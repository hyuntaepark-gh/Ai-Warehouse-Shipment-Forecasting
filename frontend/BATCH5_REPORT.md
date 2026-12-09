# Warehouse IQ — Migration Batch 5 QA and review

December 8, 2026. Recommendation: READY FOR LOCAL VISUAL REVIEW WITH LIMITATIONS.

## Executive summary

Numerical Stability is implemented as the eleventh Next.js workspace. Batch 5 scope is this page only. Batches 1–4 have been accepted locally with documented limitations; Model Strategies and Research Validation remain in Streamlit and have not been migrated. No production or Render change occurred.

The workspace separates the documented V1→V2 matched numerical correction from V3 one-component preprocessing ablation. Two datasets (M5/Favorita), five horizons (1/4/12/26/52 weeks) and five saved configurations provide exactly 50 public methodology contexts. No measured model score, numerical performance delta, failure count, success percentage, component ranking or interaction effect was generated or disclosed.

## Design and interactions

The compact toolbar provides labeled native dataset, horizon and configuration selectors, reset and sources. Defaults match the original app: M5 / 52 weeks / FullControl. A live status line confirms all three selections. Dataset descriptions retain the retail-benchmark population boundary.

Two independent diagrams distinguish evidence types:

- Matched correction: pinned V1 prior run → corrected V2 run. Matching target keys, actuals, masks and complete rows are prerequisites. The diagram remains unchanged when selecting a preprocessing configuration.
- V3 ablation: FullControl reference → selected saved design. FullControl is explicitly identified as a reference with no removal. Each other choice displays its exact component-removal definition, without assigning a measured effect or ranking.

The original four-step numerical review explains frozen references, finite/inverse-transformation behavior, failed-row accounting and matched ranking. The adjacent complete-row contract and restricted-evidence panel distinguish required conditions from observed results. Neither is a pass/fail dashboard.

FR-NS-COMPONENTS preserves all five original rows and meanings: FullControl, NoLog, NoStoreScale, NoStandardization, NoUpperCap. Its keyboard-operable row controls select the same configuration as the toolbar. FR-NS-CHECKS preserves all four original conditions and required-evidence strings. Every condition opens a source-detail drawer without claiming that an experiment passed.

Source, correction, ablation and publication-boundary drawers retain authored references and interpretation limits. Dialogs trap focus and restore it on Escape. Copied links contain only validated display state; reload, back/forward and reset work. Research Overview and its evidence drawer link internally to this page with dataset context. Only Model Strategies and Research Validation remain external in the thirteen-destination shell.

At desktop widths the evidence types sit side by side. Tablet layouts stack the diagrams while retaining a compact toolbar and a two-column review checklist. At 390px all controls and exact table definitions remain readable, the checklist and evidence panels stack, and the ablation diagram uses full-width nodes. Visual review identified an awkward NoStandardization line break in the first mobile diagram; this focused layout correction keeps the saved identifier whole. No page or evidence-table horizontal overflow was observed after correction.

## Research integrity and public contract

Presentation schema version 6 adds only `batch5.stability`. The explicit exporter reads the same four frozen public resources and constructs named fields: public text, two dataset descriptions, five horizon parameters, four authored flow labels, both exact methodology tables and three public source references. No private source file, withheld register, unapproved result object or generic data endpoint is used.

Typed strict runtime contracts require the supported dataset and horizon sets, exact ordered configuration and condition identifiers, correct table identities, string definitions and no unknown properties. Canary tests inject scores, deltas, failure counts, success percentages and unapproved row fields; all are dropped before JSON serialization. Only horizon design parameters are numeric within the new subtree.

The four comparison conditions remain exact:

1. Matched correction requires a pinned prior run, matching complete-row count and verified V1/V2 difference.
2. V3 FullControl uses the same V2 saved complete-case reference and retains the original horizon and strategy.
3. Single-component removal requires reference matching, zero failed eligible rows and a complete successful fraction before full-cohort scoring.
4. Invalid or missing results remain null/unavailable, never zero error or successful runs.

The zero-failure and successful-fraction phrases describe prerequisites, not newly published counts or percentages. Failed-row subsets cannot be ranked against full cohorts. Single removals do not estimate interactions; the study is not factorial. An observed saved numerical correction does not establish a general causal mechanism. This frontend verification checks parity with the authored public record; it does not independently reproduce or measure the restricted experiments.

All accepted ten-page data retain canonical SHA-256 `fb7b736c322a4c310e983d36f16be23db63fe25147df2e9ecbdc6c964b154696`. The existing published seasonal-naive mean remains 20.68%, with its source-reconciliation issue unchanged.

## Completed verification

