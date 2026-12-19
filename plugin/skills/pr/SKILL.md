---
name: pr
description: Draft, create, or update a pull request title or description, including before and after screenshots, recordings, test evidence and rollout notes. Use for PR bodies in any repository. Skip code review, CI triage and branch operations unless producing the description.
---

Read [the reader check](../../references/reader.md). Write for a reviewer who sees the PR and diff and missed every conversation that led here.

**Body only means every word of the answer could be pasted into the PR.** Start at the first template heading and stop at the last relevant line. No preface, divider, notes about omissions, drafting rationale, suggestions or postscript. Never repeat confidential source material even to explain why you excluded it. For a fixture, use only the supplied evidence.

## Establish the baseline

Read the target repo's template, conventions and instructions. Inspect the actual base, merge base, current head and diff. For a stack, compare with the immediate parent. Check the relevant before path and tests on that base. Do not sell a bug introduced and removed on this branch as an improvement. Distinguish base, deployed behavior and proposed behavior.

For an edit, read the live body in full. Preserve human edits, media, issues and checkboxes. Re-fetch immediately before writing and reconcile any new edits. Update outdated claims after a rebase or upstream merge.

## Explain the change

- Match the repo title format and required headings, including gitmoji and conventional scope where expected. Don't copy one repo's checklist into another. Keep optional prose short.
- Lead with the action a user takes, what unexpectedly happens, and what changes for them. Name the page, condition and visible result. If a feature is new, introduce it. For backend changes use a concrete request, output or invariant without inventing a UI.
- Give the smallest example that lets the reviewer predict the result. Let the example explain the change once. Skip the generic restatement and commit list. For example, “Rename Books to Fiction and export the catalog. The ZIP still lists Books, so importing it restores the old name. This change writes Fiction to both the category list and each item.” Check that both outcomes are true before using any example.
- Explain why the existing path failed when that helps evaluate the fix. Include a dependency, tradeoff, remaining gap or deployment order only when it changes review or rollout. Clarify what another PR already delivered. Avoid narrating implementation history.
- Give a reproducible check with the expected outcome. Report what actually ran, where, on which version when relevant, and any meaningful check still missing. A passing unit test or mocked response cannot establish a hosted result.

## Show the evidence

Capture real UI yourself when the change is visible. Use the authorized work profile and safe fixtures. Compare the same scenario on base and head with matching viewport, theme and data. Keep the whole page in context, point to the changed detail without obscuring it, and supply separate, clearly captioned Before and After images. Show relevant light and dark states inline. Do not put dark mode behind an accordion. Put the evidence beside the claim, within the repo template.

For motion, flicker or a sequence, prefer a real recording that shows the trigger and result. Use a real response excerpt, sample export or test output for changes a screenshot cannot demonstrate. No synthetic substitutes. If blocked, state exactly what could not be captured. Never present a mockup as proof.

For an authorized PR update attach through a repo-approved host or the GitHub editor. Confirm visibility, scrub private data and keep internal links, local paths, names and workspace details out of public repos. Check the saved, rendered body, image loading, order, captions, links and readability. Preserve earlier assets unless superseded. If only drafting in chat, keep media local and don't publish.

## Scope

A request for copy returns copy only. Create as draft unless directed otherwise. Respect branch and push permissions. Do not independently request review, post comments, merge, or trigger workflows. If publishing was requested, report the link and any relevant evidence gap. For a body-only request return only the PR body, including meaningful test gaps inside the appropriate section.
