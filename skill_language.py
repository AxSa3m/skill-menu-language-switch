"""Prepare localized display metadata for native agent skill pickers."""

import argparse
import ctypes
import hashlib
import json
import locale
import os
from pathlib import Path
import re
import sqlite3
import stat
import subprocess
import sys
import tempfile
import unicodedata
from contextlib import contextmanager
sys.path.insert(0, str(Path(__file__).resolve().parent / ".vendor"))
import yaml


HERE = Path(__file__).resolve().parent
CODEX = Path(os.environ.get("CODEX_HOME") or (Path.home() / ".codex"))
STATE = Path(os.environ.get("SKILL_MENU_LANGUAGE_STATE") or
             (Path(os.environ.get("LOCALAPPDATA") or os.environ.get("XDG_STATE_HOME") or
                   (Path.home() / ".local/state")) / "skill-menu-language"))

BUILTIN = {"en", "ja", "zh-CN", "zh-TW"}
GUIDE_LANGUAGES = ("en", "zh-CN", "hi", "es", "ar", "fr", "bn", "pt", "id", "ur")
LANGUAGE_NAMES = {
    "de": ("German", "Deutsch", "德语", "德文"),
    "fr": ("French", "Français", "法语", "法文"),
    "es": ("Spanish", "Español", "西班牙语", "西语"),
    "pt": ("Portuguese", "Português", "葡萄牙语", "葡语"),
    "pt-br": ("Brazilian Portuguese", "Português do Brasil", "葡萄牙语（巴西）", "巴西葡萄牙语", "巴西葡语"),
    "pt-pt": ("European Portuguese", "Português de Portugal", "葡萄牙语（葡萄牙）", "欧洲葡萄牙语"),
    "it": ("Italian", "Italiano", "意大利语"),
    "la": ("Latin", "Latina", "Lingua Latina", "拉丁语", "拉丁文"),
    "ko": ("Korean", "한국어", "韩语", "韩国语"),
    "th": ("Thai", "ไทย", "ภาษาไทย", "泰语"),
    "ar": ("Arabic", "العربية", "阿拉伯语", "Modern Standard Arabic", "العربية الفصحى", "现代标准阿拉伯语"),
    "id": ("Indonesian", "Bahasa Indonesia", "印度尼西亚语", "印尼语"),
    "ur": ("Urdu", "اردو", "乌尔都语"),
    "hi": ("Hindi", "हिन्दी", "हिंदी", "印地语"),
    "ta": ("Tamil", "தமிழ்", "泰米尔语"),
    "bn": ("Bengali", "Bangla", "বাংলা", "孟加拉语"),
    "en": ("English", "英语"), "ja": ("Japanese", "日本語", "日语"),
    "zh-CN": ("中文", "简体中文", "Chinese", "Mandarin Chinese", "普通话", "Simplified Chinese"), "zh-TW": ("繁體中文", "繁体中文", "Traditional Chinese"),
    "auto": ("跟随系统语言", "系统语言", "System language"),
    "original": ("恢复原文", "原文", "Original descriptions"),
}


def codex_packages():
    """Materialized packages plus installed entries in managed local marketplaces."""
    cache = CODEX / "plugins/cache"
    packages = set()
    for package in cache.glob("*/*"):
        versions = [p for p in package.iterdir() if p.is_dir() and
                    re.fullmatch(r"\d+(?:\.\d+)*", p.name)] if package.is_dir() else []
        if versions:
            packages.add(max(versions, key=lambda p: tuple(map(int, p.name.split(".")))).resolve())
        if (package / "local").is_dir():
            packages.add((package / "local").resolve())
    runtime = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache") / "codex-runtimes"
    markets = list((CODEX / ".tmp/bundled-marketplaces").glob("*"))
    markets.extend(runtime.glob("*/plugins/*"))
    for market in markets:
        for plugin in (market / "plugins").glob("*"):
            root = plugin.resolve()
            if root.is_relative_to(market.resolve()) and (cache / market.name / plugin.name).is_dir():
                packages.add(root)
    return sorted(packages)


def skill_files(host="codex", extra=(), packages=None):
    if extra:
        return sorted({p.resolve() for root in extra for p in root.rglob("SKILL.md")})
    if host == "grok":
        return sorted((Path.home() / ".grok/skills").rglob("SKILL.md"))
    skills = CODEX / "skills"
    roots = [skills, skills / ".system", Path.home() / ".agents/skills"]
    roots.extend(p / "skills" for p in (codex_packages() if packages is None else packages))
    files = {p.resolve() for root in roots for p in root.glob("*/SKILL.md")}
    # gstack on Windows also registers a small number of nested copies.
    files.update(p.resolve() for p in (skills / "gstack").glob("*/SKILL.md"))
    return sorted(files)


