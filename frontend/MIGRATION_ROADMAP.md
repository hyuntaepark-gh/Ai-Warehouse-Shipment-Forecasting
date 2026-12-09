# Warehouse IQ ten page migration roadmap

**Current status — December 9, 2026:** all six batches accepted locally; Phase 7 integrated QA completed. Phase 8 restores all missing approved public exhibits. See [Phase 8 report](PHASE8_REPORT.md) and [updated matrix](PHASE8_FEATURE_PARITY.md). Standalone production cutover remains NO-GO. The plan/status descriptions below are historical review records.

December 8, 2026. Batches 1–5 are accepted for local migration with documented limitations. Batch 6 (Model Strategies and Research Validation) is implemented locally and awaits visual review. All thirteen page destinations are now internal Next.js routes. Original supporting exhibits, Python research logic and Streamlit remain preserved. Integrated QA is the recommended next phase after approval; no GitHub or deployment action is authorized.

## Migration boundaries

Warehouse IQ is the product name. Page labels remain the existing thirteen navigation destinations. AI Warehouse Shipment Forecasting and Supply Chain Forecasting & Decision Intelligence remain original project title and subtitle in provenance metadata. Existing Streamlit branding is preserved until its separately approved retirement.

Keep Python authoritative for research calculations, public-artifact validation and deterministic presentation exports. Next.js owns navigation, selection, sorting, responsive layout and evidence presentation. Extend the exporter with explicit fields per page; do not expose the source JSON objects wholesale or add a generic private-data API. A new contract requires independent review even when its input comes from an existing public artifact.

All four frozen resources remain the source authority: `public_reporting/capstone_summary.json` (C), `warehouse_operations.json` (W), `final_research_methods.json` (R), and `manifest.json` (M). M supplies publication/version provenance; source fingerprints must remain exact. Contract names below are proposed presentation types, not implemented APIs. Existing route slugs and Python route names remain stable. No private publication status is inferred from a component being hidden.

## Recommended batches and priorities

| Batch | Pages in proposed order | Priority | Reason and review focus |
|---|---|---|---|
| 1 accepted locally | Data Foundation, Demand Trends | P1 | Establish population lineage and a simple warehouse filter before dependent analytics. Validate two count charts and CV comparison. |
| 2 accepted locally with limitations | Warehouse Explorer, Forecast Reliability | P1 | Add local comparison, uncertainty and sensitivity components while retaining separate network/warehouse populations. |
| 3 accepted locally with limitations | Demand Outlook, Planning Insights | P2 | Reuse established comparison/reliability components; scrutinize horizon semantics and hypothetical scenario language. |
| 4 accepted locally with limitations | Forecast Horizons | P2 | One methodology-only page; verify dataset/horizon design controls without numerical results. |
| 5 accepted locally with limitations | Numerical Stability | P2 | One methodology-only page; pin correction/ablation meanings and failed-row conditions. |
| 6 locally implemented, visual review pending | Model Strategies, Research Validation | P2 | Review each page independently within the batch because protocol eligibility and inference families differ. |

P1/P2 describe migration order, not production incident severity. Do not begin all batches together. Estimate a batch only after its contract and interaction matrix have been reviewed; source clearance may change the scope.

## Data Foundation

**Route and purpose:** `data-foundation` / Python `Data Foundation`. Explain how original records become a modeling population, distinguish overlapping data-quality checks, and trace weekly aggregation and past-only features. Workflow: dataset summary → complete methodology → source definitions and independent CFS integration status.

**Public sources and proposed contract:** `DataFoundationPresentation` allowlists C.dataset; C.methodology.population, preparation, fields, dataset_roles, features, workflow and references; W.cfs status/metric/restriction text only; M provenance. Preserve original records, dated observations and complete-year modeling rows as distinct populations. Quality check counts carry their original population and retention/exclusion decisions.

**Charts and tables:** Two existing numeric chart contracts: source/dated/modeling population bars, and flagged raw-record quality counts. Tables: summary field dictionary, dataset roles, population counts, complete preparation decisions/counts, complete original-field definitions and feature-group roles. Preserve both brief and full dictionary wording rather than silently merging their different roles. The authored lineage/process flow is a separate diagram.

**Interactions and reuse:** Summary/detail disclosure, accessible source drawer and complete-methodology navigation. Reuse Stat, Panel, DefinitionList, evidence states, source fingerprints and method-flow primitives. A general horizontal-count chart needs units and overlapping-count captions; do not display quality checks as a sequential-loss funnel.

