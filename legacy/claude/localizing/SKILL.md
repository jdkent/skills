---
name: localizing
description: Reproduce an unexplained failure and name its cause before changing any code. Use when the report arrives as evidence rather than a diagnosis - a pasted traceback, pytest output, CI log, asv table, screenshot, or a live URL to a failed job, run, or record - or when the user asks "why did X fail", "replicate this", "check this error", or reports something broken with no cause named. Ends at a named cause plus a failing test; applying the fix belongs to another skill.
---

# Localizing

A failure is **localized** when it reproduces on demand from a committed input and the cause is named at `file:line`. Until then, every fix is a guess, and a guess that happens to make the symptom go away is worse than no fix.

## Steps

1. **Capture the artifact verbatim first.** Save the traceback, log, table, or URL payload to the scratchpad before reading any source. Paraphrasing an error loses the field that identifies it.

2. **Reproduce from the real input, not a reconstruction.** If the report names a live record - a studyset, a meta-analysis, a collection, a job - fetch that record and drive the failure with it. A synthetic input that resembles the real one tests a different bug. Commit the minimal real input once it is found.

3. **Reproduce in the environment that failed.** Match the interpreter, the container, and the dependency versions. Read `AGENTS.md` / `.github/copilot-instructions.md` for the project's own commands rather than inventing one. Where local editable installs are in play, print `<pkg>.__file__` and confirm it points where you think before trusting any result.

4. **Shrink it.** Bisect the input, then the configuration, to the smallest case that still fails. Note what makes the failure disappear - that boundary is usually the cause.

5. **Name the cause and classify it:** introduced by this branch / pre-existing on the base branch / pre-existing but this branch makes it load-bearing / latent and unreachable through the public API. A pre-existing bug that this branch turns into a headline feature's failure mode is this branch's problem.

6. **Write the test that fails against the unfixed source**, and state the count it fails at. A finding without a reproduction is an opinion.

7. **Name the repo that owns the fix.** The symptom surfaces where it is observed; the cause often lives upstream. Fix it where the rule belongs, not where it was noticed.

8. **Stop.** Report the cause, the reproduction, the classification, and the owning repo. Fixing during the hunt changes the tree the remaining hunt runs against, and coupled findings get misdiagnosed.

## Done when

The failure reproduces on demand from a committed input, the cause is named at `file:line`, a test fails against the unfixed source, and the owning repo is identified.

## Report

State plainly what you checked and found **correct**, not only what you found broken - a report that lists only problems gives the reader no way to tell scope from silence. If a hypothesis was investigated and ruled out, say so and say how.
