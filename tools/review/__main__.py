"""One macOS agent for both transcript sources, independent of interactive sessions."""

import argparse
import datetime as dt
import json
import os
import plistlib
import shutil
import subprocess
import sys
from pathlib import Path

from .reports import inspect_pattern, monthly, show, weekly_text
from .reviewer import ROOT, STATE, pilot
from .weekly import WEEK, ZONE, first_cutoff, lock, review_week, save, write

LABEL = "local.comms.review"
AGENT = Path.home() / "Library/LaunchAgents" / f"{LABEL}.plist"
DOMAIN = f"gui/{os.getuid()}"


def schedule(enable):
    if AGENT.exists():
        subprocess.run(
            ["launchctl", "bootout", f"{DOMAIN}/{LABEL}"],
            check=False,
            capture_output=True,
        )
    if not enable:
        AGENT.unlink(missing_ok=True)
        return
    AGENT.parent.mkdir(parents=True, exist_ok=True)
    STATE.mkdir(mode=0o700, parents=True, exist_ok=True)
    python = shutil.which("python3") or sys.executable
    config = {
        "Label": LABEL,
        "WorkingDirectory": str(ROOT),
        "ProgramArguments": [python, "-m", "tools.review", "run"],
        # Daily catch-up also covers login after a missed Saturday or a failed call.
        "StartCalendarInterval": {"Hour": 20, "Minute": 0},
        "RunAtLoad": True,
        "ProcessType": "Background",
        "Umask": 0o077,
        "StandardOutPath": str(STATE / "schedule.log"),
        "StandardErrorPath": str(STATE / "schedule.log"),
        "EnvironmentVariables": {"PATH": "/usr/bin:/bin:/opt/homebrew/bin:/usr/local/bin"},
    }
    AGENT.write_bytes(plistlib.dumps(config))
    subprocess.run(["launchctl", "bootstrap", DOMAIN, str(AGENT)], check=True)


def run(now, state=STATE):
    weeks = []
    end = first_cutoff(now, state)
    changed = False
    while end <= now:
        report = state / f"week-{end.date()}.md"
        week = review_week(end, state)
        weeks.append(week)
        if not report.exists():
            inspect_pattern(week, state)
            text = weekly_text(week, weeks[0] if len(weeks) > 1 else None)
            write(state / "latest.md", text)
            write(report, text)
            changed = True
        if len(weeks) > 1 and (len(weeks) - 1) % 4 == 0 and not (state / f"month-{end.date()}.md").exists():
            monthly(weeks, state)
            changed = True
        end += WEEK
    save(
        state / "status.json",
        {
            "checked": now.isoformat(),
            "reports": len(weeks),
            "next_week_end": end.isoformat(),
        },
    )
    return changed


def notify(message):
    subprocess.run(
        [
            "/usr/bin/osascript",
            "-e",
            f'display notification "{message}" with title "Comms"',
        ],
        check=False,
        capture_output=True,
        timeout=15,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["install", "uninstall", "run", "status", "pilot", "show"])
    parser.add_argument("key", nargs="?")
    args = parser.parse_args()
    os.umask(0o077)
    if args.action in ("install", "uninstall"):
        schedule(args.action == "install")
    elif args.action == "pilot":
        pilot()
    elif args.action == "show":
        show(args.key)
    elif args.action == "status":
        status = STATE / "status.json"
        print(json.loads(status.read_text()) if status.exists() else "No completed check yet")
        print(STATE / "latest.md")
    else:
        try:
            with lock():
                if run(dt.datetime.now(ZONE)):
                    notify("Your local communication review is ready. Ask Comms for the latest report.")
        except BlockingIOError:
            print("Review already running")
        except Exception as exc:  # noqa: BLE001 - the scheduler must redact all failures
            # Never write model output, request text or conversation paths to the log.
            name = type(exc).__name__
            print(dt.datetime.now(ZONE).isoformat(), "Review failed", name)
            save(
                STATE / "status.json",
                {"failed": dt.datetime.now(ZONE).isoformat(), "error": name},
            )
            notify("Review interrupted. The next check will retry from the last saved batch.")
            sys.exit(1)


if __name__ == "__main__":
    main()
