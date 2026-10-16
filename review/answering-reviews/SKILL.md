---
name: answering-reviews
description: Answering review comments on a pull request - fixing or replying to every thread, from people and bots alike - until none is left without a response. Use when the user says they left a review or comments on a PR, links a PR comment or a bot's review (sourcery, code-quality), asks to respond to or address the comments, or asks whether all comments were answered.
---

# Answering reviews

A PR with review comments is waiting on you, not on the reviewer.

## Steps

1. **Collect every comment, from every author.** Inline threads: `gh api repos/<owner>/<repo>/pulls/<n>/comments` (a thread is answered when some comment has `in_reply_to_id` pointing at it, whoever wrote it). Top-level reviews and comments: `gh pr view <n> --json reviews,comments`. Bots count. Write the list down with each thread's id.

2. **Classify each one**: *fix* (the comment is right), *answer* (a question, or a request that is already met), *push back* (you think it is wrong: say why, with evidence, and leave the decision to the reviewer).

3. **Fix in one pass.** Make every *fix* change, run the affected tests (`testing`), commit and push. A fix that changes design goes through the same rules as any change (`implementing`).

4. **Reply in every thread**: what changed and the commit sha, or the answer, or the reasoning. `gh` posts as the user, so begin each reply with "(Claude)". Leave resolving threads to the reviewer.

5. **Recount.** Re-run step 1 and confirm every thread from step 1 has a reply.

## Done when

Every comment from step 1 has a reply in its thread, every *fix* is pushed with its sha in the reply, and the recount shows no thread unanswered.
