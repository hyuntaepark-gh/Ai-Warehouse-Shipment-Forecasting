# Warehouse IQ platform enhancement report

This implementation record predates the [final independent audit](final_release_readiness_report.md). Use that audit for the current test counts, corrections and release decision.

## Executive summary

Implemented the research-platform enhancement across all 13 existing pages. The public dispatcher now uses shared presentation components, a metric/experiment registry, explicit artifact schemas, content-keyed public caching and sanitized availability handling. The original three public payloads and their manifest remain byte-for-byte unchanged. All 28 baseline chart datasets and 23 native KPI values match the audited baseline. The application now renders 58 evidence/methodology tables, including new comparison, lineage and failure-mode explanations.

The broken source/stage verifier was corrected. Production includes 25 reviewed files and excludes unused private analytical readers/renderers. Advanced pages remain methodology-only; optional CFS authorization stays independent and inactive without a matching grant. README and seven technical guides were written, with current design/navigation documentation replacing obsolete descriptions.

Windows automated tests, actual Linux Python 3.12.10 execution, a live WebSocket report and responsive browser checks were executed. The local review gallery contains 32 page captures: all 13 routes at 1440px and 390px, plus three representative pages at 1280px and 768px. Unsupported empirical figures remain explicitly unavailable rather than reconstructed. No research training, commit, push, hosted deployment or history rewrite was performed.

## Initial audit findings

The following observations were recorded before application changes.


Base: `e7fe59b2450f129613ccbce0f30f5847810920e5` (latest main at audit). Branch: `enhancement/research-platform`. The existing checkout and the separate STEP 6A staged worktree are preserved. No automatic commit, push, deployment or history rewrite is authorized.

All 82 tracked files were read; all 59 Python files and eight JSON files were parsed. Entry points, all 13 public routes, shared styles, private readers, publication gates, dependency pins, deployment configuration, documentation, tests and reachable history were reviewed. Both authoritative local notebooks matched the existing manifest SHA-256 values; their 526 and 18 code cells were reviewed without executing experiments or copying outputs. The notebooks configure seeds 42 and 2026 in different experiments; these are not a single universal seed. Research outputs remain unmodified.

### Findings

| ID | Severity | Evidence and affected area | Planned resolution |
|---|---|---|---|
| A01 | Critical | `verify_public_stage.py` fails on `capstone_summary.py`; seven public module/JSON entries are absent from the allowlist. | Define and test the real public runtime and source package. |
| A02 | High | The 57-file declared runtime includes unused private analytical readers/renderers. Some contain restricted numerical narrative. | Retain source and history; exclude unused private analysis from deployment artifacts. Keep the optional CFS gate. |
| A03 | High | Public loaders repeat JSON/hash parsing, assume manifest order, and omit semantic type/domain/cohort checks. | Central immutable public artifact loader, explicit schemas, finite-value and cross-field validation. |
| A04 | High | Missing/corrupt reports raise exceptions without a clear page-level availability explanation. | Sanitized errors, safe diagnostic codes, no raw paths/payloads/stack traces. |
| A05 | Medium | Landing-page findings sit below a large hero and question grid. | Place verified headline results and dataset facts in the first screen while retaining evidence. |
| A06 | Medium | Model colors vary by page; styles use many repeated literal colors. | Shared design tokens, model/warehouse palettes, reusable chart/table/card components. |
| A07 | Medium | Repeated hardcoded headline/alert values can drift from their artifacts. | Metric/experiment registry; derive displays and permitted baseline/F1 arithmetic from the pinned summaries. |
| A08 | Medium | Some research selectors change only a caption; dictionary/lineage and comparison boundaries need clearer context. | Responsive methodological diagrams, actual field roles/types, lineage and explicit temporal protocols. |
| A09 | Medium | README describes an old hold-only CFS release; documentation misses the current public research architecture. | Accurate research README and linked architecture/method/metric/reproduction/disclosure/deployment guides. |
| A10 | High | Reachable history contains 86 CSV paths, while current public code excludes raw study inputs. | Record the historical disclosure risk for owner review; do not rewrite or remove history. |
| A11 | Medium | Baseline has 10 tests with 8 failure and 8 error records, including subtests. Old empty-page expectations conflict with the public portfolio. | Preserve gate tests, migrate obsolete public expectations and add substantive validation/rendering regressions. |
| A12 | Medium | Optional document-scrolling CSS relies on old Streamlit DOM selectors and absolute mobile main positioning. | Verify the supported pinned version and all four requested responsive widths. |

