# Final independent release-readiness audit

Audit date: 2026-12-07, America/New_York. Candidate branch: `enhancement/research-platform`. Base and unchanged HEAD: `e7fe59b2450f129613ccbce0f30f5847810920e5`.

## Release decision

**READY WITH MINOR LIMITATIONS — for review and a subsequent manually authorized release of the current public reporting candidate.** No verified critical, high or medium defect remains open in the audited application delta. This decision covers the 25-file public runtime and reviewed current-source changes. It does not certify historical repository distribution rights, reproduce every original experiment, measure Render production capacity, or authorize publishing restricted numerical results.

The previous implementation was independently inspected rather than accepted from its report. The audit reviewed the tracked diff, new source/schema/test/document files, historical implementation report and gallery; rendered all 13 pages in an actual browser; reconciled public evidence with accessible original artifacts; reran automated tests; and rebuilt a clean Linux verification environment. Verified correctness, filter interpretation and visual defects were corrected. All three original public payloads and their manifest retain their exact bytes. No commit, merge, push, hosted deployment, publication grant or original research modification was performed.

## Findings and corrections

| ID | Severity | Reproduced issue and affected files | Correction and evidence |
|---|---|---|---|
| F01 | Medium | `reporting_assets.py`: malformed JSON Schema could raise `UnknownType` instead of the availability boundary. | Validate the schema itself with `check_schema`; wrap `SchemaError` as sanitized `invalid_schema`. Regression covers the malformed type. |
| F02 | Medium | `reporting_assets.py`, staging: alternate-root verification could validate global schemas while copying different schemas. | Verify reports with the schema directory belonging to the supplied source root. A temporary-root regression rejects its invalid schema. |
| F03 | Medium | `verify_public_stage.py`, installation docs: the documented local `.venv` caused strict source scanning to fail. | Exclude ordinary `.venv` directories from source scanning and runtime copying; retain linked-entry rejection. Regression stages a reviewed checkout containing a virtual environment. |
| F04 | Medium | `warehouse_reporting.py`, `capstone_summary.py`: fixed CV ranking and unfiltered evidence rows contradicted warehouse selection; full-study interpretation could imply selected-subset results. | Derive CV ranking within selection, handle one/zero warehouses, filter the Summary warehouse table and identify full-cohort references. Unit and actual browser checks cover A/S, C-only and empty selections. |
| F05 | Medium | `warehouse_reporting.py`: a positive baseline-minus-model value was labeled “Change from baseline (pp)”. | Label “Error reduction (pp)”; keep the original sign/formula and published scores. Regression verifies +6.52 and the explicit reduction label. |
| F06 | Medium | `capstone_summary.py`: the 90% target annotation overlapped Warehouse A’s 78.85% label on shared coverage figures. | Place the target caption above the plotting region. Actual DOM bounding boxes changed from a 12.3 × 9.1px overlap to zero at 1440px and 390px. Original coverage data remain unchanged. |
| F07 | Medium | `warehouse_reporting.py`: Data Foundation unconditionally said optional CFS was inactive even though an independently authorized gate can activate it. | Explain independent exact-service/commit/file authorization. No gate, specification, approval or payload was changed. Regression rejects the unconditional claim. |
| F08 | Low | Warehouse and advanced page headings repeated boundary banners and lengthy configuration descriptions. | Keep one study context and visible restricted-results status, contextual expanders and source registers; remove duplicate banners. All five advanced pages retain zero performance charts/metrics. |
| F09 | Low | `final_research_reporting.py`: horizon 1 produced “1 weeks” and “1 steps”. | Use singular labels for 1, plural for other supported horizons; add regression and verify actual browser output. |
| F10 | Low | Shared presentation code contained an unused footer/imports and a second copy of alert confusion arithmetic. | Remove dead presentation code and delegate to the canonical count calculation. Existing golden chart/KPI checks pass. |

No new analytical feature or empirical result was introduced. Checkboxes now say “Show naive benchmark in chart”, matching their chart-only effect; complete evidence tables intentionally retain all model columns.

## Page-by-page verification

Default Linux/AppTest counts below are corroborated by actual desktop and mobile browser rendering. Native KPI counts exclude authored Summary headline cards. Charts total 28, tables total 58 and native metrics total 23. All 28 baseline chart data/label fingerprints and 23 native metric values remain unchanged.

