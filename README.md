# Warehouse IQ

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Next.js](https://img.shields.io/badge/Next.js-000000?style=flat-square&logo=nextdotjs&logoColor=white)
![React](https://img.shields.io/badge/React-087EA4?style=flat-square&logo=react&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=flat-square&logo=plotly&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost-Machine%20Learning-FF8C00?style=flat-square)
![Time Series](https://img.shields.io/badge/Time%20Series-Forecasting-2563EB?style=flat-square)
![Supply Chain](https://img.shields.io/badge/Supply%20Chain-Analytics-15803D?style=flat-square)
![Business Analytics](https://img.shields.io/badge/Business-Analytics-0891B2?style=flat-square)
![Decision Intelligence](https://img.shields.io/badge/Decision-Intelligence-7C3AED?style=flat-square)
![Research](https://img.shields.io/badge/Applied-Research-B45309?style=flat-square)

**AI Warehouse Shipment Forecasting — Original Research Title**

**Supply Chain Forecasting & Decision Intelligence**

Rutgers University MITA Capstone & Advanced Research Platform

[![Live Demo](https://img.shields.io/badge/LIVE_DEMO-Streamlit-DC2626?style=for-the-badge&logo=streamlit&logoColor=white)](https://ai-warehouse-shipment-forecasting.onrender.com/)
[![Portfolio](https://img.shields.io/badge/PROFESSIONAL-PORTFOLIO-2563EB?style=for-the-badge)](https://hyuntaepark-gh.github.io/)

---

## Project Overview

Warehouse IQ is an end-to-end forecasting and decision intelligence platform designed to transform historical warehouse order-demand data into actionable operational insights.

The project combines time-series forecasting, machine learning, uncertainty estimation, operational risk analysis, and interactive data visualization within a unified research analytics workspace.

Originally developed as the AI Warehouse Shipment Forecasting Capstone project, Warehouse IQ extends the original research through an advanced retail forecasting methodology and a modern thirteen-page Next.js frontend.

The platform preserves the original Python research engine and Streamlit application while providing a structured foundation for analytical exploration, research validation, and forecast-driven decision support.

![Warehouse IQ Next.js Executive Workspace](docs/images/warehouse-iq-next-overview.jpg)

*Locally validated Next.js executive workspace. The existing hosted application remains the preserved Streamlit implementation. No Next.js production deployment is claimed.*

---

## Project at a Glance

| Dimension | Project Scope |
|---|---|
| Project Type | Graduate Capstone & Advanced Research |
| Primary Domain | Supply Chain and Warehouse Analytics |
| Source Data Records | 1,048,575 |
| Core Modeling Records | 1,036,643 |
| Warehouse Locations | 4 |
| Products | 2,160 |
| Product Categories | 33 |
| Core Modeling Period | 2012–2016 |
| Public Research Pages | 13 |
| Preserved Chart Datasets | 28 |
| Primary Technologies | Python, Next.js, React, TypeScript, Streamlit |
| Analytical Focus | Forecasting, Uncertainty, Risk, and Decision Intelligence |

---

## Key Results

### Historical Forecasting Performance

| Evaluation Metric | Result |
|---|---:|
| Naive Baseline WAPE | 19.00% |
| XGBoost WAPE | **12.48%** |
| Absolute Error Reduction | **6.52 Percentage Points** |
| Relative Error Reduction | **34.32%** |
| Matched Evaluation Period | 51 Weeks |

The XGBoost model demonstrated a 34.32% relative reduction in weighted absolute percentage error compared with the naive baseline across 51 matched rolling one-week total-demand forecasts in 2016.

This improvement represents historical forecasting performance under the documented evaluation conditions. It does not represent measured operational savings or guaranteed future forecasting performance.

### Additional Research Findings

| Finding | Evaluation Scope | Interpretation |
|---|---|---|
| XGBoost WAPE: 12.48% vs. Naive: 19.00% | Rolling one-week total-demand forecasting across 51 matched 2016 weeks | 6.52 percentage-point reduction in forecasting error |
| TimesFM 3.0 WAPE: 12.35% | Separate fixed-origin annual 2016 experiment across 52 weeks | Different origin information and evaluation cohort |
| M5 XGBoost WAPE: 4.57% | Separate retail sales replication across 10 stores and 520 store-weeks | Demonstrates workflow replication in a different domain |
| Empirical Interval Coverage: 90.82% | 188 of 207 warehouse-weeks against a 90% target | Overall coverage exceeds the target, while warehouses A and C fall below it |
| Warning Recall: 100% | 24 captured cases | All observed positive cases were captured within the evaluated sample |
| Warning Precision: 11.88% | 24 captured cases among 202 alerts | 178 false alerts limit automatic escalation |

The results represent separate analytical experiments with different targets, forecast origins, cohorts, and information sets.

They should not be interpreted as a single cross-experiment model leaderboard.

---

## Business Problem

Warehouse operations depend on the ability to anticipate future demand and allocate operational resources effectively.

Inaccurate forecasting can contribute to planning inefficiencies, demand-capacity mismatches, and unexpected operational pressure.

Traditional forecasting approaches may focus primarily on point prediction accuracy without adequately communicating uncertainty, warehouse-level differences, or the practical implications of warning signals.

Warehouse IQ addresses these challenges by connecting predictive analytics with operational decision-support methodology.

### Research Questions

- Which forecasting methods perform best under matched evaluation conditions?
- How does aggregated network demand forecasting differ from individual warehouse performance?
- How can forecast uncertainty be communicated to operational stakeholders?
- How can warning signals support proactive planning?
- What are the limitations of transferring forecasting methods across different datasets?
- How can research evidence be presented through reliable analytical applications?

Historical order demand is used as a proxy for shipment demand. The source data does not independently verify physical outbound shipments, staffing requirements, operational capacity, or realized cost savings.

---

## Business Objectives

The project is designed around five analytical objectives:

| Objective | Analytical Application |
|---|---|
| Demand Forecasting | Estimate future order-demand patterns |
| Performance Evaluation | Compare forecasting models against relevant baselines |
| Forecast Reliability | Evaluate uncertainty and interval coverage |
| Operational Risk Analysis | Identify potential demand-related warning signals |
| Decision Support | Translate analytical results into interpretable planning information |

The objective is not simply to achieve lower forecasting error but to evaluate how forecasts can contribute to informed operational planning.

---

## Data Sources

The research integrates multiple datasets with clearly separated analytical roles.

| Dataset | Research Role | Public Scope |
|---|---|---|
| Historical Product Demand | Primary Capstone dataset | 1,048,575 source records and 1,036,643 core modeling records |
| M5 Forecasting Accuracy | Separate retail replication and forecast horizon research | Selected Capstone replication scores and advanced methodology |
| Favorita Store Sales | Separate advanced retail extension | Methodology only; quantitative results are restricted |
| CFS Area | Independently governed contextual coverage | No CFS payload is loaded by the public study summaries |

### Primary Dataset Characteristics

- Four warehouses
- 2,160 products
- 33 product categories
- Historical signed order-demand observations
- Core modeling period covering 2012–2016

The external retail datasets support methodological investigation and replication. Their results do not independently validate physical warehouse shipment forecasting.

---

## Analytical Framework

The research workflow connects historical data preparation, forecasting, validation, uncertainty assessment, and decision-support reporting.

```mermaid
flowchart LR
    A[Historical Demand Data] --> B[Data Preparation]
    B --> C[Feature Engineering]
    C --> D[Forecasting Models]
    D --> E[Model Evaluation]
    E --> F[Uncertainty Assessment]
    F --> G[Operational Risk Analysis]
    G --> H[Decision Support]
    H --> I[Research Analytics Platform]
```

The workflow separates model development and evaluation from the public reporting application.

The public interface presents approved analytical outputs rather than retraining models or generating unsupported experimental results.

---

## Forecasting Methodology

### 1. Baseline and Statistical Models

Reference forecasting methods provide a foundation for evaluating whether more advanced models improve historical predictive performance.

Methods include:

- Naive forecasting
- Seasonal reference forecasting
- Statistical forecasting methods
- Exponential smoothing approaches

### 2. Machine Learning Models

Machine learning methods are evaluated to identify nonlinear demand relationships and improve forecast performance.

| Model | Research Application |
|---|---|
| Random Forest | Nonlinear demand forecasting |
| XGBoost | Gradient-boosted demand prediction |
| ETS | Statistical forecasting and supplementary evaluation |
| TimesFM 3.0 | Separate fixed-origin annual forecasting experiment |

### 3. Advanced Forecasting Research

The advanced research extension investigates additional forecasting methodologies and numerical behavior.

Research topics include:

- DirectRidge and RecursiveRidge forecasting
- Five forecast horizons
- Numerical stability and preprocessing
- V3 reference strategies
- Separate R16 meta-model research
- V3/R19 paired block-inference families

Advanced research pages explain authored methodologies without publishing restricted empirical outputs.

Detailed documentation is available in the [Research Platform Documentation](docs/RESEARCH_PLATFORM.md).

---

## Model Evaluation

Forecasting methods are evaluated using quantitative error metrics and experiment-specific validation designs.

| Metric | Purpose |
|---|---|
| WAPE | Aggregate weighted forecasting error |
| MAE | Average absolute forecasting deviation |
| RMSE | Evaluation of larger forecasting errors |
| Interval Coverage | Reliability of uncertainty estimates |
| Recall | Proportion of observed positive warning cases captured |
| Precision | Proportion of issued alerts corresponding to observed positive cases |

Evaluation designs include:

- Rolling one-week forecasting
- Fixed-origin annual forecasting
- Recursive forecasting experiments
- Product category-level evaluation
- Warehouse-level evaluation
- Aggregated network demand evaluation
- External retail forecasting replication

The original category means, unfavorable 2015 comparison, recursive errors, and separate quantile coverage remain available within the preserved research record.

The 2016 evaluation period was reused, and earlier folds informed model selection. Consequently, the results should not be interpreted as fully independent prospective validation.

---

## Forecast Reliability and Uncertainty

Operational planning requires an understanding of both predicted demand and uncertainty surrounding those predictions.

The research evaluates empirical prediction interval coverage against a 90% target.

| Reliability Metric | Result |
|---|---:|
| Target Coverage | 90.00% |
| Empirical Coverage | 90.82% |
| Covered Warehouse-Weeks | 188 |
| Evaluated Warehouse-Weeks | 207 |

Although overall empirical coverage exceeded the target, warehouses A and C individually fell below the intended coverage level.

Interval containment should not be interpreted as point forecasting accuracy.

Interval-width sensitivity and additional prospective evaluation remain necessary to determine practical operational usefulness.

---

## Operational Risk and Warning Analysis

The platform evaluates demand-related warning signals as a potential decision-support mechanism.

| Warning Metric | Result |
|---|---:|
| Recall | 100.00% |
| Precision | 11.88% |
| Captured Positive Cases | 24 |
| Total Alerts | 202 |
| False Alerts | 178 |

The documented warning configuration captured all observed positive cases within the evaluated sample.

However, its low precision demonstrates an important operational trade-off between detecting potential risks and generating excessive alerts.

These results support further threshold sensitivity analysis and human review rather than automatic operational escalation.

---

## System Architecture

The platform separates governed research execution from its public analytical presentation layer.

```mermaid
flowchart LR
    N[Restricted Research Execution] -->|Reviewed Transcription| A[Frozen Public Assets]
    A --> L[Integrity and Contract Checks]
    L --> C[Public-Only Parse Cache]
    C --> R[13 Public Research Routes]
    U[Shared Research UI] --> R
```

### Architectural Layers

| Layer | Responsibility |
|---|---|
| Research Layer | Forecasting experiments and analytical methodology |
| Data Layer | Approved public reporting artifacts |
| Validation Layer | Integrity, schema, and contract verification |
| Reporting Layer | Analytical metrics, figures, and research evidence |
| Application Layer | Interactive research workspace |
| Deployment Layer | Runtime staging, compatibility checks, and release gates |

### Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python, TypeScript |
| Frontend | Next.js, React |
| Analytical Application | Streamlit |
| Data Processing | pandas, NumPy |
| Machine Learning | XGBoost, Random Forest |
| Forecasting | Statistical Methods, ETS, TimesFM 3.0 |
| Visualization | Plotly |
| Deployment | Render, Docker-oriented staging |
| Validation | Python unittest, Public Artifact Integrity Checks |

The Next.js frontend uses pinned Next.js, React, and TypeScript dependencies.

See `frontend/package-lock.json` for the documented frontend dependency configuration.

Research training and checkpoint dependencies remain outside the public application runtime.

---

## Research Analytics Platform

Warehouse IQ organizes the research into thirteen dedicated analytical pages.

### Capstone Research

| Page | Analytical Purpose |
|---|---|
| Capstone Overview | Executive research summary and complete research record |
| Demand Trends | Historical demand patterns and trends |
| Warehouse Explorer | Warehouse-level comparative analysis |
| Model Performance | Forecasting benchmark evaluation |
| Demand Outlook | Forecast-oriented analytical presentation |
| Planning Insights | Operational interpretation and decision support |
| Forecast Reliability | Uncertainty and interval coverage |
| Data Foundation | Dataset scope and analytical foundations |

### Advanced Research

| Page | Research Purpose |
|---|---|
| Research Overview | Advanced research objectives and scope |
| Forecast Horizons | Multi-horizon forecasting methodology |
| Numerical Stability | Numerical preprocessing and methodological stability |
| Model Strategies | Alternative modeling strategies |
| Research Validation | Research evaluation design and methodological boundaries |

Each analytical page prioritizes a focused primary view while providing access to supporting tables, charts, and methodological details.

The Capstone Overview includes the **Complete Research Record**, preserving the original research result panels and methodological evidence.

All 28 original chart datasets remain reachable.

Application controls do not retrain models or generate missing demand traces.

---

## Application Features

- Executive research dashboard
- Historical demand visualization
- Warehouse-level analytical comparison
- Model performance benchmarking
- Forecast uncertainty visualization
- Operational warning analysis
- Interactive analytical controls
- Expandable research evidence
- Sortable analytical tables
- Research methodology documentation
- Public-data integrity validation
- Direct-link navigation

The preserved Streamlit application supports validated native query parameters, including:

- `?page=model-performance`
- `?page=warehouse-explorer`
- `?page=research-validation`

Page refresh and browser history retain valid destinations. Invalid identifiers safely fall back to the Overview page.

The interface uses a light analytical workspace, a dark navigation rail, local system fonts, and original vector icons.

A complete dark appearance and custom theme toggle are not currently implemented.

---

## Business Value

Warehouse IQ demonstrates how forecasting research can be connected to interpretable operational analytics.

| Business Application | Potential Value |
|---|---|
| Warehouse Planning | Anticipate future order-demand patterns |
| Resource Allocation | Inform resource planning through projected demand |
| Operational Monitoring | Identify potential demand-related warning conditions |
| Forecast Evaluation | Compare alternative forecasting methods |
| Risk Management | Communicate uncertainty and analytical limitations |
| Management Reporting | Present structured research findings to stakeholders |
| Supply Chain Analytics | Support evidence-based operational analysis |

The project demonstrates the analytical foundations of forecast-driven decision support.

Potential applications do not represent measured organizational outcomes, independently validated staffing recommendations, or realized operational savings.

---

## Engineering Highlights

Beyond forecasting accuracy, the project emphasizes reliable analytical application development.

Key engineering contributions include:

- Separation of restricted research execution and public reporting
- Public artifact integrity and contract validation
- Frozen reporting datasets and manifests
- Modular application architecture
- Validated direct-link routing
- Preserved Streamlit implementation
- Thirteen-page Next.js frontend migration
- Explicit runtime staging inventories
- Compatibility and regression testing
- Controlled release and rollback procedures
- Documented research and deployment boundaries

This design connects data science research with analytics engineering and decision-oriented application development.

---

## Repository Structure

```text
frontend/
    Thirteen-page Next.js workspace,
    public exporter, tests, and current QA documentation

app.py
    Preserved Streamlit public-only dispatcher

navigation.py
    Thirteen routes, sidebar, and validated direct links

research_ui.py
    Workspace tokens, original icons, KPIs,
    charts, sortable tables, and disclosure

assets/brand-mark.svg
    Original warehouse and forecast logo and favicon

public_assets.py
    Frozen hashes, public contracts, and public-only cache

capstone_summary.py
    Executive overview and complete Capstone research record

warehouse_reporting.py
    Seven selectable analytical pages

final_research_reporting.py
    Five Advanced Research methodology pages

public_reporting/
    Three original payloads and frozen manifest

verify_public_stage.py
    Explicit source and 15-file runtime inventories

run_dashboard.py
    Local, preview, and Render port launcher

deployment/
    Preserved release gates, Linux constraints,
    and deployment smoke checks

tests/
    Gate, artifact, routing, UI,
    and data-fingerprint regression tests

reports/
    Release history and current refinement evidence
```

Original analytical modules remain in the source tree for research provenance and separately governed execution.

These modules are not imported by the active public entry point or included in the 15-file production stage.

Previous unreachable dispatcher implementations remain preserved through the original modules and Git history.

---

## Local Installation

### Requirements

- Python 3.12.10 recommended
- Python virtual environment
- Dependencies defined in `requirements.txt`
- Linux dependency constraints where applicable

Phase 8 documents compatibility validation using Python 3.12.10 on Windows and Python 3.11.18 in Linux.

These results do not independently establish the current hosted runtime configuration.

### 1. Clone the Repository

```bash
git clone https://github.com/hyuntaepark-gh/Ai-Warehouse-Shipment-Forecasting.git
cd Ai-Warehouse-Shipment-Forecasting
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment on macOS or Linux:

```bash
source .venv/bin/activate
```

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt -c deployment/linux-constraints.txt
python -m pip check
```

### 4. Run the Preserved Streamlit Application

```bash
python run_dashboard.py local
```

Local application address:

```text
http://127.0.0.1:8507
```

Local mode binds to `127.0.0.1:8507`.

Preview mode uses loopback and an optional `PORT`.

Render mode requires a valid assigned `PORT` and binds to `0.0.0.0`.

### 5. Next.js Frontend

The modern frontend is documented separately.

See:

- [Frontend Quick Start](frontend/README.md)
- [Frontend Architecture](frontend/ARCHITECTURE.md)
- [Feature Parity](frontend/PHASE8_FEATURE_PARITY.md)

The Next.js frontend remains locally validated and is not represented as an independently deployed production application.

---

## Testing and Validation

Execute the regression tests and public artifact verification:

```bash
python -m unittest discover -s tests -v
python verify_public_stage.py
```

Prepare and validate a public runtime preview:

```bash
python verify_public_stage.py --stage .render-preview
python .render-preview/run_dashboard.py local
```

The staging destination must be new.

Known virtual-environment, cache, and preview directories are excluded.

Unknown ordinary source entries and linked entries fail validation.

The production stage copies 15 explicitly approved files, including all four exact public JSON assets.

Private inputs, old analytical readers, test files, documentation, and screenshots are excluded from the preserved Streamlit production runtime.

---

## Docker-Oriented Runtime Validation

For a Docker-capable environment:

```bash
python deployment/prepare_linux_context.py ../warehouse-iq-linux-context
```

```bash
docker build -t warehouse-iq-research ../warehouse-iq-linux-context
```

```bash
docker run --rm -e PORT=18721 warehouse-iq-research python linux_smoke.py --runtime /opt/warehouse-iq
```

The documented research distinguishes emulated Linux validation actually executed from Docker builds and hosted releases that have not been independently verified.

---

## Project Status and Deployment

| Component | Documented Status |
|---|---|
| Original Research Engine | Preserved |
| Streamlit Application | Preserved; existing hosted service reference |
| Next.js Frontend | Locally Validated |
| Frontend Migration | Six Batches Accepted Locally |
| Phase 8 | Public Exhibits Restored and Local Compatibility Validated |
| Independent Production Cutover | NO-GO |
| Next.js Production Deployment | Not Claimed |
| Hosting and Release Verification | Pending |

All six frontend migration batches are accepted locally.

Phase 8 restores missing approved public exhibits and validates local compatibility.

Independent production cutover remains **NO-GO** pending actual hosting and release verification, together with remaining workflow and accessibility acceptance.

The authenticated Phase 7 Render assessment identified the original Python 3.11 runtime failure, including an unguarded `Path.is_junction` call.

Phase 8 fixes a separate non-runtime package-helper occurrence and validates compatibility locally.

The Phase 7 assessment represents a dated hosting snapshot rather than a fresh Phase 8 production inspection.

`render.yaml` remains unchanged. Its declarations do not prove effective hosting service settings.

Actual frontend hosting configuration, CDN and security headers, production rollback, and release verification remain outstanding.

No fresh Phase 8 production inspection or deployment is claimed.

---

## Reproducibility and Data Governance

The public application reproduces approved research reporting views rather than the entire model-training environment.

The public runtime excludes:

- Raw research records
- Dated target and prediction traces
- Restricted prediction interval records
- Private research notebooks
- Original private data exports
- SHAP magnitudes
- Restricted advanced empirical outputs
- Separately governed CFS payloads

Original public JSON and manifest bytes remain frozen.

The preserved Streamlit application does not enable browser downloads or static-file serving.

Next.js publishes only its allowlisted static frontend artifact and approved public presentation JSON.

Existing independent CFS, service, and commit approval requirements remain unchanged.

A source scan does not constitute a historical secret or distribution certification. Reachable repository history requires owner review before expanding distribution.

---

## Research Limitations

The project maintains explicit boundaries between demonstrated analytical capability and independently validated operational performance.

### Data Limitations

- Historical order demand is a proxy for shipment demand.
- Physical outbound shipment activity is not independently verified.
- Actual staffing, capacity, and operational costs are unavailable.
- External retail datasets represent separate analytical domains.

### Evaluation Limitations

- Different forecasting experiments use different targets, cohorts, and forecast origins.
- The 2016 evaluation period was reused.
- Earlier evaluation folds informed model selection.
- Forecast interval coverage varies across warehouses.
- Low warning precision limits automated escalation.
- Additional interval-width and warning-threshold sensitivity analysis remains necessary.

### Reproducibility Limitations

- The public application does not reproduce the complete research training environment.
- Restricted datasets, model checkpoints, and empirical outputs remain outside the public runtime.
- Full research-environment reproduction requires separately governed materials.

### Deployment Limitations

- Next.js production deployment has not been established.
- Current hosting configuration has not been independently reverified during Phase 8.
- Production release, security headers, rollback, and remaining accessibility acceptance require separate validation.

The project should not be interpreted as a fully deployed enterprise warehouse management system or as independent proof of realized operational benefits.

---

## Future Research and Development

Potential future extensions include:

- Prospective forecasting validation
- Independent holdout evaluation
- Warehouse-level interval calibration
- Warning threshold sensitivity analysis
- Operational cost and capacity integration
- More comprehensive forecast reliability assessment
- Independent frontend hosting validation
- Accessibility and workflow refinement
- Controlled production deployment and rollback validation

Future extensions remain subject to research-data governance and release approval requirements.

---

## Documentation

### Application and Architecture

- [Frontend Quick Start](frontend/README.md)
- [Frontend Architecture](frontend/ARCHITECTURE.md)
- [Research Platform Documentation](docs/RESEARCH_PLATFORM.md)
- [Professional UI/UX 2.0 Report](reports/professional_ui_v2_report.md)

### Validation and Integration

- [Phase 8 Readiness Report](frontend/PHASE8_REPORT.md)
- [Feature Parity Report](frontend/PHASE8_FEATURE_PARITY.md)
- [GitHub Integration Scope](frontend/GITHUB_INTEGRATION.md)

### Deployment and Release

- [Hosting and Rollback Gate](frontend/HOSTING.md)
- [Render Readiness Assessment](frontend/RENDER_READINESS_ASSESSMENT.md)
- [Previous Release and Recovery Record](reports/production_release_report.md)

Do not merge or deploy an unapproved release branch without reviewing the documented validation, hosting, and rollback requirements.

---

## Skills Demonstrated

| Competency | Project Application |
|---|---|
| Business Analytics | Operational planning and analytical interpretation |
| Data Analytics | Historical demand exploration and performance analysis |
| Analytics Engineering | Governed reporting artifacts and validation |
| Machine Learning | Comparative predictive modeling |
| Time-Series Forecasting | Rolling, annual, and multi-horizon evaluation |
| Statistical Analysis | Forecast uncertainty and reliability assessment |
| Decision Intelligence | Risk-oriented analytical interpretation |
| Data Visualization | Interactive research dashboards |
| Application Development | Next.js, React, TypeScript, and Streamlit |
| Software Testing | Regression and integrity validation |
| Cloud Deployment | Runtime preparation and controlled release engineering |
| Applied Research | Transparent methodology and research documentation |

---

## Data Attribution

- [Historical Product Demand — Felix Zhao / Kaggle](https://www.kaggle.com/datasets/felixzhao/productdemandforecasting)
- [M5 Forecasting Accuracy](https://www.kaggle.com/competitions/m5-forecasting-accuracy)
- [Corporación Favorita Grocery Sales Forecasting](https://www.kaggle.com/competitions/store-sales-time-series-forecasting)

Original project developed as part of the Rutgers University Master of Science in Information Technology and Analytics Capstone.

No dataset-owner endorsement is implied.
