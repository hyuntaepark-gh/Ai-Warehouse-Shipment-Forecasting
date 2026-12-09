# Warehouse IQ Batch 1 migration review

> Accepted local Batch 1 baseline. This report records its scoped verification; current migration status is recorded in `BATCH3_REPORT.md`.

December 8, 2026. **Recommendation: ACCEPT Batch 1 for local product review.** Data Foundation and Demand Trends are implemented in the existing Next.js workspace. Acceptance does not authorize another migration batch, GitHub publication or production release.

## Implemented scope

Five destinations now run locally in Next.js: the original three pilot pages plus Data Foundation and Demand Trends. The other eight destinations still open the existing Streamlit application. Page identifiers remain stable, and the approved shell, Warehouse IQ branding, command search, navigation, provenance and mobile behavior are retained.

Data Foundation is an interactive lineage workspace. Six selectable stages distinguish original order records, usable-date preparation, complete modeling years, weekly aggregation, origin-available model inputs and reviewed public reporting. The detail area explains the selected stage, its source and transformation boundary. Only the three published record populations have counts; aggregate series and reporting objects receive no invented row count. Selection is keyboard-operable, shareable and restored by URL reload/history.

The page preserves original record counts, overlapping data-quality flags, population-specific negative counts, retention/exclusion decisions, prepared field roles, full field definitions, dataset roles and feature-group descriptions. Population bars and the expandable raw-quality comparison provide readable exact-value alternatives. CFS Area Record Coverage remains unavailable and explains the original independent approval/integrity requirements.

Demand Trends provides compact warehouse controls for A/C/J/S, linked chart/table selection, exact six-decimal CV, contextual interpretation, clear/reset/restore and shareable filter state. Empty selection shows no comparison and no substitute zero. All fifteen nonempty subsets were checked. Warehouse selection changes existing CV rows only; the total-demand training diagnostics stay fixed. Methodology and unavailable traces remain secondary disclosures.

## Data contracts and research integrity

`DATA_CONTRACT.md` records exact source paths and all new fields. Python still validates the four frozen public resources before emitting allowlisted presentation fields. The original public JSON resources are unchanged; no private research directory is read. Explicit authored lineage/field definitions reproduce the existing cleared renderer meanings. The six-stage view organizes documented transformations and is labeled as study lineage rather than pipeline execution.

The local static presentation artifact is schema version 2, adding `batch1.foundation` and `batch1.trends`. Its size is 29,668 bytes and SHA-256 is `2e15c5fcdf3432664f52391a08b26e8b620c5a5510ca63d75bd4cbcd34494a82`. This version change does not change Python APIs or the four original public resources. Overview, experiments, advanced methodology and provenance content remain identical to the approved pilot, verified by a fixed canonical hash test. Existing clients of this local static frontend should reload the matching versioned build; no production frontend API has been changed.

Record populations remain 1,048,575 original, 1,037,336 usable-date and 1,036,643 complete-year rows. Missing dates are 11,239 raw rows. Repeated rows, zeros and signed quantities were retained under the original decisions. Negative counts of 10,469 raw and 5,899 dated rows remain separate. Quality flags overlap and are never added or shown as sequential row losses.

Warehouse CV remains A 0.304523, C 0.465548, J 0.241486 and S 0.428601. Its population remains the 2012–2016 weekly warehouse EDA population, distinct from lag-model rows. STL strength 0.602 and Lag-52 correlation 0.523316 describe the 208-week pre-2016 training series; the separate test chronology has 52 weeks. No dated series, growth estimate, category/date filter, CFS value or new forecast result is introduced.

All 28 original chart datasets remain reachable under the unchanged regression fixture. All 51 original table datasets remain preserved. A fresh Streamlit evidence capture contains 52 current unique public table views and exactly matches the pre-Batch baseline, including all current supporting view content. The current count includes one additional public view beyond the original 51 datasets. The four public JSON fingerprints match their frozen pins.

## Verification results

