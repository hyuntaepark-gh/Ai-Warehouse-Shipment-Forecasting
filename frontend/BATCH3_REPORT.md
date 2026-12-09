# Warehouse IQ Batch 3 migration review

December 8, 2026. **Status: READY FOR VISUAL APPROVAL WITH DOCUMENTED LIMITATIONS.** Demand Outlook and Planning Insights are implemented locally on `enhancement/professional-ui-v2`. All seven accepted pages remain functional. Four Advanced Research detail pages remain in Streamlit and have not been migrated.

## Demand Outlook

The page provides three visible historical protocol controls, original-order WAPE comparisons, linked exact-value tables, source/cohort context, keyboard-accessible selection, evidence drawers and a clearly labeled archive register. Protocol changes update the horizon, observation unit/count, roster, scores, period and information rule together. They do not produce a cross-protocol ranking.

| Protocol | Horizon and population | Exact original exhibit order and WAPE |
|---|---|---|
| Rolling evaluation | 1 week; 51 matched network weeks | Naive 19.00%, SARIMA 13.05%, Random Forest 12.82%, XGBoost 12.48% |
| Fixed-origin annual | 52 weeks; 52 network weeks | Seasonal Naive 18.75%, ETS 12.87%, TimesFM 3.0 12.35% |
| Recursive diagnostic | 12 weeks; 36 warehouse-weeks; Warehouse J excluded | Seasonal Naive 70.62%, XGBoost 59.39% |

These are the original Demand Outlook exhibits, not the detailed Model Performance rosters. The deeper comparison link intentionally opens the existing detailed workspace, which retains nine rolling and eight annual models. Browser back returns to the original Outlook exhibit and state.

An authored information-flow explanation distinguishes weekly observed-history refresh, a fixed end-2015 annual origin, and prediction feedback in the recursive diagnostic. The complete original source protocol text remains visible. Rolling and annual network comparisons are never pooled with recursive warehouse-week evidence.

The archive retains origin 2016-12-25, the saved window 2017-01-01 to 2017-03-19, the 12-week horizon and original archived-status wording. It contains metadata only, stays fixed when protocol changes and does not supply dated forecast quantities, a current curve or validated 2017 accuracy. Expanded archive tables support keyboard horizontal scrolling on narrow screens.

## Planning Insights

The page presents historical alert performance, interval reliability, hypothetical saved assumptions and the original operational monitoring priorities. The historical alert-reference band explicitly remains fixed across all views: 100% recall, 11.88% precision, 178 false alerts, 24 captured of 24 high-demand cases, 202 triggered alerts and 207 warehouse-weeks.

Risk detection and interval reliability reuse `AlertOutcomeChart` and `EmpiricalCoverageChart`, extracted from the approved Forecast Reliability implementation into `components/reliability-evidence.tsx`. The existing Reliability page uses the same helpers. Original markup, source tuples, empirical target markers, selection and exact-value behavior are retained and covered by existing browser checks. Supporting Planning tables preserve original alert outcomes and empirical warehouse/overall coverage values.

| Saved scenario | Demand multiplier | Underforecast weight | Overforecast weight |
|---|---|---|---|
| Baseline | 1.0 | 2.0 | 1.0 |
| Demand +10% | 1.1 | 2.0 | 1.0 |
| Demand +20% | 1.2 | 2.0 | 1.0 |

The dropdown and accessible table selection change only the displayed saved assumptions and URL state. Historical KPIs and served analytical payload bytes remain unchanged for all three selections. Browser checks recorded no write requests. Reset scenario retains the assumptions view and restores Baseline; page reset returns to Risk detection. There is no simulation, arbitrary multiplier input, loss output, staffing recommendation or savings calculation.

P90 is consistently described as a historical warehouse-specific training-demand threshold, not verified physical warehouse capacity. Monitoring priorities preserve the existing Local accuracy, Uncertainty, Alert quality and Horizon evidence wording. Source/limitation drawers and deeper reliability links provide context without changing forecasts or exposure boundaries.

## Data contracts and preservation

Presentation schema version 4 adds `batch3.outlook` and `batch3.planning`. It remains a local static frontend artifact, not a change to Python APIs or the original public resources. `DATA_CONTRACT.md` identifies the exact source fields, state identifiers, validation and exclusions.

The exporter still reads only the four frozen public JSON inputs. Outlook uses the original `capstone_summary.json` experiment exhibits. Archive/scenarios come from explicit fields in `warehouse_operations.json`; monitoring wording follows the existing cleared `warehouse_reporting.py` table. Planning reuses the unchanged Batch 2 alert/interval source objects rather than introducing alternative analytical outputs.

Runtime validation requires the three original protocol IDs, exact roster labels/order, 1/52/12-week horizons, 51/52 network and 36 warehouse-week populations, and the exact three saved multiplier/weight combinations. Detailed-roster substitution, reordering, cross-population units and unapproved scenario multipliers fail closed. HTTP failures show real unavailable evidence with retry, without sample values or substitute zeros.

All accepted seven-page data sections are identical to the accepted Batch 2 payload, verified by a fixed canonical hash. Historical three-/five-page hash checks remain in place; the five-page projection now explicitly names its original fields, including evidence policy, so the new Batch 3 root section does not change that historical comparison. Expected prior hashes were not changed. All 24 previous frontend tests are retained and six new Batch 3 regressions pass.

