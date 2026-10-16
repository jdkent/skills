---
name: multi-perspective-code-review
description: Perform code review using multiple relevant perspectives, combining high-level architecture analysis with low-level implementation details. Use when users ask for review, critical evaluation, diff analysis, or quality/risk assessment.
---

# Multi Perspective Code Review

## Overview

Use this skill to review changes from complementary viewpoints, then synthesize findings into a single prioritized report. The goal is both strategic correctness (design, boundaries, data model) and tactical correctness (bugs, tests, edge cases).

## When To Use

Use this skill when requests include:
- "review", "critically review", "evaluate", "git diff", "style check"
- requests for risks/regressions/missing tests
- requests to examine code from senior or cross-functional viewpoints

## Perspective Selection

Always include:
1. Senior architect/designer perspective
2. Senior software engineer perspective

Add domain-specific perspectives when relevant:
- Database engineer when schema/queries/migrations/ORM models are touched
- Senior TypeScript engineer when JS/TS frontend/backend code is touched
- Optional extra lenses (security, performance, reliability) when clearly applicable

## Review Workflow

1. Gather context:
- `git status --short`
- `git diff --name-only` and targeted `git diff`
- run relevant tests if needed for validation

2. Build findings per perspective:
- Architect: boundaries, cohesion/coupling, interface design, extensibility, failure modes
- Senior engineer: correctness, edge cases, clarity, test gaps, regressions
- Database: constraints, indexes, transactions, migration safety, query behavior
- TypeScript: type safety, runtime validation, state/async behavior, API contracts

3. Merge findings and de-duplicate overlapping issues.

4. Report in severity order with file references.

## Output Format

- `Findings` (primary, ordered by severity)
- `Open Questions/Assumptions` (if any)
- `Secondary Summary` (brief)

Each finding should include:
- Perspective tag (`Architect`, `Engineer`, `Database`, `TypeScript`, etc.)
- Why it matters
- Concrete evidence (`path:line`)
- Suggested fix direction

## Review Standards

- Prioritize behavioral bugs and risk over style-only nits.
- Keep recommendations minimal and actionable.
- Separate confirmed issues from speculative concerns.
- Maintain a mix of high-level and low-level analysis in every review.