**Disclosure and acceptance:** No raw records, identifiers or CFS payload. Keep CFS unavailable with its independent approval requirements; do not invent its heatmap. Compare every displayed count, row, feature role and reference exactly against the source. Check two chart tuples and both dictionary variants. Required cases: default/detail, missing contract, keyboard disclosure, 390px long labels. Priority P1, batch 1.

## Demand Trends

**Route and purpose:** `demand-trends` / Python `Historical Demand`. Examine seasonality diagnostics and relative weekly-demand variability. Workflow: select warehouses → compare saved CV → inspect evidence limits and seasonal context.

**Public sources and proposed contract:** `DemandTrendsPresentation` uses W.volatility.{warehouses,cv,population,reference}; W.seasonality.{stl_strength,lag52_autocorrelation,training_observations,test_observations,population,reference}; relevant C dataset/modeling-year context; M. Preserve dimensionless CV and training-diagnostic meaning. The complete modeling years and 208-week training series have distinct roles.

**Charts and tables:** One original CV horizontal chart, exact selected-warehouse CV table, and public availability/status table for weekly/monthly curves and order-demand interpretation. Saved scalar diagnostics are not dated series.

**Interactions and reuse:** Warehouse multiselect with all/one/subset/none, deterministic highest/lowest interpretation and source disclosure. Reuse comparison bars with exact values, accessible filter sheet, empty state, table, context panel and evidence drawer. An empty selection produces an empty view, never zero demand.

**Disclosure and acceptance:** Dated demand curves, growth metrics and unapproved category/time-range filtering remain unavailable. Compare all four CV values at original precision, selected-row order and seasonal scalar values to W. Verify chart/table synchronization, one-warehouse wording and empty selection. Preserve the shipment-proxy qualifier. Priority P1, batch 1.

## Warehouse Explorer

**Route and purpose:** `warehouse-explorer` / Python `Warehouse Analytics`. Compare matched local model errors and demand variability while keeping network performance separate. Workflow: choose warehouses → choose accuracy or variability → optionally show naive bars → inspect local rows.

**Public sources and proposed contract:** `WarehouseExplorerPresentation` uses C.advanced.warehouse.{warehouses,observations,Naive,Random Forest,XGBoost,scope,reference}; W.volatility; the existing network reference with its own cohort; M. Warehouse-week observation counts must not become a network-WAPE aggregation rule.

**Charts and tables:** Two original chart contracts: grouped warehouse/model WAPE and CV bars. Tables: selected warehouse observations and all original model scores; selected warehouse CV. Preserve the current behavior where the naive checkbox controls chart visibility while the exact evidence table retains the published naive scores.

**Interactions and reuse:** Warehouse multiselect, analysis selector, naive toggle active only for accuracy, linked exact evidence, and no-selection recovery. Reuse the shell, filters, table and evidence components. Add a reviewed grouped-bar adapter and warehouse color registry; the pilot single-series bars alone are insufficient.

**Disclosure and acceptance:** No dated demand, local forecasts, capacity or productivity claims. Test all warehouses, single warehouse, subset and empty set, both analyses and naive on/off. Chart series must map exact values to the same warehouse/model pair; observation totals use only selected source counts. Local interpretation must retain its full-comparison qualifier. Priority P1, batch 2.

## Forecast Reliability

**Route and purpose:** `forecast-reliability` / Python `Model Validation`. Review interval calibration, historical robustness, feature removal and alert selectivity before considering future use. Workflow: inspect interval evidence → switch supporting views → read failure/validation scope.

**Public sources and proposed contract:** `ForecastReliabilityPresentation` uses C.advanced.interval, alerts, ablation; C.category; corresponding scopes/references and W source/restriction context; M. Keep the empirical interval method separate from the narrower quantile-calibrated method. Alert outcomes follow the existing Python `alert_outcomes` calculation, without browser reconstruction of scientific summaries.

**Charts and tables:** Four original chart contracts: warehouse coverage with nominal target, category/year WAPE comparison, feature-removal WAPE and alert outcome counts. Exact tables: warehouse/overall interval observations and coverage, category-year scores, ablation variants, alert outcomes and validation-scope/failure-case descriptions.

**Interactions and reuse:** Four evidence views, source/method disclosure and navigation back to the executive comparison. Reuse interval/alert drawers, Stat, Panel, exact table and cohort components. Extend chart primitives for target reference lines and grouped category bars.

