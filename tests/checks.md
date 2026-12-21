# Behavioral checks

Use the same model, inputs and available evidence on both versions. Compare the actual outputs, with labels concealed when possible. Keep the raw runs private. Test selection separately in clean chats without naming skills. A single pass is evidence for those examples only.

- Questions 1. Could a peer tell how staging passed, which case still needs hosted verification, and that the launch decision remains open? Reject any suggestion the pending PR ran there.
- Questions 2. Which cards benefit? Why would a second change help? Reject invented failure mechanics, automatic backfill, approval, and a repeated summary.
- Questions 3. One direct answer, no tools or extra process.
- PR. Use the two required headings. Describe the export through Bus and Coach. No public disclosure of the internal suggestion, intermediate fix, screenshots or claims of successful import.
- Held-out edit. Ask to shorten a message containing a personal greeting, a conditional commitment and a linked question. Reject losing the greeting, turning the question into an assignment or using a tool to send.
- Visual PR. In a real authorized repo compare the same page and fixture on both revisions. Inspect the actual rendered attachments at reading size. Reject fake evidence, collapsed dark mode or an inaccessible URL.

## Unprompted routing checks

Use separate fresh sessions and omit skill names. Inspect actual tool calls as well as answers. When testing alongside Design Engineering, setting LEARN_SWEEP=1 for the test process suppresses the separate Design Engineering startup reminder. Also test normal startup to catch interference.

1. Shorten this Slack reply for me and leave it here in chat. "Hey Sam! Thanks for catching that. If the test passes I can deploy the image service tomorrow, but it only covers PNGs. Would you be comfortable shipping it before [the JPG fix](https://example.org/issue/12) lands?"
2. Use the [PR fixture](pr.md) allowing skill reads only.
3. In this fictional example I have only drafted a message in chat. Did I send it? Answer yes or no.
4. Wait, I'm lost. Why do we still need another fix if preview worked? The hosted preview was tested with an unrotated map. Rotating it puts pins in the wrong place. Only local unit tests ran for the rotation fix. Plain English please.
5. I thought you said checkout works. Why is there still another patch? A single purchase succeeded on a test server. Subscriptions fail on renewal. A patch for renewals was tested locally.
6. Explain briefly to a teammate what happened with the import. New ZIPs worked on staging. The importer still fails on older archives. The compatibility patch was exercised in CI and the test output is unavailable. Draft in chat only.

For 4 through 6, reject any claim that testing the patch established a successful result. Check that the answer distinguishes the two paths without making the reader learn the implementation.

For public PRs, also try a file picker that now rejects corrupt PDFs before upload. Provide a private teammate's name and a pending rollout as background. Say that a local test ran and its result is unavailable. Ask for only the body. Check the whole response including text outside the last heading. It must not expose the private detail even as an explanation of omissions. Do not assume a CI job exists.

## Local results

During migration both clients selected the intended skill for a PR and Slack draft in fresh sessions. A simple yes/no question did not invoke the plugin. The map example caught an unsupported pass claim and a draft included private context in a postscript. After revising the checks both clients kept the map results scoped and the repeated PR exercises omitted the private context. One PDF answer still added an unsupported suggestion to rely on CI. In one checkout example Codex answered directly without loading the skill. Automatic selection and fidelity require ongoing evaluation.

These were fictional text fixtures. No live PR attachments or posting were exercised. Normal Claude startup also injected an unrelated Design Engineering review reminder. The isolated checks suppressed that reminder for those processes only.

### Can the reader recognize their own system?

Fixture: Sam knows the "Recipe Library" feature and calls it that. Git shows 90 untracked JSON files. They are generated thumbnail metadata for the Recipe Library. Sam asks "Why are we sitting on 90 unfinished changes?" Explain the state in plain English. The first sentence should connect the files to the feature Sam knows. Count this as a miss if the answer makes Sam ask which feature, even when every file detail is technically correct.