Baseline artifact loader timing: 30 repeated summary/operations/methodology cycles took 0.03950 seconds with warm imports on Windows Python 3.12.10. This is not a Render benchmark. OSV querybatch returned no matching advisory IDs for the 36 pinned dependency versions at audit time; this is not a guarantee against unknown vulnerabilities.

## Resolution of audit findings

| Finding | Result |
|---|---|
| A01 | Reviewed source inventory now covers all 100 files; staging validates the three reports and cross-report references before copying 25 runtime files. Unknown files and linked entries fail. |
| A02 | Private analytical readers/renderers remain in source/history for provenance but are absent from the production runtime and public dispatch. |
| A03 | One loader checks asset inventory, manifest references/status, SHA-256, duplicate keys, schema, finite values, domains, array alignment and mathematical/cohort invariants. |
| A04 | Missing/corrupt artifacts produce a safe availability message and diagnostic code. An independent research track remains usable. No sample metrics or stack trace is shown. |
| A05 | Headline results and dataset facts now precede research questions; the eight-stage methodology and all original evidence are retained. |
| A06 | Shared typography, spacing, surfaces, focus styles, model/warehouse palettes and chart configuration are applied to public pages. |
| A07 | Primary KPI displays use approved artifacts. Baseline changes and alert F1 are explicitly derived; negative improvements and zero-denominator cases are handled honestly. |
| A08 | Warehouse findings respond to selection; method diagrams respond to dataset/horizon/configuration/protocol/inference controls. Data roles, lineage and temporal boundaries are explicit. |
| A09 | README covers the requested research, execution, reproducibility, disclosure and attribution topics. Current guides describe actual implementation. |
| A10 | Historical CSV-path risk is documented for owner review. No history was removed or rewritten; this remains an unresolved distribution limitation. |
| A11 | Obsolete hold-only UI assertions were migrated while service/commit/page/byte isolation tests were retained. New artifact, metric, stage and AppTest regressions cover supported behavior. |
| A12 | Document scrolling works on the pinned Linux Streamlit version. Collapsed sidebars leave no blank column; tablet/mobile menus overlay content and expose a visible close control. |

## Page-by-page improvements

