# AI Warehouse Shipment Forecasting — Professional UI/UX 2.0

Review date: December 7, 2026, America/New_York. Working branch: `enhancement/professional-ui-v2`. Verified main/base revision: `4b7116badb349b93da678e239cd8e7a65f4738da` (merged PR #10). This implementation remains uncommitted and unpublished, pending the user's visual approval.

## Executive summary

The active application is rebranded as **AI Warehouse Shipment Forecasting**, with **Supply Chain Forecasting & Decision Intelligence** as its subtitle and **Capstone & Advanced Research Platform** as its classification. The redesign retains Streamlit and the previous reduction in information density while substantially changing the workspace, original vector identity, dark navigation rail, KPI hierarchy, analytical panels, tables and research diagrams.

The design combines an organized technical workspace, restrained typography and surfaces, and clear analytical comparisons. It uses no third-party logos, image-generation service, new application dependency or frontend migration. No commercial SaaS, authentication, upload, payment or new research feature was introduced.

**Final decision: READY FOR REVIEW WITH LIMITATIONS.** The actual local application, screenshot gallery, tests and clean Linux execution support design/code review. Full dark mode, physical-device and complete accessibility certification remain outside the completed validation. The original Render failure cause and actual production SHA are still unverified. No production-readiness claim, commit, push, merge or deployment is made.

![Actual local redesigned Overview](../docs/images/research-overview.jpg)

## Independently verified baseline

Latest main was fetched before branch creation. PR #10 had been merged, so its completed progressive-disclosure implementation is part of this branch's clean base. A new worktree preserves the earlier enhancement branches and unrelated local research work. The previous failed PR #6 and rollback PR #7 remain in Git history; their deployment configuration was not reapplied.

A fresh baseline run passed all 33 applicable tests in 12.750 seconds. The current Overview already rendered one chart by default; seven charts appeared across default routes. All 13 local pages were captured before editing at 1440 and 390 pixels, producing 26 fresh baseline images. The current public site was inspected read-only and showed the merged Warehouse IQ research interface. That observation does not authenticate its deployed SHA or Render settings.

The earlier platform/release-readiness reports are absent from current main because their implementation was reverted; their history remains on the preserved enhancement branch. The current production-recovery and research-refinement reports were reviewed. Historical counts of 48 tests, 53 default tables and 28 default charts describe earlier revisions, not this baseline. All 28 original chart datasets remain the separate research-preservation target.

## Design system and application shell

| Area | Implementation |
|---|---|
| Identity | Original geometric warehouse/forecast SVG used in sidebar and actual favicon; full official name in Overview, browser title, About and footer |
| Color | Canvas #F6F8FB; surfaces #FFFFFF; text #172033; supporting text #475569; border #E2E8F0; accent #087F8C; navigation #111C2D |
| Semantic states | Success #16805A, warning #946016, error #C24141, information/focus #2563EB; text labels accompany color |
| Typography | Local system sans-serif stack; no new external typeface; compact metadata, clear h1/h2 hierarchy and tabular analytical numerals |
| Spacing | Shared 4/8/12/16/24/32/48 scale, bounded flexible content, consistent surfaces/radii and restrained shadow |
| Navigation | 264px native collapsible dark sidebar; original CSS-masked line icons, full labels, active/hover/focus states, real repository link and disclosure information |
| KPI system | Connected responsive metric strip; primary outcome emphasis, explicit units/context and smaller long contextual values |
| Chart workspace | Shared white analytical panel, experiment captions, subtle grids, stable model/warehouse colors, hover, zoom, reset and legend controls |
| Tables | Semantic HTML, numeric alignment, explicit row ordering, missing-value labels and labeled keyboard-scroll regions; no export control |
| Methodology | Numbered reusable process rail, saved-horizon indicators, contextual dataset/protocol controls and mobile stacking |
| Status | Public historical results versus public methodology/restricted quantitative results; essential limitations remain visible |

`research_ui.py` centralizes presentation tokens and reusable components. Existing route keys, query slugs and analytical functions remain compatible. Native widgets remain responsible for interactions. CSS targets owned classes/st-key containers; a small isolated framework adapter covers the main block container, sidebar accessible label and sidebar caption. Generated framework class names are not targeted. This adapter requires visual verification when upgrading Streamlit.

The light analytical workspace is the supported appearance, paired with a dark navigation rail. A full dark theme was evaluated and deferred because the custom diagrams, chart surfaces and evidence components would require separate comprehensive theme validation. There is no decorative or nonfunctional custom theme toggle. Native framework settings remain accessible.

## Page-by-page redesign

All listed pages passed rendering checks at 1920, 1440, 1280, 768, 390 and 360 pixels. Capture identifiers use the page slug, such as `1440-model-performance.jpg` and `390-model-performance.jpg`, in the gallery's before/after folders.

| Page / capture slug | Original visual problem | New layout and analytical interaction | Research preservation |
|---|---|---|---|
| Capstone Overview / capstone-overview | Equal emphasis on dataset counts; primary evidence and caveats separated vertically | Balanced outcome/scale/reduction/coverage strip; dominant comparison with adjacent finding/limitation panel; three purposeful research links | One default chart; complete nine-chart record and all methodology remain selectable |
| Demand Trends / demand-trends | Flat filter/KPI/chart hierarchy | Selected-warehouse toolbar, cohesive strip, framed variability chart and concise finding | Actual saved CV, seasonality and restricted time-series boundary retained; no invented trend curve |
| Warehouse Explorer / warehouse-explorer | Local/network evidence visually similar | Selected scope explicitly labeled; accuracy/variability view, stable warehouse colors and exact secondary evidence | Naive control, empty selection, local populations and separate network reference retained |
| Model Performance / model-performance | Controls and comparisons lacked a strong analytical surface | Aligned experiment/metric/view controls, primary outcome strip and one chart panel | Rolling/annual/M5/recursive remain separate; earlier origins, category and feature evidence remain reachable |
| Demand Outlook / demand-outlook | Long dates competed with analytical outcomes | Smaller contextual date typography, selected protocol, framed comparison and historical origin context | Archived 2017 outputs remain historical; no unsupported dated actual/forecast trace |
| Planning Insights / planning-insights | Alert tradeoff lacked visual priority | Recall, precision and false alerts together; finding before selectable risk/interval/scenario evidence | 24 captured cases, 178 false alarms and unitless scenario assumptions retained; no business savings claim |
| Forecast Reliability / forecast-reliability | Coverage context fragmented across blocks | Cohesive coverage strip, visible A/C caveat, clear selected evidence panel and target annotation | Coverage is distinct from accuracy; unfavorable warehouse evidence and calibration limits remain |
| Data Foundation / data-foundation | Six isolated boxes did not explain lineage | Numbered six-stage research process with concise stage definitions; dictionary and full methodology secondary | Population counts, overlapping quality checks and independent CFS governance retained |
| Research Overview / research-overview | Generic workflow cards with limited track comparison | Compact methodology process and optional Capstone/Advanced scope comparison | Methods only; no restricted scores or inferred winners |
| Forecast Horizons / forecast-horizons | Method steps did not read as a temporal design | Saved-horizon indicator and selected direct/recursive workflow | Five original horizons; dataset/cohort boundaries retained; indicator is not an empirical curve |
| Numerical Stability / numerical-stability | Preprocessing selection and propagation explanation weakly connected | Selected configuration, horizon indicator and ordered propagation/safeguard flow | Controlled correction versus ablation distinctions retained; no causal or empirical invention |
| Model Strategies / model-strategies | Strategy workflow looked identical to unrelated pages | Dataset/protocol toolbar and eligible-candidate/selection/evaluation sequence | V3 references and R16 meta-model families remain distinct; absent scores stay absent |
| Research Validation / research-validation | Inference context and verification types competed for attention | Family/block controls, paired-origin process and concise limitation label | V3/R19 and primary/sensitivity inference remain separate; reproduction/prospective claims remain qualified |

Verified visual defects corrected during review included the old Data Foundation box layout, repeated Research Validation limitation prefix, long KPI typography and transient sidebar frames in the embedded screenshot surface. Final desktop captures use an isolated local Chromium session with real fixed viewports. Browser tooling was installed only in the external QA directory; application dependencies were not changed.

## Technical improvement status

| Requested item | Status | Evidence / remaining limitation |
|---|---|---|
| 1. Actual Render deployment commit verification | Not resolved | Public page observed; no authenticated deploy record or original traceback |
| 2. README modernization | Resolved | Official name/subtitle, actual screenshot, research/methods/architecture/run/test/disclosure/release guidance |
| 3. Active versus legacy paths | Resolved | Public-only dispatcher verified; original restricted analytical modules remain unimported and preserved |
| 4. Research naming consistency | Resolved | Current UI uses Capstone Research and Advanced Research; formal source titles/history preserved |
| 5. Public disclosure | Resolved for reviewed candidate | Four frozen assets, no private loaders/downloads, existing independent gates unchanged; no historical-rights certification |
| 6. Main information density | Resolved | One Overview chart and seven default route charts retained; complete research depth remains conditional |
| 7. Direct page links | Resolved locally | Existing 13 slugs, native callbacks, refresh/back/forward and invalid fallback checked |
| 8. Mobile UI | Resolved locally | All 13 pages at six widths, mobile navigation and evidence interaction; physical devices not tested |
| 9. Application rebranding | Resolved locally | Current UI, browser title, SVG/favicon, About/footer, launcher description and current guides use official name |
| 10. Design maintainability | Resolved | Shared token/component/diagram system; small documented framework CSS adapter |
| 11. Performance | Partially resolved | Conditional chart execution retained; public cache unchanged; Linux resource observations below, no load test |
| 12. Accessibility | Partially resolved | Labeled controls, native focus, h1/h2 active sections, keyboard table scrolling and text/status context; no full audit/certification |
| 13. Production deployment risks | Not resolved | Original failure cause, actual settings/SHA, hosted limits and candidate acceptance remain open |

## Research integrity and disclosure

All four public JSON files are byte-identical to the verified base and retain their frozen SHA-256 values:

| Asset | SHA-256 |
|---|---|
| capstone_summary.json | `2aa25925c09a72ddb7f6797c9487d03fd29c63438ed29cad187a5cc29345aa04` |
| warehouse_operations.json | `02c6711997082bb4ef2e0213f69ea66c519e9a4d12b332ec5e7df3d2ff599302` |
| final_research_methods.json | `c22b52714eeeb9c61f32047ef53f2874915189997a630c69784aada32ebdadde` |
| manifest.json | `cfc07a3f785c3fe84db7e908267736bf39932925160b9032558dd7a56786d2d5` |

All 28 original chart data fingerprints remain reachable. Source-isolated table reconciliation captured 51 unique baseline table datasets across primary and secondary views. All remain accessible in the new rendering. Fifty have identical cell text; one table now explicitly labels previously absent cells Not reported. Normalizing only those missing labels reconciles all 51; numerical cells are unchanged. One new nonnumerical track-scope comparison explains existing Capstone/Advanced boundaries, yielding 52 unique table datasets in the captured views.

Original findings remain 12.48% versus 19.00% rolling WAPE, separate annual TimesFM 12.35%, separate M5 XGBoost 4.57%, empirical coverage 90.82%, recall 100%, precision 11.88% and 178 false alerts. The 6.52-point difference is explicitly percentage points. Local errors, unfavorable category/recursive findings, calibration cohorts and retrospective selection limits remain available. No model retraining, result modification, new forecasting trace, SHAP magnitude or business outcome was introduced.

The artifact loader, frozen pins and independent publication/approval modules remain unchanged. Restricted raw records, notebooks, dated targets/predictions, residuals and advanced empirical scores remain excluded from UI, tooltips, query inputs, downloads, public assets and runtime. Public sources are cited without private local paths. Repository-history distribution rights remain a separate owner responsibility. The earlier DOCX container hash mismatch is historical evidence, not repinned or claimed resolved; this work uses frozen public reporting.

## Automated testing and Linux compatibility

The complete applicable baseline suite had 33 passing tests. No test was deleted, skipped or weakened to obtain a pass. Branding/title expectations, h2 section queries and stage count were updated to the specified behavior; all original research and approval assertions remain. Four new behavioral tests cover current-page identity, actual evidence sorting, mixed/missing ordering and self-contained SVG staging. The final suite has **37 passing tests** (17.054 seconds in the final run), with zero failures, zero errors and zero skips.

The earlier 48-test count belongs to the implementation reverted by PR #7. The restored ten-test suite was expanded to 33 in merged PR #10; this branch expands it to 37. Baseline and final test receipts are retained externally. The intentional corrupt/missing public-asset test produces a sanitized diagnostic; routine bare-test Streamlit warnings do not indicate application exceptions.

The reviewed source inventory contains **92 files**. Runtime staging contains **15 files**, adding only `assets/brand-mark.svg` to the previous 14-file public stage. No new application package, requirements, Render blueprint, Linux constraint, paid service or hosting plan was added. The launcher changes only its description. Source-only docs/tests and the single actual README image remain outside the runtime.

The final stage was executed in an isolated Linux VM using the digest-pinned official Python 3.12.10 slim Debian filesystem and pinned cached wheels. Dependency checking passed. Actual final results: UID 10001, assigned PORT on `0.0.0.0`, health HTTP 200, live WebSocket render with one chart and the 12.48% headline, all 13 routes, zero raw CSV reads, zero downloads and 12 restricted URL probes. All 15 guest runtime file hashes match the reviewed normalized stage. Observed first health was 7.103 seconds and peak server RSS 95.1 MiB in CPU emulation.

A Docker daemon build and authenticated Render validation were not performed. These observations are not production latency/capacity or load-test results. Host browser testing used Streamlit 1.66.0; the clean Linux constraints use 1.67.0. Both exercised the candidate's public rendering. Secondary charts remain conditionally selected, and the immutable public cache remains in use. Expanders still execute cheap content; the existing advanced Capstone chart factory is not universally lazy.

## Browser visual validation and reviewer assessment

The deliverable gallery contains 26 fresh baseline and 78 final redesigned viewport images: all 13 pages at 1440/390 before, and all 13 at 1920/1440/1280/768/390/360 after. Embedded browser captures were inspected first; final fixed-viewport Chromium captures avoid a screenshot-surface sidebar animation artifact. Each final route/width checks expected chart count, no application exception, no old current UI branding and no document horizontal overflow. Native navigation, direct URLs, filters, table ordering, advanced controls and keyboard evidence scrolling were exercised separately. Viewport screenshots are not complete page exports; secondary details remain in the actual app.

The light workspace/dark navigation combination was reviewed on desktop, tablet and mobile. Complete dark appearance is not implemented or claimed tested. Physical touch devices, exhaustive assistive technology, all browsers and production-specific behavior were not certified. Chart labels on the narrowest screens still require careful reading; supporting tables intentionally scroll within their regions. Important limitations remain visible rather than concealed to obtain a cleaner screenshot.

The following **reviewer assessments** use a five-point scale with half steps. They are informed by actual paired 1440/390 captures, not a user study or objective performance measurement. Each cell is before → after. H=visual hierarchy, C=information clarity, T=typography, L=layout, V=chart readability, I=interaction usability, D=design consistency, R=responsive behavior, F=research discoverability. N/A means that page intentionally has no primary empirical chart; its authored diagram contributes to layout and clarity scores.

| Page | H | C | T | L | V | I | D | R | F |
|---|---|---|---|---|---|---|---|---|---|
| Capstone Overview | 3→4.5 | 4→4.5 | 3→4 | 3→4.5 | 3.5→4 | 3.5→4 | 3→4.5 | 3.5→4 | 4→4 |
| Demand Trends | 3.5→4 | 4→4 | 3→4 | 3→4 | 3.5→4 | 3.5→4 | 3→4.5 | 3.5→4 | 4→4 |
| Warehouse Explorer | 3→4 | 4→4 | 3→4 | 3→4 | 3.5→4 | 3.5→4 | 3→4.5 | 3→4 | 4→4 |
| Model Performance | 3.5→4.5 | 4→4.5 | 3→4 | 3→4 | 3.5→4 | 4→4.5 | 3→4.5 | 3→4 | 4→4 |
| Demand Outlook | 3→4 | 4→4 | 3→4 | 3→4 | 3.5→4 | 3.5→4 | 3→4.5 | 3→3.5 | 4→4 |
| Planning Insights | 3.5→4.5 | 4→4.5 | 3→4 | 3→4 | 3.5→4 | 3.5→4 | 3→4.5 | 3→4 | 4→4 |
| Forecast Reliability | 3.5→4.5 | 4→4.5 | 3→4 | 3→4 | 3.5→4 | 3.5→4 | 3→4.5 | 3→4 | 4→4 |
| Data Foundation | 3→4.5 | 3.5→4 | 3→4 | 3→4.5 | N/A | 3.5→4 | 3→4.5 | 3.5→4 | 4→4.5 |
| Research Overview | 3→4 | 3.5→4.5 | 3→4 | 3→4.5 | N/A | 3.5→4 | 3→4.5 | 3.5→4 | 3.5→4.5 |
| Forecast Horizons | 3→4 | 3.5→4.5 | 3→4 | 3→4.5 | N/A | 3.5→4 | 3→4.5 | 3.5→4 | 4→4 |
| Numerical Stability | 3→4 | 3.5→4 | 3→4 | 3→4 | N/A | 3.5→4 | 3→4.5 | 3→4 | 4→4 |
| Model Strategies | 3→4 | 3.5→4 | 3→4 | 3→4.5 | N/A | 3.5→4 | 3→4.5 | 3.5→4 | 4→4 |
| Research Validation | 3→4 | 3.5→4 | 3→4 | 3→4 | N/A | 3.5→4 | 3→4.5 | 3→4 | 4→4 |

Global reviewer assessment: brand consistency 3→4.5, professional appearance 3→4.5, accessibility 3→3.5, maintainability 3.5→4, research integrity 4.5→4.5. No perfect scores are assigned. The strongest improvement is the consistent shell and method/analytical hierarchy; mobile chart density, the small framework CSS adapter and incomplete accessibility/dark-theme validation remain limitations. Palette contrast calculations identified muted #64748B text on the canvas at 4.47:1; it was replaced with #52647C, giving 5.68:1. Primary text measures 15.29:1, sidebar supporting text 8.30:1 and both research status badges exceed 6:1 for their declared backgrounds. These checks cover authored token combinations, not every framework state. These scores do not represent independent human evaluation; one implementation agent performed the review.

The final role-based review considered design consistency, enterprise component maintenance, BI metric clarity, supply-chain proxy limitations, statistical cohort boundaries, recruiter-facing project explanation and production safety. No sub-agent or independent external reviewer was used. Review readiness therefore does not replace owner approval or hosted acceptance.

## Deployment readiness and rollback preparation

Local revision is an uncommitted worktree based on `4b7116b`; GitHub main contains merged PR #10 at that revision when last verified. No UI/UX 2.0 revision is published on GitHub. The actual currently deployed revision remains unverified despite observing the public page.

The current `render.yaml` still declares manual deployment, Python 3.12.10, constrained dependency install/check, guarded staging, assigned PORT and the existing health endpoint. Actual dashboard commands, branch, build filters, auto-deploy settings, plan and runtime resources require authenticated inspection. The earlier PR #6 release failed across all 13 page bodies despite healthy HTTP status; PR #7 restored the previous runtime. That incident's exact exception is unknown. No presumed package or Python cause is reported fixed.

Before any authorized release: inspect failed and last-successful deploy logs/IDs/SHAs; compare actual commands/root/Python/dependencies/environment with the reviewed source and 15-file stage; record the actual successful rollback target; validate a separately approved hosted candidate using health plus live WebSocket content, all 13 routes, mobile and disclosure checks. Obtain explicit approval before committing/pushing, merging or deploying this redesign. No staging/preview environment, production load test or paid resource was created.

## Final Git status and review handoff

Working branch: `enhancement/professional-ui-v2`. No deleted files. Expected modifications cover theme, app/navigation, three public renderers, shared UI, launcher description, public-stage verifier, Linux smoke/title expectations, regression tests, README/current guides and the one actual README screenshot. New files are the original `assets/brand-mark.svg` and this report. Temporary tooling, screenshots/gallery, logs and runtime stages remain outside the checkout. Original research assets, gate modules, other worktrees, release and rollback history are preserved.

Recommended commit message: `feat: rebrand and redesign AI Warehouse Shipment Forecasting research platform`.

Recommended PR title: `AI Warehouse Shipment Forecasting — Professional UI/UX 2.0`.

The working tree is intentionally uncommitted for approval. Final changed-file inventory, full test output, screenshot/interaction receipt, table reconciliation, source/runtime hashes and Linux log are retained with the local QA deliverable. No force push, history rewrite, commit, push, main merge, Render setting change or production deployment was performed.

Final inventory: 17 modified tracked files, two new files (`assets/brand-mark.svg`, this report), zero deleted files and no staged changes. The 78 final image dimensions and eight browser interaction checks passed. Current source contains 92 reviewed files; all 15 runtime hashes match the final Linux execution.
