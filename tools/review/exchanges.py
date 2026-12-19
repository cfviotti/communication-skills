"""Read visible text only. No session copies or raw conversation index on disk."""

import datetime as dt
import hashlib
import json
import re
from pathlib import Path

SOURCES = {
    "Claude": ".claude/projects/*/*.jsonl",
    "Codex": ".codex/sessions/*/*/*/rollout-*.jsonl",
}
# Count the exchange when the next user message arrives, even across weeks.
SKIP = re.compile(
    r"^(?:LEARN-SWEEP|COMMS-REVIEW|# AGENTS\.md instructions|\[SYSTEM NOTIFICATION|"
    r"This session is being continued from a previous conversation|Caveat:|"
    r"<(?!response-annotations>|send_user_message_question_reply>))",
    re.IGNORECASE,
)
PRIVATE = re.compile(
    r"(?i)\b(?:password|passwd|authorization|api[_ -]?key|access[_ -]?token|"
    r"client[_ -]?secret|private[_ -]?key|secret|bearer)\b[\s:=\"']+(?:bearer\s+|basic\s+)?\S+|"
    r"\b(?:gh[pousr]_|github_pat_|xox[baprs]-|sk-|AKIA)[\w-]{10,}|"
    r"(?:https?|file|slack)://\S+|(?:/Users/|/home/|~/)\S+|"
    r"\S+@\S+\.\w+|\b[\w+/=-]{32,}|\b\d{7,}\b"
)


def clean(text):
    text = re.sub(r"<system-reminder>.*?</system-reminder>", "", text, flags=re.DOTALL)
    text = text.rsplit("## My request:", 1)[-1] if "# Files mentioned by the user:" in text else text
    text = re.sub(r"\s*<environment_context>.*?</environment_context>", "", text, flags=re.DOTALL)
    return text.strip()


def excerpt(text, limit):
    text = re.sub(r"```.*?(?:```|$)|~~~.*?(?:~~~|$)", "[block]", text, flags=re.DOTALL)
    text = re.sub(
        r"-----BEGIN [^-]+-----.*?(?:-----END [^-]+-----|$)",
        "[private]",
        text,
        flags=re.DOTALL,
    )
    text = PRIVATE.sub("[redacted]", text)
    text = "\n".join(line.rstrip() for line in text.splitlines())
    if len(text) > limit:
        return text[: limit // 2] + " […] " + text[-limit // 2 :]
    return text


def messages(app, path):
    with path.open("rb") as stream:
        for line in stream:
            if not line.endswith(b"\n"):
                break
            if app == "Codex":
                if b'"session_meta"' in line[:120]:
                    meta = json.loads(line)["payload"]
                    if meta.get("source") not in ("vscode", "cli", "desktop"):
                        return
                    continue
                if b'"response_item"' not in line[:120] or b'"message"' not in line[:200]:
                    continue
                row = json.loads(line)
                msg = row["payload"]
                if msg.get("type") != "message":
                    continue
                user = msg.get("role") == "user"
                if not user and (msg.get("role") != "assistant" or msg.get("phase") != "final_answer"):
                    continue
            else:
                if b'"user"' not in line[:600] and b'"assistant"' not in line[:600]:
                    continue
                row = json.loads(line)
                if row.get("type") not in ("assistant", "user") or any(
                    row.get(key)
                    for key in (
                        "isMeta",
                        "isSidechain",
                        "isCompactSummary",
                        "sourceToolAssistantUUID",
                    )
                ):
                    continue
                msg = row["message"]
                user = row["type"] == "user"
                if not user and msg.get("stop_reason") not in (
                    "end_turn",
                    "stop_sequence",
                ):
                    continue
            body = msg.get("content", "")
            if isinstance(body, list):
                body = "\n".join(
                    b.get("text", "") for b in body if b.get("type") in ("input_text", "output_text", "text")
                )
            if not body:
                continue
            text = clean(body)
            if user and text.startswith(("LEARN-SWEEP", "COMMS-REVIEW")):
                return
            if not text or (user and SKIP.match(text)):
                continue
            yield dt.datetime.fromisoformat(row["timestamp"]).astimezone(), user, text


def collect(start, end, home=None):
    seen = set()
    for app, pattern in SOURCES.items():
        for path in sorted((home or Path.home()).glob(pattern)):
            if path.stat().st_mtime < start.timestamp():
                continue
            prompt = answer = previous = ""
            session = hashlib.sha256(path.name.encode()).hexdigest()[:16]
            for when, user, text in messages(app, path):
                if when >= end:
                    break
                if not user:
                    answer = text
                    continue
                if prompt and answer and when >= start:
                    # Forked chats may replay an earlier transcript.
                    key = hashlib.sha256((app + when.isoformat() + answer + text).encode()).hexdigest()[:20]
                    if key not in seen:
                        seen.add(key)
                        yield {
                            "key": key,
                            "app": app,
                            "session": session,
                            "when": when.isoformat(),
                            "context": excerpt(previous, 650),
                            "question": excerpt(prompt, 1400),
                            "answer": excerpt(answer, 3200),
                            "followup": excerpt(text, 1300),
                        }
                if answer:
                    previous = answer
                prompt, answer = text, ""
