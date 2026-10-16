---
name: work-graph
description: Plan and schedule the meta-analysis pipeline work as a dependency graph, so agents run in parallel only on independent items. Use before launching any agent that writes (code, PRs, data on beast), when an item's scope changes (a function, schema or file moves between repos or files), at each check-in, and after every hand-back.
---

# Work graph

The graph is `~/projects/workflow_coordination/orchestration/workgraph.json`. The tool is
`python3 -I ~/projects/.claude/hooks/workgraph.py {show|ready|check <id>|set <id> <status>|drift}`.
A PreToolUse hook (`guard_agent_workgraph.py`) blocks an Agent launch unless the prompt has a line `workgraph: <id>`
for an item that can start now, or `workgraph: read-only` for an agent that changes nothing.

Why (journal F38, 2026-10-11): agents ran in parallel along one chain (study_schema → ingestion #64 → #69/#67/#75).
Each of four contract changes forced repins, rebases and re-checks of everything above it.

## An item
`{"title", "repo", "pr", "status", "depends_on": [ids], "touches": [...], "note"}`
- **touches** lists every file or directory the work may change, as `<repo>:<path>` (a trailing `/` covers the tree),
  plus every shared interface it changes or reads as `contract:<name>`. Known contracts include
  `contract:study_schema` (anything in study_schema), `contract:roles-artifact`, `contract:parse-files`,
  `contract:entity-identity` and `contract:neurostore-ingest-api`.
  Test directories are ignored for overlap, because a clash there is a mechanical rebase.
- **depends_on** means "must be merged first". Use it whenever B reads what A defines, or both change the same file.
  Dependencies are followed transitively.
- **status** is one of queued, running (set by the hook at launch), review, ready, merged, blocked or dropped.

## Rules
1. **Before launching a writing agent,** add or update its item. Run `workgraph.py ready` and pick from that list. Put
   `workgraph: <id>` in the prompt. Never work around the hook by tagging read-only on an agent that writes.
2. **Contract first.** A change to a contract (study_schema, an artifact format, an API) is its own item. Every consumer
   depends on it. Consumers pin the merged contract (study_schema main, never a PR head).
3. **One agent per chain, in merge order.** The next item in a chain starts only when its predecessor is merged.
   Gather all of a review's findings, then fix and rebase once.
4. **After every hand-back,** `set` the item's status (review / ready / blocked / merged) and update its `touches` to what
   the PR really changed.
5. **Scope changes:** when work moves a function, schema or file somewhere else (another repo, another file), or a review
   says a PR needs a file it didn't list, update `touches` and `depends_on` before anything else launches. Then rerun
   `ready`. A new overlap can turn two parallel items into a chain.
6. **At each check-in,** run `workgraph.py drift`. It compares each open PR's real changed files with its `touches` and
   flags files outside scope and overlaps between unordered items. Fix the graph, or reorder the work, for every line it
   prints.

## Experiment notes
This is experiment E6 in the journal. Record when the hook blocks something useful, when it blocks wrongly (and why),
and whether rebase rounds actually drop. Don't assume the hook alone fixes planning: the graph is only as good as its
`touches`.
