---
name: pruning
description: Pruning comments, docstrings, field descriptions and prose to what is live, unique and non-editorializing, with rationale moved to the documentation where it belongs. Use when the user says trim, concise, succinct, verbose or too wordy, asks for rationale to live in documentation rather than comments or docstrings, says comments are not documentation, or asks to remove text that belongs elsewhere (design prose in a field description, history in a comment). Also the final pass over any branch's added prose; for duplicated code use simplifying.
---

# Pruning

Every line of prose is load. A line earns its place by changing what a reader - human or agent - does. The default fate of documentation is **sediment**: stale layers that settle because adding feels safe and removing feels risky.

## Rules

1. **Describe the present.** State what the code does and why it does it that way. Prose about what the code used to do, which alternative was tried, or how performance changed belongs in a `Notes` section or the commit message, never inline.

2. **One meaning, one place.** When a rationale appears in a docstring, a comment, and a design doc, keep the one authoritative home and delete the rest. Duplication inflates a meaning's apparent importance past its real rank and guarantees the copies drift.

3. **Cut no-ops.** An instruction or explanation the reader already applies by default pays load to say nothing. When a sentence fails this test, delete the whole sentence rather than trimming words from it.

4. **Comment the confusing and the non-standard only.** Where the code reads plainly, leave it alone. Where it looks wrong but is right, say why in one line.

5. **Read at roughly 10th-grade level.** Short sentences, concrete nouns, no throat-clearing.

6. **Keep the domain vocabulary neutral in a general-purpose package.** Settle a table of concept to term, apply it, then rescan added lines for leak words. A term that is not merely domain-flavored but semantically wrong is a bug in disguise, not a wording problem.

7. **Verify reasoning before writing it.** A docstring that only *describes* can go stale; one that *reasons* can be wrong, and wrong actively misdirects. Check what the call sites actually pass before reasoning about what a guard catches.

## numpydoc placement

The framework already answers where reasoning goes:

| Section | Contents |
|---|---|
| Summary line | one imperative line, description only |
| `Parameters` / `Returns` | the contract, including the facts that make the reasoning valid |
| `Raises` / `Warns` | failure modes as part of the interface - the consequence, not just the condition |
| `See Also` | disambiguation from siblings; "this is not redundant with that" lives here |
| `Notes` | derivations, why-not-the-alternative, what was dropped and why |
| `References` | citations |

For a schema or config field: the description states what the field means and what values are legal. Design rationale goes in the design doc, referenced by name.

## Done when

Net prose line count is down, every remaining line bears on what the code does, each meaning has exactly one home, and no line describes a past state of the code. If the change alters user-visible behavior - a new warning counts - add a `versionchanged::` note and say so.
