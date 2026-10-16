---
name: choosing-environment
description: Choosing the environment a project command runs in (docker compose, a .venv or named env, uv, or the remote server) before running tests, scripts, builds or migrations. Use the first time a session runs a project command in a repo, when the user names an environment ("use .nimare-3.11", "there is a venv you should use"), or when a command fails for environment reasons (missing package, wrong interpreter, blocked network).
---

# Choosing the environment

## Steps

1. **The user's instruction wins.** A named environment, interpreter or container is used as given. Next, read the repo's own instructions (`AGENTS.md`, `CLAUDE.md`, `.github/copilot-instructions.md`, `Makefile`, CI workflow) for the command it documents.

2. **Otherwise read the signals, in this order:**
   1. compose file (`docker-compose.yml`, `compose.yaml`) and the task is app or service work → `docker compose run --rm <service> ...` or `exec` into a running one;
   2. `Dockerfile` without compose → build and run the image;
   3. `.venv/` or another dot-directory env with `bin/python` → `<env>/bin/python`, `<env>/bin/pytest`;
   4. `uv.lock` or a uv-managed `pyproject.toml` → `uv run ...`;
   5. system interpreter, last.

3. **Validate the choice in one cheap call**: the binary exists, the service is listed, and the package under test imports from where you expect (`python -c "import pkg; print(pkg.__file__)"`). Unset an inherited `VIRTUAL_ENV` that points at another project.

4. **Ask for network up front** when the command downloads or queries a remote service (package index, OSF, an API) and the sandbox blocks network, rather than learning it from a failed run.

5. **Send heavy work to beast** (`ssh beast-proxy`, in a scratch clone): full suites, large profiling runs, training, anything that holds many GB of RAM or many cores for minutes. The laptop is for short targeted runs.

## Report

One line before the first substantial command: environment, the signal that chose it, the exact command prefix.
