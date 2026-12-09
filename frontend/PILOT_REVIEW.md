# Enterprise workspace pilot — review report

> Stage-specific three-page pilot evidence. The current nine-page migration status and verification are recorded in `BATCH3_REPORT.md`.

December 8, 2026. Status: **READY FOR REFINEMENT REVIEW**. The Next.js architecture and overall enterprise direction are approved. The focused refinements and ten-page roadmap are ready for the next review; implementation of the remaining pages has not started.

## Delivered experience

Capstone Overview, Model Performance and Research Overview run in a separate Next.js / React / TypeScript application. The enterprise shell has a collapsible sidebar, persistent context header, command search, shareable public view state, evidence drawers and mobile navigation. The ten other pages remain visibly external destinations in the existing Streamlit application.

The Overview makes the matched comparison its primary story: 12.48% rolling XGBoost WAPE, 19.00% matched naive WAPE, 6.52 percentage points and 51 network weeks. Four ranked bars open model evidence. Interval coverage and alert precision live below the primary comparison and retain their separate warehouse-week populations. Original source counts remain available without competing with the executive comparison.

Model Performance supports four separate experiments and eight approved experiment/metric combinations. A ranked chart and exact-value table share selection; model drawers retain cohort, information rule and original scores. Sorting changes presentation only. Desktop/tablet filters remain inline, while mobile has an apply/reset sheet and chart/table switch. Reset and browser history work. Selection survives a reload through validated URL identifiers.

Research Overview has dataset context, a searchable four-workstream index, authored methodology diagrams, interpretation, limitations and source drawers. Changing M5/Favorita changes context, not a fabricated quantitative result. Restricted research never reaches the frontend. Other research destinations continue to open Streamlit.

## Design specification as implemented

- Restrained teal identity, neutral light canvas, white analytical surfaces and a dark executive interpretation panel.
- Owned CSS tokens for ink, supporting text, borders, focus, spacing and responsive layout; system typography with no remote font request.
- Desktop sidebar 244px, compact sidebar 72px; below 1024px navigation moves to a modal. At 390px KPIs form two columns, all four research workstreams appear in a two-column grid, filters use a sheet and model views have sticky chart/table controls. Full model names and exact values sit above each bar; the mobile table shows the selected metric without horizontal scrolling.
- Primary headings 30px desktop / 28px mobile, reusable KPI hierarchy and supporting labels with sufficient contrast in the sampled review.
- Bars are keyboard-operable native buttons. Exact values remain available in a semantic table. Desktop shows all approved metric columns; mobile keeps the chosen metric beside the full model name, with other metrics available through Filters. Radix dialogs trap focus, close on Escape and restore invoking focus.
- Clear public-methodology, historical-evaluation, restricted-result and unavailable-data states. No inactive user/avatar/export controls or placeholder analytical actions.

The refinement gallery compares the approved and refined Next.js pilot at matching widths, with 12 updated viewport frames, 12 full-page captures and 25 interaction-state screenshots. The earlier Streamlit comparison gallery remains available separately. Visual review covered all three pages at 1440, 1280, 768 and 390 pixels. The Next.js shell removes Streamlit's framework framing, separates executive and detailed evidence, and creates coordinated selection/filter workflows. The owner has approved the architecture and enterprise direction. This refinement review focuses on the mobile workflows, branding and panel balance rather than reopening the overall design.

## Focused improvements after pilot approval

- Mobile comparison rows use a full-name/exact-value line and a full-width bar below it. Values use tabular numerals; even annual RMSE remains readable at 390px. The table keeps the selected metric visible beside wrapped model names rather than requiring sideways navigation.
- Chart/table controls remain available while scrolling. Switching views brings the analytical content into view, preserves button focus and announces the active view. Linked selection identifies the chosen model. Reset also restores ascending order and the chart view.
- All four mobile research workstreams are visible in a two-column grid. The index reports matching entries out of four; search, keyboard selection and empty recovery remain functional.
- Warehouse IQ is consistent across the sidebar, mobile/desktop header, page browser titles and provenance identity. The original research title/subtitle remain labeled project metadata in provenance. Existing Streamlit branding is preserved.
- Desktop chart/insight proportions and model label sizing are adjusted. Tablet comparison context uses an expandable information rule rather than a narrow competing panel. No data export, analytical result or experiment population changed.

## Verification actually performed

