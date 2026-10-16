---
name: exploring-designs
description: Widen the design space before committing to one, then delete the alternatives. Use when the user asks what the most intuitive or expressive interface would be, whether a design is simpler or more cohesive than what exists, what the options are, how an established package or standard structures the same problem, or asks for a design doc, UML, or a throwaway prototype. Ends with one design chosen on measured or cited evidence and the losers removed rather than kept behind a flag.
---

# Exploring designs

Committing early to the first workable design is how a codebase accumulates two ways to do one thing. The cost of widening the space is one prototype; the cost of not widening it is permanent.

## Steps

1. **State the question the design must answer**, in one sentence, before proposing anything. "How should X be represented" is not a question; "what object owns the transformation, and what does each consumer need to read from it" is.

2. **Read the prior art, by name.** Someone has solved the general shape of this - a package with a mature interface, a published standard, an ontology. Find it, read how it structures the problem, and say what it would cost you to align. Grounding the design in prior art is the same procedure as grounding a formula; use `grounding` for the reading.

3. **Sketch at least two candidates**, including the one where the existing implementation wins. Describe each by what its consumers must do, not by its internals.

4. **Find the cheapest experiment that discriminates between them.** A throwaway prototype of the one access pattern that differs beats a full implementation of either. Identify what you have not tried yet and do it in a small but meaningful way.

5. **Measure parity on the axes that matter**, using `profiling`: time and peak memory at three small sizes, cold and warm. A design that is more cohesive and measurably slower on the hot access path is a trade, and the trade gets stated with numbers.

6. **Write the design down** - a design doc or UML with the boundaries between objects, updated with the final measurements. It is the reference the implementation is checked against.

7. **Delete the loser.** Repoint its references, remove the code, and keep a short `Notes` record of what was dropped and why. Compatibility shims and feature flags preserving the old design are not free: they are the second way to do one thing, arriving with the fix.

8. **Test whether a claimed distinction is real** before building it in. Two options that coincide at a fixed parameter value are one option, and a public name implying a contrast that does not exist is worse than no name.

## Done when

The question is stated, at least two candidates were compared against prior art and a measurement, one is chosen with the evidence recorded in a design doc, and the alternatives are deleted rather than parameterized.
