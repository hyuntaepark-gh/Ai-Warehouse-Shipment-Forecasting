# Warehouse IQ Batch 2 migration review

> Accepted local Batch 2 baseline with documented limitations. This report records its scoped verification; current migration status is recorded in `BATCH3_REPORT.md`.

December 8, 2026. **Status: READY FOR VISUAL APPROVAL WITH LIMITATIONS.** Warehouse Explorer and Forecast Reliability are implemented locally on `enhancement/professional-ui-v2`. Batch 1 remains accepted and functional. Six destinations remain in Streamlit; no later batch has started.

## Delivered workspaces

Warehouse Explorer provides compact A/C/J/S selection, accuracy/variability modes, a chart-only naive baseline toggle, linked warehouse selection, exact-value tables, source definitions and local evidence drawers. Each warehouse/model comparison retains its original observed weeks. The 51-week total-demand network comparison remains a distinct destination; local WAPE values are never averaged into a network score. Switching to CV changes the scope and KPIs to the saved 2012–2016 weekly warehouse EDA population. It does not reuse 2016 accuracy counts as CV sample sizes.

The grouped comparison renders model names and exact values directly beside native keyboard-operable bars. On mobile, each model name/value appears above its bar, and the primary exact-value table keeps the original three WAPE scores visible without document-level horizontal scrolling. Per-warehouse week counts remain visible in the row label. Naive values stay in the supporting table when naive chart bars are hidden, matching the original Streamlit behavior. Clear selection, restore, reset and browser history work.

Forecast Reliability is a method-aware workspace with four visible evidence views: Prediction intervals, Category backtests, Feature sensitivity and Alert performance. Selecting a view updates its chart, KPIs, scope, interpretation, source and exact-value table together. Selection highlights evidence without changing the population. Supporting validation/failure-case statements remain expandable.

The empirical view shows a labeled 90% target reference for each warehouse, published 90.82% overall coverage, 188/207 outcomes and exact per-warehouse observation counts. A/C remain below target. A separate method drawer reports the narrower quantile-calibrated coverage of 83.09% and explicitly assigns no empirical denominator, target or warehouse breakdown to it. No dated interval, residual trace or prospective calibration claim is introduced.

The category view preserves the three annual model pairs and reported annual means; the ablation view preserves five feature-removal variants and their mean annual category-week WAPE; the alert view preserves original precision/recall and the four historical outcome counts. Context and aggregation remain specific to each view.

## Public contracts and parity

`DATA_CONTRACT.md` records every cleared input path and the exclusions. The deterministic Python exporter still reads only the four hash-pinned public resources. Presentation schema version 3 adds `batch2.explorer` and `batch2.reliability`; it does not change original public JSON resources, research calculations or Python APIs. Reload the matching local frontend build when reviewing a new presentation version.

All accepted five-page presentation sections remain identical to Batch 1, including the entire `batch1` object. A fixed canonical hash test checks the complete prior payload excluding only the presentation schema version. The original pilot-specific hash regression also remains intact.

| Existing source contract | Batch 2 parity |
|---|---|
| Warehouse accuracy | All twelve Naive/RF/XGBoost WAPE values and 52/52/51/52 observed weeks remain exact. Lowest-model labels select existing scores; no new aggregate error is produced. |
| Warehouse variability | Reuses the unchanged Batch 1 CV rows: A 0.304523, C 0.465548, J 0.241486, S 0.428601, with their separate EDA scope. |
| Empirical intervals | Target 90%, observed 90.82%, 188/207, warehouse coverage 78.85/86.54/100.00/98.08% and source observation counts remain exact. Warehouse covered numerators are not inferred. |
| Quantile method | The separate 83.09% coverage summary is retained. Its bounds, denominator, target and per-warehouse observations are not supplied or reconstructed. |
| Category annual comparisons | All six annual values, the reported means, chronology, scope and source are retained without pooling. |
| Feature sensitivity | All five variants and mean annual WAPE values remain exact; feature removal is not a causal claim or SHAP magnitude. |
| Alert outcomes | Python reproduces the original `alert_outcomes` arithmetic: captured 24, false alerts 178, missed 0, correct non-alerts 5; total 207. Precision remains 11.88% and recall 100%. |

The two Explorer chart contracts and four Reliability chart contracts are mapped to their original source tuples and units. The original 28 chart datasets remain reachable under the unchanged regression fixture. All original 51 table datasets and four public JSON resources remain intact. A fresh Streamlit capture of 52 current unique public table views exactly matches the accepted Batch 1 baseline; the current view count includes the existing additional public comparison view.

The presentation payload is 35,890 bytes, SHA-256 `c761a07ac291ad3ca1356979e921e18dc2675a38b84bd67f52cf7ffcd63e0d68`. Only approved summaries and authored validation statements are exported. No dated predictions, interval bounds, residual arrays, private scores, SHAP magnitudes or restricted advanced results enter JSON or bundles.

## Verification performed

