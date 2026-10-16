---
name: preserving-behavior
description: Prove that a change left the unchanged path unchanged. Use for any refactor, simplification, DRY pass, migration, rename, or optimization that claims no behavior change, and whenever the user asks for a change to be "as small as possible", "minimal", or verified for parity against main or a previous implementation. Requires a pinned baseline and bit-identical output, not an argument that the change should be safe.
---

# Preserving behavior

"It should be the same" is not a result. Behavior-preserving means **proven**, against a baseline pinned before the change.

## Steps

1. **Read the whole diff.** `git diff <base>...HEAD` plus `git diff` and `git diff --cached`. Uncommitted work is part of the change under review.

2. **Pin the baseline outside the project directory.**

   ```bash
   git worktree add /tmp/.../basetree <base>   # never inside the repo
   ```

   Run both trees over a matrix of configurations, with the new feature *inactive* where one exists. Hash every reported output. The target is **bit-identical**, not close.

3. **Re-baseline if the tree moved.** If the working tree was edited outside your session mid-flight, a stale baseline manufactures differences that do not exist. Whoever asked for the verification should not be editing the tree while it runs.

4. **Check the exact reductions.** The general case must collapse bit-for-bit to the special case it generalizes, and the new path must equal the base branch when the feature is off.

5. **Keep the passes separate.** Simplify in one pass, fix in another. Mixing them makes it impossible to tell which change moved a number.

6. **Net line count goes down.** A simplification that adds lines is a redesign; say so and justify it separately.

7. **Name the behavior changes you did make.** A removed guard is a behavior change. So is an added warning. Flag each one, and add a `versionchanged::` note.

## Collapsing the duplicated rule

Most defects that survive a refactor come from **one rule re-derived in two places and enforced in one**. Adding the missing check leaves that shape intact. Instead:

- **Canonicalize at the boundary.** Normalize once at the top of the entry point, document the canonical shape, then delete every downstream conditional.
- **Record the resolved decision as state and have consumers read it**, rather than each consumer re-deriving it from the user-facing option.
- **Replace scattered ad-hoc checks with one declarative constraint table** checked at a single entry point, so adding a parameter is a table line rather than something to remember.
- **Delete, do not parameterize.** When two paths exist and one is strictly more defensible, remove the loser and repoint its references. Keep a short `Notes` record of what was dropped and why.

## Done when

The baseline is pinned, output is bit-identical across the configuration matrix (or every difference is named and justified), net lines are down, and every behavior change is listed with a `versionchanged::` note. Report the test count passing, the coverage delta per touched module, and what you deliberately did not change.
