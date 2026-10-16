---
name: refactor-optimize-code
description: Refactor and optimize a specific function or class by identifying real bottlenecks, enforcing measurable success criteria, and improving performance, memory use, maintainability, or correctness. Use when a user asks to clean up, speed up, simplify, harden, or benchmark a concrete part of an existing codebase, especially when implementation details should be determined through disciplined analysis rather than prescribed upfront.
---

# Refactor Optimize Code

## Overview

Use this skill to perform a disciplined refactor or optimization pass on a specific function or class.

Execution pipeline:

inspect → define success → choose approach → isolate bottleneck → implement → validate → benchmark → finalize

Key constraints:
- Do not modify structure before identifying the dominant cost or design issue
- Explicitly choose between refactor (behavior-preserving) and redesign (method-changing)
- Do not claim improvements without validation (and benchmarking when relevant)

---

## Workflow

### 1. Inspect

Read the target symbol and sufficient surrounding code to understand:
- public contract and invariants
- hot path versus fallback path
- dominant data structures and representations
- ownership of memory and temporary allocations
- conversion overhead (e.g., serialization, object models)
- duplicated logic or unnecessary abstraction layers
- existing tests and expected behavior

If performance is the concern:
- identify repeated work, large allocations, or I/O costs
- establish a baseline before making changes
- when performance or memory is involved, use measurement (timing, allocation, or frequency) rather than intuition to identify the dominant cost.

Do not proceed to structural changes without identifying the dominant cost or design issue.

---

### 2. Define Success

Translate the request into concrete, testable criteria:
- what behavior must remain unchanged
- whether exact equivalence is required
- what is being optimized: time, memory, I/O, complexity, readability
- which execution path matters most

Require at least one measurable criterion:
- latency or throughput
- peak memory or allocation reduction
- reduction in duplication or complexity
- numerical equivalence tolerance

Do not proceed without a clear success condition.

---

### 3. Choose Approach: Refactor vs Redesign

Select one mode explicitly:

Refactor:
- preserve outputs and semantics
- improve structure, performance, or maintainability

Redesign:
- change method, assumptions, or outputs
- justify correctness or tradeoffs explicitly

Do not mix approaches implicitly. If behavior changes, it is a redesign.

---

### 4. Isolate the Bottleneck

Identify the dominant issue:
- redundant computation
- excessive allocation or copying
- mismatched data representation
- unnecessary abstraction or indirection
- I/O or conversion overhead

If no clear bottleneck exists:
- restrict changes to clarity, correctness, or simplification

---

### 5. Implement

Apply changes targeting the dominant issue first.

Guiding heuristics:
- eliminate unnecessary work (compute, allocation, conversion)
- align representation with access patterns and downstream computation
- preserve the common fast path; isolate slower paths
- remove duplication and dead logic
- simplify control flow and abstractions

Avoid:
- cosmetic refactors without impact
- speculative optimizations without evidence
- unnecessary configuration
- maintaining parallel implementations without need

Implementation and structural cleanup should occur in the same pass.

---

### 6. Validate

Demonstrate that the change satisfies success criteria:
- targeted checks for affected behavior
- equivalence comparisons against baseline
- regression checks for edge or fallback paths

If equivalence cannot be demonstrated:
- reclassify the change as a redesign and justify it

Any change affecting performance, memory, or control flow must be validated.

---

### 7. Benchmark

Benchmark whenever performance or memory improvements are claimed:
- before versus after comparison
- focus on dominant execution path
- measure wall time and/or peak memory
- use warm-state runs unless cold start matters

If no improvement is observed:
- revert the change or document the tradeoff

---

### 8. Complexity Analysis

Include only when it clarifies scaling behavior:
- dominant time and space complexity
- asymptotic versus constant-factor improvements
- impact of memory locality or I/O

---

### 9. Finalize

Ensure the final code reflects the intended architecture:
- remove dead or superseded code
- remove stale comments and outdated abstractions
- update docstrings and usage examples if needed
- ensure consistency with the chosen approach

No intermediate or transitional structures should remain.

---

## Final Output

Provide a concise summary:
- Change: what was modified
- Rationale: why this design was chosen
- Validation: how correctness was verified
- Benchmark: measured impact (if applicable)
- Rejected alternatives: only if meaningful
- Limitations or follow-ups: remaining constraints

Keep the summary high signal.
