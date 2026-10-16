---
name: designing
description: Designing an interface, schema, data model or architecture by widening the options before committing to one, then keeping only one. Use when the user asks for a design doc or proposal, asks whether something would be a cleaner, more intuitive or more cohesive interface, how to represent or categorize something, whether the architecture should change, or to take inspiration from another package or repo. Ends with one design chosen on evidence and the alternatives deleted.
---

# Designing

Committing to the first workable design is how a codebase gets two ways to do one thing. Widening the space costs a prototype; not widening it is permanent.

## Steps

1. **State the question** the design must answer, in one sentence, before proposing anything. "How should X be represented" is not a question; "which object owns the transformation, and what does each consumer need to read from it" is.

2. **Find the codebase's own analogue first.** Name the existing place that already solves this shape (how endpoints map to classes, how a sibling estimator takes options) and follow it unless you can say why not. A new interface that invents its own dispatch is the correction the user most often makes.

3. **Read the prior art, by name**: a package with a mature interface, a published standard, an ontology, or the repo the user pointed at. Say what aligning would cost. The reading procedure is `grounding`.

4. **Put the choices only the user can make to the user.** Scope, which backend first, what is the source of truth, what to keep: list them as numbered questions and wait for answers before step 5. Everything else, decide. When the user wants the plan stress-tested, use `grilling`.

5. **Sketch at least two candidates**, including the one where the existing implementation wins. Describe each by what its consumers must do, not by its internals; `codebase-design` has the vocabulary (deep modules, seams). For each, list the names, keys and files it reserves, and check none collides with what users' own data can contain.

6. **Run the cheapest experiment that separates them.** A throwaway of the one access pattern that differs beats a full build of either; `prototype` builds logic and UI throwaways. Measure the hot path with `profiling` when speed or memory is at stake, and state the trade in numbers.

7. **Write the design doc**: boundaries between objects, the decision, the evidence, updated with final measurements. It is what the implementation is checked against.

8. **Keep one design.** Delete the loser and repoint its references. One exact path: no flag or parameter to choose the old way, no fallback lookup, no compatibility shim. Record what was dropped and why in the doc's notes.

9. **Test that a claimed distinction is real** before naming it. Two options that coincide at a fixed parameter value are one option.

## Done when

The question is stated, the codebase analogue and prior art are named, the user's choices are answered, two or more candidates were compared on an experiment, one is chosen with evidence in a design doc, and the alternatives are deleted.
