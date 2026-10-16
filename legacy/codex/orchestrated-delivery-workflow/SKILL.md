---
name: orchestrated-delivery-workflow
description: Orchestrate end-to-end implementation by sequencing environment discovery, interface-first coding, targeted VCR-first Python testing, and multi-perspective code review. Use for feature work, bug fixes, and refactors that should follow a disciplined workflow.
---

# Orchestrated Delivery Workflow

## Overview

Use this skill to enforce a consistent delivery sequence across four skills:
1. `env-discovery`
2. `iterative-interface-first-coding`
3. `python-targeted-vcr-testing` (for Python testing)
4. `multi-perspective-code-review`

This skill is a coordinator. It does not replace the four skills; it sequences them with explicit entry/exit criteria.

## When To Use

Use this skill when the user asks for:
- implementing a feature or bug fix
- writing tests and code changes
- cleanup plus review before finishing
- an end-to-end workflow rather than ad hoc steps

## Orchestration Sequence

### Stage 1: Environment Selection (`env-discovery`)
Goals:
- Detect runtime signals and choose execution environment.
- Prefer compose/docker when available; otherwise `.venv`, then `uv`.

Exit criteria:
- Runtime choice is stated.
- Command prefix is explicit and ready for subsequent stages.

### Stage 2: Design + Implementation (`iterative-interface-first-coding`)
Goals:
- Capture goals/non-goals/failure modes.
- Design interfaces/contracts before full logic.
- Implement iteratively with DRY refactors.

Exit criteria:
- Interfaces and implementation approach are explicit.
- Code changes are made in small verifiable increments.

### Stage 3: Verification (`python-targeted-vcr-testing`)
Goals:
- Run targeted tests by default (avoid full suite unless asked).
- For Python/API tests, prefer `pytest-vcr` cassette recording over mocks.

Exit criteria:
- Relevant tests executed and reported.
- Cassette strategy documented when API behavior is tested.
- Any fallback to mocking is justified.

### Stage 4: Final Review (`multi-perspective-code-review`)
Goals:
- Evaluate changes with mixed high-level/low-level perspectives.
- Always include architect + senior engineer lenses; add DB/TS where relevant.

Exit criteria:
- Findings listed in severity order with file references.
- Open questions/assumptions called out.
- Final summary reflects risk and readiness.

## Decision Rules

- If user constraints conflict with defaults (for example, asks for full suite), user instruction wins.
- If task is non-Python, skip Python-specific testing guidance while still using targeted test scope.
- If no code changes are requested (analysis-only), run Stage 1 and Stage 4 only as applicable.

## Handoff Template

Before each stage, provide:
- `Stage`: `<1|2|3|4>`
- `Using skill`: `<skill-name>`
- `Input from previous stage`: `<short summary>`
- `Planned output`: `<what this stage will produce>`

After each stage, provide:
- `Completed`: `<yes/no>`
- `Output`: `<short summary>`
- `Next stage`: `<skill-name>`

## Final Deliverable Checklist

- Environment choice is explicit.
- Goals/non-goals/failure modes were addressed.
- Interfaces were designed before broad logic implementation.
- Targeted tests were run and reported.
- Final multi-perspective review is included.
