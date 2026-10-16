# What to check against, by project

## Meta-analysis methods (PyMARE, NiMARE)

| Claim | Independent check |
|---|---|
| variance estimators, dof corrections, meta-regression | `metafor` (R) |
| robust variance estimation, dependent effect sizes | `robumeta` (R), `robu()` |
| GLM contrasts, design matrices | `statsmodels`, `patsy` |
| smooth terms, sum-to-zero constraints | `mgcv` (R) |
| estimator API conventions (fit/predict, trailing-underscore attributes, declarative parameter constraints) | scikit-learn - adopt the mechanism, and state which part of the convention you decline and why |
| Bayesian variants | Stan via `cmdstanpy` |

Reference implementations run in Docker with a pinned base image.

## Study / analysis metadata schemas (study-schema)

| Concern | Authority |
|---|---|
| task and paradigm taxonomy | BrainMap taxonomy, Cognitive Atlas, CogPO |
| general term coverage | BioPortal, ONVOC |
| analysis results representation | CDISC Analysis Results Standard (crosswalk, not adoption) |
| population / intervention / comparison / outcome fields | PICO |

A crosswalk document that records parity and disagreement is the deliverable; alignment is not
the same as adoption, and each divergence is a stated decision.

## API and data surfaces (neurostore, compose)

The OpenAPI spec in the `openapi` submodule is the authority for the API surface; NIMADS is the
authority for studyset structure. When a downstream repo disagrees with the spec, the spec wins
or the spec changes - never a silent third behavior.
