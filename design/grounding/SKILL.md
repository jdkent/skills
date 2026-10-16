---
name: grounding
description: Grounding a claim in the authority it rests on, and showing that an independent implementation agrees. Use when the question is "is this actually correct?" rather than "does it run?" - a formula, constant or threshold, an assumption the work rests on ("what assumptions did you make, are they correct?", "what was the justification?"), a mathematical or algebraic check, a schema field mapped to a standard or ontology, a citation, or a claim to follow an established package (metafor, statsmodels, patsy, scikit-learn, BrainMap, Cognitive Atlas, ONVOC). Also when the user says look it up, research it, read the literature, or re-derive from first principles.
---

# Grounding

A claim is **grounded** when it names its source, the source has been read rather than recalled, and something independent of your implementation agrees with it. Three failure modes make this worth the cost:

1. **Plausible and wrong.** Runs, produces sensible-looking numbers, passes the suite, and is off. Only independent reimplementation and simulation find these.
2. **Confidently miscited.** A docstring or field description asserting a guarantee the cited source does not make - sometimes with a proof attached. Only reading the source finds these.
3. **A distinction that is not real.** Two options, two functions, or two schema fields encoding a contrast that collapses at a fixed parameter value.

## Steps

1. **Read the source in full.** Not the abstract, not a summary, not memory. For a standard or ontology, read the section that defines the thing you are mapping to.

2. **Name the clause, not just the work.** "Follows Hedges, Tipton & Johnson (2010)" is not checkable when the paper offers several weightings; "eq. (7) of Fisher & Tipton (arXiv:1503.02220)" is. The same applies to a standard: name the element, not the specification.

3. **Restore the attribution chain.** Methods arrive through a lineage. Crediting only the last link misrepresents the method.

4. **Extract the validity floors into code.** Sources state where their approximation stops holding. A floor stated in prose and unchecked in code is a trap: make it a named constant and warn on the quantity itself, not on a proxy for it.

5. **Account for every numeric literal.** Each is one of three things, and the docstring says which, at the literal: **derivable** (write the two lines of algebra), **empirically fitted** (cite the fit, then pin it against the closed forms it must hit, and assert monotonicity over the range the code can actually reach), or **a tuning default** (one named constant, one place - a bare literal duplicating a named default survives a change to the constant).

6. **Reimplement from the published formula, never by reading the code.** Reading the code reproduces its bugs. Write the naive, obviously-correct version and report max absolute *and* relative error. Check the closed-form endpoints, the exact reductions, and the round trips.

7. **Search for a counterexample to every claimed guarantee.** Any asserted inequality, bound, monotonicity, or "always" gets a random search over the input space before it is written down. A proof sketch is not evidence.

8. **Compare against an independent implementation** whenever the method or the mapping exists elsewhere. This is the strongest evidence available. See [references/cross-implementation.md](references/cross-implementation.md).

9. **Treat a measured divergence as a decision, not a footnote.** Quantify it, work out which side is more defensible, then either delete the alternative or document the choice with the numbers. Two options where one is strictly more defensible is a maintenance liability.

10. **Verify every citation** - journal, volume, pages, and that the key resolves. Add nothing you cannot confirm.

11. **List the assumptions the work rests on** - about the input data, the run configuration, the parameters chosen - and check each against the real data or the source, saying which held. A tuning choice ("lr/10") needs its quantitative justification or the experiment that would give one.

## Authorities by project

Which independent thing to check against: [references/authorities.md](references/authorities.md).

## Done when

Every formula, constant, and mapped field names a source that was read; an independent reimplementation or an established package agrees, with the error reported; every claimed guarantee has been searched for a counterexample; and every divergence is either eliminated or documented with numbers.
