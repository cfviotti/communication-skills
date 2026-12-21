"""A shared checkpoint makes retries resume the first unclassified exchange."""

import datetime as dt
import fcntl
import json
import os
from contextlib import contextmanager
from zoneinfo import ZoneInfo

from .exchanges import collect
from .reviewer import MODEL, STATE, classify

WEEK = dt.timedelta(days=7)
ZONE = ZoneInfo("America/Sao_Paulo")


def first_cutoff(now, state):
    """Keep an existing review schedule or start with the last complete week."""
    marker = state / "first-cutoff.txt"
    if marker.exists():
        return dt.datetime.fromisoformat(marker.read_text().strip()).astimezone(ZONE)
    prior = min(state.glob("week-????-??-??.json"), default=None)
    if prior:
        end = dt.datetime.fromisoformat(json.loads(prior.read_text())["end"]).astimezone(ZONE)
    else:
        local = now.astimezone(ZONE)
        saturday = local - dt.timedelta(days=(local.weekday() - 5) % 7)
        end = saturday.replace(hour=19, minute=45, second=0, microsecond=0)
        if end > local:
            end -= WEEK
    write(marker, end.isoformat())
    return end


def write(path, text):
    temp = path.with_suffix(path.suffix + ".partial")
    temp.write_text(text)
    os.replace(temp, path)


def save(path, obj):
    write(path, json.dumps(obj, ensure_ascii=False, indent=2) + "\n")


@contextmanager
def lock(state=STATE):
    state.mkdir(parents=True, exist_ok=True, mode=0o700)
    with (state / "lock").open("a") as f:
        fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield


def batches(exchanges):
    batch, size = [], 0
    for item in exchanges:
        # Split requests for context fit, never drop the rest of the week.
        if batch and (len(batch) >= 48 or size + len(str(item)) > 120000):
            yield batch
            batch, size = [], 0
        batch.append(item)
        size += len(str(item))
    if batch:
        yield batch


def review_week(end, state=STATE):
    path = state / f"week-{end.date()}.json"
    data = (
        json.loads(path.read_text())
        if path.exists()
        else {
            "end": end.isoformat(),
            "model": MODEL,
            "effort": "high",
            "rows": [],
            "usage": [],
            "complete": False,
        }
    )
    if data["complete"]:
        return data
    if not all((p.is_dir() and os.access(p, os.R_OK)) for p in roots()):
        raise RuntimeError("Missing access to local Claude or Codex sessions")
    seen = {x["key"] for x in data["rows"]}
    todo = (x for x in collect(end - WEEK, end) if x["key"] not in seen)
    for batch in batches(todo):
        rows, usage = classify(batch, state)
        data["usage"].append(usage)
        data["rows"].extend(rows)
        save(path, data)
        print(end.date(), len(data["rows"]), "judged", flush=True)
    data["complete"] = True
    save(path, data)
    return data


def roots():
    from pathlib import Path

    return [Path.home() / ".claude/projects", Path.home() / ".codex/sessions"]
