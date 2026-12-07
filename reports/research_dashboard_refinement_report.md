# Warehouse IQ research dashboard refinement report

Review date: December 7, 2026 (America/New_York). Branch: `enhancement/research-ux-refinement`. Base: `69ee4439e9a2c1cc1de2ed499c2846968818adfc`.

## Outcome and release decision

The local redesign and technical refinement are complete and ready for code review. All 13 research pages now prioritize a primary question, with secondary evidence available through labeled selectors and expanders. The original research payloads remain unchanged. This report records implementation and pre-commit verification for the authorized enhancement-branch integration. The candidate commit and PR are recorded in the GitHub handoff. No production merge or deployment is authorized.

**Production release decision: NOT READY.** The earlier Render failure's actual exception, deployed revision and service configuration have not been authenticated. Local Windows and clean Linux checks passed, but they cannot establish what ran in that failed service. Render-specific verification is explicitly deferred to release preparation. This does not block the completed local redesign.

## Initial findings and implemented changes

| Finding | Priority | Resolution |
|---|---|---|
| Overview displayed nine charts and ten tables before a reader chose a research question | High | Four dataset facts, one matched comparison and a visible uncertainty/alert limitation; complete record selected explicitly |
| Default routes serialized 28 charts across 13 pages | High | Seven default charts across the same routes; selectable secondary evidence retains all original chart datasets |
| Model metrics could be interpreted outside their selected experiment | High | Experiment, supported metric and analytical view are synchronized; secondary views suppress unrelated comparison KPIs |
| Existing test run recorded eight failures and eight errors | High | Reconciled stale held-page assumptions with approved public reporting; retained independent publication gates and added meaningful data/control regressions |
| Source inventory rejected an existing public renderer | High | Explicit reviewed source inventory and separate 14-file runtime inventory |
| `app.py` had unreachable legacy code after unconditional public stops | Medium | Short public-only dispatcher; original analytical modules and historical entry point preserved |
| Selected warehouse table and variability interpretation could disagree with filters | Medium | Tables and CV interpretation follow the actual selection; empty selections show guidance |
| Long headers, repeated cards and inconsistent page terminology obscured evidence | Medium | Shared typography, spacing, chart treatment, responsive KPIs and consistent Advanced Research terminology |
| Sidebar destinations were not durable direct URLs | Medium | Validated 13-slug query links; native sidebar callbacks and browser history |
| Artifact availability and running revision were unclear | Medium | Verified public-only loader/cache, safe availability codes and validated supplied revision metadata |
| Original Render exception was unavailable | Release blocker | Remains unresolved; no guessed dependency or Python fix is presented as its root cause |

## Page-by-page implementation

All rows passed local browser checks at 1920, 1440, 1280, 768, 390 and 360 pixels. Original route keys remain compatible; user-facing names use the current navigation terminology.

| Page | Primary experience | Secondary evidence and research preservation |
|---|---|---|
| Capstone Overview | Dataset facts, rolling 12.48% versus 19.00% WAPE and visible reliability/alert tradeoff | Complete research record retains nine original charts, research questions, methods, unfavorable findings, tables and sources |
| Demand Trends | Selected warehouses' saved coefficient of variation | Exact table and interpretation follow selection; no fabricated dated demand curve |
| Warehouse Explorer | Warehouse accuracy or variability | Local results are distinct from network reference; naive toggle and table share scope |
| Model Performance | Matched experiment, supported error metric, one comparison chart | Category, warehouse and ablation views remain available; rolling/annual/recursive/M5 cohorts are separate |
| Demand Outlook | One selected rolling, annual or recursive protocol | Origin/cohort explanation and archived 2017 dates remain explicit; no current forecast claim |
| Planning Insights | Recall, precision and false alerts before intervention claims | Selectable risk, intervals and unitless scenario assumptions; no simulated business savings |
| Forecast Reliability | Coverage and lowest-warehouse coverage with A/C warning | Separate category/ablation/alert evidence; wide intervals and unverified future calibration remain visible |
| Data Foundation | Compact six-stage lineage and population counts | Dictionary, dataset roles and complete preparation/methodology evidence; independent CFS boundary retained |
| Research Overview | Advanced extension purpose and conceptual workflow | Original technical record and sources under disclosure; no withheld scores |
| Forecast Horizons | Dataset and horizon update an authored method diagram | Five horizons and original direct/recursive assumptions retained |
| Numerical Stability | Selected dataset, horizon and preprocessing configuration | Original numerical safeguards and limitations retained; no invented performance comparison |
| Model Strategies | Separate V3 reference and R16 meta-model protocols | Eligibility, selection and methodological details retained without merging empirical families |
| Research Validation | Dataset, V3/R19 family and disjoint-origin block controls | Primary/sensitivity and multiplicity distinctions retained; reproducibility and prospective validation remain separate |

