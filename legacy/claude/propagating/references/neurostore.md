# Site list - neurostore monorepo

Authority for the API surface is the OpenAPI spec in the `neurostore/openapi` submodule.
It is a submodule: changes there are a separate commit, and `git submodule update --init
--recursive` runs before any build.

## Adding or changing a field on a study / analysis / image / point

Trace these in order; each is a site that can silently disagree:

1. `store/backend/neurostore/openapi` - the spec (submodule; commit separately)
2. `store/backend/neurostore/models/data.py` - SQLAlchemy model, and `models/__init__.py` if exported
3. `store/backend/migrations/versions/` - a new Alembic revision; check `down_revision` chains to head
4. `store/backend/neurostore/schemas/data.py` - marshmallow schema; decide `load_only` / `dump_only`
   and whether the field belongs in the studyset serialization at all
5. `store/backend/neurostore/resources/` - the view, including any `data_views/` variant, filters,
   and sort/order handling
6. `store/backend/neurostore/ingest/` - population on ingest (neurovault, neurosynth, ace)
7. `store/backend/neurostore/tests/api/` - round-trip test: POST it, GET it back, PUT it
8. `compose/neurosynth-frontend/src/**` - generated API types plus any component reading the field
9. Consumers outside this repo - see [neurostuff-repos.md](neurostuff-repos.md)

Test commands are in `AGENTS.md` and `.github/copilot-instructions.md`. Use those; do not
invent alternates.

## Data-level changes

A change that alters which rows exist (filtering ingested images to a level, backfilling a
metadata field) needs its own checks: are there orphaned rows, and does the change create any?
Run the read-only count first, report it, then apply.