| Check | Result |
|---|---|
| Original Python regression suite | 39 passed; original tests and fixtures unchanged |
| Frontend contract suite | 43 passed: all 36 retained plus seven Batch 5 tests |
| Existing ten-page browser regressions | 81 groups passed (21 + 13 + 8 + 15 + 14 + 10) |
| Batch 5 browser checks | 11 groups passed |
| Supported context parity | All 50 combinations verified against exact public configuration and condition definitions |
| Responsive geometry | 240 scenarios: all 50 contexts plus ten approved pages at 1440/1280/768/390px |
| Practical keyboard QA | Native selectors, all five configuration rows, eight drawers, focus trap/restore, reset and shared history passed |
| Text contrast sample | 2,020 sampled text/background pairs, minimum 5.02:1, zero findings below 4.5:1 |
| TypeScript | `tsc --noEmit` passed |
| Optimized build | Static export passed; 23 distributable files |
| Disclosure audit | Zero private research files, source maps, credential or workstation-path findings |
| Original Streamlit evidence | Fresh capture of all 52 current public table views exactly matches the accepted baseline |
| Preservation | 28 original chart datasets, 51 original table datasets and four frozen JSON resources unchanged |
| Source/runtime gate | 134 reviewed source files; original 15-file Python runtime preserved |
| Git safety | Existing branch and HEAD unchanged, no files staged |

The browser checks verify every configuration at each of the ten dataset/horizon contexts, unchanged correction-diagram content, exact selected-design wording, both public tables and the absence of score/chart components. All 50 contexts are then exercised at all four widths. Controls, diagram nodes and public table values have no clipping or document overflow. Selected rows and feedback are awaited before subsequent interactions.

Eight malformed contract cases (injected score/failure/success fields, unsupported or duplicated configurations, missing condition, unsupported horizon and missing Batch 5 section) and HTTP 503 fail closed. Try again restores the valid methodology page without a substituted score or success claim. Selector changes do not mutate served evidence bytes and issue no write requests.

All previous tests remain active. The older nine-page golden-hash test now explicitly projects its original keys while retaining its original expected hash; the separate ten-page golden hash protects the complete accepted Batch 4 payload. No valid tests were removed, skipped or weakened.

Visual inspection covered desktop/laptop, full tablet/mobile pages, selected configurations and restricted-evidence drawers. Responsive and interaction checks and screenshots were repeated after the mobile identifier fix. Accessibility review is practical QA, not formal certification.

## Preservation and changed files

New files: `components/stability.tsx`, `BATCH5_REPORT.md`.

Updated: additive public exporter/presentation JSON; strict runtime/types; source-parity tests; shell route, share state and scope text; Research Overview internal link; scoped styles; page metadata; README, data contract, roadmap and historical Batch 4 acceptance note. `verify_public_stage.py` registers exactly the two new source files.

All original non-frontend files match their pre-Batch-5 source hashes except this explicit source allowlist registration. The Python research engine, Streamlit app, original tests, calculations, chart/table fixtures, deployment files and Render settings are untouched. Pre-existing unrelated changes are preserved.

Unchanged public-resource SHA-256 fingerprints:

- capstone_summary.json: `2aa25925c09a72ddb7f6797c9487d03fd29c63438ed29cad187a5cc29345aa04`
- warehouse_operations.json: `02c6711997082bb4ef2e0213f69ea66c519e9a4d12b332ec5e7df3d2ff599302`
- final_research_methods.json: `c22b52714eeeb9c61f32047ef53f2874915189997a630c69784aada32ebdadde`
- manifest.json: `cfc07a3f785c3fe84db7e908267736bf39932925160b9032558dd7a56786d2d5`

Current presentation JSON: 59,126 bytes; SHA-256 `a0cb5ffa605448fc55fe3ce6d6a7f16faac8d5b9bfbf6329e7fb39aca53722d3`.

## Review deliverables

Open `http://127.0.0.1:18600/?page=numerical-stability` for the running local workspace. `warehouse-iq-migration-batch-5-review.zip` contains the offline before-and-after gallery, matching frames at all four widths, selected configurations, method/source/condition drawers, restricted/unavailable states, this report, the data contract, roadmap, limitations and a SHA-256 manifest.

The review package contains 48 screenshots: four before frames, eight after frames and 36 interaction states. Archive CRC, per-file SHA-256 fingerprints, report parity, all gallery image references and the full-page toggle have been verified.

Before frames reuse the corresponding verified Streamlit baseline. The renderer and public data are unchanged, supported by the fresh 52-view table parity capture. Unrelated pages' regression screenshots, raw research data, source code, private output registers, logs, credentials and build caches are excluded from the package.

## Remaining limitations and recommendation

- Restricted numerical experiments are not independently reproduced here. There are no cleared numerical deltas, measured success rates, failure counts, component rankings or error-distribution arrays in this page.
- Saved configuration selection is context inspection only; it is not an ablation runner, simulation or causal test. Matching requirements are necessary conditions rather than evidence that the current context passed them.
- Long source references can require drawer scrolling. QA covers Windows Chromium at four widths; Safari/Firefox, physical devices and extended screen-reader checks remain unverified.
- No formal accessibility certification or frontend production-hosting validation is claimed.
- Authenticated Render failure evidence, deployed SHA, production caching/headers and deployment readiness remain unverified. No production change or Render action was performed.
- The published 20.68% source-reconciliation issue remains unchanged.

Accept Batch 5 locally after visual review or request focused corrections. Model Strategies and Research Validation require a later explicit authorization. Stop here: no staging, commit, push, PR, merge, deployment or Render setting change.

## Subsequent scope status

Batch 5 has been accepted for local migration with documented limitations. This remains its historical review record. See BATCH6_REPORT.md for the final two-page migration review; Numerical Stability data and behavior remain preserved.
