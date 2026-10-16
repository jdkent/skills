---
name: preserving-behavior
description: Preserving behavior - proving that a refactor, simplification, migration, rename or optimization left the unchanged path unchanged, against a pinned baseline. Use when a change claims no behaviour change, when the user asks for parity or identical output relative to main, master or a previous run or implementation, or before shipping an optimization. Requires bit-identical output or every difference named, not an argument that the change is safe.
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

## Migrations

A migration is a refactor of data. Count records at each grain before and after (rows per source, artifacts per key) and match them; a key coarser than the source's grain silently overwrites. Build at least one fixture from real migrated output and run it through every downstream consumer. When a count drops, report first which copy lost it (the source, or a derived artifact that can be rebuilt).

## Done when

The baseline is pinned, output is bit-identical across the configuration matrix (or every difference is named and justified), net lines are down, and every behavior change is listed with a `versionchanged::` note. Report the test count passing, the coverage delta per touched module, and what you deliberately did not change.
