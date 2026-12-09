# Warehouse IQ — Enterprise Research Analytics Workspace

A thirteen-page Next.js / React / TypeScript workspace over preserved Python forecasting research. Warehouse IQ is the product identity; AI Warehouse Shipment Forecasting is the original research title.

**Status:** local Phase 8 remediation and verification; independent production cutover remains **NO-GO**. No Next.js production deployment is claimed. Read [Phase 8 report](PHASE8_REPORT.md), [updated feature parity](PHASE8_FEATURE_PARITY.md), [architecture](ARCHITECTURE.md) and [hosting gate](HOSTING.md).

## Portfolio preview

![Warehouse IQ executive workspace](../docs/images/warehouse-iq-next-overview.jpg)

[Mobile Model Performance screenshot](../docs/images/warehouse-iq-next-mobile-models.jpg) · [GitHub integration scope](GITHUB_INTEGRATION.md). Screenshots contain only approved public evidence; they are local validation, not a production deployment.

## Run locally

From repository root, using compatible Node and Python:

    npm ci --prefix frontend
    python frontend/export_public_data.py --check
    npm --prefix frontend run typecheck
    npm --prefix frontend run build
    npm --prefix frontend run serve

Open http://127.0.0.1:18600. The serve command is a development HTTP server, without production security headers. For development use npm --prefix frontend run dev instead. The default Streamlit companion is local; public release builds must set NEXT_PUBLIC_STREAMLIT_URL before building.

## Workspaces

Capstone Overview, Model Performance, Research Overview, Data Foundation, Demand Trends, Warehouse Explorer, Forecast Reliability, Demand Outlook, Planning Insights, Forecast Horizons, Numerical Stability, Model Strategies and Research Validation.

All destinations use validated ?page= identifiers. Model Performance now includes the original earlier annual-origin chart and separate yearly/pooled tables. Research Overview includes its exact original supporting tables. Forecast Reliability includes the original ablation Change (pp) column.

Public evidence parity does not imply identical Plotly/Streamlit interaction controls. See the per-exhibit matrix and remaining workflow acceptance limits.

## Data and scientific boundaries

Four frozen source JSON resources are authoritative. The schema-8 presentation is deterministic and explicitly allowlisted. Existing schema-7 sections are unchanged; only approved public supporting evidence is added. Methodology pages expose no restricted numerical results, rankings or significance claims. Different experimental populations remain separate. The unresolved published 20.68% issue is preserved.

See [data contract](DATA_CONTRACT.md). The original Python engine and Streamlit application remain intact; frontend changes do not grant permission to publish private data.

## Verification

    python -m unittest discover -s tests -v
    python -m unittest discover -s frontend/tests -v
    npm --prefix frontend run typecheck
    npm --prefix frontend run build

The build checks deterministic public data and audits the distributable output. Use the Phase 8 report for executed browser, Linux, security and accessibility evidence and unavailable checks. No formal accessibility certification is claimed.

## Review history

[Pilot](PILOT_REVIEW.md), [migration roadmap](MIGRATION_ROADMAP.md), [Batch 1](BATCH1_REPORT.md), [Batch 2](BATCH2_REPORT.md), [Batch 3](BATCH3_REPORT.md), [Batch 4](BATCH4_REPORT.md), [Batch 5](BATCH5_REPORT.md), [Batch 6](BATCH6_REPORT.md), and [Phase 7 baseline](INTEGRATED_QA_REPORT.md) are historical review records. Their earlier route counts and approval restrictions describe their original stages.

## Source hygiene

Commit reviewed implementation, lockfile, tests and relevant documentation only after approval. Exclude node_modules, .next, out, tsbuildinfo, environment/credential files, private research inputs, raw authenticated logs and external QA screenshots/ZIPs/caches. No commit, push, PR, merge, deployment or Render change is authorized by these documents.