def metadata(path):
    text = path.read_text(encoding="utf-8-sig")
    match = re.match(r"^---\s*\n(.*?)\n---[ \t]*(?:\n|$)", text, re.S)
    if not match:
        raise ValueError("缺少技能元数据")
    try:
        info = yaml.safe_load(match[1])
    except yaml.YAMLError:
        # Codex also accepts simple unquoted, single-line descriptions containing ": ".
        names = re.findall(r"^name: +([^\n]+)$", match[1], re.M)
        descriptions = re.findall(r"^description: +([^\n]+)$", match[1], re.M)
        if len(names) != 1 or len(descriptions) != 1 or descriptions[0][0] in "|>":
            raise
        info = {"name": names[0], "description": descriptions[0]}
    return str(info["name"]), str(info["description"]).strip()


def scalar_node(mapping, key):
    if not isinstance(mapping, yaml.MappingNode):
        raise ValueError("界面配置应为 YAML 映射")
    matches = [value for field, value in mapping.value if field.value == key]
    if len(matches) > 1:
        raise ValueError("界面配置有重复字段")
    return matches[0] if matches else None


def display_info(data, group="interface", label="short_description"):
    text = (data or b"").decode("utf-8-sig")
    root = yaml.compose(text)
    interface = scalar_node(root, group) if root else None
    field = scalar_node(interface, label) if interface else None
    if field and not isinstance(field, yaml.ScalarNode):
        raise ValueError("不支持的介绍格式")
    return text, interface, field


def replace_description(data, value, group="interface", label="short_description"):
    text, interface, field = display_info(data, group, label)
    nl = "\r\n" if "\r\n" in text else "\n"
    quoted = json.dumps(value, ensure_ascii=False)
    if field:
        start, end = field.start_mark.index, field.end_mark.index
        suffix = nl if text[start:end].endswith("\n") else ""
        text = text[:start] + quoted + suffix + text[end:]
    elif interface:
        if interface.flow_style:
            raise ValueError("不支持向行内 YAML 对象添加字段")
        start = interface.start_mark.index - interface.start_mark.column
        indent = " " * interface.start_mark.column
        text = text[:start] + indent + label + ": " + quoted + nl + text[start:]
    else:
        text += (nl if text and not text.endswith("\n") else "") + group + ":" + nl
        text += "  " + label + ": " + quoted + nl
    result = (b"\xef\xbb\xbf" if data and data.startswith(b"\xef\xbb\xbf") else b"") + text.encode()
    before = yaml.safe_load(data or b"") or {}
    before.setdefault(group, {})[label] = value
    if yaml.safe_load(result) != before:
        raise ValueError("校验未通过，已保留原文件")
    return result


def system_language():
    if sys.platform == "darwin":
        try:
            return subprocess.check_output(["defaults", "read", "-g", "AppleLocale"], text=True).strip().split("@")[0]
        except (OSError, subprocess.CalledProcessError):
            pass
    if os.name != "nt":
        return (os.environ.get("LC_ALL") or os.environ.get("LC_MESSAGES") or os.environ.get("LANG")
                or locale.getlocale()[0] or "en").split(".")[0]
    buf = ctypes.create_unicode_buffer(85)
    lang_id = ctypes.windll.kernel32.GetUserDefaultUILanguage()
    if ctypes.windll.kernel32.LCIDToLocaleName(lang_id, buf, len(buf), 0):
        return buf.value
    return locale.windows_locale.get(lang_id, "en").replace("_", "-")


def select_language(tag):
    def normalize(value):
        return " ".join(unicodedata.normalize("NFKC", value).casefold().split()).replace("_", "-")
    tag = normalize(tag)
    for language, names in LANGUAGE_NAMES.items():
        if any(tag == normalize(name) for name in names):
            return language
    if tag in ("india", "indian", "印度", "印度语"):
        raise ValueError("请选择具体语言，例如：印地语、泰米尔语、孟加拉语 / Choose Hindi, Tamil or Bengali.")
    if tag in ("自动", "默认语言"):
        return "auto"
    if tag == "zh" or tag.startswith("zh-"):
        return "zh-TW" if any(x in tag.split("-") for x in ("tw", "hk", "mo", "hant")) else "zh-CN"
    if tag in ("c", "posix"):
        return "en"
    return tag.split("-")[0] if tag.split("-")[0] in ("en", "ja") else tag


def load_pack(lang):
    """Load only the chosen built-in. Other languages use user-local SQLite rows."""
    if lang not in BUILTIN:
        return {}
    pack = HERE / "packs" / (lang + ".json")
    receipt = HERE / "installation.json"
    if receipt.is_file():
        source_root = json.loads(receipt.read_bytes()).get("pack_source")
        if source_root:
            source = Path(source_root) / pack.name
            if source.is_file():
                incoming = source.read_bytes()
                local = read_file(pack)
                if incoming != local:
                    json.loads(incoming)
                    atomic_replace(pack, incoming, local)
    return json.loads(pack.read_bytes()) if pack.is_file() else {}


