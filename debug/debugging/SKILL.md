---
name: debugging
description: Debugging a failure or unexpected result by reproducing it from the real input, naming its cause at file:line, and, when a fix is wanted, making the smallest fix with a test that fails without it. Use when the user pastes an error, traceback or log ("I got this"), links a failing CI job, run or record, says something is not working, broken or failing (locally, on staging or in production), asks "why does/is/are..." about unexpected behaviour or missing or wrong data, asks to fix the bugs or issues already identified, or asks whether a bug was fixed.
---

# Debugging

A failure is **localized** when it reproduces on demand from a committed input and the cause is named at `file:line`. Until then every fix is a guess.

## Steps

1. **Capture the artifact verbatim** (traceback, log, CI output, the URL's payload) to the scratchpad before reading source. Paraphrase loses the field that identifies it.

2. **Reproduce from the real input.** When the report names a live record (a studyset, a meta-analysis, a job, an article), fetch that record and drive the failure with it; a synthetic look-alike tests a different bug. When a reproduction is hard to get, `diagnosing-bugs` lists ways to build a tight red/green loop.

3. **Reproduce where it failed**: the same interpreter, container, platform and dependency versions (`choosing-environment`). Read-only access to staging or production is for looking, never for writing.

4. **Shrink it.** Bisect the input, then the configuration, to the smallest failing case. What makes the failure disappear is usually the cause.

5. **Name the cause and classify it**: introduced by this branch / pre-existing on the base branch / pre-existing but made load-bearing here / latent. When the failure is specific to a platform or environment, name what differs there (integer width on Windows, a missing service, a stale cache), not only what makes it pass.

6. **For missing or wrong data** ("why are there no X", "what accounts for the gap"), count the affected records and split them by cause, with a number per cause and one example each, before proposing any change.

7. **Write the test that fails against the unfixed source**, and give the count it fails at.

8. **Fix only when asked**, or when the request implies it ("fix", "minimal fix", "make it pass"). Fix in the repo that owns the rule, not where the symptom showed, with the smallest diff that turns the test green. A "why" question ends at step 7 with the fix offered.

## Report

The cause at file:line, the reproduction, the classification, the owning repo. Say what you checked and found correct, and each hypothesis you ruled out and how. When data looks lost, say first which copy is affected (the source, or a derived artifact that can be rebuilt).

## Done when

The failure reproduces from a committed input, the cause is named at file:line, a test fails against the unfixed source, and, if a fix was wanted, that test passes with the fix in the owning repo.
