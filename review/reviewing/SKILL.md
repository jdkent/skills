---
name: reviewing
description: Reviewing code, a diff, a PR, a workflow or a pipeline from several expert perspectives, and reporting findings by severity, each reproduced or marked plausible. Use when the user asks to review, critically review, audit or evaluate something, to look at it "as a senior architect/engineer", to look for code smells, anti-patterns, dead or improperly wired code, to check changes relative to main, to audit error handling or try/except blocks, or for a pre-mortem of where code is fragile. Produces findings; fixing them is a separate step unless asked.
---

# Reviewing

A review earns its cost by finding what the author could not see: a wrong edge case, a test that proves nothing, a second copy of a rule that will drift. Restating the diff is not a finding.

## Steps

1. **Gather the change.** `git diff <base>...HEAD` plus uncommitted work; for a workflow or pipeline audit, the entry points and how each stage is wired. Read the spec, issue or plan it claims to implement: a claim in the PR body the code does not do is a finding.

2. **Pick the perspectives.** Always *architect* (boundaries, ownership, coupling, interface design, failure modes) and *engineer* (correctness, edge cases, clarity, regressions). Add *database* when schema, queries, migrations or ORM change; *frontend/TypeScript* when JS/TS changes; *domain* (statistics, the science) when a method or formula changes; *performance* when a hot path changes.

3. **Run each check below, scaled to risk.** A migration, contract change or shared helper gets all of them; a doc tweak gets 1 and 7; any diff with a `try`, a `.get` default or a fallback gets 8. In the report, every check either has its numbers or says why it was skipped.
   1. **Contract**: field and enum names exactly as the authority defines them; grep every reader of a changed field or function, in every repo that consumes it.
   2. **Tests prove something**: for each new test, would it fail if the change were reverted or subtly wrong? Mutate the code and report the score and what survived; the procedure and catalogue are in `~/.claude/skills/testing/mutations.md`.
   3. **Real inputs**: run the changed code on a stated random sample of real records (read-only) and report the counts: how many processed, how many lost or wrong, against any earlier trial.
   4. **Distinctness and loss**: for every key, hash, match, dedup, upsert or skip, construct two things that differ but share the key and show they stay two; show anything dropped is recorded with a reason.
   5. **Scale**: estimate the cost at real size (N+1 queries, whole-table loads, O(n²) loops, work repeated per permutation); time it on a realistic sample when it matters (`profiling`).
   6. **Duplication and vocabulary**: is this logic already elsewhere? Does each package's vocabulary match its scope (general library vs domain package)? For each argument and variable, what is this thing: one name used for two related things, or one thing under two names, is a finding. The smell list in `code-review` (Duplicated Code, Shotgun Surgery, Speculative Generality, ...) is a useful pass.
   7. **Prose placement**: comments say why the code is the way it is, now; rationale and history go in docs (`pruning`). User-visible behaviour is in user docs or the API spec.
   8. **Error handling**: each `try` covers only the call that raises, each caught type is tied to one line, and no handler or default (`.get`, `getattr`, a coercion) turns bad input into plausible output. The checklist is [error-handling.md](error-handling.md).
   9. **Fragility**: what reasonable future edit (a new caller, a new enum value, a reorder, an upgrade) would break this code somewhere else? Name the edit and the breakage, or drop it. The catalogue and entry format are [fragility.md](fragility.md); for a whole-module pre-mortem it is the main check.

4. **Merge and de-duplicate** findings across perspectives.

## Report

A verdict (ready / fix needed), then findings most severe first: perspective, file:line, the concrete failure scenario, why it matters, the fix direction, CONFIRMED (reproduced or traced) or PLAUSIBLE. Then the checks run with their numbers, the checks skipped and why, and what was checked and found correct. Test results only from runs you made.

## Done when

Every perspective in step 2 is covered, every check in step 3 is reported with numbers or a reason for skipping, and every finding is CONFIRMED or PLAUSIBLE with a file:line.