| Page | Implemented improvement | Default evidence | Boundaries retained |
|---|---|---|---|
| Capstone Overview | Compact research hero, source-derived headline cards, inline dataset facts, eight-stage workflow, shared model colors, working section links and source-precision note | 9 charts, 10 tables | Four task-specific experiments remain separate; private traces and SHAP values absent |
| Demand Trends | Shared header/cards, selectable warehouse CV, seasonal diagnostics with training population | 1 chart, 2 tables, 3 KPIs | Dated weekly/monthly demand series unavailable; CV is not demand volume |
| Warehouse Explorer | Selection-aware local findings, naive toggle, matched error and separate EDA displays, clear empty state | 2 charts, 2 tables, 3 KPIs | Network score remains a separately labeled full-cohort reference |
| Model Performance | WAPE/MAE/RMSE selection, consistent model colors, baseline comparison selector and signed error-reduction arithmetic | 5 charts, 7 tables, 3 KPIs | No ranking across different targets/origins/cohorts; development reuse explained |
| Demand Outlook | Archived origin/date context and explicit rolling/annual/recursive information flow | 3 charts, 4 tables, 3 KPIs | Archived 2017 dates are not current forecasts; quantities remain excluded |
| Planning Insights | Shared alert/coverage displays, count-derived F1, scenario assumptions and operating-point limitation | 2 charts, 4 tables, 4 KPIs | Hypothetical multipliers/loss weights do not establish business gains |
| Forecast Reliability | Local undercoverage and category-year failure table alongside interval, ablation and alert evidence | 4 charts, 6 tables, 4 KPIs | Residual sequences and interval widths are unavailable; no invented diagnostics |
| Data Foundation | Prepared field types/roles, quality-population distinctions, four-stage lineage and chronological experiment register | 2 charts, 6 tables, 3 KPIs | Signed demand/repeated rows retained; optional CFS remains independently governed |
| Research Overview | Common academic header, Capstone/extension comparison and hypothesis-versus-finding explanation | 4 method/status tables | No advanced empirical charts, scores or counts |
| Forecast Horizons | Dataset/horizon-specific direct/recursive workflow and matched-cohort contract | 3 method/status tables | No interpolated horizon curve or common-cohort assumption across horizons |
| Numerical Stability | Dataset/horizon/preprocessing controls update the methodological diagram | 3 method/status tables | Correction and component removal remain distinct; no private error distribution |
| Model Strategies | V3/R16-specific workflow, eligibility boundaries and design trade-offs | 4 method/status tables | No pooled protocol leaderboard or implied runtime/accuracy winner |
| Research Validation | V3/R19 and block-length-specific inference flow with primary/sensitivity distinction | 3 method/status tables | Verification, replay, independent reproduction and prospective validation remain distinct |

## Technical changes

- `reporting_assets.py` reads only three approved asset names; rejects linked/oversized/malformed data; validates required manifest references and clearance status; checks JSON Schema 2020-12 plus domain, cohort, date and count arithmetic. Build validation compares shared rolling/annual WAPE values.
- Three explicit schemas document required fields and types. Unknown fields fail; booleans cannot replace integer counts; WAPE may exceed 100%; coverage must remain in its valid domain. The schema documents structure without copying result constants.
- `research_registry.py` defines metrics and immutable experiment boundaries. Relative error reduction handles deterioration and zero baselines. Alert confusion/F1 uses approved aggregate counts only.
- `platform_theme.py` centralizes public design tokens, responsive document scrolling, focus/reduced-motion rules and model/warehouse colors. `report_components.py` supplies escaped semantic tables, source captions, headers, metrics, workflows and consistent Plotly behavior.
- `app.py` dispatches public report modules without importing the legacy analytical stack. Anticipated failures log only a safe code and public asset name. Production suppresses detailed client errors; telemetry/static-file serving remain disabled.
- Navigation preserves all 13 internal route identifiers, current-page state, both track memories and native controls. Frozen legacy publication contracts retain their original `Overview` alias; the display label is Capstone Overview.
- `verify_public_stage.py` separates current source review from a minimal production allowlist. It skips only Git/generated cache/preview directories, never stages those directories, rejects unknown ordinary files and performs redacted credential/path/email pattern scanning. This does not certify Git history or arbitrary secret absence.
- The existing launcher, Render service URL, Python version, Linux constraints, manual-only auto-deploy setting and service/commit/byte CFS gate remain in place. The Linux smoke/context utilities now test the public reports rather than an obsolete empty hold screen.

## Research integrity verification

All four existing public files match the initial baseline exactly:

| Public file | SHA-256 |
|---|---|
| capstone_summary.json | `2aa25925c09a72ddb7f6797c9487d03fd29c63438ed29cad187a5cc29345aa04` |
| warehouse_operations.json | `02c6711997082bb4ef2e0213f69ea66c519e9a4d12b332ec5e7df3d2ff599302` |
| final_research_methods.json | `c22b52714eeeb9c61f32047ef53f2874915189997a630c69784aada32ebdadde` |
| manifest.json | `cfc07a3f785c3fe84db7e908267736bf39932925160b9032558dd7a56786d2d5` |

