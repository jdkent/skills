# Review template

Fill every section; a section that does not apply says why in one line. Headings are what the contributor sees on GitHub.

```markdown
## Summary

<One or two sentences: does the PR fix #ISSUE, and what, if anything, must change before merge.>

**Verdict:** fixes the issue / fixes it partly / does not fix it. **Recommendation:** approve / request changes / comment.

## Reproduction

Base `<short sha>` (merge-base with `<base branch>`), head `<short sha>`, Python X.Y, <key deps>.

| Case | Expected (from the issue) | Base | Head |
|---|---|---|---|
| <the issue's script, each variant> | ... | ... | ... |
| <extra cases from the diff's branches> | ... | ... | ... |

<The script, collapsed if long:>
<details><summary>Reproduction script</summary>

    ...

</details>

## Findings

Most severe first. Each: **severity** (blocking / should fix / nit), `file:line`, what goes wrong with the input that triggers it, the suggested fix, CONFIRMED (reproduced, output shown) or PLAUSIBLE (traced, not run).

## Earlier review comments

| Comment | Status | Evidence |
|---|---|---|
| <author: one-line summary> | CONFIRMED / REFUTED / fixed in <sha> | <output or line> |

## Tests

- PR tests on base: <which fail, and how>.
- Mutations on head: <each mutation, caught or survived>.
- Suggested tests (red on base, green on head):

    ```python
    ...
    ```

- Scoped suite on head: <N passed, M skipped, failures and whether they also fail on base>; lint: <result>.

## Performance

<Either one line on why it cannot matter, or:>

| Size (<what scales>) | Base time | Head time | Base peak MB | Head peak MB |
|---|---|---|---|---|

Growth exponent: base ~<k>, head ~<k>. <One sentence on what changed.>
```