The published seasonal-naive category mean remains **20.68%**. Its documented reconciliation issue with the displayed annual scores remains unresolved and unchanged. No source value or scientific interpretation was silently corrected.

The new payload is 41,354 bytes, SHA-256 `d58976f3c7eccd271e752f705103d6a24cb06a92d0d96e38f4dd67c6baa05adf`. Raw records, dated predictions, private archive quantities/thresholds, interval arrays, residuals, loss outputs and restricted Advanced Research results remain excluded.

All 28 original chart datasets remain reachable under the unchanged regression fixture. All 51 original table datasets and four frozen public JSON resources remain intact. A fresh capture of 52 current unique public Streamlit table views exactly matches the accepted Batch 2 baseline; the current view count includes the existing additional public comparison view.

## Verification results

| Check | Result |
|---|---|
| Python regression suite | 39 passed; original tests and fixtures unchanged |
| Frontend contract/privacy suite | 30 passed: 24 retained and 6 new Batch 3 regressions |
| Existing browser groups | 57 passed across the pilot, refinements, Batch 1 and Batch 2; only authorized external-destination expectations updated to four |
| New Batch 3 browser groups | 14 passed |
| Responsive scenarios | 60 scenarios: all nine default pages at 1440/1280/768/390px plus every protocol and saved scenario at those widths |
| TypeScript checking | Passed |
| Optimized Next.js build | Passed, including deterministic export validation and distributable audit |
| Distributable audit | 23 files; no private research files, source maps, credentials or workstation paths found |
| Practical contrast review | 538 desktop/mobile text samples; minimum 4.65:1 after correcting expanded archive headers |
| Original supporting evidence | Fresh 52-view public Streamlit table capture exactly matches baseline |

Browser checks cover all nine Outlook scores and their order, source cohorts/information rules, the separate detailed roster, archived dates/status, linked selection, keyboard controls, focus trapping/Escape/focus return, share links, reload/back/forward, reset, exact assumptions, unchanged reference/evidence bytes, source drawers, monitoring priorities, HTTP failure/retry and malformed-contract rejection. No uncaught page errors, document overflow or clipped numeric values were found in the recorded scenarios.

Practical keyboard/contrast testing does not establish formal accessibility certification. Primary protocol and scenario controls remain visible on mobile. Complete archive evidence uses a focusable horizontal-scroll region; primary score and assumption values remain readable without document-level sideways scrolling.

## Visual review materials

The gallery compares Demand Outlook and Planning Insights with the matching original Streamlit pages at 1440, 1280, 768 and 390 pixels. Original before frames are reused from the verified prior capture; renderer/public-resource byte preservation and fresh table comparison establish continuing source parity.

Updated viewport/full-page captures and interaction states show protocol changes, source-order score selection, model/source drawers, expanded archive metadata, risk/interval evidence, each saved scenario, mobile/tablet navigation and controlled unavailable evidence. The single ZIP contains the offline gallery, screenshots, current report/contracts/roadmap, concise limitations, validation summary and integrity manifest. It excludes application source, raw research data, logs, dependencies and caches.

## Git and application safety

Only frontend source/presentation/documentation and explicit frontend source registration in `verify_public_stage.py` changed. The Python research engine, Streamlit application/renderers, original tests/fixtures, public resources and deployment configuration remain byte-identical to the pre-Batch snapshot. Pre-existing user changes are preserved.

The reviewed source inventory is 130 files, including 35 frontend source files. The Python runtime stage remains 15 files and excludes frontend packages/assets. No dependency, training process, replacement backend or production service was introduced.

Branch remains `enhancement/professional-ui-v2`. HEAD remains `badac73331ef4406ef22e51e9f4319633ecf15f2`. No staging, commit, push, PR, merge, deployment or Render setting change occurred.

## Remaining limitations and recommendation

- Historical protocols have different populations, horizons and information sets. Their WAPE values cannot establish a common cross-protocol ranking or future performance.
- The 2017 archive supplies metadata only. Private saved quantities/thresholds and sparse later observations do not establish complete archived-period accuracy.
- Scenario assumptions are fixed published settings, not a simulation. Incident costs, operational savings, optimized staffing and prospective decision impacts remain unavailable.
- The source-reconciliation issue around the published 20.68% seasonal-naive mean remains documented. Underlying source reconciliation is not resolved by this migration.
- Validation covers local Windows/Chromium and four widths. Linux frontend hosting, Safari/Firefox, physical devices, extended assistive-technology testing and production headers/caching remain unverified. Long source metadata can require scrolling in mobile drawers/archive tables.
- Existing Render revision/failure evidence remains outside this batch and unverified. A successful local build is not a production GO.

**Recommendation:** Accept Batch 3 for local migration after visual approval, with these limitations retained. Stop here. Forecast Horizons, Numerical Stability, Model Strategies and Research Validation detail pages remain in Streamlit. Later migration, GitHub integration and production release require separate authorization.

## Subsequent scope status

Batch 3 has been accepted for local migration with its documented limitations. Its report remains historical acceptance evidence. See BATCH4_REPORT.md for the current Forecast Horizons review; Batch 3 evidence and calculations remain unchanged.