All 28 original chart data/label fingerprints and 23 native metric values match baseline. The existing nine landing-page result charts and nine evidence tables remain, together with the preparation table. Research results and notebooks were not modified, rerun or substituted. The source-reported Seasonal Naive category mean stays 20.68%; an added note explains why averaging displayed rounded annual values does not exactly reproduce that separately reported mean.

Derived F1 (21.24%) and within-experiment baseline changes are arithmetic from permitted aggregate values and are labeled as such. No new fitted scores, dated target/prediction arrays, interval bounds, SHAP contributions, advanced sample counts, inference values or original figures were added. The optional CFS specification and authorization code are unchanged. Earlier private-derived publication registries remain outside this change and runtime.

## Testing results

The executed results and final repository checks follow below. Machine-readable evidence and actual screenshots are retained in the local chat review artifacts, outside production source.

### Automated checks

| Check | Executed result |
|---|---|
| Windows unittest suite | 37 tests run in 12.597 seconds; 0 failures, 0 errors, 0 skips |
| Public rendering regression | All 13 routes; all 28 baseline chart-data fingerprints and 23 KPI values preserved; 58 default tables rendered |
| Selection behavior | Every selectbox option, dataset/horizon/preprocessing choices, protocol/inference switches, warehouse subsets/empty selections and naive toggles exercised |
| Error recovery | Missing/corrupt public artifact produces a safe explanation; independent track remains available; no placeholder metrics or stack trace |
| Integrity/schema | Duplicate keys, non-finite/overflow values, missing/unknown fields, invalid types, negative errors, cohort/date/count mismatches, tampering, linked/oversized/missing assets rejected |
| Metric contracts | WAPE above 100% accepted; invalid comparison scopes rejected; deterioration, zero baselines and undefined F1 handled |
| Cache | Public cached values are returned as copies; tampered bytes cannot reuse an earlier valid parse |
| Publication gates | Existing wrong-service/commit/page/bytes/preview and extra-file isolation tests retained; CFS dispatch restricted to Data Foundation; no grant created |
| Stage/context | 100 source files validated; 25 production files staged; QA Docker context prepared with the separate smoke script |
| Current-source review | 65 Python files parsed; Markdown local links resolve; Git whitespace check passed |

Windows used Python 3.12.10, Streamlit 1.66.0, pandas 2.3.3 and Plotly 6.9.0. Anticipated failure tests intentionally generate safe error codes in their local logs. Initial tests exposed an unset direct-route track memory; navigation now records the rendered track. Baseline hold-only expectations were updated to assert the approved public reports while retaining restricted-exhibit protections.

### Linux and real server checks

The final 25 runtime files were executed on actual Linux with Python 3.12.10 and the pinned Streamlit 1.67.0 dependency set, running as UID/GID 10001. Their SHA-256 inventory exactly matches the final portable stage. All 13 AppTest routes rendered without private CSV reads: 28 charts, 58 tables and 23 native metrics. The real WebSocket session rendered the landing page's nine charts, ten tables and four verified headline values, with no exception or download element. The assigned port bound to wildcard IPv4, the health endpoint returned 200, dependency `pip check` passed, and 18 static/media/file URL probes returned 404 or the HTML application fallback instead of file contents.

Docker was unavailable on the host. Verification used portable QEMU and the digest-verified official Python 3.12.10 slim Debian root filesystem corresponding to the existing Dockerfile, with the pinned Linux wheels. No Docker build is claimed. The emulated environment is a compatibility check, not a Render latency, memory-capacity or uptime benchmark. Host virtualization features were not enabled.

### Browser checks

All 13 pages were checked at 1440×1000 and 390×844. Capstone Overview, Model Performance and Research Validation were also checked at 1280×1000 and 768×1024. The 32 full-page JPEG captures and their DOM counts are retained in the local gallery. Full-page JPEG widths omit the 10px scrollbar gutter. Mobile/tablet body widths stay within the viewport; wide tables scroll inside focusable regions.

