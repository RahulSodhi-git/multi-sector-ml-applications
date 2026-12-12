# Portfolio architecture

The repository uses a sector-first structure: each applied ML problem owns its data, notebook, dependencies, and documentation. Root-level tooling validates the portfolio without forcing incompatible scientific packages into one environment.

## Shared lifecycle

1. **Acquire and validate data** — confirm schema, types, missingness, target availability, and licensing.
2. **Prepare features** — clean, encode, scale, and engineer domain-relevant signals.
3. **Train models** — use task-appropriate estimators and deterministic random seeds.
4. **Evaluate honestly** — keep validation data separate and choose metrics aligned with the decision.
5. **Record artifacts** — save predictions, reports, parameters, and model metadata.
6. **Monitor** — when deployed, measure drift, data quality, performance, and fairness.

## Sector boundaries

| Sector | Input | Output | Primary risk |
| --- | --- | --- | --- |
| Healthcare | Patient attributes | Predicted drug class | Clinical misuse and weak external validity |
| Battery | Time-series sensor telemetry | Anomaly flags and degradation trends | False alarms, missed faults, missing source data |
| Real estate | Property attributes | Predicted sale price | Leakage, geographic drift, biased valuation |

## Recommended MLOps evolution

The current assets are notebook-led experiments. A production-quality evolution should extract pure preprocessing and training modules, add dataset contracts, record experiments with MLflow, orchestrate assets with Dagster or an equivalent system, and publish versioned model cards.

```mermaid
flowchart TD
  S[Schema validation] --> P[Reusable preprocessing]
  P --> T[Versioned training job]
  T --> E[Evaluation gate]
  E --> R[Model registry]
  R --> D[Serving or batch scoring]
  D --> M[Monitoring and drift alerts]
  M --> T
```

Experiment tracking and orchestration are a roadmap for this portfolio, not a claim about the current executable state.
