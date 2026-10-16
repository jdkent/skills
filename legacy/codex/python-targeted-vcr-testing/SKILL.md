---
name: python-targeted-vcr-testing
description: Write and run Python tests with a default preference for targeted test execution and pytest-vcr cassette recording for external API interactions. Use when implementing/fixing Python code, especially API-integrated behavior.
---

# Python Targeted Vcr Testing

## Overview

Use this skill to keep Python testing fast, realistic, and reproducible: run the smallest relevant test scope first, and prefer recording real API interactions with `pytest-vcr` over mocking external calls.

## Defaults

- Do not run the full test suite unless explicitly requested.
- Use targeted tests based on touched files, symbols, and failing stack traces.
- Prefer `pytest-vcr`/VCR cassettes for external API behavior.
- Use mocking only when VCR is impractical.

## When To Use

Use this skill when:
- Working in Python repos with `pytest`
- Adding tests for API clients/integrations
- Debugging failing tests and narrowing failures quickly
- Replacing brittle mocks with stable recorded cassettes

## Workflow

1. Discover test scope:
- Map changed files/functions to nearest test modules.
- Start with the smallest useful selection (single test, test class, then file).

2. Choose execution environment:
- Follow environment-selection policy (compose/docker when present; otherwise `.venv`/`uv`).

3. Write/update tests:
- Prefer behavior-driven assertions over implementation details.
- For external APIs, use VCR recording so tests replay deterministically.

4. Record/replay strategy:
- Record when creating/updating expected interactions.
- Replay without network for routine runs.
- Keep cassette paths deterministic and easy to locate.

5. Protect secrets and stability:
- Filter auth tokens/API keys from cassettes.
- Avoid assertions on volatile fields (timestamps, request IDs) unless normalized.

6. Run progressively:
- Single test -> narrow file subset -> related module tests.
- Expand scope only when needed.

## Preferred Patterns

- Use real request/response behavior with VCR for API boundaries.
- Keep cassettes under the project test cassette conventions.
- Keep tests readable and representative of production usage.

## When Mocking Is Acceptable

Use mocks as fallback only when:
- The interaction cannot be recorded reliably (non-deterministic streaming/challenge flows).
- Credentials/policies block recordable traffic.
- The test target is internal logic unrelated to external API behavior.

If mocking is used, state why VCR was not suitable.

## Output Checklist

Before finishing:
- Confirm targeted tests run (not full suite by default).
- Confirm cassette-based API testing preference was followed.
- List exact tests executed and any cassette updates.
