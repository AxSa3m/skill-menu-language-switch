import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import skill_language as menu


class NativeMenuTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.skills = self.root / "skills"
        self.skill = self.skills / "demo" / "SKILL.md"
        self.skill.parent.mkdir(parents=True)
        self.original = b"---\r\nname: demo\r\ndescription: Find things\r\n---\r\n# Run these steps\r\n"
        self.skill.write_bytes(self.original)
        self.interface = self.skill.parent / "agents" / "openai.yaml"
        for attr, val in [("STATE", self.root / "state"), ("HERE", self.root)]:
            p = patch.object(menu, attr, val)
            p.start()
            self.addCleanup(p.stop)
        (self.root / "packs").mkdir()
        self.catalog = self.root / "packs/ja.json"
        self.catalog.write_text("{}", encoding="utf8")

    def put(self, source):
        for language, value in (("zh-CN", "查找项目"), ("ja", "項目を探す"), ("en", "")):
            (self.catalog.parent / (language + ".json")).write_text(
                json.dumps({menu.phrase_id("demo", source): value}), encoding="utf8")

    def apply(self, host, lang, **kwargs):
        return menu.switch(host, lang, [self.skills], **kwargs)

    def test_codex_preserves_metadata_body_line_endings_and_restores_bytes(self):
        self.interface.parent.mkdir()
        original = b'\xef\xbb\xbfinterface:\r\n  display_name: Demo\r\n  short_description: "Search" # keep\r\n  icon_small: "./icon.svg"\r\n'
        self.interface.write_bytes(original)
        self.put("Search")
        for lang in ("zh-CN", "ja"):
            self.assertEqual(self.apply("codex", lang)["changed"], 1)
            self.assertEqual(self.apply("codex", lang)["changed"], 0)
            self.assertIn(b"# keep\r\n", self.interface.read_bytes())
            self.assertEqual(self.skill.read_bytes(), self.original)
        self.apply("codex", "original")
        self.assertEqual(self.interface.read_bytes(), original)

    def test_new_sidecar_roundtrip_and_manual_edit_protection(self):
        self.put("Find things")
        self.apply("codex", "ja")
        self.assertTrue(self.interface.exists())
        self.apply("codex", "original")
        self.assertFalse(self.interface.exists())
        self.apply("codex", "ja")
        self.interface.write_bytes(b"# user edit")
        self.assertTrue(self.apply("codex", "original")["errors"])
        self.assertEqual(self.interface.read_bytes(), b"# user edit")

    def test_grok_updates_only_metadata_and_restores_exact_bytes(self):
        self.put("Find things")
        self.assertEqual(self.apply("grok", "ja")["changed"], 1)
        head, meta, body = menu.frontmatter_parts(self.skill.read_bytes())
        self.assertEqual(menu.yaml.safe_load(meta)["metadata"]["short-description"], "項目を探す")
        self.assertEqual(menu.yaml.safe_load(meta)["description"], "Find things")
        self.assertEqual(body, menu.frontmatter_parts(self.original)[2])
        self.assertEqual(self.apply("grok", "original")["changed"], 1)
        self.assertEqual(self.skill.read_bytes(), self.original)

    def test_extend_to_new_language_and_refresh_saved_choice(self):
        export = self.root / "fr.json"
        result = self.apply("codex", "fr", pending=export)
        self.assertEqual(result["missing"], 1)
        self.assertFalse(self.interface.exists())
        data = json.loads(export.read_text(encoding="utf8"))
        data[0]["translation"] = "Rechercher des éléments"
        export.write_text(json.dumps(data), encoding="utf8")
        self.assertEqual(self.apply("codex", "fr", import_file=export)["changed"], 1)
        self.assertEqual(self.apply("codex", None)["language"], "fr")

    def test_auto_and_unsupported_host(self):
        self.put("Find things")
        with patch.object(menu, "system_language", return_value="ja-JP"):
            self.assertEqual(self.apply("codex", "auto")["language"], "ja")
        self.assertEqual(self.apply("claude", "ja")["status"], "no-display-only-adapter")
        self.assertEqual(self.skill.read_bytes(), self.original)

    def test_on_demand_full_names_roundtrip_and_reuse(self):
        # The previous selection must remain usable while the agent prepares new text.
        self.put("Find things")
        self.apply("codex", "简体中文")
        for name, translation in (
            ("हिन्दी", "चीज़ें खोजें"), ("Español", "Buscar elementos"),
            ("العربية", "البحث عن عناصر"), ("Français", "Rechercher des éléments"),
            ("বাংলা", "বিষয় খুঁজুন"), ("Português", "Procurar itens"),
            ("Bahasa Indonesia", "Cari item"), ("اردو", "اشیا تلاش کریں"),
        ):
            with self.subTest(name=name):
                previous = self.interface.read_bytes()
                first = self.apply("codex", name)
                self.assertEqual(first["status"], "translations_required")
                self.assertEqual(self.interface.read_bytes(), previous)
                self.assertEqual(self.apply("codex", name)["request_file"], first["request_file"])
                rows = json.loads(Path(first["request_file"]).read_bytes())
                self.assertEqual([r["source"] for r in rows], ["Find things"])
                rows[0]["translation"] = translation
                ready = self.root / "ready.json"
                ready.write_text(json.dumps(rows), encoding="utf8")
                self.assertEqual(self.apply("codex", name, import_file=ready)["missing"], 0)
                self.assertEqual(menu.display_info(self.interface.read_bytes())[2].value, translation)
                self.assertEqual(self.apply("codex", None)["changed"], 0)
        self.apply("codex", "恢复原文")
        self.assertFalse(self.interface.exists())

    def test_partial_import_waits_for_remaining_translations(self):
        self.put("Find things")
        self.apply("codex", "简体中文")
        previous = self.interface.read_bytes()
        extra = self.skills / "second/SKILL.md"
        extra.parent.mkdir()
        extra.write_bytes(self.original.replace(b"demo", b"second"))
        request = self.apply("codex", "法语")
        rows = json.loads(Path(request["request_file"]).read_bytes())
        rows[0]["translation"] = "Rechercher"
        ready = self.root / "partial.json"
        ready.write_text(json.dumps(rows[:1]), encoding="utf8")
        result = self.apply("codex", "French", import_file=ready)
        self.assertEqual((result["missing"], result["changed"]), (1, 0))
        self.assertEqual(self.interface.read_bytes(), previous)
        self.assertEqual(self.apply("codex", None)["language"], "zh-CN")

    def test_names_and_variants(self):
        for name in ("巴西葡萄牙语", "Português do Brasil", "Brazilian Portuguese", "pt_BR"):
            self.assertEqual(menu.select_language(name), "pt-br")
        self.assertNotEqual(menu.select_language("葡萄牙语"), menu.select_language("葡萄牙语（葡萄牙）"))
        with self.assertRaisesRegex(ValueError, "Hindi"):
            menu.select_language("印度")

    def test_clean_installer_copies_only_requested_pack(self):
        checkout = Path(__file__).resolve().parents[1]
        env = dict(os.environ, HOME=str(self.root), USERPROFILE=str(self.root),
                   CODEX_HOME=str(self.root / "codex"), SKILL_MENU_LANGUAGE_STATE=str(self.root / "state"),
                   PYTHONIOENCODING="utf-8")
        dest = self.root / "codex/skills/skill-menu-language"
        subprocess.run([sys.executable, str(checkout / "install.py"), "--host", "codex", "--defer"],
                       env=env, capture_output=True, check=True)
        self.assertTrue((dest / "installation.json").is_file())
        self.assertFalse((dest / "packs").exists())
        self.assertFalse((self.root / "state").exists())
        first = subprocess.run([sys.executable, str(checkout / "install.py"), "--host", "codex",
                                "--language", "Français"], env=env, capture_output=True, check=True)
        self.assertIn(b"translations_required", first.stdout)
        self.assertFalse((dest / "packs").exists())
        self.assertFalse((dest / "docs").exists())
        subprocess.run([sys.executable, str(dest / "skill_language.py"), "--language", "中文"],
                       env=env, capture_output=True, check=True)
        self.assertEqual([p.name for p in (dest / "packs").iterdir()], ["zh-CN.json"])
        self.assertFalse((dest / "translations.json").exists())

    def test_plugin_menu_changes_one_string_and_restores(self):
        path = self.skills / ".codex-plugin" / "plugin.json"
        path.parent.mkdir()
        original = (b'\xef\xbb\xbf{\r\n "name":"demo","description":"Search",'
                    b'"apps":"./.app.json","interface":{"displayName":"Demo",'
                    b'"shortDescription":"Search"}\r\n}\r\n')
        path.write_bytes(original)
        self.catalog.write_text(json.dumps({
            menu.phrase_id("plugin:demo", "Search"): "検索"
        }), encoding="utf8")
        self.assertEqual(self.apply("codex", "ja")["changed"], 1)
        self.assertEqual(path.read_bytes(), original.replace(b'"shortDescription":"Search"',
                         '"shortDescription":"検索"'.encode()))
        self.assertEqual(self.apply("codex", "ja")["changed"], 0)
        self.apply("codex", "original")
        self.assertEqual(path.read_bytes(), original)

    def test_no_plugin_field_no_semantic_fallback(self):
        self.assertIsNone(menu.plugin_display(self.skills / "plugin.json",
                          b'{"name":"x","description":"Used for routing"}'))

    def test_portable_plugin_changes_only_openai_extension(self):
        data = b'{"name":"x","extensions":{"other":{"interface":{"shortDescription":"A"}},"com.openai":{"interface":{"shortDescription":"B"}}}}'
        name, source, change = menu.plugin_display(self.skills / "plugin.json", data)
        self.assertEqual((name, source), ("plugin:x", "B"))
        self.assertEqual(change("译文"), data.replace(b'"B"', '"译文"'.encode()))


if __name__ == "__main__":
    unittest.main()
