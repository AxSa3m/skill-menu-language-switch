import json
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
        self.catalog = self.root / "translations.json"
        self.catalog.write_text("{}", encoding="utf8")

    def put(self, source):
        self.catalog.write_text(json.dumps({
            menu.phrase_id("demo", source): {"zh-CN": "查找项目", "ja": "項目を探す", "en": ""}
        }), encoding="utf8")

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


if __name__ == "__main__":
    unittest.main()