| Page | Charts | Tables | Native metrics | Desktop/mobile |
|---|---:|---:|---:|---|
| Research Overview | 0 | 4 | 0 | Pass |
| Forecast Horizons | 0 | 3 | 0 | Pass |
| Numerical Stability | 0 | 3 | 0 | Pass |
| Model Strategies | 0 | 4 | 0 | Pass |
| Research Validation | 0 | 3 | 0 | Pass |
| Capstone Overview | 9 | 10 | 0 | Pass |
| Demand Trends | 1 | 2 | 3 | Pass |
| Warehouse Explorer | 2 | 2 | 3 | Pass |
| Model Performance | 5 | 7 | 3 | Pass |
| Demand Outlook | 3 | 4 | 3 | Pass |
| Planning Insights | 2 | 4 | 4 | Pass |
| Forecast Reliability | 4 | 6 | 4 | Pass |
| Data Foundation | 2 | 6 | 3 | Pass |

All 13 pages were checked at 1440px and 390px. Model Performance and Forecast Reliability were additionally checked at 1280px; Model Performance and Numerical Stability at 768px: 30 unique page/width pairs. Captures include recaptures after corrections. No outer horizontal overflow, native exception panel or missing expected chart/table was found. Small tables deliberately scroll within labeled, focusable regions; a keyboard check moved a 348px-wide table viewport across 470px of content without widening the document.

Visual review covered typography, page hierarchy, model colors, KPI alignment, sidebar behavior, content density, table precision, uncertainty captions and restricted-result visibility. The Summary presents four population-labeled headline findings before the detailed evidence. Warehouse pages connect evidence to interpretation and limitations; advanced pages distinguish authored diagrams from measured outputs. No fabricated demand series, SHAP reconstruction, empirical horizon chart, threshold curve or business savings was added to fill unavailable evidence.

The local final-audit gallery contains actual viewport screenshots. Early background full-page screenshots showed browser compositing artifacts; affected final gallery files were replaced with foreground viewport captures. Screenshots are evidence of the displayed viewport, not full-page image exports or a certification of every scroll position. Actual browser navigation/rendering and automated route checks cover the remaining page content.

## Functional and accessibility checks

Automated interaction coverage exercises every declared public selector option, warehouse subsets and empty selections, metric/baseline controls, advanced dataset/horizon/configuration/protocol/inference options, track memory, return navigation and reading mode. Actual browser checks additionally exercised selected and empty warehouses, MAE, naive hide/show, legend hide/restore, zoom/reset, hypothetical +20% scenario assumptions, Favorita/horizon 1, R16, R19/block 4, reading mode, the Methodology anchor and keyboard table scrolling. The anchor reached its target (top approximately 0px). A final fresh browser session confirmed singular labels and zero advanced numerical charts.

The five advanced pages have no numerical performance charts, native score metrics or download controls. The public application has no downloadable artifacts to exercise. Static/media/file URL probes are separately described below. Controls explain authored methods and cannot manufacture numerical results.

The long-lived test tab logged four health/connectivity errors while the owned QA server was deliberately restarted. These were not silently discarded: the connection recovered and a fresh final browser session recorded zero console errors. No persistent application exception was observed. The initial fresh-session heading wait also used the navigation label instead of the actual Summary title; this was a test locator mistake and was corrected after inspecting the rendered DOM.

Accessibility checks include semantic headings, named controls, skip link, keyboard-operable table overflow, focus styling and responsive sidebar controls. A full assistive-technology/WCAG audit, every browser engine and every Plotly gesture permutation were not tested.

## Research integrity

Original report, slide deck, protected weekly notebook and final manuscript notebook SHA-256 values match their existing public-manifest source pins. Sources were read only; no training or notebook execution occurred. The source report and slides were inspected through their document XML; notebook code and saved outputs were used only for reconciliation.

The retained reconciliation receipt records **117/117 comparisons passing**: 78 exact model/metric row mappings for rolling, annual, earlier-year and pooled CSV tables; four M5/recursive WAPE mappings; four EDA CV values from the correct complete-modeling-population snapshot; two empirical interval values; eight report category-year/mean values; and 21 published-rounding checks in the specifically cited warehouse-WAPE, ablation and coverage notebook snapshots. The last 21 are scoped saved-output checks, not a new experiment replay or full independent calculation from prediction arrays.

Additional source checks confirmed dataset size, warehouse/product/category counts, core modeling rows, quality counts including dated negative demand from weekly cell 43, alert counts/precision/recall, shifted rolling features, interval calibration years, recursive distance and archived 2017 date tokens. The receipt has **24/25 checks passing**; the remaining item is a deliberately narrower evidence limitation: the exact final common rolling-week index was not independently reconstructed. The original common-intersection code (cells 634/637/641/644) and saved 51-week count were inspected; the annual test endpoints are directly recorded in cells 175–176, and the rolling start appears in saved comparisons. No contradictory source date was found, and the existing approved rolling date label was preserved. The archive date checks establish source presence, not fresh forecast generation.

