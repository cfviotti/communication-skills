---
name: write
description: Explain confusing results, assess a tradeoff, answer a skeptical follow-up, or write or edit a message, technical explanation, handoff, or report. Use for shortening an existing draft and when Caio asks why, what changed, what is still missing, or how to explain something to someone else. Skip routine acknowledgments and simple facts.
---

Read [the reader check](../../references/reader.md) for the current deliverable. If the requested deliverable is a PR body, follow [the PR instructions](../pr/SKILL.md) instead. Do not chain unrelated skills or apply this workflow to the rest of the session.

## Choose how to answer

- **Caio asks a question.** Answer in English unless asked otherwise. Respect "just answer". For one confusing follow-up, normally use a single paragraph of up to three short sentences. Say which case worked, which other case matters and how far the evidence goes. No preamble, headings or recap for this case. Never infer a successful result from "we ran it". Expand only for additional questions, explicit depth or a necessary distinction.
- **A peer asks for evidence.** Lead with what actually happened. Example of a useful distinction in a reply: “Staging put the pins in the right places on an unrotated map. The PR fixes pin placement on rotated maps. We tested that case locally only.” Add a decision or request only if the sender intends one.
- **Drafting for someone else.** Read the target exchange when available. Match the speaker's phrasing, level of familiarity and directness. Keep questions open if the sender is genuinely asking. Preserve the reason for asking. Give copy-ready text without assistant commentary inside it.
- **Editing an existing message.** Check the latest version and confirm the exact target from thread, text and author. Keep the author's additions, links, nesting and attachments. Change the requested span only. If authorized to edit live, verify the result and report what actually changed.
- **A decision or report.** Show what changes for the reader, your recommendation and the decisive reason. Keep fact, recommendation and outstanding decision distinct. Put links next to the claims they support. Include owners only where established or clearly proposed.

## Give the eye a path

Use ordinary sentences for one idea. Separate a finding from a request with a blank line. Use parallel short leads when comparing cases, ordered steps for sequences, or a table for repeated attributes. Use a visual when geometry, dependencies or changing states are the hard part. Keep a short answer short.

For Slack, use native list formatting and nesting if supported, preserving existing rich text on edits. If only plain text is available, use short paragraphs or disclose any material formatting limitation. For longer documents, check the first screen, line breaks, hierarchy, wrapping, links and any media in the actual destination when possible.

Avoid em dashes, canned compliments, forced contrasts, invented labels, and compulsory introductions or conclusions. Don't paraphrase your answer again at the end.

## Final check for claims about results

Compare the answer against the original evidence, including when a tool call summarized it. For each result word such as "passed", "fixed", "shipped" or "approved", locate the matching result in the source. If the source says only that a check ran, write "tested locally" or "the result wasn't reported". Remove every stronger claim before delivery.