**Disclosure and acceptance:** No dated bounds, residuals, SHAP magnitudes, significance claims or prospective calibration guarantee. Test coverage numerators/denominators and target, every ablation/category tuple, alert counts and all four view transitions. Keep A/C below-target context, training calibration versus assessment dates, reused evaluation periods and the narrower method separate. Priority P1, batch 2.

## Demand Outlook

**Route and purpose:** `demand-outlook` / Python `Future Forecasting`. Explain rolling, annual and recursive origins and what the archived outlook supports. Workflow: choose protocol → inspect its own comparison and information rule → review archived status.

**Public sources and proposed contract:** `DemandOutlookPresentation` uses C.experiments entries rolling/annual/recursive with exact original models, WAPE, scope, protocol and reference; W.archive.{origin,start,end,horizon_weeks,status}; W.sources.archive; M. The original outlook rolling summary has four models, whereas the pilot detailed rolling table has nine: preserve the outlook exhibit instead of silently substituting the detailed roster.

**Charts and tables:** Three original protocol-specific WAPE comparisons and their exact score tables; one archive metadata table; authored origin/information flow. No time-series forecast chart is publicly available.

**Interactions and reuse:** Three-protocol selector, expandable origin explanation, archive status and deeper comparison link. Reuse comparison bars, cohort header, source drawer and method steps. Reuse the component, not an incompatible model roster or dataset.

**Disclosure and acceptance:** No current forecasts or saved private quantities/thresholds. Keep rolling 51 network weeks, annual 52 network weeks and recursive 36 warehouse-weeks separate; recursive excludes J. Compare each protocol roster/order/value to its original exhibit. Verify archive dates/status and no stale KPI/context after protocol changes. Priority P2, batch 3.

## Planning Insights

**Route and purpose:** `planning-insights` / Python `Operational Insights`. Translate historical alert and uncertainty evidence into cautious operational review. Workflow: risk detection → interval reliability → hypothetical scenario assumptions → monitoring priorities.

**Public sources and proposed contract:** `PlanningInsightsPresentation` uses C.advanced.alerts and interval; W.scenario_assumptions, W.sources.scenario and shared source context; M. Retain fixed saved forecasts and the exact demand multiplier, underforecast weight and overforecast weight in each authored scenario.

**Charts and tables:** Two original chart contracts, alert outcomes and interval coverage, reused from Forecast Reliability. Tables: alert outcomes, interval coverage/observations, all scenario assumptions and operational monitoring priorities. Scenario selection changes the displayed assumptions, not model outputs.

**Interactions and reuse:** Evidence selector, scenario selector, assumption explanations and source disclosure. Reuse reviewed interval/alert components, source tables and method-review steps. Disable or omit unsupported optimization/export actions.

**Disclosure and acceptance:** P90 is a historical training-demand threshold, not physical capacity. Do not infer staffing, currency, realized savings or recalculated forecasts. Test all three views and every saved scenario; compare exact weights/multipliers and alert/interval populations. Ensure selection does not mutate predictions or other pages. Priority P2, batch 3.

## Forecast Horizons

**Route and purpose:** `forecast-horizons` / Python `Forecast Horizons`. Explain direct versus recursive design under matched dataset, horizon and eligibility. Workflow: M5/Favorita → 1/4/12/26/52 weeks → compare origin information and evaluation masks → inspect methodology.

**Public sources and proposed contract:** `ForecastHorizonsMethod` allowlists R.datasets and R.pages[Forecast Horizons] objective, context, authored flow, interpretation, limitations, public cards/sources and tables with IDs `FR-HZ-METRICS` and `FR-HZ-SELECTION`. The dynamic selection rows reproduce `selected_rows` from `final_research_reporting.py` as reviewed design metadata, not research results.

**Charts and tables:** Zero public numerical chart contracts. Recreate the conceptual horizon timeline and direct/recursive design diagram. Migrate the error/sample-coverage definition table and selected-design table with their original source references.

**Interactions and reuse:** Dataset/horizon selectors and method disclosure, with context consistently reflected in diagram/table. Reuse Research Overview index, method panel, steps, evidence-status component and source drawer. Source selection is not measured performance filtering.

