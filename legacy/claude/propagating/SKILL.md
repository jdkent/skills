---
name: propagating
description: Land one change in every place that must agree, and prove none was missed. Use when the user says align, "update the relevant spec files/database/ingestion/etc.", "all the relevant files", asks to add a field or attribute across a stack, asks to align two schemas, or reports that an upstream package changed its API and asks what needs updating downstream. The demand is exhaustiveness - the enumeration comes first and gets checked at the end.
---

# Propagating

One decision, many sites that must agree. The failure mode is never the hard site; it is the site nobody listed. So the enumeration is the work, and it happens **before** any edit.

## Steps

1. **Name the authority.** Which artifact is the source of truth for this change - the OpenAPI spec, the storage schema, the upstream package's public API, the published standard? Everything else conforms to it. If two artifacts both claim authority, settle that first; you are about to encode the answer in N places.

2. **Enumerate the sites, as a checklist, from the authority.** Derive it by tracing the authority's consumers, not from memory. Write the checklist into your response so it can be checked off. Repo-specific site lists: [references/neurostore.md](references/neurostore.md), [references/neurostuff-repos.md](references/neurostuff-repos.md).

3. **Confirm the list before editing.** A checklist with a missing row produces a change that passes its own review.

4. **Edit every site**, then re-derive the list independently and diff it against the first. Two derivations agreeing is the cheapest exhaustiveness evidence available.

5. **Prove none was missed**, mechanically:
   - grep the old name / old shape and confirm the count is zero, or that every survivor is deliberate
   - run the test suite of every repo on the list, not only the one you edited
   - for a renamed or added field, check the serialization boundary in both directions: can it be written, and does it come back

6. **Decide the release shape.** A cheap backward-compatible fallback beats a coordinated multi-repo release. State plainly which one the change requires, and name any capability the downstream side cannot reach yet as follow-on work.

## Two schemas that must agree

When two schemas describe the same thing at different distances from the source (an extraction schema close to the source's language, a storage schema that is cleaner and more expressive), the rule is one-directional: every field in the downstream schema has a direct analog upstream. Check both directions and report fields with no counterpart - each one is either a gap or a field that should not exist.

## Done when

Every site on the checklist is edited, the list was derived twice and agreed, the old shape greps to zero, every affected repo's suite passes, and the release shape is stated. Say explicitly what you chose not to change and why.
