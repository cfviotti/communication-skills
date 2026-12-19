---
name: write
description: Explain confusing results, assess a tradeoff, answer a skeptical follow-up, or write or edit a message, technical explanation, handoff, or report. Use when Caio asks why, what changed, what is still missing, or how to explain something to someone else. Skip routine acknowledgments and simple facts.
---

Use [the reader check](../../references/reader.md) for the current deliverable. If the requested deliverable is a PR body, follow [the PR instructions](../pr/SKILL.md) instead. Do not chain unrelated skills or apply this workflow to the rest of the session.

## Choose how to answer

- **Caio asks a question.** Give the answer in English unless asked otherwise. Respect "just answer". If he sounds lost, identify which two things he might be conflating and explain the link you skipped last time. For a narrow follow-up, try one or two sentences first. State what changed and the one missing link. Stop there if that answers it. Don't add a decision for the user, or repeat the conclusion. Never fill gaps with a plausible implementation story. If a fact is missing, omit it or state the uncertainty.
- **A peer asks for evidence.** Lead with what actually happened. Example of a useful distinction in a reply: “Staging put the pins in the right places on an unrotated map. The PR fixes pin placement on rotated maps. We tested that case locally only.” Add a decision or request only if the sender intends one.
- **Drafting for someone else.** Read the target exchange when available. Match the speaker's phrasing, level of familiarity and directness. Keep questions open if the sender is genuinely asking. Preserve the reason for asking. Give copy-ready text without assistant commentary inside it.
- **Editing an existing message.** Check the latest version and confirm the exact target from thread, text and author. Keep the author's additions, links, nesting and attachments. Change the requested span only. If authorized to edit live, verify the result and report what actually changed.
- **A decision or report.** Show what changes for the reader, your recommendation and the decisive reason. Keep fact, recommendation and outstanding decision distinct. Put links next to the claims they support. Include owners only where established or clearly proposed.

## Give the eye a path

Use ordinary sentences for one idea. Separate a finding from a request with a blank line. Use parallel short leads when comparing cases, ordered steps for sequences, or a table for repeated attributes. Use a visual when geometry, dependencies or changing states are the hard part. Keep a short answer short.

For Slack, use native list formatting and nesting if supported, preserving existing rich text on edits. If only plain text is available, use short paragraphs or disclose any material formatting limitation. For longer documents, check the first screen, line breaks, hierarchy, wrapping, links and any media in the actual destination when possible.

Avoid em dashes, canned compliments, forced contrasts, invented labels, and compulsory introductions or conclusions. Don't paraphrase your answer again at the end.
