# Communication skills

Use one entry point when you need to force a pass. In Claude Code use `/comms:write`. In Codex use `$comms:write`. A PR request routes to the PR instructions. A simple question should get a simple answer, without invoking a skill.

| Task | Skill | Activation |
| --- | --- | --- |
| Explain something, answer a follow-up, write or edit a message | [write](plugin/skills/write/SKILL.md) | Automatic or explicit |
| Draft or update a PR, capture and check evidence | [pr](plugin/skills/pr/SKILL.md) | Automatic or explicit |
| Diagnose a specific draft | [audit](plugin/skills/audit/SKILL.md) | Explicit |
| Test a possible change against feedback | [learn](plugin/skills/learn/SKILL.md) | Explicit |

[The shared reader check](plugin/references/reader.md) is the source of truth. [The global instructions](routing.md) keep the basics available when skill selection misses. The plugin has no automatic sends or background training. Global instructions ask the current agent to save sanitized communication feedback only when the author corrects the writing or explicitly endorses a reusable choice. Examples are fictional. Keep real messages and evaluation logs local.

## Local installation

Run from the repo root. Each client uses the same source.

```sh
claude plugin marketplace add "$PWD"
claude plugin install comms@communication-skills
codex plugin marketplace add "$PWD"
codex plugin add comms@communication-skills
```

For new machines, add the contents of routing.md to the global instructions in each app.

To update the skills, bump the plugin version, run `claude plugin update comms@communication-skills` and `codex plugin add comms@communication-skills`, then start fresh sessions. If routing.md changes, sync the marked blocks in both global files and preserve the rollback journal. The source repo must stay at its installed path.

## Verification and rollback

Run `.local/venv/bin/python tests/verify.py` on the installed Mac. It checks the two copies against source, validates each manual switch and runs the Codex schema check on shared fields. Claude's manual activation field is checked separately because the standalone Codex validator does not accept it. See [behavioral checks](tests/checks.md).

Keep a local backup of your previous settings before changing global instructions.

## Feedback and review

An agent can save one short paraphrase per topic and conversation with `python3 tools/feedback.py record topic-slug 'short paraphrase'`. Inspect pending suggestions with `python3 tools/feedback.py list`. They stay in the ignored `.local/learning/inbox` on this machine. Never store private conversations, links or identifiers. Source IDs are hashed. Unidentified sessions cannot inflate counts. Detection relies on the agent recognizing a correction and having write access.

Two distinct identifiable sessions or one explicit general preference make a topic eligible for review. The Design Engineering daily reminder can include that count when the repos are siblings. Run `comms:learn` to review it. No preferences are promoted automatically. To test isolation, repeat counting and input checks run `python3 -m unittest discover -s tests`.

## Does Comms help?

Ask either agent “How is Comms doing?” from any project on this Mac. Both can read
[the latest weekly report](.local/reviews/latest.md) and [the four-week comparison](.local/reviews/monthly.md)
once generated. The first report covers the week before installation. The first
four-week report becomes available after four full weeks with Comms.

### What the score means

One observation is a finished text answer followed by a user message. A likely
miss means that follow-up reveals a communication problem the original answer
could reasonably have prevented. A new request or disagreement alone does not
qualify. Unclear cases and mechanical replies stay out of the denominator.
An answer with no subsequent user message provides no evidence either way.

Every week one Codex reviewer checks eligible local Claude Code and Codex chats.
It classifies exchanges with GPT-6.3 Astra at high effort, then examines examples
from separate chats to challenge the leading finding. Every four weeks the same
model uses xhigh effort to compare the counts against the previous period and
the baseline. No other agent runs a parallel review. Learn Taste still collects
design and engineering preferences separately.

This measures observed follow-ups, not skill activation or causation. Changes
in task mix, model, chat length or capture coverage can move the rate. Long
threads carry more weight. Clipping can remove evidence. The baseline used
flattened whitespace, so treat changes in layout judgments cautiously.
An example code lets you check a decision against the original local text.
No preferences are changed automatically.

### Run on this Mac

From this repo with Python 3.11+ and a signed-in Codex CLI, run
`python3 -m tools.review` with one of these arguments.

| Argument | Effect |
|---|---|
| `install` | Install the per-user macOS LaunchAgent and check due work immediately. |
| `status` | Show the latest check and next weekly cutoff. |
| `run` | Catch up on completed weeks. Finished weeks make no new model requests. |
| `show CODE` | Print the filtered exchange from local history. Treat this output as private. |
| `pilot` | Exercise the real reviewer with five fictional examples. |
| `uninstall` | Stop scheduled runs and keep the local reports. |

Weeks close Saturday at 19:45 São Paulo time. The Mac checks at login and daily
at 20:00 local time, then requests a macOS notification when a report is ready.
A shared file lock prevents overlap. Completed batches are saved before the next
batch. A failed request retries on the next check. Run and unit-test commands
do not change hook trust or create a recurring chat. Stop the LaunchAgent before
restoring the old skill installation.

### Privacy

Only install where sending filtered text from **both** clients to the signed-in
Codex service is appropriate. This is not offline inference. Local parsing skips
tool output, images, reasoning, known automation and subagents. It removes common
credentials, URLs and code blocks and shortens long messages. Filtering cannot
guarantee removal of sensitive content. The reviewer receives conversation text
on stdin in an ephemeral read-only session with apps, hooks, web search and the
shell tool disabled. It does not resume user threads.

The ignored `.local/reviews` folder contains dates, hashed identifiers,
classifications, usage, generic recommendations, reports and scheduler status.
Source messages are read on demand. Removing a conversation makes its example
unavailable. Weekly and monthly usage totals cover completed model calls,
excluding separate pilot runs. The LaunchAgent is `local.comms.review`.