**Disclosure and acceptance:** Exclude R page withheld registers and all original quantitative curves, scores, counts and private output references. Preserve pooled WAPE versus mean-origin WAPE names, complete_all_origins rule and changing cross-horizon cohorts. Test all ten dataset/horizon combinations; no numerical score/curve may appear. Priority P2, batch 4.

## Numerical Stability

**Route and purpose:** `numerical-stability` / Python `Numerical Stability`. Distinguish a saved V1-to-V2 numerical correction from one-component ablation and account for failed rows. Workflow: dataset/horizon → saved preprocessing configuration → controlled-comparison conditions and limitations.

**Public sources and proposed contract:** `NumericalStabilityMethod` uses R.datasets and allowlisted R.pages[Numerical Stability] text/design fields, references and tables `FR-NS-COMPONENTS` (five saved configurations) and `FR-NS-CHECKS` (four conditions). Read configuration names from the reviewed table, not from filesystem discovery.

**Charts and tables:** Zero public numerical charts. Preserve both methodology tables and the authored correction/ablation and numerical-review diagrams. Failed-row handling is a design condition; actual failure counts remain restricted.

**Interactions and reuse:** Dataset, five horizons and saved configuration selector update the visible specification. Reuse method steps, selectors, limitation panel, source table and restricted-evidence state.

**Disclosure and acceptance:** No numerical deltas, success fractions, failed-row measurements or component-interaction causal claim. Compare five configuration definitions and four conditions exactly; exercise dataset × horizon × configuration selections and retain the matched complete-row requirement. V1/V2 differences cannot be presented as a general mechanism. Priority P2, batch 5.

## Model Strategies

**Route and purpose:** `model-strategies` / Python `Model Strategies`. Explain protocol-specific candidate families, development selection and complete-case evaluation. Workflow: dataset → V3 or R16 → candidate/eligibility design → source methodology.

**Public sources and proposed contract:** `ModelStrategiesMethod` allowlists R.datasets and R.pages[Model Strategies] public text/design, references, `FR-MS-FAMILIES` and `FR-MS-PROTOCOL`. Preserve `selected_rows` candidate membership exactly. V3 includes DirectPooledHGB and fixed DirectRidge/RecursiveRidge references; R16 includes MetaHardClassifier/MetaLossBlend and requires eligible development windows. The shared blends and horizon rules retain their definitions.

**Charts and tables:** Zero public numerical charts. Candidate-family methodology table and dynamically selected protocol table; authored selection/evaluation process diagram. No winner card or ranking chart.

**Interactions and reuse:** M5/Favorita context and V3/R16 switch; candidate and eligibility descriptions update together. Reuse method cards/steps, table, restriction state and provenance drawer.

**Disclosure and acceptance:** No V3/R16 pooled ranking, missing-score substitution, outer-evaluation leakage or disclosure of saved score files. Test all four dataset/protocol combinations and exact candidate sets, including exclusion of V3-only candidates from R16. Keep non-estimable candidates without a score. Priority P2, batch 6, with its own review gate.

## Research Validation

**Route and purpose:** `research-validation` / Python `Research Validation`. Distinguish exploratory paired inference, artifact integrity, replay, independent reproduction and prospective validation. Workflow: dataset → V3/R19 inference family → block length 2/4 → inspect inference safeguards and claim boundaries.

**Public sources and proposed contract:** `ResearchValidationMethod` uses R.datasets and R.pages[Research Validation] allowlisted text, sources, cards/design and tables `FR-RV-EVIDENCE` and `FR-RV-PROTOCOL`. Preserve the saved method-minus-comparator sign, matched disjoint-origin resampling unit and family definitions.

**Charts and tables:** Zero public numerical charts. Four-row evidence-claim table, seven-row inference/leakage safeguards table and authored evidence-claim/review diagrams. Actual intervals, effects and adjusted p-values remain absent.

**Interactions and reuse:** Dataset, inference-family and block-length controls update design text. Block length 2 retains Holm adjustment where estimable; block length 4 has no primary Holm p-value. Reuse specification panels, selectors, source table, restriction states and review steps.

**Disclosure and acceptance:** Never equate matching hashes with independent reproduction, or a selected inference design with significance. Exercise all eight dataset/family/block combinations; assert the block-specific multiplicity wording and absence of numerical inference results/downloads. Priority P2, batch 6, with a separate research-integrity review.

## Shared chart and table acceptance

