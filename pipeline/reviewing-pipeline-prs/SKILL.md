---
name: reviewing-pipeline-prs
description: Review a PR (or batch) from the meta-analysis pipeline roadmap - ingestion, pondie, neurostore, study_schema, NiMARE, compose-runner - for correctness, test depth, comment-vs-documentation placement, performance, architecture/abstraction, and edge cases drawn from the real inputs. Use when the orchestrator asks for a PR review or re-check. Produces a findings report; never edits, comments on, approves or merges the PR.
---

# Reviewing pipeline PRs

A review is worth its cost when it finds what the author could not see: a wrong edge case, a test that proves nothing,
a second copy of logic that will drift. Restating the diff is not a finding. Scale effort to risk: a data migration,
a contract change or a shared helper gets every section; a registry line or a doc tweak gets 1 and 6 only.
This is the pipeline's instance of the `reviewing` skill: the sections below carry the pipeline's contract, scale
and inputs.

## 1. Correctness against the contract
- The contract is study_schema main (field and enum names exactly) plus the canvas item and the decisions in
  `~/projects/workflow_coordination/ROADMAP_JOURNAL.md`. A claim in the PR body that the code doesn't do is a finding.
- Grep every reader of a changed field or function across all six repos, not just this one.

## 2. Tests: do they prove anything?
For each new test ask: would it fail if the change were reverted or subtly wrong? Findings:
- asserts only that code runs, a type, or a non-empty result; mocks the very thing under test; checks source text
  (`inspect.getsource`) instead of behaviour; one happy-path fixture for logic with branches.
- Missing: the edge cases from section 5; a regression test that reproduces the bug a fix claims to fix.
Prove a weak test weak by mutating the code locally (flip a condition, drop a line) and running it. Report what survived.

## 3. Comments vs documentation
- A code comment says why this code is the way it is, in the present. Design rationale, history, alternatives and
  "how the pipeline works" belong in the design doc / journal (or the commit message), not inline.
- Behaviour a user or API caller can see (a new endpoint, a changed default, a new warning, a dropped input, a status
  code) must be in user-facing docs/OpenAPI; a comment is not enough. Missing user docs is a finding.
  Don't ask for CHANGELOG entries in neurostore. The user removed one from #1825 ("you do not need to write to the
  changelog", 2026-10-10). Elsewhere, ask only if the repo's recent merged PRs edit its changelog.
- For heavy prose diffs, load the `pruning` skill for the full rules.

## 4. Performance
Estimate the cost at the real scale, don't guess: ns-pond is ~61k papers / ~680k catalog rows; neurostore points ~2M;
NiMARE permutations ×10k. Look for per-row queries (N+1), loading a whole table, unbatched UPDATEs, O(n²) over points,
work repeated per permutation or per fold, re-reading files in a loop. Time it on a realistic sample when it matters
(load `profiling` for growth curves). A migration's lock scope and duration is always in scope.

## 5. Edge cases from the expected inputs
Derive them from what the inputs actually contain, not a generic list. Pull real values when cheap (distinct values
from a DB copy, a sample of corpus files on beast read-only) and run the code on them. Typical for this pipeline:
empty or all-null analyses, zero points, a table with no coordinates, mixed spaces in one studyset, statistic kinds
P/F/missing/NaN/0, duplicate rows, ≥10 rows (string vs integer sort), unicode in names, old artifacts lacking a new
field, re-runs (idempotence), two concurrent uploads, a revision before/after its record.

## 6. Architecture and abstraction
- Is this logic already somewhere else (study_schema `keys`/`statistics`/enums, pondie `CodexCaller`, another repo)?
  Check the Duplication watch table in the journal and add any new copy you find, with file:line.
- Does the change put the fact with its one owner (canvas rule 1)? Does a reader now write its input (rule 4)?
- Propose an abstraction only when 2+ live copies must agree; otherwise note it, don't push it.
- For interface questions, the `codebase-design` skill has the vocabulary.

## 7. Distinctness and loss (any rule that keys, matches, merges, dedups or drops)
For every key, hash, match, `setdefault`, `seen` set, upsert or skip: construct two things the paper reports as different
that share the key (two contrasts in one sentence or on one table's rows, two unnamed analyses, opposite directions) and
show they stay two. Then show that anything dropped is recorded with a reason. Stability under re-runs is not enough:
the 2026-10-10 key rule passed three stability reviews while it merged `PO > Sil` and `PC > Sil`.

## Report
Verdict per PR (ready / fix needed), then findings most severe first: file:line, concrete failure scenario, fix,
CONFIRMED (reproduced/traced) or PLAUSIBLE, and which section (1-7) found it. Sections 2 and 5 always report their
numbers (mutations run and survived; records sampled, processed, lost), or say why the PR did not need them; every
review of a behaviour-changing PR runs both. Note which other sections you skipped and why.
Report test results you actually ran.
