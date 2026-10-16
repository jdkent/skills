---
name: simplifying
description: Simplifying code by removing duplication, dead code, redundant structures and second ways of doing one thing, so each rule has a single source of truth. Use when the user asks whether code is DRY or has a single source of truth, says it is repetitive, redundant or bloated, asks to clean up, consolidate or remove dead, unused or improperly wired code, or asks for a refactor that reduces complexity or code. Behaviour is proven unchanged with preserving-behavior.
---

# Simplifying

Most defects that survive a refactor come from **one rule derived in two places and enforced in one**. The goal is less code with one home per rule.

## Steps

1. **Inventory before editing.** List each duplicated rule, redundant structure, dead or unwired path, with file:line for every copy. For dead code, show it is unreachable (no caller, no entry point, no config that selects it).

2. **Pick the mode out loud.** *Refactor*: outputs and semantics stay identical. *Redesign*: the method, assumptions or outputs change, and the change is justified on its own. A refactor that changes behaviour is a redesign.

3. **Collapse each duplicated rule to one owner:**
   - **Canonicalize at the boundary.** Normalize once at the entry point, document the canonical shape, delete every downstream conditional.
   - **Record a resolved decision as state** and have consumers read it, rather than each re-deriving it from the user-facing option.
   - **Replace scattered checks with one declarative table** checked at one entry point, so adding a parameter is a table line.
   - **Compose rather than copy** data structures, so each name and value is written once.

4. **Delete, do not parameterize.** When two paths exist and one is more defensible, remove the other and repoint its references; no option to choose the old way. Record what was dropped and why in the commit message or the docs' notes.

5. **Keep each package's vocabulary at its scope.** Domain terms ("study", "sample_size") stay in the domain package; a general library uses general terms. Check new lines in a general package for leaked words.

6. **Prove it.** Refactors pass `preserving-behavior` (pinned baseline, identical output). Simplify in one pass and fix bugs in another, so it is clear which change moved a number. When speed matters to the user, the result is at least as fast (`profiling`).

## Done when

Every inventoried copy has one owner, dead paths are deleted, net lines are down (a simplification that adds lines is a redesign, said so), the package vocabulary is clean, and behaviour is proven unchanged or every change is named.
