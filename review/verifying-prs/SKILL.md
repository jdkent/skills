---
name: verifying-prs
description: Verifying that a pull request fixes the issue it claims to - reproducing the issue on the base branch, rerunning that reproduction on the PR head, testing the PR's tests against the unfixed code, timing the change at growing sizes when it touches a hot path, and writing a markdown review the user can post. Use when the user links an issue and its PR, asks whether a PR fixes an issue, asks to reproduce an issue and check the fix, or asks for a review of a contributor's bug-fix PR before merging.
---

# Verifying PRs

A PR is **verified** when the issue's reproduction is *red* on the base commit and *green* on the PR head, in the same environment, and the PR's tests go red when the fix is removed. Reading the diff and agreeing with it is not verification.

This skill strings together `debugging` (reproduce), `testing` (tests that fail when wrong), `profiling` (growth curves) and `reviewing` (findings with file:line). Their rules apply; the steps below say where each one plugs in.

## Steps

1. **Gather the claim, verbatim.** Save to the scratchpad: the issue (`gh issue view N --json title,body,comments`), the PR (`gh pr view N --json title,body,commits,baseRefName,headRefOid,closingIssuesReferences,comments,reviews`), its diff, and the inline review comments (`gh api repos/O/R/pulls/N/comments`), bots included. With only a PR, find the issue in `closingIssuesReferences` or the body; with none, the PR body is the claim. List the claim as checkable statements: the expected and actual outputs, and every behaviour the PR body or the bot summary says it adds.

2. **Two worktrees, one environment.** `git fetch upstream pull/N/head:pr-N`, then `git worktree add --detach <dir>/base $(git merge-base upstream/<base> pr-N)` and `git worktree add --detach <dir>/head pr-N`. Never `git stash` or switch the user's branch. Run both with the same interpreter (`choosing-environment`) and point it at each tree with `PYTHONPATH=<tree>`; confirm with `python -c "import pkg; print(pkg.__file__)"` that each run imports the tree you meant, since an editable install silently wins otherwise. Record both SHAs. Test suites, benchmarks and mutation runs go to beast, with the worktrees there too (`choosing-environment` step 5; for NiMARE, reuse the env recorded in the project memory).

3. **Reproduce on base.** Run the issue's script as written, from a file in the scratchpad. The output must match the issue's "actual" section; when it does not, say how it differs, check whether base moved since the issue's version, and stop if it cannot be reproduced. A fix for a bug nobody can trigger is a finding on its own. When the issue is not a bug, the red state is what base lacks: for a feature, show the missing capability on base and exercise it on head with a real input; for a refactor or a performance issue, pin base's outputs and prove head's are identical (`preserving-behavior`); for a docs change, build or render the changed page and check each claim it makes against the code.

4. **Run the same script on head**, and compare with the issue's "expected". Then widen it along the branches the diff creates: each option or strategy the code now switches on, the empty case, the input shapes the touched code indexes into (sliced, reordered, filtered views; missing columns; one row). Every concern raised in an existing review comment gets its own reproduction here and is marked CONFIRMED or REFUTED with the output.

5. **Prove the tests.** For each test the PR adds, copy the PR's test file into the base tree and run it: it must fail on base, and the report gives the failure. Then mutate the fix on head (revert one hunk at a time, then mutations from the catalogue in `~/.claude/skills/testing/mutations.md`) and rerun; list the mutations that survived. Where a branch from step 4 has no test, or a mutation survived, write the test: in the module's existing test file, using its fixtures, `parametrize` style and naming, with expected values from an independent source (`testing`). Run it red on base and green on head. Keep these tests in the scratchpad as a patch; the contributor's branch is theirs.

6. **Decide on performance, then measure if it can matter.** Skip with a one-line reason when the diff is docs, tests or config only, or when the changed lines sit outside any loop over data and add constant work. Otherwise name the size the touched code scales with (studies, foci, voxels, permutations) and time base against head at three sizes, each about 4x the last, with peak memory (`tracemalloc` or `/usr/bin/time -v`) beside time. Run both versions in one process, alternating rounds and reporting medians: separate processes on this machine vary more than most effects. Report the growth exponent for each (slope of log time against log size) and whether the PR changed it; a constant-factor change gets its percentage.

7. **Run the scoped suite on head**: the test files the PR touches plus those that import the changed functions, and the linters the repo's CI runs. Report counts. A failure also present on base is pre-existing and says so.

8. **Write the review** to `pr-reviews/pr-N.md` in the repo root (untracked), following `report-template.md`. It is written to the contributor, who will read it on GitHub: specific, kind, every claim backed by output from steps 3-7. Strip local paths, usernames and scratchpad names from anything that will be posted.

9. **Offer to post; never post unasked.** Give the command (`gh pr review N --repo O/R --comment --body-file pr-reviews/pr-N.md`) and ask which kind: comment, approve or request changes. Posting is public and goes out under the user's name. Remove the worktrees when the user is done with them (`git worktree remove`).

## Done when

The reproduction has been run on both SHAs with outputs recorded; each PR test is shown failing on base; every surviving mutation, uncovered branch and earlier review concern is listed with its status; performance has either a three-size before/after table with exponents or a one-line reason for skipping; and the review file exists, unposted, with the posting command offered.
