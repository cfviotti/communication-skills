# Communication skills

Use one entry point when you need to force a pass. In Claude Code use `/comms:write`. In Codex use `$comms:write`. A PR request routes to the PR instructions. A simple question should get a simple answer, without invoking a skill.

| Task | Skill | Activation |
| --- | --- | --- |
| Explain something, answer a follow-up, write or edit a message | [write](plugin/skills/write/SKILL.md) | Automatic or explicit |
| Draft or update a PR, capture and check evidence | [pr](plugin/skills/pr/SKILL.md) | Automatic or explicit |
| Diagnose a specific draft | [audit](plugin/skills/audit/SKILL.md) | Explicit |
| Test a possible change against feedback | [learn](plugin/skills/learn/SKILL.md) | Explicit |

[The reader check](plugin/references/reader.md) asks what a reader knows, what they will ask next and what evidence supports the answer. For example, if a reviewer asks how a change passed before it merged, explain what ran on staging, what changed locally and what still needs a hosted test.

## Install

Clone the source and run the commands for the client you use. Keep the checkout in place.

```sh
git clone https://github.com/cfviotti/communication-skills.git
cd communication-skills

# Claude Code
claude plugin marketplace add "$PWD"
claude plugin install comms@communication-skills

# Codex
codex plugin marketplace add "$PWD"
codex plugin add comms@communication-skills
```

Start a new session and try “Shorten this release note while keeping the open question and the links.” If you want the same routing outside plugin selection, copy the relevant parts of [routing.md](routing.md) into your own instructions and adjust the checkout path. The plugin does not change those files, send messages or start a background review.

[Design Eng](https://github.com/cfviotti/design-engineering-skills) is optional. If you clone the two repositories side by side, running `./install.sh --with-comms` from Design Eng installs both in the clients it finds.

To update, pull the source and run `claude plugin update comms@communication-skills` or `codex plugin add comms@communication-skills`. Start a new session.

## Verify

Use Python 3.11 or newer. Run `python3 -m unittest discover -s tests` for feedback and review tests. With PyYAML installed, `python3 tests/verify.py` checks both clients' skill settings. Add `--installed codex` or `--installed claude` to compare a default local cache with the source. See [behavioral checks](tests/checks.md) for examples.

## Optional feedback

Choose whether to enable feedback capture in your agent instructions. With your approval, an agent can save one short paraphrase per topic and conversation with `python3 tools/feedback.py record topic-slug 'short paraphrase'`. Inspect pending suggestions with `python3 tools/feedback.py list`. They stay in the ignored `.local/learning/inbox` on this machine. Never store private conversations, links or identifiers. Source IDs are hashed. Unidentified sessions cannot inflate counts. Detection relies on the agent recognizing a correction and having write access.

Two distinct identifiable sessions or one explicit general preference make a topic eligible for review. The Design Engineering daily reminder can include that count when the repos are siblings. Run `comms:learn` to review it. No preferences are promoted automatically. To test isolation, repeat counting and input checks run `python3 -m unittest discover -s tests`.

## Optional weekly review on macOS

**This sends filtered excerpts from local Claude Code and Codex chats to the signed-in Codex service.** Only run it if you can share that content. The four skills work without it.

The first run uses the most recent complete week as a baseline. Subsequent runs pick up from the saved schedule. Reports live in `.local/reviews/latest.md` and, after four more weeks, `.local/reviews/monthly.md`.

### What the score means

One observation is a finished text answer followed by a user message. A likely
miss means that follow-up reveals a communication problem the original answer
could reasonably have prevented. A new request or disagreement alone does not
qualify. Unclear cases and mechanical replies stay out of the denominator.
An answer with no subsequent user message provides no evidence either way.

Every week one Codex reviewer checks eligible local Claude Code and Codex chats.
It uses the CLI default model at high effort, then examines examples
from separate chats to challenge the leading finding. Every four weeks the same
model uses xhigh effort to compare the counts against the previous period and
the baseline. No other agent runs a parallel review. If enabled, Design Eng manages design and engineering preferences separately.

This measures observed follow-ups, not skill activation or causation. Changes
in task mix, model, chat length or capture coverage can move the rate. Long
threads carry more weight. Clipping can remove evidence. The baseline used
flattened whitespace, so treat changes in layout judgments cautiously.
An example code lets you check a decision against the original local text.
No preferences are changed automatically.

### Run the optional review

With readable histories for both clients and a signed-in Codex CLI, run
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
do not change hook trust or create a recurring chat. To choose a model, put its CLI identifier in `.local/reviews/model.txt`. Stop the LaunchAgent before moving the checkout.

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


## License

[MIT](LICENSE) © Caio Viotti. Keep the copyright and permission notice with copies or substantial portions of this work.