The five Advanced Research pages show public methodology with quantitative results restricted. That label describes disclosure, not experimental success or completion. Formal academic references and notebook names have not been renamed.

## Eight-item technical completion checklist

| Requested technical item | Status | Evidence / limit |
|---|---|---|
| Actual Render commit verification | Deferred / unresolved | No authenticated deploy record or original exception was available. About accepts only a validated supplied SHA; metadata alone does not verify a deploy |
| README correction | Resolved locally | Current architecture, all 13 pages, methods, limits, run/test/stage instructions and an actual local screenshot |
| Unreachable `app.py` code | Resolved | Exactly one public renderer is dispatched; dead tail removed without activating restricted loaders |
| Advanced Research terminology | Resolved | Navigation, page headers and current guides agree; formal source names preserved |
| Research disclosure indicators | Resolved locally | Public historical results versus restricted quantitative outputs stated; frozen assets, no downloads, no private loaders in runtime |
| Main dashboard information density | Resolved | Overview default nine to one chart; explicit full-record selection retains depth |
| Direct page URLs | Resolved locally | All 13 slugs plus invalid/repeated fallback tested; refresh, sidebar, back and forward exercised in browser |
| Actual mobile interface verification | Resolved locally | 78 after captures at six widths, native sidebar and keyboard table-scroll interaction; not physical-device or screen-reader certification |

## Design system, navigation and accessibility

`research_ui.py` owns the restrained navy/teal theme, responsive KPI grids, chart/table treatment, bounded workspace and common disclosure text. Warehouse and method colors are stable. CSS targets owned HTML and public Streamlit key containers; native controls and sidebar behavior remain available. Full design and route contracts are documented in [DESIGN_SYSTEM](../docs/DESIGN_SYSTEM.md) and [NAVIGATION](../docs/NAVIGATION.md).

Chart titles, metric units and experiment captions provide context. Exact evidence tables have labeled focusable horizontal-scroll regions. A browser keyboard interaction focused a table and moved its scroll position without moving the document horizontally. Model/warehouse multi-selection, empty selection, naive visibility, experiment/metric, scenario and advanced method controls were exercised. Mobile navigation was closed before content review; its open overlay is native navigation behavior.

No date-range filter was added to a source that lacks an approved dated series. Query parameters are an allowlist, never filesystem inputs. No new page, dataset, model training, empirical result or dependency was introduced.

## Visual audit and before/after evidence

A fresh local Streamlit application was used independently of the previous Render login session. Baseline screenshots cover all 13 pages at 1440, 768 and 390 pixels: **39 captures**. After screenshots cover all 13 at 1920, 1440, 1280, 768, 390 and 360: **78 captures**. The comparison gallery and JSON receipts are retained in the local QA artifacts outside Git. The README includes one reviewed actual Overview screenshot; screenshots are excluded from the runtime stage.

All 78 final route/width checks recorded zero visible application exceptions and no document horizontal overflow. The browser console receipt is empty. These checks establish local responsive rendering, not complete accessibility or browser compatibility certification. Final desktop captures were repeated with stable sidebar geometry and explicit screenshot bounds. All 78 final image widths match their viewport labels; baseline desktop images omit the 10-pixel scrollbar gutter.

