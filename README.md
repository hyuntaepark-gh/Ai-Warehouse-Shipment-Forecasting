# Warehouse IQ

**AI Warehouse Shipment Forecasting — original research title**

**Supply Chain Forecasting & Decision Intelligence**
Capstone & Advanced Research Platform

An enterprise research analytics workspace for historical warehouse order-demand forecasting and a separate advanced retail extension. The local thirteen-page Next.js frontend preserves the original Python research engine and Streamlit application.

[Existing live application](https://ai-warehouse-shipment-forecasting.onrender.com/) · [Repository](https://github.com/hyuntaepark-gh/Ai-Warehouse-Shipment-Forecasting) · [Professional UI/UX 2.0 report](reports/professional_ui_v2_report.md)

**Current status:** all six migration batches are accepted locally. Phase 8 restores missing approved public exhibits and validates local compatibility. Independent production cutover remains **NO-GO** pending actual hosting/release verification and remaining workflow/accessibility acceptance. No Next.js production deployment is claimed.

[Frontend quick start](frontend/README.md) · [Architecture](frontend/ARCHITECTURE.md) · [Phase 8 readiness report](frontend/PHASE8_REPORT.md) · [Feature parity](frontend/PHASE8_FEATURE_PARITY.md) · [Hosting and rollback gate](frontend/HOSTING.md)

The authenticated Phase 7 Render assessment established the original Python 3.11 runtime failure; it is a dated snapshot, not a claim of a fresh Phase 8 production inspection. Original Streamlit screenshots and research documentation below remain preserved.

![Warehouse IQ Next.js executive workspace](docs/images/warehouse-iq-next-overview.jpg)

The screenshot shows the locally validated Next.js workspace. The live service remains the preserved Streamlit application. See [GitHub integration scope](frontend/GITHUB_INTEGRATION.md) for the protected-file boundary and validation of the published tree.

## Research problem and data

The Capstone asks which methods work within matched forecasting tasks, how network errors differ from warehouse errors, and how uncertainty and warning quality affect planning interpretation. Order demand is a proxy for shipments; the source does not verify outbound shipments, staffing, capacity or savings.

| Dataset | Research role | Public scope |
|---|---|---|
| Historical Product Demand, Felix Zhao / Kaggle | Main Capstone; signed order demand | 1,048,575 source records; four warehouses, 2,160 products, 33 categories; 1,036,643 core modeling rows in 2012–2016 |
| M5 | Separate retail replication and horizon research | Selected Capstone replication scores; advanced methodology |
| Favorita | Separate advanced retail extension | Methodology; quantitative results restricted |
| CFS Area | Independently governed contextual coverage | No CFS payload is loaded by the public study summaries; original gates and research modules remain preserved |

## Verified findings and their boundaries

| Finding | Evaluation | Interpretation |
|---|---|---|
| XGBoost WAPE 12.48% versus naive 19.00% | Rolling one-week total-demand forecast; 51 matched 2016 weeks | Derived 6.52 percentage points less error; not mean warehouse WAPE or measured savings |
| TimesFM 3.0 WAPE 12.35% | Separate fixed-origin annual 2016 experiment; 52 weeks | Different origin information and cohort from rolling forecasts |
| M5 XGBoost WAPE 4.57% | Separate retail sales; 10 stores, 520 store-weeks | Workflow replication does not validate physical warehouse shipments |
| Empirical coverage 90.82% | 188 of 207 warehouse-weeks; 90% target | A/C fall below target; containment is not point accuracy |
| Recall 100%, precision 11.88% | 24 captured cases among 202 alerts | 178 false alerts limit automatic escalation |

The original category means, unfavorable 2015 comparison, recursive errors and separate quantile coverage remain accessible. Results do not form a cross-experiment leaderboard. Original public JSON and manifest bytes are frozen.

## Research pages

**Capstone Research:** Capstone Overview, Demand Trends, Warehouse Explorer, Model Performance, Demand Outlook, Planning Insights, Forecast Reliability, Data Foundation.

**Advanced Research:** Research Overview, Forecast Horizons, Numerical Stability, Model Strategies, Research Validation. These explain authored methods without public performance charts or withheld scores.

Each analytical page prioritizes one view. Select secondary evidence when needed; expand exact tables and sources. Overview’s **Complete research record** retains all original result panels and methodological detail. All 28 original chart datasets remain reachable. Controls do not retrain models or invent missing demand traces.

The preserved Streamlit application uses validated native query parameters, such as `?page=model-performance`, `?page=warehouse-explorer` and `?page=research-validation`. Refresh and browser history retain destinations; invalid identifiers safely fall back to Overview.

## Methods and evaluation

The Capstone includes naive/seasonal references, statistical methods, Random Forest, XGBoost and separate annual/supplementary methods including TimesFM 3.0 and ETS. Rolling, fixed-origin annual, recursive, category and external-retail experiments use different targets, cohorts and information sets. WAPE, MAE and RMSE must be interpreted within those boundaries. The 2016 period was reused and earlier folds informed selection.

Advanced methodology covers DirectRidge/RecursiveRidge, five horizons, numerical preprocessing, V3 reference strategies, separate R16 meta-models and V3/R19 paired block-inference families. Diagrams show selected methods; they are not empirical simulations. See [architecture, methods and disclosure](docs/RESEARCH_PLATFORM.md).

## Architecture and technology

```mermaid
flowchart LR
  N[Restricted research execution] -->|Reviewed transcription| A[Frozen public assets]
  A --> L[Integrity and contract checks]
  L --> C[Public-only parse cache]
  C --> R[13 public research routes]
  U[Shared research UI] --> R
```

The frontend uses pinned Next.js, React and TypeScript packages; see frontend/package-lock.json. The preserved companion uses Python, Streamlit, Plotly, pandas and NumPy. Phase 8 validates Python 3.12.10 on Windows and Python 3.11.18 in Linux. Repository constraints describe an intended pinned environment, not proof of the current Render environment. Research training/checkpoint dependencies remain outside the public runtime.

```text
frontend/                    Thirteen-page Next.js workspace, public exporter, tests and current QA docs
app.py                       Preserved Streamlit public-only dispatcher
navigation.py                13 routes, sidebar and validated direct links
research_ui.py               Workspace tokens, original icons, KPIs, charts, sortable tables and disclosure
assets/brand-mark.svg         Original warehouse / forecast vector logo and favicon
public_assets.py             Frozen hashes, public contracts and public-only cache
capstone_summary.py          Executive view and complete Capstone record
warehouse_reporting.py       Seven selectable analytical pages
final_research_reporting.py   Five Advanced Research method pages
public_reporting/            Three original payloads and frozen manifest
verify_public_stage.py       Explicit source and 15-file runtime inventories
run_dashboard.py             Local/preview/Render port launcher
deployment/                  Preserved gates, Linux constraints and smoke checks
tests/                       Gate, artifact, routing, UI and data-fingerprint regressions
reports/                     Release history and current refinement evidence
```

Original analytical modules remain in source for provenance and separately governed research. They are not imported by the active public entry point or copied into the 15-file production stage. The previous unreachable dispatcher tail was removed; its research implementations remain preserved in their original modules and Git history.

## Local installation and validation

Use Python 3.12.10 and activate your virtual environment before installing:

```console
python -m venv .venv
python -m pip install -r requirements.txt -c deployment/linux-constraints.txt
python -m pip check
python run_dashboard.py local
```

Local mode binds `127.0.0.1:8507`. Preview uses loopback and optional `PORT`; Render mode requires a valid assigned PORT and binds `0.0.0.0`.

```console
python -m unittest discover -s tests -v
python verify_public_stage.py
python verify_public_stage.py --stage .render-preview
python .render-preview/run_dashboard.py local
```

The stage destination must be new. Known virtual-environment/cache/preview directories are excluded; unknown ordinary source entries and linked entries fail. Production copies 15 explicit files, including all four exact public JSON assets. No private inputs, old analytical readers, tests, documentation or screenshot enters that runtime.

For a Docker-capable environment:

```console
python deployment/prepare_linux_context.py ../warehouse-iq-linux-context
docker build -t warehouse-iq-research ../warehouse-iq-linux-context
docker run --rm -e PORT=18721 warehouse-iq-research python linux_smoke.py --runtime /opt/warehouse-iq
```

The report distinguishes the emulated Linux validation actually executed from an unexecuted Docker build or hosted release.

## Disclosure, reproducibility and deployment

The light workspace and dark navigation rail use local system fonts and original vector icons. Full dark appearance is not implemented; no custom theme toggle is provided.

The app reproduces approved reporting views; it does not reproduce the entire research by retraining. Raw records, dated targets/predictions/intervals, private notebooks, original exports, SHAP magnitudes and restricted advanced empirical outputs are excluded. Evidence tables support local row ordering without export. The preserved Streamlit app enables no browser downloads or static-file serving. Next.js publishes only its allowlisted static frontend artifact and public presentation JSON. Existing independent CFS/service/commit approval requirements are unchanged.

The source scan is not a historical secret/distribution certification. Reachable repository history needs owner review before expanding distribution. Full research-environment/checkpoint reproduction, prospective operational validation and interval-width/threshold sensitivity remain limitations.

render.yaml is unchanged. Its declarations do not prove effective service settings. The authenticated Phase 7 assessment verified the deployed SHA at that time and confirmed the original unguarded Path.is_junction call on Python 3.11. Phase 8 fixes a separate non-runtime package-helper occurrence and validates compatibility locally. Actual frontend-host configuration, CDN/security headers and release rollback remain unverified; no fresh Phase 8 production inspection or deployment is claimed. See frontend/RENDER_READINESS_ASSESSMENT.md and frontend/HOSTING.md.

Do not merge or deploy this branch without review and approval. See the [Professional UI/UX 2.0 report](reports/professional_ui_v2_report.md) and [previous release/recovery record](reports/production_release_report.md).

Attribution: [Historical Product Demand / Felix Zhao](https://www.kaggle.com/datasets/felixzhao/productdemandforecasting), [M5](https://www.kaggle.com/competitions/m5-forecasting-accuracy), [Favorita](https://www.kaggle.com/competitions/store-sales-time-series-forecasting). Original project: Rutgers MITA Capstone; no dataset-owner endorsement is implied.