| Check | Result |
|---|---|
| Existing repository Python suite | 39 tests passed; no test removed or weakened |
| New Python export/privacy suite | 12 tests passed |
| TypeScript checking | Passed |
| Optimized static Next.js build | Passed, including pre-export and post-build disclosure gates |
| Existing browser interaction groups | 21 passed; no uncaught browser page errors |
| Focused refinement groups | 8 passed, including all eight mobile experiment/metric combinations, exact table parity, visible workstream access, sticky controls, reset and product metadata |
| Default responsive views | 12 passed; no document overflow, clipped KPI/bar values or unexpected unavailable state |
| Runtime contract failure checks | HTTP failure, invalid schema, duplicate registry and incomplete methodology fail closed; retry recovery verified |
| Practical keyboard review | Chart activation, focus trapping, Escape and focus restoration verified |
| Sampled text contrast | 111 samples; minimum 4.74:1; no sampled text below 4.5:1 |
| Production dependency advisory query | npm audit --omit=dev reported zero known vulnerabilities at review time |
| Public static artifact | 23 output files; no source maps, private research files, credential literals or workstation paths found |

The browser checks include all approved experiment/metric combinations, ranking order, linked table/chart selection, drawers, reset, URL reload/history, copy-link normalization, command navigation, dataset/workstream selection, search empty state, restricted evidence, loading, unavailable data and responsive navigation/filter/table flows. These are local Chromium checks, not a formal accessibility certification or cross-browser certification.

## Research and legacy preservation

The four frozen public JSON resources are byte-identical. Every exported detailed model score is compared against its cleared source; unsupported metrics are absent. The deterministic 19,428-byte presentation payload has SHA-256 `e1fdbe51a9a5e1a14d8c228e3029ae8398f6d7d0b8d9f81ab0d79de5942c58c7`.

All 28 original chart datasets remain reachable under the unchanged regression fixtures. All 51 original table datasets are preserved; a fresh capture of 52 current unique public table views exactly matches the pre-pilot Streamlit baseline (the current UI includes an additional public comparison view).

Of the 95 reviewed files present at the beginning of this phase, only `verify_public_stage.py` changed. The engine, app entry point, renderers, tests, deployment configuration and public resources are byte-identical to that baseline. The verifier explicitly registers the 24 frontend source files, including the new migration roadmap, supports their nested directories and excludes only exact frontend build/cache paths after link checks. Unknown source files still fail closed. The existing Python runtime stage remains 15 files and contains no frontend assets or dependencies.

The pre-refinement snapshot contained 118 reviewed files. This refinement changes only frontend UI/documentation plus the explicit source-inventory registration for `MIGRATION_ROADMAP.md`; the source inventory is now 119 files. Pre-existing uncommitted Streamlit refinement changes remain intact. The branch remains `enhancement/professional-ui-v2`; HEAD remains `badac73331ef4406ef22e51e9f4319633ecf15f2`. No staging, commit, push, PR, merge, deployment or Render configuration change was performed.

## Architecture and operational limits

The pilot is a static Next.js export: Python validates and selects public fields at build time; React validates a strict runtime contract and performs presentation interactions. There is no new API, authentication system, training process or live forecasting service. `DATA_CONTRACT.md` describes each allowlisted population and publication boundary. `README.md` documents reproduction and local serving.

Validation used local Windows, Python 3.12, Node 26 and Chromium. A Linux frontend build, hosting headers/caching, a production domain/base path, Safari/Firefox, physical devices and assistive-technology testing were not verified. The previous Render failure cause and authenticated production state remain outside this pilot; this work does not resolve or assert them. Existing Streamlit links require that separate workspace to be running. Light mode is the approved pilot scope.

The custom horizontal bars demonstrate two coordinated comparison views. They do not constitute migration of all 28 original Plotly charts; the more complex charts in the other ten pages require a separate chart-library and behavior parity decision. Source disclosure scanning is a guardrail, not proof against every possible secret format. The public-only boundary primarily comes from frozen inputs and explicit field construction.

## Risks and migration recommendation

- **P0:** No unresolved blocker found for local review. Production authorization is absent.
- **P1 before any release:** Establish an approved hosting/runtime plan, verify Linux/hosted behavior and resolve existing Render evidence blockers through the separate release process. Never reuse this local readiness conclusion as a production GO.
- **P1 before broader migration:** Owner acceptance of the three workflows and per-page research/data parity plans for the remaining ten pages, especially complex chart interactions and evidence gates.
- **P2:** Broader browser/device and screen-reader validation, longer keyboard sessions, visual tuning at intermediate widths and review of mobile table navigation.

**Recommendation:** Keep the approved Next.js architecture and proceed to a separately reviewed first migration batch after acceptance of these refinements. `MIGRATION_ROADMAP.md` specifies all ten remaining pages, their exact public source paths and methodology table identifiers, chart/table obligations, disclosure rules, component reuse, acceptance cases and priorities. Six small batches start with Data Foundation and Demand Trends, followed by explicit contract, design, functional and research-integrity gates. The roadmap also identifies supporting Overview/Model Performance exhibits still available only in Streamlit, so the pilot is not mistaken for complete feature parity. No remaining page has been migrated or production release authorized.
