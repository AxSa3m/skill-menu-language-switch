"""Install the skill into one agent and prepare its display descriptions."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


SOURCE = Path(__file__).resolve().parent
FILES = ("SKILL.md", "agents/openai.yaml", "skill_language.py", "LICENSE")
LEGACY_CATALOGS = {
    "9b2675e55e03f8d740e303b7233f04ffa86d07cddb8891c6200c0cec97ae75cb",
    "e96ed33d9c5fe35c9c2edecdc41c10b064a2f0c36f6955078883c5970fce1ee1",
}


def install(host, language, defer=False):
    roots = {"codex": Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex"),
             "claude": Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude"),
             "grok": Path.home() / ".grok"}
    root = roots[host] / "skills"
    dest = root / "skill-menu-language"
    root.mkdir(parents=True, exist_ok=True)
    marker = "skill-menu-language/1"
    receipt_data = dict(installer=marker, host=host, python=sys.executable, pack_source=str(SOURCE / "packs"))
    receipt_bytes = json.dumps(receipt_data).encode("utf-8")
    if dest.exists():
        receipt = dest / "installation.json"
        if not receipt.exists() or json.loads(receipt.read_text(encoding="utf-8")).get("installer") != marker:
            raise SystemExit(f"Existing skill is not owned by this installer: {dest}")
        # Upgrades preserve any journals and restore points for the controller itself.
        for item in FILES:
            if item == "agents/openai.yaml":
                continue
            target = dest / item
            fd, tmp = tempfile.mkstemp(dir=target.parent)
            os.close(fd)
            try:
                shutil.copyfile(SOURCE / item, tmp)
                os.replace(tmp, target)
            finally:
                Path(tmp).unlink(missing_ok=True)
        fd, tmp = tempfile.mkstemp(dir=dest)
        try:
            with os.fdopen(fd, "wb") as f:
                f.write(receipt_bytes)
            os.replace(tmp, receipt)
        finally:
            Path(tmp).unlink(missing_ok=True)
        # Only remove unmodified monolithic catalogs shipped by previous releases.
        legacy = dest / "translations.json"
        if legacy.is_file() and hashlib.sha256(legacy.read_bytes().replace(b"\r\n", b"\n")).hexdigest() in LEGACY_CATALOGS:
            legacy.unlink()
    else:
        with tempfile.TemporaryDirectory(dir=root) as staging:
            stage = Path(staging) / dest.name
            for item in FILES:
                (stage / item).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(SOURCE / item, stage / item)
            if importlib.util.find_spec("yaml") is None:
                subprocess.run([sys.executable, "-m", "pip", "install", "--target",
                                str(stage / ".vendor"), "PyYAML==6.0.3"], check=True)
            (stage / "installation.json").write_bytes(receipt_bytes)
            stage.rename(dest)
    cmd = [sys.executable, str(dest / "skill_language.py"), "--host", host]
    if language:
        cmd += ["--language", language]
    print(f"Installed: {dest}", flush=True)
    if defer:
        return 0
    return subprocess.call(cmd)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", required=True, choices=["codex", "claude", "grok"])
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--language", help="Choose a language by name; defaults to the system language on first install")
    mode.add_argument("--defer", action="store_true", help="Install the controller without preparing or applying a language")
    args = parser.parse_args()
    raise SystemExit(install(args.host, args.language, args.defer))