The seasonal strength 0.602 and lag-52 autocorrelation 0.523316 match weekly cells 277 and 271. Training/test observation counts match cell 176; the separate quantile-interval coverage matches cell 825. These additional saved-source checks do not reconstruct diagnostic arrays.

The original implementation’s experiment registry, method contracts and manuscript definitions were reviewed for target, horizon, origin information, chronological selection, complete-case populations, V3/R16 separation and V3/R19 inference separation. WAPE’s absolute-actual denominator is present in the original calculation code. MAE/RMSE are target-unit errors, not portable cross-dataset rankings. Lag/rolling shifts and fixed/rolling/recursive information sets are distinguished. This is a source/code consistency review, not proof that every saved experiment is leakage-free.

Arithmetic from approved aggregates remains explicit: rolling XGBoost 12.48% versus naive 19.00% gives 6.52 percentage points of reduction; alert counts imply TP 24, FP 178, FN 0, TN 5 and F1 21.24%; empirical coverage is 188/207, or 90.82%, against a 90% target. The warehouse coverage checks now enforce compatible integer counts. Category Seasonal Naive mean remains the original reported 20.68%, rather than a replacement computed from rounded annual values.

The study remains retrospective. The 51-week rolling network, 52-week fixed-origin annual, 207 warehouse-week, category-year, M5 and recursive populations are separate. Training-population CV exports were not substituted for the complete-population EDA snapshot. Scenario demand factors and unitless alert weights are hypothetical. No realized cost, capacity, staffing, inventory or shipment improvement is claimed. Missing dated demand, residuals, interval widths, SHAP magnitudes and advanced scores remain missing.

## Public disclosure and source boundary

All new files and the complete tracked diff were inspected. Three schemas, public-only registry/components, authored documentation, regression code and approved aggregate fixture values add no private empirical payload. The current source verifier passes 101 explicitly reviewed files; unknown ordinary entries and linked entries fail. The production allowlist contains exactly 25 files and excludes audit documents, tests, legacy private-analysis readers, notebooks, raw CSVs and saved research exports. No CSV or notebook exists in the current Git tip or proposed new files.

Public payload hashes are unchanged:

| File | SHA-256 |
|---|---|
| capstone_summary.json | `2aa25925c09a72ddb7f6797c9487d03fd29c63438ed29cad187a5cc29345aa04` |
| warehouse_operations.json | `02c6711997082bb4ef2e0213f69ea66c519e9a4d12b332ec5e7df3d2ff599302` |
| final_research_methods.json | `c22b52714eeeb9c61f32047ef53f2874915189997a630c69784aada32ebdadde` |
| manifest.json | `cfc07a3f785c3fe84db7e908267736bf39932925160b9032558dd7a56786d2d5` |

Advanced public assets contain methodology and withheld-result identifiers, with no advanced performance arrays, inference outputs or hidden score tooltips. The public cache accepts only approved report names and verified content/schema bytes. Anticipated failures log safe codes/public filenames; regression tests cover unavailable/corrupt assets without publishing raw paths or payloads. Static serving and image-export controls are disabled. The Linux smoke patched raw CSV reading to fail and recorded zero reads; 18 restricted static/media/file URL probes returned the application shell or 404, never the requested study files.

Existing CFS gate/specification and service/commit approval requirements are unchanged. No grant or private-derived publication-review registry was copied. The source pattern scan is not a universal secret detector. Reachable Git history contains 86 unique CSV paths; the audit did not publish, copy, rewrite or certify those historical payloads. Repository-wide distribution rights and any historical remediation require owner review before expanding distribution. The release decision applies to the current public reporting delta, not a new disclosure authorization.

## Executed validation

