---
name: which-skill
description: Which of my skills fits the situation, and in what order to use them.
disable-model-invocation: true
---

# Which skill

| Situation | Skill | Pairs with |
|---|---|---|
| Choosing an interface, schema, data model or architecture; a design doc | `designing` | `codebase-design`, `prototype`, `grilling` |
| "Is this correct?": formulas, assumptions, citations, standards | `grounding` | `research` |
| Building a feature or fix from a plan or checklist | `implementing` | `tdd` |
| One change that must land in every place that agrees | `propagating` | |
| Where a command should run (compose, venv, uv, beast) | `choosing-environment` | |
| An error, a failing job, wrong or missing data | `debugging` | `diagnosing-bugs` |
| Writing or fixing tests; cassettes; real inputs | `testing` | `tdd` |
| Slow, memory, parallelism, benchmarks | `profiling` | `preserving-behavior` |
| DRY, dead code, redundancy, single source of truth | `simplifying` | `preserving-behavior` |
| Proving a refactor, migration or optimization changed nothing | `preserving-behavior` | |
| Reviewing or auditing code, a PR or a pipeline | `reviewing` | `code-review` |
| Replying to PR review comments | `answering-reviews` | |
| Trimming comments, docstrings and prose | `pruning` | |
| Pipeline roadmap: scheduling agents, reviewing roadmap PRs | `work-graph`, `reviewing-pipeline-prs` | |

Common sequences:
- **New feature**: `designing` → `implementing` (with `testing`) → `reviewing` → `answering-reviews`.
- **Bug**: `debugging` → `testing` → `reviewing`.
- **Speed-up**: `profiling` → `simplifying` → `preserving-behavior`.
- **Cleanup**: `simplifying` → `preserving-behavior` → `pruning`.
