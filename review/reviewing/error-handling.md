# Error handling

For every `try/except` and every silent default in scope, trace the callees before judging: a `ConnectionError` from `db.connect()` is expected, a `KeyError` from `prepare_query()` is a bug.

1. **Is catching the right mechanism?** Yes for external state (filesystem, network, database, subprocess) and for parsers whose exception is their validation API (`json.loads`, `int()` on text from outside, `strptime`, `model_validate`, `uuid.UUID`). No for built-ins around local logic: a caught `KeyError`, `AttributeError`, `IndexError` or `TypeError` can come from any depth and hides the bug that raised it. Use `in`, `isinstance` or a lookup that fails loudly. Parsing a value the system produced itself is a bug signal, not validation.
2. **Is the `try` minimal?** It holds only the call that raises the caught type. Setup goes above it; processing goes in `else`. Two independent risky calls get two blocks.
3. **Is the `except` narrow?** Each caught type is tied to one line in the block. A bare `except:` is never right. `except Exception` belongs only at an entry point (CLI main, request handler, task runner) that logs the traceback and is meant to keep going.
4. **Can the caller tell failure from success?** `pass`, a default return, or log-and-continue all look like success upstream. Retries need a limit and a backoff. A re-raise keeps the cause (`raise X from e`).
5. **Silences outside `try`.** `.get(k, default)`, `getattr(x, a, default)`, `hasattr` guards, `contextlib.suppress`, and functions that coerce whatever they are given (accept a union, fix up a bad value and carry on) all turn bad input into plausible output. Silently wrong output is the most severe kind of finding. The function should raise where the bad value enters, naming it.

Narrowing an `except` changes behaviour: a failure that was hidden will now surface. Name which one, and reproduce it when you can, before recommending the change.