| Check | Actual result |
|---|---|
| Original Python regression suite | 39 passed; original test files/fixtures unchanged |
| Frontend contract/privacy suite | 17 passed: original 12 retained plus 5 Batch 1 regressions |
| Existing pilot browser checks | 21 groups passed, with only the authorized external-destination count updated from ten to eight |
| Focused pilot refinement checks | 8 groups passed again, including mobile comparison values and all four workstreams |
| New Batch 1 browser checks | 13 groups passed, including all fifteen nonempty warehouse subsets |
| Five-page responsive review | All five pages checked at 1440, 1280, 768 and 390px; no document overflow or clipped numerical values found |
| TypeScript check | Passed |
| Optimized Next.js static build | Passed, including deterministic export check and distributable disclosure audit |
| Static output audit | 23 files; no private research files, source maps, credential literals or workstation paths found |
| Supporting evidence | Fresh 52-view Streamlit capture exactly matches baseline |
| Sampled text contrast | 152 samples at desktop/mobile; minimum 4.99:1 after correcting the selected lineage-number contrast |

Browser coverage includes stage selection and source populations, keyboard activation/focus, reset, selected chart/table feedback, filter links, reload/back/forward, expanded definitions/quality evidence, empty recovery, unknown URL normalization, HTTP failure/retry and malformed-contract rejection. Both new pages have unavailable-state screenshots. Public table regions can receive keyboard focus and scroll when a complete multi-column evidence table is wider than the mobile viewport. Practical accessibility checks do not establish formal certification.

The before-and-after gallery compares the two new pages against matching unchanged Streamlit baseline screenshots at all four requested widths. The baseline screenshots are reused from the prior verified Streamlit visual capture; renderer/public-data byte preservation and the fresh table capture establish their continuing source parity. Updated viewport and full-page screenshots, active filters, selected stages/warehouses, expanded evidence, empty selections and unavailable evidence are provided locally.

## Preservation and changed scope

Only frontend source/data/documentation and the explicit frontend source registration in `verify_public_stage.py` changed in this batch. Original Python engine, Streamlit entry point/renderers, tests, chart fixtures, public reporting resources and deployment configuration are byte-identical to the pre-Batch snapshot. Pre-existing user changes remain intact.

The reviewed source inventory is 122 files, including 27 frontend source files. The Python runtime stage remains 15 files and does not include frontend assets or packages. Unknown source files still fail closed. No package/dependency addition or replacement Python service was required.

The branch remains `enhancement/professional-ui-v2`; HEAD remains `badac73331ef4406ef22e51e9f4319633ecf15f2`. Nothing was staged, committed, pushed, merged or deployed. No PR, Render setting or production service was changed.

## Known limitations and remaining blockers

- CFS quantitative coverage/heatmap lacks its approved package and remains unavailable. Activation requires the exact cleared asset, publication approval and integrity requirements.
- Dated demand curves, growth indicators and unsupported product/date filters remain absent because the available public scalar summaries do not support them.
- This is a local Windows/Chromium static-build review. Linux frontend hosting, Safari/Firefox, physical devices, extended assistive-technology testing and production headers/caching were not verified here.
- Existing Render production revision and original failure evidence remain outside Batch 1 and unresolved by this work. A local build is not a deployment GO.
- Detailed mobile quality/definition/dataset tables intentionally preserve full evidence columns and may scroll horizontally within focusable regions. Primary KPIs, lineage controls, CV chart and CV table require no horizontal document scrolling.
- The diagram is authored retrospective lineage, not observed pipeline telemetry. No current execution/health indicators are implied.

## Acceptance and next review

Accept Batch 1 as the local migration of Data Foundation and Demand Trends, subject to owner review of the gallery and interactive app. Both pages meet the scoped data, functional and design gates without expanding scientific claims or exposing restricted outputs.

`MIGRATION_ROADMAP.md` now records Batch 1 as implemented with review pending. Stop here. Warehouse Explorer and Forecast Reliability remain the proposed second batch and require a separate authorization after this review; the other six remaining pages are also untouched. Production readiness, GitHub integration and deployment remain separate decisions.