| Check | Actual result |
|---|---|
| Pre-correction full suite | 37 tests passed |
| Intermediate suites | 45, then 47 tests passed |
| Final full suite | **48 tests passed**, 16.482 seconds in the final post-documentation rerun (the preceding final-code run also passed in 16.148 seconds); 11 regressions added during this independent audit |
| Public reporting verifier | Three pinned payloads, schemas, semantics and shared values pass |
| Current-source verifier | 101 reviewed source files pass |
| Production staging | 25 files; original JSON bytes preserved; no private inputs |
| Linux live process | Python 3.12.10, UID 10001, public mode, assigned PORT and `0.0.0.0` bind |
| Linux health/WebSocket | HTTP 200; nine live Summary charts, ten tables, four correct headline values; zero exceptions/downloads |
| Linux route smoke | All 13 routes; 28 charts, 58 tables, 23 native metrics; raw CSV reads zero |
| Dependency integrity | Offline pinned-wheel install in fresh official Python root filesystem; `pip check` passed |
| Browser | 30 page/width pairs; final fresh-session console has zero errors |
| Original files | 87 implementation/test/public files and 87 archived outputs retain their recorded hashes |

Local QA evidence is retained separately from Git: `final-tests.txt`, `final-doc-tests.txt`, `research-reconciliation.json`, `additional-source-checks.json`, `final-linux-results.json`, `final-linux.log`, `browser-audit.json`, final diff/status receipts, runtime hashes and screenshot gallery. Paths are local review artifacts rather than public application endpoints. The historical implementation report remains available and now links to this superseding audit.

## Linux and Render compatibility

A fresh emulated Alpine VM rebuilt the digest-pinned official Python 3.12.10 slim Debian amd64 root filesystem in RAM, installed the pinned Linux wheels and ran the minimal application as UID/GID 10001. This independently recreated environment uses the same official Python base as the Dockerfile; the Docker daemon/build command itself was not executed. No host virtualization setting, paid infrastructure or external application account was changed.

Final smoke measured server RSS/HWM 91,412kB and nine threads before additional browser sessions. This is one emulated smoke observation, not peak multi-user load or a Render memory/latency guarantee. The app performs no startup training/model download. Cold-start, concurrent-user capacity and the actual Render instance limit remain unmeasured.

`render.yaml` retains Python 3.12.10, manual deploy trigger, public mode and `/_stcore/health`. Build is `python -m pip install -r requirements.txt -c deployment/linux-constraints.txt && python -m pip check && python verify_public_stage.py --stage .render-preview`. Start is `python .render-preview/run_dashboard.py render`. Render supplies an integer PORT in 1–65535; the launcher rejects missing/invalid Render ports and binds all IPv4 interfaces. A fresh stage destination is required. No private source path or publication secret is needed for ordinary public reports.

