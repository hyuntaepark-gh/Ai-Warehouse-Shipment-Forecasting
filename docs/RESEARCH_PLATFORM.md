# AI Warehouse Shipment Forecasting — architecture and evaluation

This guide describes the local UX refinement, not a new production deployment.

## Active and preserved code

`app.py` configures the public workspace, resolves one route and dispatches to exactly one public renderer. It no longer contains unreachable imports and calls after unconditional public `st.stop()` branches. No restricted loader was activated to remove that dead tail. Original analytical implementations, publication contracts and gate modules remain in source; the old entry point is available at base revision `69ee443` in Git history.

The public runtime contains 15 files. `verify_public_stage.py` has a separate explicit source inventory for tests, history and legacy implementations. It never recursively copies that source inventory into production. JSON bytes remain exact; Python/config text is normalized to LF. Unknown files and symlink/junction entries are rejected. Known virtual-environment/cache/preview directories are excluded. The one reviewed README screenshot is source-only.

## Frozen artifact boundary

`public_assets.py` accepts three approved filenames. It verifies current file and manifest bytes against frozen hashes, rejects duplicate/non-finite JSON and checks expected structures, experiment alignment and count arithmetic. Only verified public bytes enter the parse cache; returned data are independent copies. Missing/corrupt assets produce a safe availability code and no substitute values. Anticipated logs contain approved filenames/codes, not paths or source payloads.

Four public file pins are unchanged. Slides and both notebooks still match the historical source hashes. The current DOCX container differs from its source pin, although eight public category-table values still match. That observation does not authorize repinning the report or incorporating later findings. Frozen public reporting remains authoritative for this refinement.

## Experiment boundaries

| Setting | Target / cohort | Information set |
|---|---|---|
| Rolling | Total order demand; 51 matched 2016 weeks | Earlier observed outcomes may refresh lag inputs |
| Annual | Separate 52-week 2016 test | One end-2015 origin; no actual refresh |
| Recursive | Three eligible warehouses; 36 warehouse-weeks | 12 predicted steps feed later features |
| Category | Annual category backtests, 2014–2016 | Mean annual WAPE differs from pooled WAPE |
| M5 | Separate retail sales; 520 store-weeks | Last-52-week rolling holdout, not warehouse shipments |

WAPE is 100 × sum absolute error / sum absolute actual demand. MAE/RMSE use target units. Percentage-point reduction subtracts published percentage values; relative reduction divides the difference by baseline error. Both are derived comparisons, not savings. Category means retain source precision.

Coverage is 188/207 = 90.82% against a 90% target; A/C under-cover. Recall 100% accompanies precision 11.88% and 178 false alerts. Separate quantile coverage and unfavorable recursive evidence remain available. Earlier folds informed selection and the 2016 period was reused. No prospective generalization or realized business gain is claimed.

## Information hierarchy and execution

Default Overview renders one matched comparison instead of nine plots. Complete research record retains original landing panels, preparation, workflow, sources and limitations. Analytical selectors choose one section; only the selected branch serializes its charts. Expanders execute their contents, so they hold cheap tables, text and sources. The existing advanced factory still constructs a small four-figure bundle when requested; universally lazy execution is not claimed.

All 28 original chart data fingerprints remain reachable. Table presentation/text changed; numerical records come from unchanged public JSON. Methodology-only pages have no invented numerical KPIs. Direct URLs use a 13-slug query-parameter allowlist. Sidebar selection, links, refresh and back/forward were tested. Invalid/repeated identifiers safely resolve to Overview; query values never become filenames.

## Advanced Research and disclosure

Five pages expose authored methods, dataset/horizon controls, preprocessing configurations and separate V3/R16 and V3/R19 protocol descriptions. Selection updates diagrams, not scores. There are zero public quantitative performance charts or score metrics. Restriction does not mean an experiment is incomplete or unsuccessful. Formal notebook filenames and academic references are preserved.

No raw records, dated demand/forecast/interval arrays, residuals, SHAP magnitudes, private original figures or advanced empirical outputs enter the 15-file stage. Original independent CFS gates remain unchanged; these study summaries do not load a CFS payload. Current-tree scanning is not a certification of historical repository distribution rights.

## Deployment verification

`render.yaml`, dependencies and launcher behavior are unchanged; the launcher description uses the official project name. Their declarations must still be compared with the actual service. No Render setting, plan, production branch or automatic-deploy trigger was changed. The exact earlier production exception remains unavailable; a presumed Python/dependency cause is not reported as resolved.

About this research accepts only a validated supplied `RENDER_GIT_COMMIT` and public manifest fingerprint. Absent/invalid revisions are labeled local/unavailable. Arbitrary environment values, private paths, service IDs and credentials are not shown. Supplied metadata still needs confirmation against an actual Render deploy record.

The Docker context retains its digest-pinned official Python 3.12.10 slim Debian base and UID 10001. Local Linux verification recreates that filesystem in an isolated VM. A Docker daemon build and authenticated hosted staging are separate checks. Health, live WebSocket and rendered-page checks must all pass; health 200 alone missed the previous incident.

Before an approved release: inspect actual logs/settings, fix only a demonstrated mismatch, review this diff, rerun regression and Linux checks, record the previous successful deploy and exact candidate SHA, then perform separately authorized deployment and production acceptance. Do not reapply the old failed branch wholesale or weaken publication gates.

## Professional workspace identity

The active shell uses the full official project name, original `assets/brand-mark.svg` logo/favicon, and original CSS-masked line icons with no icon-font requests. The vector adds one reviewed runtime file. Source-only documentation and the single actual README image remain excluded from the runtime. Native sidebar, query links and controls remain functional. The polished light workspace is paired with a dark navigation rail; a complete dark theme is deferred.

Evidence tables use semantic HTML with explicit row-order selectors. Sorting preserves the original rows, places missing values last and never substitutes zeros. This retains keyboard-accessible scroll regions and avoids the automatic CSV export exposed by native interactive dataframes. Default order and chart datasets remain unchanged.
