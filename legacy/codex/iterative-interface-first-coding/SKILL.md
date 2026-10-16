---
name: iterative-interface-first-coding
description: Implement features iteratively by defining goals/non-goals, failure modes, and interfaces first, then writing tests before production logic. Use for new features, refactors, and bug fixes where maintainability and DRY design matter.
---

# Iterative Interface First Coding

## Overview

Use this skill for disciplined implementation: clarify problem framing first, define contracts, write targeted tests, then implement in small slices. Refactor repeated logic aggressively to keep code DRY.

## When To Use

Use this skill when:
- Adding or modifying behavior in production code
- Designing a new API/interface/module boundary
- Refactoring duplicated logic
- Implementing bug fixes that need regression tests

## Workflow

1. Problem framing:
- State goals
- State explicit non-goals
- List critical constraints
- Enumerate likely failure modes and edge cases

2. Interface-first design:
- Define/adjust public interfaces (function signatures, types, request/response contracts)
- Describe how new interfaces fit existing architecture
- Prefer small composable interfaces over tightly coupled ones

3. Tests first:
- Write tests that validate intended behavior and failure modes
- Start with targeted tests for touched modules/paths
- Ensure tests reflect realistic usage patterns

4. Implement minimal vertical slice:
- Write the smallest amount of logic needed to pass tests
- Avoid broad speculative refactors during first pass

5. Iterate:
- Add/adjust tests for uncovered scenarios
- Extend implementation incrementally
- Keep each cycle small and verifiable

6. DRY refactor pass:
- Identify duplicated logic introduced or pre-existing nearby
- Extract shared abstractions only when they reduce complexity
- Preserve readability and explicitness

7. Verify and summarize:
- Re-run targeted tests
- Summarize interface decisions, test additions, and refactors
- Call out residual risks

## Design Guardrails

- Do not skip goals/non-goals framing when requirements are ambiguous.
- Do not add broad architecture changes without evidence they are needed.
- Keep abstractions purposeful; avoid "clever" indirection.
- Prefer consistency with the existing codebase style and patterns.

## Output Checklist

Before finishing, confirm:
- Goals/non-goals were captured
- Interfaces were designed before full implementation
- Tests were added/updated before or alongside logic
- Duplicate logic was reduced when appropriate
- Targeted tests were executed and reported
