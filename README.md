<p align="center">
  <img src="assets/multi-sector-ml-banner.png" alt="Multi-Sector ML Applications — healthcare, battery technology, and real estate" width="100%">
</p>

<h1 align="center">Multi-Sector ML Applications</h1>

<p align="center">
  <strong>Three industries. Three learning problems. One reproducible machine-learning portfolio.</strong>
</p>

<p align="center">
  <a href="https://github.com/RahulSodhi-git/multi-sector-ml-applications/actions/workflows/portfolio-quality.yml"><img alt="Portfolio checks" src="https://github.com/RahulSodhi-git/multi-sector-ml-applications/actions/workflows/portfolio-quality.yml/badge.svg"></a>
  <img alt="Python" src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white">
  <img alt="Jupyter" src="https://img.shields.io/badge/Jupyter-Notebooks-F37626?logo=jupyter&logoColor=white">
  <img alt="scikit-learn" src="https://img.shields.io/badge/scikit--learn-ML-F7931E?logo=scikitlearn&logoColor=white">
  <img alt="Portfolio status" src="https://img.shields.io/badge/status-active-8A2BE2">
</p>

> [!NOTE]
> These projects demonstrate applied machine learning and reproducible analysis. The healthcare model is educational and is not a clinical decision system.

## Explore the three sectors

| Sector | Learning task | Core approach | Project |
| --- | --- | --- | --- |
| 🧬 **Healthcare** | Multi-class classification | Feature engineering, SMOTE, XGBoost | [`healthcare-drug-classification`](sectors/healthcare-drug-classification/) |
| 🔋 **Battery technology** | Unsupervised anomaly detection | Rolling z-score, Isolation Forest, LOF | [`battery-anomaly-detection`](sectors/battery-anomaly-detection/) |
| 🏙️ **Real estate** | Price regression and forecasting | LightGBM, XGBoost, CatBoost, Ridge stacking | [`real-estate-forecasting`](sectors/real-estate-forecasting/) |

<p align="center">
  <img src="assets/animated-ml-pipeline.svg" alt="Animated machine-learning pipeline across three sectors" width="100%">
</p>

## What this portfolio demonstrates

- **Problem framing across domains** — classification, anomaly detection, and regression in one coherent collection.
- **Model diversity** — gradient boosting, local-density methods, statistical detection, linear models, and stacked ensembles.
- **Feature engineering** — clinical ratios, battery-cycle signals, and property interactions tailored to each domain.
- **Evaluation discipline** — classification reports, confusion matrices, anomaly agreement, and regression error analysis.
- **History-preserving consolidation** — every original project remains available through a dedicated `source/*` branch.

## Unified pipeline

```mermaid
flowchart LR
    A[Raw sector data] --> B[Validation]
    B --> C[Preprocessing]
    C --> D{ML task}
    D -->|Healthcare| E[XGBoost classification]
    D -->|Battery| F[Anomaly ensemble]
    D -->|Real estate| G[Stacked regression]
    E --> H[Evaluation]
    F --> H
    G --> H
    H --> I[Reports and predictions]
```

See [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) for the cross-sector design and [`docs/MODEL_CARDS.md`](docs/MODEL_CARDS.md) for limitations and responsible-use notes.

## Quick start

```powershell
git clone https://github.com/RahulSodhi-git/multi-sector-ml-applications.git
Set-Location multi-sector-ml-applications
```

Choose a sector and install its isolated dependencies:

<details>
<summary><strong>Healthcare — drug classification</strong></summary>

```powershell
Set-Location sectors/healthcare-drug-classification
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
jupyter notebook Drugclassification.ipynb
```

The included `drug200.csv` contains 200 records. This small educational dataset is not suitable for clinical deployment.
</details>

<details>
<summary><strong>Battery technology — anomaly detection</strong></summary>

```powershell
Set-Location sectors/battery-anomaly-detection
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
jupyter notebook batterytechmodels.ipynb
```

Provide `data/battery_sensor_data.xlsx` with the columns described in the sector README. The source dataset is not included.
</details>

<details>
<summary><strong>Real estate — price forecasting</strong></summary>

```powershell
Set-Location sectors/real-estate-forecasting
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
jupyter notebook House_price_prediction.ipynb
```

The repository includes raw data, processed features, evaluation output, and a submission file for reproducibility.
</details>

## Repository map

```text
multi-sector-ml-applications/
├── sectors/
│   ├── healthcare-drug-classification/
│   ├── battery-anomaly-detection/
│   └── real-estate-forecasting/
├── assets/                 # Banner and animated pipeline artwork
├── docs/                   # Architecture and model cards
├── tools/                  # Lightweight repository validation
└── .github/workflows/      # Automated notebook and safety checks
```

## Branch model

| Branch | Purpose |
| --- | --- |
| `main` | Unified and presentation-ready portfolio |
| `source/drug-classification` | Original healthcare history |
| `source/battery-technology` | Original battery history |
| `source/real-estate` | Original real-estate history |

The original repositories remain unchanged. New cross-sector improvements should normally start from `main`.

## Pipeline maturity

| Capability | Healthcare | Battery | Real estate |
| --- | :---: | :---: | :---: |
| Reproducible notebook | ✅ | ✅* | ✅ |
| Dataset included | ✅ | — | ✅ |
| Automated repository validation | ✅ | ✅ | ✅ |
| Experiment tracking | Roadmap | Roadmap | Roadmap |
| Production serving | Roadmap | Roadmap | Roadmap |

`*` The battery notebook requires an external spreadsheet. MLflow and Dagster are architectural goals described by the original project; their executable integration is not yet included.

## Responsible use

- Do not use the healthcare notebook to prescribe medication or replace qualified medical judgment.
- Validate models on representative, independently sourced data before drawing operational conclusions.
- Check for leakage, class imbalance, drift, calibration, and subgroup performance.
- Treat notebook metrics as experiment results, not production guarantees.

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md) before proposing a change. Keep sector-specific work inside its sector and shared tooling at the repository root.

<p align="center"><strong>One portfolio. Three domains. Practical machine learning.</strong></p>
