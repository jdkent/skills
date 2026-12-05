---
name: testing
description: Testing with tests that would fail if the code were wrong, built from real inputs and recorded real responses, run at the narrowest scope that settles the question. Use when the user asks to write, fix or extend tests, add integration tests or VCR cassettes against a real API, says tests should be designed around inputs that actually exist, asks whether tests are more than trivial, asks for mutation testing or property-based (Hypothesis) tests, or a suite fails or got slower.
---

# Testing

## Rules

1. **Test at a seam, through the public interface.** A test that mocks the thing under test, asserts only that code ran, or reads source text proves nothing.

2. **Expected values come from an independent source**: a known-good literal, a worked example, the spec, a real response. Recomputing the expectation the way the code does passes by construction.

3. **Real implementations over doubles.** A real parser on a saved fixture, a real store in a tmp dir. A network service is recorded once with VCR (`pytest-recording`, `@pytest.mark.vcr`, `record_mode: once`) and replayed; tokens and API keys are filtered from cassettes. A fake is allowed only where recording is impossible, at that boundary only, and the report says why. Production code never grows a guard to satisfy a test double.

4. **Shape assertions on real data.** Before asserting on an external payload, fetch or record one real response and derive the assertions from it. Never record against staging or production with a write.

5. **Edge cases come from the inputs**, not a generic list: pull distinct values from the real data (empty, null, zero rows, duplicates, unicode, mixed kinds, re-runs) and test those.

6. **Prove the test.** Mutate the code it covers, one mutation at a time, and run it; it must fail. Report the score and each survivor. The procedure, catalogue and report are in [mutations.md](mutations.md).

7. **Test laws, not snapshots, where a law exists.** Roundtrip (`decode(encode(x)) == x`), idempotence, an invariant (`len(merge(a, b)) <= len(a) + len(b)`), monotonicity, or equivalence to a reference implementation get a Hypothesis property test. The strategy models the valid input space: it encodes constraints (`min_value`, `from_regex`, `@st.composite` for dependent fields) rather than filtering, and its shapes come from what the real data contains (rule 5). With no property and no independent expected value, write no test: a call that only checks nothing crashed adds coverage, not evidence.

8. **Run narrow, then widen**: one test, the file, the module's suite. The full suite runs when the user asks or the change touches shared infrastructure. The environment is `choosing-environment`; a long run waits its estimated duration rather than polling every few seconds.

For a red/green build loop, `tdd`.

## Done when

Every new test fails on a mutation of the code it covers, external shapes come from real or recorded responses, any double is justified at its boundary, and the scoped run passed with its count reported.
