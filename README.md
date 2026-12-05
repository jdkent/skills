# skills

My agent skills for software development, shared by Claude Code and Codex. Each skill is a folder with a `SKILL.md`, grouped by the kind of work it covers.

> **These skills are written for my own setup, not as general-purpose skills.** They refer to my infrastructure and projects by name: `beast` (my GPU server, reached with `ssh beast-proxy`, with scratch clones under `/data/james/...`), the neurostuff repositories (neurostore, NiMARE, PyMARE, ns-pond, study_schema), my wikiskill data, and the plugin skills I happen to have installed. The `pipeline/` skills only make sense inside my meta-analysis pipeline. Borrow ideas freely, but expect to edit paths, hostnames, project names and conventions before using any of them yourself.

| Category | Skill | For |
|---|---|---|
| design | `designing` | interfaces, schemas, data models, architecture, design docs |
| | `grounding` | "is this correct?": formulas, assumptions, citations, standards |
| build | `implementing` | features and fixes in small verified slices |
| | `propagating` | one change landed everywhere it must agree |
| | `choosing-environment` | where a command runs: compose, venv, uv, beast |
| ops | `neurostuff-ops` | where staging, prod, beast and TACC are; .env and key locations; database access; what needs approval |
| debug | `debugging` | errors, failing jobs, wrong or missing data |
| test | `testing` | tests that fail when the code is wrong; real inputs; VCR |
| performance | `profiling` | growth curves, named costs, proven speedups |
| refactor | `simplifying` | DRY, dead code, one source of truth |
| | `preserving-behavior` | proof that a refactor or migration changed nothing |
| review | `reviewing` | multi-perspective reviews and audits with evidence |
| | `verifying-prs` | reproducing an issue on base and head, proving the PR's tests and timing it |
| | `answering-reviews` | replying to every PR review thread |
| docs | `pruning` | trimming comments and docstrings; rationale to docs |
| pipeline | `work-graph`, `reviewing-pipeline-prs` | the meta-analysis pipeline roadmap (project-scoped) |

`/which-skill` is the index: which skill fits a situation, and the usual sequences. Skills point to the mattpocock plugin skills they work with (`tdd`, `diagnosing-bugs`, `code-review`, `prototype`, `codebase-design`, `grilling`, `research`) rather than repeating them.

## Install

```bash
./install.sh            # Claude Code and Codex on this machine
./package.sh            # dist/<skill>.zip, one per skill, for upload to claude.ai
```

`install.sh` links each skill into `~/.claude/skills/` and `~/.codex/skills/`, and the pipeline skills into `~/projects/.claude/skills/`. Edit skills here; the links make the change live in both harnesses. For claude.ai, upload each zip under Settings → Capabilities → Skills; re-upload after a change.

## Where the skills came from

They replace seven Claude skills, six Codex skills and the two pipeline skills, which are in this repo's first commit. Two sources shaped the rewrite:

- **What worked and what I corrected**, from a wikiskill review of past Claude Code and Codex sessions (`~/.local/share/wikiskill/jdkent/wiki/`). Examples: follow the codebase's existing pattern, one exact path with no fallbacks or toggles, ask scope questions before a migration, test shapes from real responses, benchmark on production-shaped inputs.
- **When each skill should have fired.** Descriptions use the words I actually type. `evals/triggers.jsonl` holds 52 prompts from my past sessions (a few reworded) where the old skills missed or fired wrongly, each labelled with the skills that should fire and those that should not. `evals/run_triggers.py` scores the current descriptions against it.

Later additions borrow from Matthew Honnibal's [claude-skills](https://github.com/honnibal/claude-skills) (MIT): the mutation catalogue in `testing/mutations.md`, the property-based test rule in `testing`, and the error-handling checklist and pre-mortem fragility catalogue in `reviewing/`. They are condensed and folded into the existing skills rather than installed as separate slash commands.

## Adding or changing a skill

Follow `writing-for-agents`: front-load the description's leading word, one trigger per distinct case, steps that end on a checkable "Done when". Re-run `evals/run_triggers.py` after changing a description, and add any new miss you see in practice to `evals/triggers.jsonl`.
