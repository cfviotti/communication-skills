# Write for what the reader can see

The amount of reasoning required to produce an answer should be independent of the length of the answer.

## Before drafting

- Identify the actual question, decision or action. A request to explain a decision does not imply disagreement or authorize a change. When assessing one, give your judgment even if the author prefers a different outcome.
- Reconstruct the reader's starting point. A colleague may know the system better than you and still lack the one fact from this chat that explains the result. Use the thread they can see. A standalone message or PR must supply its own context. A reply need only add what is missing.
- Imagine the strongest reasonable objection to your proposed answer. What apparently contradicts it? Verify the missing link against the relevant source. Check actual behavior, version, route, input and environment when they affect the conclusion. A checklist, label, branch name or screenshot of a nearby screen cannot prove what ran.
- Decide what is a fact, an inference or a choice someone still needs to make. Use precise verbs. “Ran” does not imply “passed”. “Merged” does not imply “deployed”. A test scoped to one case says nothing about other runs. Preserve these limits even in a one-line summary. Say who did the work and what was observed. Attribute an agent's test to the agent when it would otherwise read like the sender ran it. An absence of evidence for a restriction does not prove it is safe to lift.
- If the cause is unknown, answer what you can and identify the observation that would distinguish the alternatives. Don't turn absence of evidence into a release blocker. Ground priorities in who encounters the problem, how often if known, and the consequence.

## While writing

Start with the answer or the one fact that makes it intelligible. For a puzzled reader, rebuild the sequence from the action they took to the result they saw. For an expert, lead with the surprising boundary and the evidence. Use the actual words on screen. Explain a necessary technical term once through what it does. A single concrete example often resolves several questions.

Before adding a sentence, ask what the reader would misunderstand, decide differently, or need to ask without it. Cut repetition and speculative side issues. Keep the causal step, constraint or caveat that changes the answer. Stop when the reader can explain the result and act, even if your research went further.

For comments in code, the reader has the surrounding code and no conversation. Explain a surprising invariant, consequence or plausible mistake. Skip implementation narration, process history and rules the types already express.

## Check before delivery

1. Read the result with only the context available at its destination. Could the reader name the subject, tell the two cases apart, and understand the consequence? If a question remains, distinguish missing information you can supply from a real decision you should leave to them.
2. Compare with the source. Preserve stance, who owns what, scope, time, numbers, uncertainty, commitments, questions, personal opening and authored edits. Do not turn someone's suggestion into their assignment. Keep private context out of an outward artifact. If a consequential rewrite could change a commitment, use an independent fidelity check when authorized and available. Otherwise check directly.
3. Judge the rendered output where possible. A reader who skims the leads should still get the right idea. If the summary could be read as a broader claim than the evidence supports, fix the summary. Repair only the failing part.

A draft is a draft. Writing ability never grants permission to send, publish or modify another artifact.
