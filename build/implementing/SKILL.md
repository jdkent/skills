---
name: implementing
description: Implementing a feature, behaviour change or fix in small verified slices that follow the codebase's existing patterns. Use when the user says implement, add, build, make the change, "do 1 through 6", hands over a plan, spec or checklist to finish, or asks for a minimal fix or patch on a branch. For changes that add or alter behaviour; a one-line or cosmetic edit just gets made.
---

# Implementing

## Steps

1. **Frame it.** Goals, non-goals, and the failure modes the change must handle, in a few lines. For work longer than one sitting, write the task list to a file in the repo's scratch area and keep it current.

2. **Ask only what only the user can decide.** Scope, ordering ("one backend at a time"), what is the source of truth, what to keep or drop: put these as numbered questions before writing code. When the user has said not to ask, ask only about a change of approach they would want a say in, and decide the rest.

3. **Follow the codebase's existing pattern.** Find how this repo already does the same kind of thing (file per resource, how handlers are named and found, how options reach an estimator) and match it. Name the analogue in your report.

4. **Interface before logic.** Write the signature, types or request/response contract first; `codebase-design` has the vocabulary for where the seam goes.

5. **Test at the seam, then build the smallest slice that passes.** One test, one slice, repeat (`tdd` runs that loop). How to make the tests prove something, and use real inputs and recorded responses rather than mocks, is `testing`. When the user asks for a minimal fix, the diff is the smallest one that turns the test green.

6. **One path.** Derive one exact answer and fail loudly when it does not exist. When the new path replaces an old one, delete the old one: no parameter to choose between them, no fallback lookup, no compatibility shim, and update the tests that encoded the old behaviour.

7. **Run the targeted tests in the right environment** (`choosing-environment`), and widen to the module's suite before finishing.

8. **Finish the list.** Work through every item on the plan or checklist; stop early only for a decision from step 2 that is still open, and say which.

## Report

What changed (file:line), the existing pattern it follows, tests added and the counts that passed, what was left undone and why.

## Done when

Every item on the list is done or named as blocked, the tests that cover the change pass in the project's environment, and no second path for the same behaviour remains.
