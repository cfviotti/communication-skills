# Comms

Ask for an explanation or a draft with `comms:write`. It checks what the reader already knows, verifies the most likely point of confusion, and chooses the format for that answer. Give it a PR body request and it uses `comms:pr` to check the actual base and capture relevant evidence.

Call `comms:audit` for a critique, or `comms:learn` to evaluate a possible change to these preferences. Neither should run by default. Use the slash prefix in Claude Code and the dollar prefix in Codex.

The plugin runs without background hooks and never publishes a draft on its own. See [LICENSE](LICENSE) for reuse.