At 1440 pixels, Overview main-content scroll height changed from 9,273 to 1,618 pixels, Model Performance from 3,422 to 1,638, and Research Overview from 1,862 to 1,254. These are measurements of the captured default views, not promises for every expansion or viewport. Collapsed evidence tables still execute; DOM table counts include hidden evidence.

Actual interactions covered direct navigation, refresh, back/forward, invalid destinations, annual model metrics, mobile empty filters, Favorita/horizon selection and keyboard table scrolling. The gallery compares real application captures rather than design mockups.

## Research and disclosure preservation

All four public JSON files retain their original SHA-256 bytes:

| Asset | SHA-256 |
|---|---|
| `capstone_summary.json` | `2aa25925c09a72ddb7f6797c9487d03fd29c63438ed29cad187a5cc29345aa04` |
| `warehouse_operations.json` | `02c6711997082bb4ef2e0213f69ea66c519e9a4d12b332ec5e7df3d2ff599302` |
| `final_research_methods.json` | `c22b52714eeeb9c61f32047ef53f2874915189997a630c69784aada32ebdadde` |
| `manifest.json` | `cfc07a3f785c3fe84db7e908267736bf39932925160b9032558dd7a56786d2d5` |

The regression fixture fingerprints the original 28 chart datasets from base `69ee443`, including trace names, coordinates and numerical annotations while excluding styling. All remain reachable through the new controls. This is not a claim that all original table HTML or prose is byte-identical; presentation and the selected-warehouse table bug changed. Numerical records remain in the same frozen JSON. Coverage 90.82%, recall 100%, precision 11.88%, 178 false alerts, adverse category/recursive evidence and the separate annual/rolling/M5 comparisons remain available.

Original source slides and both notebooks match historical manifest pins. The current DOCX container hash differs; the cause is unknown. Eight public category-table values were cross-checked and still agree. The report was not repinned and no later finding was incorporated. No source research or public result was retrained or rewritten.

`public_assets.py` verifies frozen file and manifest bytes, rejects duplicate/non-finite JSON and checks expected structures/count relationships. Only verified public bytes enter its bounded cache; callers receive independent copies. Missing/corrupt files produce an availability code without private paths or substitute results.

The runtime excludes raw CSV, private notebooks, dated target/prediction arrays, residuals, private plots and restricted advanced scores. No browser download is enabled. Independent publication approval modules and specifications are unchanged. Current-tree source scanning does not certify historical repository distribution rights; that remains a separate owner review before broader distribution.

## Regression and runtime validation

Baseline `unittest` discovery ran ten test methods and produced eight failure plus eight error records, including subtests. Several expected all study pages to be held despite the approved public reporting routes. One old Overview label also disagreed with the active route. These expectations were corrected narrowly; independent approval tests remain active. No baseline test file was removed: both original five-method modules remain, and 23 new test methods were added. Two obsolete integration cases were replaced: approved public routes must render without CSV access, and public Data Foundation must not invoke the separate CFS renderer. The original wrong-service/commit/page/bytes/preview, cross-scope, conditional-approval, unexpected-file and altered-package checks remain. The 48-test count in PR #6 belongs to its separate, reverted implementation; PR #7 removed those additional modules before this branch began. This PR does not delete them from current main or weaken their surviving gate contracts.

The final suite contains **33 passing tests** (13.168 seconds in the integration pre-commit run). It covers retained publication gates, frozen asset tampering/missing files, JSON validation, safe failure handling, independent cache copies, routes and query fallback, supplied revision sanitization, progressive rendering, selected/empty filters, all experiment metrics, secondary views, scenarios, advanced controls, all 28 chart data fingerprints and public staging. An intentional missing-asset case logs a safe availability code. Routine Streamlit bare-test context warnings are not application exceptions.

The source verifier accepts **90 explicitly reviewed files**. The deployable stage contains **14 files**: application entry point, navigation, three public renderers, shared UI, public asset loader, launcher, requirements, Streamlit config and the four JSON assets. Source-only tests, documentation and the README JPEG do not enter production. Unknown ordinary files and linked entries are rejected. The final Docker context preparation also checks this separation.