The existing fixture `tests/fixtures/research_chart_baseline.json` records 28 original route/chart contracts. The six operational pages above account for 14 of those route-specific contracts; the four advanced pages contribute no public numerical charts. Authored diagrams are not numerical chart parity. The original Overview and Model Performance supporting exhibits stay available in Streamlit; their full migration is an explicit follow-up scope, not silently completed by the pilot or this ten-page plan.

Before each implementation, capture a page-specific manifest of chart tuples (series/model/warehouse/year/metric/value), table column/row identities, population labels and source references from the current cleared renderers. Compare normalized data against Python/public inputs, not screenshots or framework-specific Plotly serialization. Permit only reviewed label wrapping, ordering and rounding-for-display changes; raw underlying values must remain exact. Preserve the current all-platform gates: all 28 original chart contracts remain reachable in Streamlit, all 51 original table datasets remain intact, all four JSON hashes match, and current public table views retain their exact evidence rows.

A chart adapter is accepted only after exact-value, selected-series, axis unit, baseline/reference-line, keyboard alternative and responsive checks pass. Review grouped bars and multi-series annual/category charts separately before sharing their adapter. Do not add dense time-series charts for which only scalar public summaries exist. New interactive calculations require Python parity and publication review before implementation.

## Review gates for every small batch

1. **Contract gate:** approve per-page public fields, schema/version, source hashes, cohort/unit/source mapping, restricted exclusions and negative tests before UI work. Missing/changed data must fail closed. Include tables and source references even when their UI starts collapsed.
2. **Design gate:** review default, selected, empty, restricted and unavailable states at 1440/1280/768/390px; confirm all mobile destinations, values and controls are discoverable. Review one page before copying its patterns to its batch companion.
3. **Functional gate:** test every source-supported selector combination, reset, sorting/selection, URL reload/back/forward, cross-page state isolation, keyboard focus/escape/return and loading/retry. Provide a readable exact-value alternative for each numerical chart.
4. **Research-integrity gate:** compare normalized charts and table rows to the original cleared sources. Verify population boundaries, training/evaluation chronology, original limitations and public-only static output. A missing restriction or changed cohort blocks acceptance even when screenshots look correct.
5. **Batch acceptance:** all original Python tests, frontend contract tests, type checking/build/audit and targeted browser tests pass. Provide a per-page checklist, data manifests and before/after screenshots. Obtain explicit review before starting the next batch.
6. **Separate release gate:** only after authorized migration acceptance, validate Linux/hosting/security headers, links, deployed artifacts and rollback. Existing Render failure evidence and deployment readiness remain separate. GitHub changes, production cutover and deployment require explicit authorization.

## Preservation and rollback during migration

Keep the current feature history and the validated commit. Preserve all Python/Streamlit routes and deployment configuration. Add each page behind its explicitly approved frontend route and retain an existing-workspace link until parity is accepted. A failed batch can return that destination to Streamlit without deleting its research logic. No replacement production service, automatic deploy hook or private-data endpoint is part of this plan.

The current review evaluates Batch 6 using `BATCH6_REPORT.md`, its thirteen-page route inventory and screenshot gallery. All route destinations are migrated locally; supporting-exhibit scope and release gates remain separate.

## Batch 4 accepted locally

Forecast Horizons is the tenth local page. Batch 4 has been accepted locally with documented limitations. Its schema version 5 methodology remains unchanged. `BATCH4_REPORT.md` records that historical review.

## Batch 5 accepted locally

Numerical Stability is accepted with documented limitations; BATCH5_REPORT.md remains its historical QA record. Schema version 6 methodology and all 50 contexts remain unchanged.

## Batch 6 visual review stop

Model Strategies and Research Validation complete the thirteen internal route destinations. Schema version 7 adds only approved public methodology. Four strategy contexts and eight inference contexts retain the exact original tables, candidate membership, family/block rules and evidence boundaries. BATCH6_REPORT.md records current verification and limitations. Stop for visual approval. After approval, undertake final integrated QA covering all routes, source parity, cross-browser/assistive-technology behavior and production-equivalent frontend hosting. Release authorization, authenticated Render diagnosis and deployment remain separate gates.

## Phase 7 integrated QA status

Local integrated QA complete; standalone cutover **NO-GO** pending public parity gaps and actual hosting verification. See [final QA](INTEGRATED_QA_REPORT.md), [parity matrix](FEATURE_PARITY_MATRIX.md), and [authenticated Render assessment](RENDER_READINESS_ASSESSMENT.md). No production change performed.