def frontmatter_parts(data):
    match = re.match(rb"((?:\xef\xbb\xbf)?---[ \t]*\r?\n)(.*?)(^---[ \t]*\r?$)", data, re.M | re.S)
    if not match:
        raise ValueError("Missing YAML frontmatter")
    return data[:match.start(2)], match[2], data[match.end(2):]


def display_adapter(host, original, fallback):
    if host == "codex":
        field = display_info(original)[2]
        return (field.value if field and field.value else fallback,
                lambda text: replace_description(original, text))
    head, meta, tail = frontmatter_parts(original)
    group, label = "metadata", "short-description"
    field = display_info(meta, group, label)[2]
    return (field.value if field and field.value else fallback,
            lambda text: head + replace_description(meta, text, group, label) + tail)


def plugin_display(path, original):
    """Read only an explicit JSON UI field. Never fall back to routing descriptions."""
    text = original.decode("utf-8-sig")
    manifest = json.loads(text)
    keys = ["interface", "shortDescription"]
    if path.parent.name != ".codex-plugin":
        keys = ["extensions", "com.openai"] + keys
    obj = manifest
    for key in keys[:-1]:
        obj = obj.get(key) if isinstance(obj, dict) else None
    if not isinstance(obj, dict) or not isinstance(obj.get(keys[-1]), str) or not obj[keys[-1]]:
        return None
    def replace(value):
        node = yaml.compose(text)
        for key in keys:
            node = scalar_node(node, key)
        updated = text[:node.start_mark.index] + json.dumps(value, ensure_ascii=False) + text[node.end_mark.index:]
        expected = json.loads(text)
        target = expected
        for key in keys[:-1]:
            target = target[key]
        target[keys[-1]] = value
        if json.loads(updated) != expected:
            raise ValueError("Plugin manifest verification failed")
        return updated.encode("utf-8-sig" if original.startswith(b"\xef\xbb\xbf") else "utf-8")
    return "plugin:" + manifest["name"], obj[keys[-1]], replace


def read_file(path):
    return path.read_bytes() if path.is_file() else None


def atomic_replace(path, data, expected):
    if data is None:
        if read_file(path) != expected:
            raise ValueError("Concurrent file change")
        path.unlink(missing_ok=True)
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, name = tempfile.mkstemp(dir=path.parent)
    tmp = Path(name)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        if read_file(path) != expected:
            raise ValueError("Concurrent file change")
        if path.exists():
            tmp.chmod(stat.S_IMODE(path.stat().st_mode))
        os.replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)