The existing [live demo](https://ai-warehouse-shipment-forecasting.onrender.com/) loaded in an actual browser during this audit and visibly served the previous “Demand Intelligence” presentation, not this candidate. The web retrieval service could not access that URL; the browser result is the evidence used. No deployed commit identity was inferred from visual similarity, and no remote service was changed.

## Documentation and remaining limits

README and the architecture, data dictionary, metrics, methods, reproducibility, disclosure, deployment, design and navigation guides were checked against actual modules, allowlists, controls and experiment scopes. README installation now tolerates its documented `.venv`; current docs link this report. Historic release records are retained as historic records. The app reproduces approved reporting, not the complete training environment.

Minor verification limitations remain: exact common rolling endpoint reconstruction as described above; complete research-environment/checkpoint reproduction; prospective operational validation; interval-width/threshold sensitivity evidence; full assistive-technology/multi-engine testing; actual Docker build and Render deployment/load measurement. Advanced numerical exhibits remain intentionally restricted. Existing historical Git contents and repository descriptive claims require a separate owner distribution review. None is disguised as a completed check or a newly approved result.

## Git state and preservation

At completion: 16 modified tracked files, 19 new files, zero deleted files and zero staged paths in this candidate. HEAD and fetched `origin/main` both remain `e7fe59b2450f129613ccbce0f30f5847810920e5`. The complete candidate contains 101 reviewed source files. No merge conflict exists against that fetched base; final patch applicability and new-path collisions are checked separately in the local readiness receipt. Fetch updates remote-tracking metadata only; no push occurred.

The original checkout remains clean at `f8474352c2db2261eb3f0894436317b0e1e32c2b`. The separate STEP 6A worktree still has its original branch, HEAD and 109 staged path/status entries. Its raw Git index checksum differs from the earlier preservation receipt; index bytes are not claimed identical. Logical staged names/status and working-file comparisons are used for preservation, and no content/staging action was taken there by this audit. Original implementation and research archive hashes all match. Generated QA stages/logs/screenshots remain outside the candidate and are not staged.

Recommended commit message: **`Refine and validate the public forecasting research platform`**.

Recommended release summary: “Unify 13 research pages with verified public artifacts, explicit experiment boundaries, consistent charts and accessible evidence tables. Correct filter interpretation, artifact validation and uncertainty labeling while preserving original research results and restricted-output boundaries.”

## Exact future commit, merge and deployment steps

These are instructions for a later authorized release. They were **not executed**. Run from this candidate’s repository root with Python 3.12.10. Stop if the branch/base/status differs from the audited receipt; rebase/merge conflicts and a newer main require another validation pass.

1. Review this report, the full diff and the 19 new files. Verify the source tree and tests. Stage only the explicit reviewed paths below; inspect the resulting index before committing.

```powershell
if ((git branch --show-current) -ne 'enhancement/research-platform') { throw 'Wrong branch' }
git fetch origin main
if ((git rev-parse origin/main) -ne 'e7fe59b2450f129613ccbce0f30f5847810920e5') { throw 'Main changed; review and retest' }
python -m pip install -r requirements.txt -c deployment/linux-constraints.txt
python -m pip check
python -m unittest discover -s tests -v
python verify_public_stage.py
$releaseFiles = @(
    '.gitattributes',
    '.streamlit/config.toml',
    'README.md',
    'app.py',
    'capstone_summary.py',
    'deployment/linux_smoke.py',
    'deployment/prepare_linux_context.py',
    'docs/DESIGN_SYSTEM.md',
    'docs/NAVIGATION.md',
    'final_research_reporting.py',
    'navigation.py',
    'requirements.txt',
    'tests/test_analytical_access.py',
    'tests/test_release_candidate.py',
    'verify_public_stage.py',
    'warehouse_reporting.py',
    'docs/ARCHITECTURE.md',
    'docs/DATA_DICTIONARY.md',
    'docs/DEPLOYMENT.md',
    'docs/METRICS.md',
    'docs/PUBLIC_DISCLOSURE.md',
    'docs/REPRODUCIBILITY.md',
    'docs/RESEARCH_METHODS.md',
    'platform_theme.py',
    'report_components.py',
    'reporting_assets.py',
    'reports/final_release_readiness_report.md',
    'reports/platform_enhancement_report.md',
    'research_registry.py',
    'schemas/capstone_summary.schema.json',
    'schemas/final_research_methods.schema.json',
    'schemas/warehouse_operations.schema.json',
    'tests/fixtures/public_render_contract.json',
    'tests/test_public_artifacts.py',
    'tests/test_public_rendering.py'
)
git add -- $releaseFiles
git diff --cached --check
git diff --cached --stat
git diff --cached
# Only after reviewing the exact staged content:
git commit -m "Refine and validate the public forecasting research platform"
```

2. With a clean candidate worktree, create a new integration branch at the freshly fetched main, merge the candidate there, rerun validation, then push that integration branch for review. Do not reuse an existing branch name blindly. This does not merge the remote main automatically.

```powershell
if (git status --porcelain) { throw 'Working tree must be clean' }
git fetch origin main
git switch -c release/research-platform origin/main
git merge --no-ff enhancement/research-platform -m "Merge reviewed public research platform"
python -m unittest discover -s tests -v
python verify_public_stage.py
python deployment/prepare_linux_context.py ../warehouse-iq-release-linux-context
# In a Docker-capable environment, using the new context above:
docker build -t warehouse-iq-research ../warehouse-iq-release-linux-context
docker run --rm -e PORT=18721 warehouse-iq-research python linux_smoke.py --runtime /opt/warehouse-iq
# After reviewing all results and the remote destination:
git push -u origin release/research-platform
```

Open a pull request from `release/research-platform` to `main` in the existing repository. Review the exact merge SHA and checks; manually merge only after approval. If main advanced or conflict resolution changes files, repeat tests, staging, Linux smoke and affected browser checks on the resulting candidate.

3. In the existing Render service, record the current deployed commit for rollback. Keep automatic deployment off. Verify the service uses the reviewed repository/main branch, Python 3.12.10, the exact build/start commands above, public mode and Render-assigned PORT. Choose manual deployment of the reviewed merged commit. Do not add private study files, credentials, CFS grants or environment paths to make optional exhibits appear.

4. After manual deployment, verify the build log and `https://ai-warehouse-shipment-forecasting.onrender.com/_stcore/health`, then exercise all 13 pages at desktop/mobile widths, warehouse/metric controls, restricted-results notices and missing-input behavior where feasible in a separate preview. Confirm no private downloads/static inputs and no console/runtime errors. Record the actual deployed SHA, environment and smoke results. If startup, disclosure or rendering checks fail, manually redeploy the recorded previous known-good SHA and investigate before another release.
