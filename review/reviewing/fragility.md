# Fragility (pre-mortem)

Code can be correct today and still break under the next reasonable edit. For each candidate below, name the edit: a refactor, a new caller, a new enum value, a dependency upgrade, something that would pass review. Then say what breaks and where. If no plausible edit breaks it, drop it. A bug that exists today is a finding, not a pre-mortem.

## What to look for

1. **Implicit ordering.** Calls that must run in sequence, or inputs assumed sorted, with nothing enforcing it.
2. **Shared mutable state.** Two components talking through a dict, module global or attribute instead of arguments and return values.
3. **Stringly-typed contracts.** Status strings, dict keys, column names or error-message text matched in more than one place; an if/elif chain that a new value falls through silently.
4. **Baked-in data assumptions.** Non-empty, positive, non-null, sorted or one-row inputs that hold only because of how upstream produces them today.
5. **Coincidental correctness.** Right for the wrong reason: two values that happen to be equal, an empty case never yet reached, a broad except that has so far met only one exception type.
6. **Non-atomic compound steps.** Check-then-act, multi-step writes with no rollback, a file written in place; an interruption leaves partial state.
7. **Invisible invariants.** "These two always have the same keys", "this field is set whenever that flag is", enforced by no type, assertion or test.
8. **Load-bearing defaults.** A default parameter, config value or environment variable that another reasonable value would make wrong, with nothing saying so.
9. **Resource lifecycle.** Connections, locks, temp files or threads cleaned up only on the happy path, not by a context manager.
10. **Version coupling.** Reliance on a dependency's undocumented behaviour or exact error text, or on a runtime detail.

## Each entry

Title, severity, file:line. Then the edit, with its plausible motivation; why it breaks (the hidden assumption at file:line); how it would surface (a test, a clear error, or silently wrong data, and at what scale); and one to three hardening steps concrete enough to do: an assertion where the value enters, a type or enum, the test that would catch it, an explicit argument instead of shared state.

Silently wrong data is high severity; a clear error on a rare path is low. Prefer fragility that runs through the design over one missing null check. Three to seven entries per module is plenty. When several entries share a cause, end with that cause and the one structural change that removes them together.