Clean Linux validation used the digest-pinned official Python 3.12.10 slim Debian filesystem in an isolated CPU-emulated VM, pinned cached wheels and UID/GID 10001. Dependency checking passed. The final 14 guest runtime hashes match the reviewed normalized stage. Actual results:

- Python 3.12.10; non-root UID 10001; assigned PORT bound to `0.0.0.0`.
- Health HTTP 200 and an actual live Streamlit WebSocket render with the 12.48% headline, one chart, zero exceptions and zero downloads.
- All 13 routes rendered; seven default charts in total; zero raw CSV reads.
- Twelve restricted URL probes returned only the application shell or a non-file response, with no source payload exposed.
- Observed first health 7.27 seconds and peak server RSS 88.0 MiB in this emulated smoke run.

These resource observations are not a load test or a prediction of Render latency/capacity. A Docker daemon build was not executed. Actual hosted startup, plan limits, service settings and production WebSocket rendering remain unverified.

## Performance and technical architecture

`app.py` imports only public reporting code and dispatches one selected page. Default chart serialization is reduced from 28 to seven across routes. Overview's full record is not constructed until selected. Secondary operational branches render only their selected view. Expanders contain cheap tables/text; Streamlit still executes those contents. The existing advanced Capstone factory constructs a small four-figure bundle when requested, so universal lazy execution is not claimed.

No new package or external service was added. Requirements, launcher, Render blueprint, Linux constraints, Docker base and original independent analytical gates remain unchanged. Existing build staging now includes the two required public helpers instead of copying research implementation directories.

## Git structure and production safety

The base `69ee443` contains the merged documentation recovery record and the restored application, following rollback PR #7. Refinement remains solely on `enhancement/research-ux-refinement`. The earlier `enhancement/research-platform`, `release/research-platform` and documentation recovery branches are preserved separately; failed release code was not cherry-picked wholesale.

The reviewed change consists of 13 modified tracked files and seven new files: public loader, shared UI, architecture guide, actual README screenshot, chart fingerprint fixture, regression module and this report. The original study implementation and original research output checks each matched all 87 recorded hashes; the original Git checkout remains clean at its prior revision. The older STEP 6A worktree retains its 109 staged paths. GitHub integration is limited to a reviewed commit, enhancement-branch push and PR targeting main. No main merge, Render setting change or deployment is authorized. The commit message and PR title include `[skip render]` to suppress automatic deployment and previews without changing service settings.

Commit title: `feat: refine research dashboard UX, navigation, and technical architecture`. The message body includes `[skip render]`.

## Remaining work and recommended release sequence

1. Review the enhancement PR, actual screenshot gallery, numerical fingerprints and current-tree disclosure scan. Keep the PR unmerged until merge approval is given.
2. At release preparation, recover authenticated Render access and inspect the failed deploy's actual traceback, commit, Python environment, commands, root directory, service configuration and dependency resolution. Record evidence before attributing a cause.
3. Compare the exact proposed SHA and 14-file stage with the actual service settings. Fix only demonstrated incompatibilities; rerun affected tests and clean Linux checks after a material change.
4. Before any separately approved deployment, record the last successful Render deploy ID and SHA, confirm an explicit rollback procedure and avoid an automatic production deployment from an unreviewed push.
5. Require health, actual WebSocket page rendering, all 13 routes, mobile acceptance and disclosure checks on the hosted candidate. A health endpoint alone was insufficient during the previous incident.

The local redesign is complete. Production acceptance and the original Render root-cause investigation remain open until actual service evidence is available.

## Integration safety references

The latest fetched `origin/main` remains `69ee443`; the enhancement starts at that exact revision, with no divergent upstream commits. `render.yaml` remains unchanged with `autoDeployTrigger: "off"`; actual dashboard settings and production SHA remain unverified. Render documents commit skip phrases in [Deploying on Render](https://render.com/docs/deploys) and PR-title skip phrases for [service previews](https://render.com/docs/service-previews) and [preview environments](https://render.com/docs/preview-environments). These controls support the requested review-only integration; they do not establish the cause of the previous failure.