@contextmanager
def locked_state():
    STATE.mkdir(parents=True, exist_ok=True)
    with (STATE / "switch.lock").open("a+b") as lock:
        lock.seek(0)
        if os.name == "nt":
            import msvcrt
            msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            fcntl.flock(lock.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        db = sqlite3.connect(STATE / "state.sqlite", isolation_level=None)
        try:
            db.execute("CREATE TABLE IF NOT EXISTS backups(host, path, original BLOB, before_hash, after_hash, PRIMARY KEY(host,path))")
            db.execute("CREATE TABLE IF NOT EXISTS words(id, lang, text, PRIMARY KEY(id,lang))")
            db.execute("CREATE TABLE IF NOT EXISTS prefs(host PRIMARY KEY, lang)")
            yield db
        finally:
            db.close()


def digest(data):
    return hashlib.sha256(data).hexdigest() if data is not None else "absent"


def phrase_id(name, source):
    return digest((name + "\0" + source).encode("utf-8"))


def import_words(db, path):
    rows = json.loads(path.read_text(encoding="utf-8-sig"))
    prepared = []
    for row in rows:
        text = row["translation"].strip()
        if not text or len(text) > 300 or any(ord(c) < 32 for c in text):
            raise ValueError("Use a single-line translation of 1 to 300 characters.")
        lang = select_language(row["language"])
        prepared.append((phrase_id(row["name"], row["source"]), lang, text))
    db.executemany("INSERT OR REPLACE INTO words VALUES(?,?,?)", prepared)


def switch(host, setting=None, roots=(), pending=None, import_file=None):
    if host == "claude":
        return {"host": host, "status": "no-display-only-adapter",
                "detail": "Claude Code shares description with model routing. No skill files were changed."}
    with locked_state() as db:
        if import_file:
            import_words(db, import_file)
        saved = db.execute("SELECT lang FROM prefs WHERE host=?", (host,)).fetchone()
        setting = setting or (saved[0] if saved else "auto")
        setting = select_language(setting)
        lang = select_language(system_language()) if setting == "auto" else setting
        if not re.fullmatch(r"[a-zA-Z]{1,12}(?:-[a-zA-Z0-9]{1,12})*", lang):
            raise ValueError("Invalid language tag")
        restore = lang == "original"
        catalog = load_pack(lang)
        packages = codex_packages() if host == "codex" and not roots else []
        index = {s.parent / "agents/openai.yaml" if host == "codex" else s: s
                 for s in skill_files(host, roots, packages)}
        if host == "codex":
            for directory in list(roots) or packages:
                for rel in (".codex-plugin/plugin.json", "plugin.json"):
                    manifest = directory / rel
                    if manifest.is_file():
                        index[manifest] = manifest
        if restore:
            entries = db.execute("SELECT path FROM backups WHERE host=?", (host,))
            index = {Path(p): (Path(p).parent.parent / "SKILL.md" if host == "codex" and Path(p).name != "plugin.json" else Path(p))
                     for (p,) in entries if not roots or any(Path(p).is_relative_to(r) for r in roots)}
        missing, errors, prepared = {}, [], []
        changed = matched = 0
        for path, skill in index.items():
            try:
                if not skill.is_file():
                    continue
                current = read_file(path)
                row = db.execute("SELECT original,before_hash,after_hash FROM backups WHERE host=? AND path=?",
                                 (host, str(path))).fetchone()
                original = row[0] if row else current
                if row and current != original and digest(current) not in row[1:]:
                    raise ValueError("Changed externally; left untouched. Inspect before reapplying.")
                if restore:
                    desired = original
                else:
                    if host == "codex" and path.name == "plugin.json":
                        entry = plugin_display(path, original)
                        if not entry:
                            continue
                        name, source, replace = entry
                    else:
                        name, fallback = metadata(skill)
                        source, replace = display_adapter(host, original, fallback)
                    key = phrase_id(name, source)
                    custom = db.execute("SELECT text FROM words WHERE id=? AND lang=?", (key, lang)).fetchone()
                    value = custom[0] if custom else catalog.get(key)
                    if value is None:
                        missing[key] = dict(name=name, source=source, language=lang, translation="")
                        continue
                    if pending:
                        matched += 1
                        continue
                    desired = original if value == source or value == "" else replace(value)
                matched += 1
                prepared.append((path, original, current, desired))
            except (KeyError, OSError, ValueError, yaml.YAMLError) as exc:
                errors.append(f"{path}: {exc}")
        if pending or (missing and lang not in BUILTIN):
            payload = json.dumps(list(missing.values()), ensure_ascii=False, indent=2).encode("utf-8")
            if pending:
                with pending.open("xb") as f:
                    f.write(payload)
            else:
                pending = STATE / "requests" / f"{host}-{lang}-{digest(payload)[:16]}.json"
                if not pending.exists():
                    atomic_replace(pending, payload, None)
            return dict(host=host, language=lang, preference=setting, matched=matched, changed=0,
                        missing=len(missing), errors=errors, status="translations_required" if missing else "preview",
                        request_file=str(pending.resolve()))
        for path, original, current, desired in prepared:
            try:
                if desired != current:
                    if read_file(path) != current:
                        raise ValueError("Concurrent file change")
                    db.execute("INSERT OR REPLACE INTO backups VALUES(?,?,?,?,?)",
                               (host, str(path), original, digest(current), digest(desired)))
                    atomic_replace(path, desired, current)
                    changed += 1
                if desired == original:
                    db.execute("DELETE FROM backups WHERE host=? AND path=?", (host, str(path)))
            except (OSError, ValueError) as exc:
                errors.append(f"{path}: {exc}")
        db.execute("INSERT OR REPLACE INTO prefs VALUES(?,?)", (host, setting))
        return dict(host=host, preference=setting, language=lang, matched=matched, changed=changed,
                    missing=len(missing), errors=errors)


def main():
    if os.name == "nt" and not sys.stdout.isatty():
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--host", choices=["codex", "grok", "claude"], default="codex")
    p.add_argument("--language", help='Language name (e.g. "Deutsch", "Português do Brasil", "印地语"), system language, original, or a language tag')
    p.add_argument("--list-languages", action="store_true", help="Show recognized full language names")
    p.add_argument("--root", type=Path, action="append", help="Explicit skill root; replaces default scan")
    p.add_argument("--export-missing", type=Path, help="Write untranslated descriptions for an agent; preview only")
    p.add_argument("--import-translations", type=Path, help="Import completed translation rows")
    args = p.parse_args()
    if args.list_languages:
        print("\n".join(" · ".join(LANGUAGE_NAMES[key]) for key in GUIDE_LANGUAGES))
        return 0
    result = switch(args.host, args.language, [r.resolve() for r in args.root or []],
                    args.export_missing, args.import_translations)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if result.get("errors") else 0


if __name__ == "__main__":
    raise SystemExit(main())
