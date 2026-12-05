# Mutations

How to prove a test, for `testing` rule 6, `reviewing` check 2 and `verifying-prs` step 5.

## Procedure

1. **Green baseline.** The tests in scope pass on the unmutated code. A red baseline is reported, not mutated over.
2. **A tree you can restore.** Mutate a file only when it has no uncommitted changes, or work in a scratch worktree (`git worktree add --detach`), so `git checkout -- <file>` restores it exactly. Never stash or overwrite the user's edits.
3. **Choose 3-8 per file** from the catalogue, aimed at the lines the change or the test claims to cover, each with one line saying what behaviour it should break. Skip imports, annotations, docstrings, test files and dead code.
4. **One at a time.** Apply it, run the narrowest tests that cover it with a timeout (a hang counts as killed), revert, and check `git diff --quiet <file>` before the next. Never stack two.
5. **Record** *killed* (which test, and whether its failure is *clear*, *indirect* or *cascading*: many tests failing at once points to code with no focused test of its own) or *survived* (the behaviour no test checks).

## Catalogue, most revealing first

1. Delete a side effect: an assignment, an append, a cache or database write.
2. Negate a condition: `if x` to `if not x`, `and` to `or`, `is None` to `is not None`.
3. Move a boundary: `<` to `<=`, `range(n)` to `range(n - 1)`, `== 0` to `== 1`.
4. Hard-code a return (`return score` to `return 0`) or swap two return branches.
5. Delete a guard clause or an early return.
6. Change a default or constant: a port, a threshold, a tolerance.
7. Swap the arguments of an internal call, or the operands of a non-commutative operator.
8. Change an operator (`+` to `-`, `//` to `/`), only where the output would show it.
9. Numerical code: change an axis, drop a transpose or a sign, `nansum` to `sum`, nudge a result by 1e-3 to test the assertion's tolerance.

## Report

A table of file, mutation, killed or survived, the test, and how clear its failure was. Then the score (killed / total), each survivor with the behaviour it shows is untested, and the test that would kill it. One test may kill several survivors; name it for the behaviour, not the mutation. After writing it, re-apply each mutation it targets and show it is now killed.
