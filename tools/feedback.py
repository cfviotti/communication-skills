"""Keep reviewable communication preferences on this machine, outside the plugin."""

import argparse
import datetime
import fcntl
import hashlib
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / ".local" / "learning"


def session_hash():
    session = (
        os.getenv("CODEX_THREAD_ID")
        or os.getenv("CLAUDE_CODE_SESSION_ID")
        or os.getenv("CODEX_SESSION_ID")
    )
    if session:
        return hashlib.sha256(session.encode()).hexdigest()[:16]
    # Missing identity must not turn repeated feedback into independent votes.
    return "unknown"


def record(key, observation, general=False):
    if not re.fullmatch(r"[a-z][a-z0-9-]{1,63}", key):
        raise ValueError("Use a short lowercase topic slug")
    if (
        not 1 <= len(observation.strip()) <= 300
        or "\n" in observation
        or "://" in observation
    ):
        raise ValueError(
            "Use a sanitized one-line paraphrase without links (300 characters max)"
        )
    if os.environ.get("LEARN_SWEEP"):
        return
    inbox = ROOT / "inbox"
    inbox.mkdir(parents=True, exist_ok=True, mode=0o700)
    path = inbox / f"{key}.json"
    with (ROOT / "lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        data = json.loads(path.read_text()) if path.exists() else {"examples": {}}
        session = session_hash()
        data["examples"][session] = {
            "date": str(datetime.date.today()),
            "feedback": observation.strip(),
        }
        data["general"] = general or data.get("general", False)
        data["ready"] = data["general"] or len(set(data["examples"]) - {"unknown"}) >= 2
        pending = path.with_suffix(".pending")
        pending.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
        pending.replace(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    add = sub.add_parser("record")
    add.add_argument("topic")
    add.add_argument("observation")
    add.add_argument("--general", action="store_true")
    sub.add_parser("list")
    args = parser.parse_args()
    if args.action == "list":
        for path in sorted((ROOT / "inbox").glob("*.json")):
            data = json.loads(path.read_text())
            print(path.stem, "ready" if data["ready"] else "pending")
            for example in data["examples"].values():
                print(" ", example["date"], example["feedback"])
    else:
        try:
            record(args.topic, args.observation, args.general)
        except ValueError as error:
            sys.exit(str(error))


if __name__ == "__main__":
    main()