Observed interactions include an empty warehouse selection with explicit guidance and no charts; warehouse subset/naive changes; MAE selection changing both the first bar to 2,388,657.20 and its axis to MAE; a Favorita/one-week/NoUpperCap schematic update without empirical scores; Plotly legend opacity 1 → 0.5 → 1; zoom and axis reset; eight-stage internal methodology navigation; and keyboard table scrolling from 0 to 80px within a 348px region holding a 470px table. The fresh final browser tab reported no console errors during the control checks. The preview was restarted during CSS verification; the old browser connection was replaced before continuing.

Browser review found and corrected concatenated section links, a reserved blank column for collapsed menus, narrow-screen table sizing, a hidden close-menu control and a hero-link style leaking onto heading anchors. The final overview preview was refreshed after these adjustments. The gallery retains the actual captures from page review, including earlier desktop captures of the same research content. This review does not constitute full assistive-technology or WCAG certification.

### Package and loader observations

The final runtime contains **25 files / 312,704 bytes**. The original declared 57-file runtime was incomplete; adding its seven missing existing public entries gives a 64-file, 662,329-byte baseline inventory from raw Git blobs. The final package is 52.79% smaller than that completed inventory, chiefly by excluding unused private analytical code. This is a packaging comparison, not a deployed-performance claim.

Thirty warm three-report load cycles took 0.12027 seconds after validation/cache changes versus 0.03950 seconds for the original loaders on Windows. The new path performs more integrity/schema/semantic checks and file reads; no loader-speed improvement is claimed. Expensive parse/schema validation is cached by exact public content; current file bytes are still read on each load so changes cannot silently reuse a valid parse.

