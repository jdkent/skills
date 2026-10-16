# Site list - the neurostuff repo graph

Five repos carry one pipeline. A change to a contract ripples along these edges:

    PyMARE  ->  NiMARE  ->  compose-runner
                   ^              ^
    nilearn -------'              |
    neurostore (data + API) ------'

| Repo | Owns |
|---|---|
| PyMARE | estimators, variance estimators, combination tests, results containers |
| nilearn | masking, permutation machinery |
| NiMARE | CBMA/IBMA estimators, studyset representation, transforms, diagnostics, workflows |
| neurostore | study/analysis/image/point storage, the OpenAPI surface, studyset serialization, ingest |
| compose (backend + frontend) | specifications, meta-analysis records, IBMA/CBMA parameter config |
| compose-runner | executes a specification against a studyset on AWS |

## Checks when an upstream contract moves

1. Install the upstream branch into the downstream environment and confirm
   `<pkg>.__file__` points at the local checkout before trusting a result.
2. Find the **translation layer** in the downstream repo - the attribute map or expected-keys
   dict - and check it in both directions. This is where a change breaks silently.
3. Run the downstream repo's own test data through its algorithms and compare against the
   released version. A "severe bug fixed" upstream shows up here as a changed number.
4. Ask what the downstream side can now express that its config does not yet expose.

Local branch and venv topology for cross-repo work is recorded in this project's memory
(`ibma_dependence_dev_envs`); the pins name unreleased versions, so a plain editable install
fails and `uv pip install --no-deps -e <repo>` is required per repo.