| Check | Result |
|---|---|
| Original Python regression suite | 39 passed; original tests and fixtures unchanged |
| Frontend contract/privacy suite | 24 passed: all 17 retained plus 7 Batch 2 regressions |
| Existing pilot browser groups | 21 passed; authorized external-destination expectation updated to six |
| Existing focused pilot groups | 8 passed, including mobile model comparisons and all four research workstreams |
| Existing Batch 1 browser groups | 13 passed, including lineage, warehouse CV subsets and evidence states |
| New Batch 2 browser groups | 15 passed, including 45 nonempty subset/view/baseline combinations |
| Responsive scenarios | All seven default pages at 1440/1280/768/390px, plus every additional Explorer/Reliability analytical view; 44 scenarios in the Batch 2 geometry audit |
| TypeScript check | Passed |
| Optimized Next.js build | Passed, including pre-build deterministic export validation and post-build disclosure audit |
| Distributable audit | 23 output files; no private research files, source maps, credentials or workstation paths found |
| Practical text contrast | 509 sampled desktop/mobile text instances; minimum 4.73:1 after correcting new table-header/supporting-label colors |
| Streamlit evidence | Fresh 52-view table capture exactly matches baseline |

Browser verification covers model/warehouse/year score parity, observation counts, target-line placement, both Explorer modes, naive hidden/shown, chart/table linking, drawers, keyboard activation/focus trapping/Escape/focus restoration, view-specific KPIs, reset, share links, reload/back/forward, empty recovery, unknown URL normalization, HTTP failures/retry, inconsistent-count rejection and unexpected quantile-field rejection. No uncaught browser page errors, document overflow or clipped numeric values were found in the recorded scenarios.

This is practical accessibility validation, not formal certification. Native controls, semantic tables and focusable evidence-table regions remain available. No pointer-only chart action is required to access the exact evidence.

## Visual review materials

The Batch 2 gallery compares Warehouse Explorer and Forecast Reliability against the unchanged Streamlit baseline at all four requested widths. Matching viewport frames and new full-page captures are provided, along with active filters, baseline changes, CV mode, selected rows, method/evidence drawers, all reliability views, expanded validation, empty states and unavailable-data states on desktop/tablet/mobile.

The Streamlit before screenshots are reused from the matching verified prior capture. Original renderer/public-data byte preservation and the fresh table capture confirm their continuing source parity. The review package contains screenshots, the current report/data contract, a concise limitations list and a portable offline gallery; it excludes source code, dependencies, caches, raw research data and logs.

## Preservation and Git state

Only frontend source/presentation/documentation and explicit source-inventory registration in `verify_public_stage.py` changed. The Python research engine, Streamlit entry point/renderers, original tests/fixtures, public resources and deployment configuration are byte-identical to the pre-Batch snapshot. Pre-existing user changes remain intact.

The source inventory now contains 126 reviewed files, including 31 frontend source files. The existing Python runtime stage remains 15 files and excludes the frontend. No new dependencies or replacement backend were needed. Existing five-page component implementations and data were preserved; the shared navigation/provenance now accurately report seven local destinations and six Streamlit destinations.

Branch: `enhancement/professional-ui-v2`. HEAD: `badac73331ef4406ef22e51e9f4319633ecf15f2`. No files were staged, committed or pushed. No PR, merge, deployment, Render setting or production service change was performed.

## Limitations and review risks

- **Source-table reconciliation, P2:** The source reports seasonal-naive category annual mean 20.68%. The arithmetic mean of its three displayed annual scores is 20.6867%, which rounds to 20.69%. Original inputs remain unchanged, and the UI explicitly labels means as published rather than recalculated. The public summary does not reconcile the difference; source-owner clarification is needed before changing any reported value. This batch does not assume an underlying precision or rounding cause.
- **Separate quantile detail, P2:** Only aggregate coverage 83.09% is cleared here. Denominators, targets, warehouse breakdowns and bounds cannot be inferred from the empirical method. The method drawer makes this limitation explicit.
- **Local validation scope, P2:** Windows/Chromium and four viewport widths were tested. Linux frontend hosting, Safari/Firefox, physical devices and extended screen-reader testing remain unverified. Detailed source references can make evidence drawers long on mobile.
- **Production release gate, P1 before release:** Hosting headers/caching and the existing Render production revision/failure evidence remain unverified. A local static build is not a production GO. No deployment or production setting was touched.
- **Publication boundaries:** Dated demand/forecast/interval arrays, residuals and private research results remain excluded. Retrospective coverage and errors do not establish future calibration, prospective superiority, physical capacity or realized business impact.

No P0 blocker was found for local visual review. Scientific source values are preserved; the documented source-table mean difference remains a review limitation rather than a silent data correction.

## Recommendation and stop point

Approve Batch 2 for local migration after visual review of the two workflows, with the listed source and validation limitations acknowledged. The existing five pages remain functional and the two new pages satisfy the scoped public-data, interaction and responsive gates.

Stop for visual approval. Demand Outlook, Planning Insights and all four remaining Advanced Research detail pages remain in Streamlit. Batch 3, GitHub integration and production release each require separate authorization.