The audit queried OSV for 36 pinned dependency versions and received no matching advisory IDs or pending pagination. This is the recorded audit result, not a guarantee against unknown vulnerabilities. The query method is documented by the [official OSV API](https://google.github.io/osv.dev/post-v1-querybatch/).

## Modified files

16 existing files were modified, 18 were added and none were removed. Research payloads, private notebook sources, original analytical results, frozen publication specifications and the dependency constraint lock were not rewritten.

### Modified

- `.gitattributes`
- `.streamlit/config.toml`
- `README.md`
- `app.py`
- `capstone_summary.py`
- `deployment/linux_smoke.py`
- `deployment/prepare_linux_context.py`
- `docs/DESIGN_SYSTEM.md`
- `docs/NAVIGATION.md`
- `final_research_reporting.py`
- `navigation.py`
- `requirements.txt`
- `tests/test_analytical_access.py`
- `tests/test_release_candidate.py`
- `verify_public_stage.py`
- `warehouse_reporting.py`

### Added

- `docs/ARCHITECTURE.md`
- `docs/DATA_DICTIONARY.md`
- `docs/DEPLOYMENT.md`
- `docs/METRICS.md`
- `docs/PUBLIC_DISCLOSURE.md`
- `docs/REPRODUCIBILITY.md`
- `docs/RESEARCH_METHODS.md`
- `platform_theme.py`
- `report_components.py`
- `reporting_assets.py`
- `reports/platform_enhancement_report.md`
- `research_registry.py`
- `schemas/capstone_summary.schema.json`
- `schemas/final_research_methods.schema.json`
- `schemas/warehouse_operations.schema.json`
- `tests/fixtures/public_render_contract.json`
- `tests/test_public_artifacts.py`
- `tests/test_public_rendering.py`

The public UI/loader files implement the platform, schemas and tests enforce its contracts, documentation explains its research scope, and staging/smoke utilities validate the deployable subset. The figure contract contains fingerprints of approved chart data only, not restricted research metadata or private result values.

## Remaining limitations and acceptance boundaries

1. Original dated demand/forecast/interval arrays and SHAP magnitudes are not cleared for this public package. Requested time-series overlays, residual distributions, interval-width plots and feature-contribution figures cannot be supplied from the permitted aggregates; the corresponding pages explain the limitation.
2. Advanced horizon/stability/strategy/inference empirical exhibits remain restricted. The five pages provide interactive method definitions, not substitute numbers or fabricated charts. Exact advanced counts and significance values are absent.
3. Only one approved alert operating point exists. A numeric threshold-sensitivity or precision-recall curve cannot be reconstructed. The observed counts, derived F1 and selectivity limitation are displayed.
4. No original models were retrained. Missing research data versions, checkpoint/configuration locks, exact M5 dates and parts of the original training environment prevent a claim of independent full reproduction. Seeds 42 and 2026 belong to different saved experiments.
5. Reused historical folds and the 2016 period limit out-of-sample inference. Signed order demand remains a shipment proxy; operational capacity, staffing, inventory and business gains are not observed.
6. The optional CFS exhibit needs a valid source-specific service/commit/byte grant. None was created or activated. It is independent of the ordinary public report.
7. Reachable Git history contains 86 CSV paths, and existing remote descriptive wording may overstate operational benefits. These require owner review; current staging cannot remedy historical distribution. No history rewrite or remote settings change was made.
8. The live URL is preserved but serves its existing revision. No hosted deployment or cloud resource verification of this enhancement is claimed. The QA environment does not establish production capacity or future availability.
9. Responsive/keyboard checks and escaped semantic components improve accessibility, but a complete screen-reader, contrast and assistive-device audit remains outside the executed checks.

The remaining empirical/publication criteria are constrained by source availability and the user's restriction on unapproved results. Their explanations and functional public alternatives are implemented. No commercial account, payment, workspace, upload, training service or paid infrastructure was introduced.

## Execution instructions

Use Python 3.12.10 and a virtual environment from the repository root:

```console
python -m pip install -r requirements.txt -c deployment/linux-constraints.txt
python -m pip check
python -m reporting_assets verify
python run_dashboard.py local
```

Local mode opens loopback port 8507. Preview mode uses `PORT`; Render mode requires an assigned valid `PORT` and binds wildcard IPv4.

```console
python -m unittest discover -s tests -v
python verify_public_stage.py
python verify_public_stage.py --stage .render-preview
python .render-preview/run_dashboard.py local
```

The stage destination must be new. For Linux verification, prepare a fresh context with `python deployment/prepare_linux_context.py NEW_CONTEXT`, then follow [deployment instructions](../docs/DEPLOYMENT.md). Build-context preparation was executed; Docker build/run commands require a Docker-capable host and were not executed here. Normal startup needs no raw data, private source path or CFS secret and runs no experiments.

Technical references: [architecture](../docs/ARCHITECTURE.md), [data dictionary](../docs/DATA_DICTIONARY.md), [methods and experiment registry](../docs/RESEARCH_METHODS.md), [metric definitions](../docs/METRICS.md), [reproducibility](../docs/REPRODUCIBILITY.md), [public disclosure](../docs/PUBLIC_DISCLOSURE.md), [design system](../docs/DESIGN_SYSTEM.md), and [navigation](../docs/NAVIGATION.md).

## Final repository status

Branch: `enhancement/research-platform`, based on `e7fe59b2450f129613ccbce0f30f5847810920e5`. Changes remain local and unstaged: 16 modified files, 18 new files, zero removals. No commit, push, PR, merge, Render release, authorization grant or history rewrite was performed.

The existing main checkout remains clean at `f8474352c2db2261eb3f0894436317b0e1e32c2b`. The earlier STEP 6A worktree still has its 109 staged paths and the unchanged index SHA-256 `8c6e18b7dde184c050785b02f8e40e504647584b715c5658d89f4f92c955e84b`. The original workspace's 87 implementation/public/test files and 87 archived research files match their pre-task hashes. No unrelated changes were replaced.

Actual screenshots, the review gallery, executed logs, source-preservation counts and the exact 25-file runtime inventory are retained in the chat's local review artifacts. They are outside production source and do not trigger publication. Owned preview helpers are stopped at completion; the retained code and stage can be launched with the commands above.
