"""Install the skill into one agent and prepare its display descriptions."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


SOURCE = Path(__file__).resolve().parent
FILES = ("SKILL.md", "agents/openai.yaml", "skill_language.py", "translations.json", "LICENSE")


def install(host, language):
    roots = {"codex": Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex"),
             "claude": Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude"),
             "grok": Path.home() / ".grok"}
    root = roots[host] / "skills"
    dest = root / "skill-menu-language"
    root.mkdir(parents=True, exist_ok=True)
    marker = "skill-menu-language/1"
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
    else:
        with tempfile.TemporaryDirectory(dir=root) as staging:
            stage = Path(staging) / dest.name
            for item in FILES:
                (stage / item).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(SOURCE / item, stage / item)
            if importlib.util.find_spec("yaml") is None:
                subprocess.run([sys.executable, "-m", "pip", "install", "--target",
                                str(stage / ".vendor"), "PyYAML==6.0.3"], check=True)
            (stage / "installation.json").write_text(json.dumps(
                dict(installer=marker, host=host, python=sys.executable)), encoding="utf-8")
            stage.rename(dest)
    cmd = [sys.executable, str(dest / "skill_language.py"), "--host", host]
    if language:
        cmd += ["--language", language]
    print(f"Installed: {dest}", flush=True)
    return subprocess.call(cmd)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", required=True, choices=["codex", "claude", "grok"])
    parser.add_argument("--language", help="First install defaults to auto; upgrades reuse the last choice")
    args = parser.parse_args()
    raise SystemExit(install(args.host, args.language))
