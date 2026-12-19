"""Check the installed copies without modifying either client. Requires PyYAML."""

import json
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

home = Path.home()
root = Path(__file__).resolve().parents[1]
source = root / "plugin"
version = json.loads((source / ".claude-plugin/plugin.json").read_text())["version"]
sys.path.insert(0, str(home / ".codex/skills/.system/skill-creator/scripts"))
from quick_validate import validate_skill

subprocess.run(["claude", "plugin", "validate", str(root)], check=True)
for client in [".codex", ".claude"]:
    installed = home / client / "plugins/cache/communication-skills/comms" / version
    for path in source.rglob("*"):
        if path.is_file():
            copy = installed / path.relative_to(source)
            assert path.read_bytes() == copy.read_bytes(), copy
    instructions = home / client / ("AGENTS.md" if client == ".codex" else "CLAUDE.md")
    assert instructions.read_text().count((root / "routing.md").read_text()) == 1
    print(client, version, "matches plugin and routing")

for folder in sorted((source / "skills").iterdir()):
    skill = (folder / "SKILL.md").read_text()
    manual = folder.name in ("learn", "audit")
    meta = yaml.safe_load(skill.split("---", 2)[1])
    options = yaml.safe_load((folder / "agents/openai.yaml").read_text())
    assert meta["name"] == folder.name
    assert meta.get("disable-model-invocation", False) is manual
    assert (
        options.get("policy", {}).get("allow_implicit_invocation", True) is not manual
    )
    # The Codex schema validator rejects Claude's manual-only field. Check the
    # field above, then validate the shared fields without changing the source.
    with tempfile.TemporaryDirectory(dir=root / ".local") as work:
        view = Path(work) / folder.name
        view.mkdir()
        (view / "SKILL.md").write_text(
            skill.replace("disable-model-invocation: true\n", "")
        )
        ok, message = validate_skill(view)
        assert ok, message
    print(folder.name, "manual only" if manual else "automatic or explicit")
