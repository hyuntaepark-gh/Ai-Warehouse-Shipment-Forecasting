# Warehouse IQ — Forecasting Research Platform

Warehouse IQ presents a Rutgers MITA Capstone on historical product order demand and a separate advanced retail-forecasting extension. The Streamlit application connects selected verified results with their targets, forecast origins, evaluation cohorts and planning limitations. It is a research portfolio for academic review and technical discussion.

[Existing live demo](https://ai-warehouse-shipment-forecasting.onrender.com/) · [Research repository](https://github.com/hyuntaepark-gh/Ai-Warehouse-Shipment-Forecasting) · [Final independent audit](reports/final_release_readiness_report.md) · [Enhancement report](reports/platform_enhancement_report.md)

The live URL is preserved. See the [production release report](reports/production_release_report.md) for the attempted deployment, production failure, rollback and required recovery checks. Local validation does not establish the hosted revision.

## Motivation and objectives

Warehouse planning depends on forecasts at different horizons and levels of aggregation. This study asks which methods work within matched historical tasks, how local errors differ from a network aggregate, and how uncertainty and excessive warnings affect interpretation. Order demand is a shipment proxy: the source does not measure verified outbound shipments, capacity, staffing or savings.

The advanced extension asks how direct and recursive forecasts behave across horizons, which numerical safeguards matter, and how development-based selection and paired inference should be evaluated. Its public pages explain methods; unapproved numerical results remain excluded.

## Datasets and verified findings

| Dataset | Role | Public scope |
|---|---|---|
| Historical Product Demand, Felix Zhao / Kaggle | Main Capstone; signed product order demand | 1,048,575 original records; 1,036,643 core modeling rows in 2012–2016; four warehouses, 2,160 products, 33 categories |
| M5 | Separate retail workflow replication and later horizon research | Selected Capstone replication scores; advanced methodology |
| Favorita | Separate later retail extension | Methodology only |
| CFS Area | Independently governed contextual exhibit | Optional display stays inactive without a matching service/commit grant; it is not a shipment training target |

| Verified result | Evaluation setting | Interpretation |
|---|---|---|
| XGBoost WAPE 12.48% | Rolling one-week total demand; 51 matched 2016 weeks | Errors are scored after summing warehouse forecasts. This is not mean warehouse WAPE. |
| TimesFM 3.0 WAPE 12.35% | Separate fixed-origin annual forecast; 52 weeks in 2016 | Different information set and cohort from the rolling comparison. |
| XGBoost WAPE 4.57% | Separate M5 replication; ten stores, 520 store-weeks | Retail sales do not validate warehouse shipments. |
| Observed interval coverage 90.82% | 188 of 207 warehouse-weeks; nominal target 90% | Coverage varies by warehouse and does not measure point accuracy. |
| Alert precision 11.88%; recall 100% | 202 alerts, 24 captured high-demand outcomes in 207 warehouse-weeks | 178 false alerts limit discrimination. Derived F1 is 21.24%, calculated from these counts. |

These panels do not form a global leaderboard. The original three-year category means and all source precision are preserved. See [metric definitions](docs/METRICS.md) and [experiment boundaries](docs/RESEARCH_METHODS.md).

## Research pages

| Capstone research | Evidence and interaction |
|---|---|
| Capstone Overview | Headline findings, population definitions, eight-stage workflow, nine charts and supporting tables |
| Demand Trends | Seasonal diagnostics and selectable warehouse variability; dated demand traces remain restricted |
| Warehouse Explorer | Warehouse selection, local model comparisons and a separate EDA population |
| Model Performance | WAPE/MAE/RMSE, earlier-year development evidence and within-experiment baseline comparisons |
| Demand Outlook | Rolling, annual and recursive information sets; archived 2017 outlook dates, without forecast quantities |
| Planning Insights | Observed alert counts, coverage and explicitly hypothetical scenario assumptions |
| Forecast Reliability | Coverage, feature removal, alert discrimination and documented failure modes |
| Data Foundation | Prepared field roles, overlapping quality checks, data lineage and chronological evaluation contracts |

Advanced pages: **Research Overview**, **Forecast Horizons**, **Numerical Stability**, **Model Strategies**, **Research Validation**. Dataset, horizon, preprocessing, protocol and inference controls update authored method diagrams. These five pages contain no public performance charts, private scores or downloads.

## Methods and evaluation

The Capstone includes naive and seasonal-naive references, statistical methods, Random Forest and XGBoost, with separate annual and supplementary methods including TimesFM 3.0, ETS, SARIMAX, Prophet, N-BEATS and N-HiTS. They were not all evaluated on identical tasks. Weekly aggregation and origin-available lags/shifted rolling features support chronological evaluation. Rolling updates, fixed-origin annual forecasts and recursive feedback are distinguished on every relevant page.

The advanced extension describes DirectRidge/RecursiveRidge, V3 reference strategies, separate R16 meta-comparators and V3/R19 paired block-bootstrap families. Method diagrams are explanatory, not simulated experimental outcomes. Reused historical folds and the 2016 period limit claims about independent generalization.

## Application architecture

```mermaid
flowchart LR
    N[Restricted reports and notebooks] -->|Reviewed transcription; no startup training| A[Approved public summary assets]
    A --> V[SHA-256, JSON Schema and semantic validation]
    V --> C[Public-only content-keyed cache]
    C --> R[13 Streamlit research routes]
    M[Metric and experiment registry] --> R
    T[Shared theme and components] --> R
    G[Separate CFS service/commit gate] -. Optional exhibit .-> R
```

Python 3.12.10, Streamlit, Plotly, pandas and jsonschema form the public runtime. Research training libraries and large model checkpoints are not application dependencies. Exact Linux dependency versions are in [linux-constraints.txt](deployment/linux-constraints.txt).

```text
app.py                          Public dispatcher and safe availability handling
navigation.py                   Stable 13-route navigation and track memory
platform_theme.py               Design tokens, responsive CSS and chart palette
report_components.py            Tables, cards, workflows, chart configuration
reporting_assets.py             Strict public loader, schemas and integrity checks
research_registry.py            Metric definitions and comparison contracts
capstone_summary.py             Capstone landing page and summary figures
warehouse_reporting.py          Seven operational research pages
final_research_reporting.py     Five advanced methodology pages
public_reporting/               Three approved payloads and their manifest
schemas/                        Three JSON Schema contracts
verify_public_stage.py          Reviewed source and minimal runtime allowlists
deployment/                     Launcher support, gates, Docker and Linux checks
tests/                          Publication, artifact and rendering regressions
docs/                           Current guides and retained release records
reports/                        Implementation and verification report
```

Legacy analytical modules and their frozen publication contracts remain in source for provenance. They are not imported by the public dispatcher or copied into the 25-file deployment runtime.

## Installation and execution

Use Python 3.12.10 in a virtual environment. Commands are relative to the repository root and work without private notebooks, raw CSVs or publication secrets.

```console
python -m venv .venv
python -m pip install -r requirements.txt -c deployment/linux-constraints.txt
python -m pip check
python -m reporting_assets verify
python run_dashboard.py local
```

Activate the virtual environment with the command appropriate for your shell before installing. Local mode listens on `127.0.0.1:8507`. For a different preview port, set `PORT` and run `python run_dashboard.py preview`. Render mode requires a valid assigned `PORT` and binds to `0.0.0.0`.

## Validation and deployment preparation

```console
python -m unittest discover -s tests -v
python verify_public_stage.py
python verify_public_stage.py --stage .render-preview
python .render-preview/run_dashboard.py local
```

The stage destination must be new. The local `.venv`, generated caches and the existing `.render-preview` directory are excluded from source scanning and never copied; unknown source files fail the build. The verifier checks the current reviewed tree, not Git history. It scans for credential/path/email patterns and validates all approved reports before staging. See [deployment instructions](docs/DEPLOYMENT.md) for the Linux smoke test and existing Render configuration. No hosted release is triggered by these commands.

## Reproducibility, disclosure and limitations

The public application reproduces the approved reporting views. It does not independently reproduce the research by retraining. Notebooks, original data, private exports, exact M5 calendar mapping and parts of the original research environment are unavailable in this package. Notebook source hashes and result locators are recorded in the existing public manifest; that metadata is not a license to distribute the source documents. See [reproducibility](docs/REPRODUCIBILITY.md).

No raw records, dated actual/prediction arrays, original figures, SHAP magnitudes, advanced empirical scores or inference values are bundled in the production stage. Approved aggregate error metrics may have order-demand units; these are not raw demand observations. The optional CFS exhibit retains its independent approval requirements. See [public disclosure](docs/PUBLIC_DISCLOSURE.md).

Historical repository commits contain CSV paths; excluding current runtime inputs does not remove earlier Git history. Owner review is required before changing distribution scope. This enhancement preserves history and creates no approval records.

Research next steps are prospective evaluation, better alert selectivity, interval width and calibration review, a complete reproducible research environment, and source-specific clearance for advanced exhibits. None is presented as a completed empirical result.

## Author and acknowledgments

Maintained by [hyuntaepark-gh](https://github.com/hyuntaepark-gh). The existing project identifies the work as a Rutgers MITA Capstone. Dataset attribution follows the original report and the public manifest: [Felix Zhao / Historical Product Demand](https://www.kaggle.com/datasets/felixzhao/productdemandforecasting), [M5](https://www.kaggle.com/competitions/m5-forecasting-accuracy), and [Favorita](https://www.kaggle.com/competitions/store-sales-time-series-forecasting). No endorsement or publication status is implied.

Further reading: [architecture](docs/ARCHITECTURE.md), [data dictionary](docs/DATA_DICTIONARY.md), [methods](docs/RESEARCH_METHODS.md), [design system](docs/DESIGN_SYSTEM.md), [navigation](docs/NAVIGATION.md), and [enhancement report](reports/platform_enhancement_report.md).
