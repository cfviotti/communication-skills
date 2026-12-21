"""Validate source, optionally comparing installed client caches. Requires PyYAML."""

import argparse
import json
from pathlib import Path

import yaml

root = Path(__file__).resolve().parents[1]
source = root / "plugin"
plugin = json.loads((source / ".claude-plugin/plugin.json").read_text())
version = plugin["version"]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--installed", choices=["codex", "claude"], action="append", default=[])
args = parser.parse_args()

market = json.loads((root / ".claude-plugin/marketplace.json").read_text())
assert market["plugins"][0]["name"] == plugin["name"] == "comms"
assert (root / market["plugins"][0]["source"]).resolve() == source
assert (root / "LICENSE").read_bytes() == (source / "LICENSE").read_bytes()
folders = {p.name for p in (source / "skills").iterdir() if p.is_dir()}
assert folders == {"write", "pr", "learn", "audit"}
for name in sorted(folders):
    folder = source / "skills" / name
    skill = (folder / "SKILL.md").read_text()
    manual = name in ("learn", "audit")
    meta = yaml.safe_load(skill.split("---", 2)[1])
    options = yaml.safe_load((folder / "agents/openai.yaml").read_text())
    assert meta["name"] == name and meta["description"].strip()
    assert meta.get("disable-model-invocation", False) is manual
    assert options.get("policy", {}).get("allow_implicit_invocation", True) is not manual
    print(name, "manual only" if manual else "automatic or explicit")

for client in args.installed:
    installed = Path.home() / f".{client}/plugins/cache/communication-skills/comms" / version
    for path in source.rglob("*"):
        if path.is_file():
            copy = installed / path.relative_to(source)
            assert path.read_bytes() == copy.read_bytes(), copy
    print(client, version, "matches plugin source")
