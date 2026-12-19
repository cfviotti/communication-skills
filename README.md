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
