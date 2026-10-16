---
name: env-discovery
description: Detect and choose the correct execution environment for a repo before running commands. Use when tasks involve running tests, scripts, builds, migrations, or CLIs and the repo may use Docker/Docker Compose, uv, or .venv.
---

# Env Discovery

## Overview

Use this skill to decide how commands should run in a project: containerized runtime first when Docker artifacts exist, otherwise local Python environments (`.venv`/`uv`) in a predictable order.

## When To Use

Use this skill when:
- The user asks to run tests, scripts, lint, migrations, build, deploy, or debug commands.
- The project may have multiple runtimes (`docker-compose`, `Dockerfile`, `.venv`, `uv`).
- The user did not explicitly force one runtime.

If the user explicitly specifies an environment, that instruction overrides auto-detection.

## Discovery Workflow

1. Detect runtime signals:
- Compose files: `docker-compose.yml`, `docker-compose.yaml`, `compose.yml`, `compose.yaml`
- `Dockerfile`/`Dockerfile.*`
- `.venv/`
- `uv.lock`, `pyproject.toml` with uv usage

2. Choose runtime in this priority order:
1. `docker compose` if compose files exist and task is app/runtime-related.
2. Docker if `Dockerfile` exists and compose does not.
3. `.venv` if present.
4. `any dot directory` with `python` or `pytest` binaries.
4. `uv run` if uv project detected.
5. System runtime as fallback.

3. Validate choice quickly:
- For compose: list services and pick likely one for the requested command.
- For `.venv`: verify binaries exist (`.venv/bin/python`, `.venv/bin/pytest`).
- For `uv`: verify `uv` is available.

4. Report decision before running substantial commands:
- Runtime selected
- Why it was selected
- Exact command prefix being used

## Command Prefixes

- Compose: `docker compose run --rm <service> ...` or `docker compose exec <service> ...`
- Docker: `docker build ...` + `docker run ...`
- `.venv`: `.venv/bin/python ...`, `.venv/bin/pytest ...`
- uv: `uv run python ...`, `uv run pytest ...`

## Default Behavior

- Prefer containerized runtime when Docker/Compose artifacts exist.
- Prefer targeted command execution and avoid broad/full runs unless requested.
- If runtime detection is ambiguous, ask one short disambiguation question only after trying obvious signals.

## Output Template

Use this concise structure before running work:
- `Environment`: `<compose|docker|.venv|uv|system>`
- `Signals`: `<files/folders/constraints found>`
- `Command prefix`: `<exact prefix>`
- `Fallback`: `<next runtime if the chosen one fails>`
