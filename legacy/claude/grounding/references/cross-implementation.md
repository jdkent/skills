# Cross-implementation validation

Agreement with an established implementation is stronger evidence than any internal check.

## Pattern

1. **Pin the environment.** A `Dockerfile` with an exact base image version, under
   `validation/<package>/`, plus a `README.md` recording what agrees and what does not.
2. **Freeze a deliberately awkward dataset.** Unequal group sizes including singletons; a
   moderator that varies *within* a group; a variance column constant within group and another
   varying sharply within group. Commit it under `tests/data/`.
3. **The reference script emits the literal test constant** - the exact text of the pinned block -
   written to a file and read programmatically. No human transcribes a number. Never pipe through
   `head` (it closes the pipe and truncates silently) and never copy off a scrolled terminal.
4. **Pin the values in the test file; keep the reference package out of the test dependencies.**
   Document the two commands that regenerate them.
5. **Compare the whole inference path**, crossed with the parameter grid - the variance component,
   the coefficients, the standard errors, *and* the degrees of freedom. Agreement on one quantity
   proves much less than it looks.
6. **Check the pins have teeth.** Delete the term under test from the source and confirm a specific
   count of cases fail. State the count.

## Statistical validation by simulation

Algebra proves you implemented the formula; simulation proves the formula does what it claims.
Measure Type I error at alpha and CI coverage at nominal over a factorial grid, not one
configuration: groups in {5, 10, 20, 50}; group size in {1, 2, 5, unequal}; within-group rho in
{0, 0.3, 0.8, 0.99}; predictors in {1, 2, 3}; **balanced and unbalanced group-level covariates**
(the cell usually omitted, and where robust variance estimators break); and the variance scale
across several orders of magnitude.

Also run estimator unbiasedness (`sd(beta_hat)` vs `mean(SE)`, ratio ~1), planted-parameter
recovery, and adversarial influence probes (mis-report one input by 1e4 and measure the weight
share one row can capture).

Run validation **read-only**: scratch scripts to the scratchpad, no edits to the source tree, so
parallel validators all see the same stable tree.

Deeper material, including the permutation-test failure modes and the full case log of defects
each rule caught, is in `~/projects/PyMARE/.claude/skills/grounded-method-change/references/`.
