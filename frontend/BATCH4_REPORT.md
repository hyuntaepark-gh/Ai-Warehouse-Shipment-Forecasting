# Warehouse IQ — Migration Batch 4 review

December 8, 2026. Status: READY FOR LOCAL VISUAL REVIEW WITH LIMITATIONS.

## Executive summary

Forecast Horizons is implemented as the tenth Next.js workspace. Scope is this page only. Numerical Stability, Model Strategies and Research Validation remain in the original Streamlit application. Batches 1–3 are accepted locally; production readiness and deployment authorization are separate and unchanged.

The page compares research methodology, not measured model performance. M5 and Favorita each support the five saved horizons: 1, 4, 12, 26 and 52 weeks. Dataset/horizon changes update the authored public context, conceptual endpoints and selected-design table only. No numerical scores, measured curves, confidence intervals, private counts or prospective forecast claims were added.

## Workspace implementation

- Compact native dataset select and a visible five-choice horizon radio group. Defaults match Streamlit: M5 / 52 weeks. Live selection feedback identifies both context and restriction.
- Shared origin t, separate DirectRidge and RecursiveRidge paths, selected t + H endpoint and matched evaluation-mask panel. At one week recursion has no later feedback step. Longer paths explicitly describe schematic predicted feedback without plotting a trajectory.
- Comparison contract separates selected dataset/distance, origin-available information, matched observations and changing cross-horizon cohorts.
- Readable pooled-WAPE and mean-origin-WAPE definitions, followed by the exact public FR-HZ-SELECTION six-row table and FR-HZ-METRICS four-row definition table.
- Public interpretation, limitations and exact source references remain visible or accessible through source/method/publication-boundary drawers.
- Research Overview links internally with dataset context; existing route identifiers are retained. Ten shell destinations are internal and three remain explicitly external.

At desktop/tablet widths the methods form a two-column analytical comparison. At 390px all five horizon choices remain visible, methods and definition panels stack, and selected-design rows wrap. The wide three-column metric-definition table scrolls inside its keyboard-focusable region; there is no page-level horizontal overflow. The primary WAPE definitions remain readable above it.

## Research integrity and contracts

The additive version-5 `batch4.horizons` payload is built field by field from frozen public methodology. The exporter never reads private research outputs. Unknown source properties, numerical result fields and the withheld-output register are excluded before serialization. Injected canaries verify the boundary. Strict runtime contracts reject unknown properties, unsupported or duplicate contexts, missing sections and mismatched design identities.

Every one of the ten selected-design contexts is compared with the original Python `selected_rows` function, including the exact source descriptions and clearance status. Metric definitions/source references are checked directly against the original public artifact. Only horizon design parameters are numeric within the new subtree.

Pooled WAPE and mean-origin WAPE remain distinct. The complete_all_origins rule requires identical eligible observations within a selected dataset/horizon pair. Cohorts can differ across horizons; overlapping targets are not independent replication. No interpolation, significance claim or cross-horizon causal ranking is implied.

Accepted nine-page payload fields retain canonical SHA-256 `ced5c44a98a90fdfb9200f726afbcfb99cab216d7a85cd4051b4d344b13c2430`. The existing 20.68% published seasonal-naive mean and its documented source-reconciliation issue are unchanged.

## Verification results

| Check | Result |
|---|---|
| Existing Python regression suite | 39 passed; original tests/fixtures unchanged |
| Frontend contract tests | 36 passed: 30 retained plus 6 Batch 4 tests |
| Existing nine-page browser checks | 71 groups passed (21 + 13 + 8 + 15 + 14) |
| Batch 4 browser checks | 10 groups passed, including all ten contexts, keyboard, drawers, share/reset, source parity, fail-closed handling and retry |
| Responsive geometry | 76 scenarios: ten contexts plus nine existing pages at 1440/1280/768/390px; no document overflow |
| Text contrast sample | 796 sampled text/background pairs, minimum 4.78:1 after caption correction |
| TypeScript | Passed (`tsc --noEmit`) |
| Optimized static build | Passed; 23 output files; disclosure audit passed |
| Fresh original Streamlit evidence capture | All 52 current public table views exactly match accepted baseline |
| Original assets | 28 chart datasets, 51 original table datasets and four frozen public JSON resources preserved |
| Source/runtime gate | 132 reviewed source files; original 15-file Python runtime unchanged |
| Git safety | Existing feature branch and HEAD unchanged; no staging, commit, push, PR, merge or deployment |

The older seven-page canonical-hash test now explicitly projects its original seven-page keys, allowing this additive section while retaining the same expected hash. A separate fixed nine-page hash protects all accepted Batch 3 data. No valid tests were removed, skipped or relaxed.

Browser failure checks inject an unknown numeric score field, unsupported horizon, duplicate configuration, missing Batch 4 section and HTTP 503. Each produces the unavailable state without a timeline or fake score, and Try again recovers. Context selections leave the fetched payload bytes unchanged and issue no write requests. Dialogs trap focus and restore their invoking control on Escape; radio arrow keys, Home, End and Space, native dataset selection and focused evidence regions were exercised. This is practical accessibility QA, not certification.

Visual inspection covered all four requested widths, full mobile/tablet pages and restricted-evidence drawers. Two small timeline captions initially measured 4.23–4.26:1; their scoped text color was darkened and the contrast sample repeated. Screenshots and page checks were refreshed after the final CSS change.

## Preservation and changed files

New: `components/horizons.tsx`, this report.

Updated: exporter and public presentation JSON; strict TypeScript/runtime contracts; source-parity tests; shell routing/share/provenance text; Research Overview internal CTA; scoped horizon styles; metadata; frontend README, data contract, roadmap and historical Batch 3 status note. `verify_public_stage.py` registers exactly the two new reviewed source files.

All original non-frontend files match the accepted pre-Batch-4 source hashes, except that explicit source allowlist registration. Existing Python/Streamlit application, calculations, research fixtures and original renderers are untouched. Public resource SHA-256 fingerprints remain:

- capstone_summary.json: `2aa25925c09a72ddb7f6797c9487d03fd29c63438ed29cad187a5cc29345aa04`
- warehouse_operations.json: `02c6711997082bb4ef2e0213f69ea66c519e9a4d12b332ec5e7df3d2ff599302`
- final_research_methods.json: `c22b52714eeeb9c61f32047ef53f2874915189997a630c69784aada32ebdadde`
- manifest.json: `cfc07a3f785c3fe84db7e908267736bf39932925160b9032558dd7a56786d2d5`

Presentation JSON: 55,178 bytes; SHA-256 `1c7d1422cd0d453376fcf75b2a05845a181e82c6d6e02362b91b93cc503276c3`. The optimized distributable audit reports zero private research files, source maps, credentials or workstation-path findings.

## Review package

`warehouse-iq-migration-batch-4-review.zip` contains an offline `index.html` gallery, before/after images at all four requested widths, selected-context and method/source/restriction states, this report, the current data contract, roadmap, limitations and file-hash manifest. Before frames reuse the matching verified Streamlit baseline; its renderer/public-data bytes are unchanged, supported by the fresh 52-view evidence comparison. The package contains 39 screenshots: four before frames, eight after frames and 27 interaction states, including all ten supported contexts. Archive CRC, per-file SHA-256 hashes, report parity and all offline gallery images/controls were verified. No application source, private datasets, raw logs, caches or unnecessary previous-page images are packaged.

Live review route: `http://127.0.0.1:18600/?page=forecast-horizons`.

## Remaining limitations and review gate

- This is methodology-only. Cleared numerical horizon evidence is unavailable, so scores, private eligible counts and empirical curves are intentionally absent.
- Cross-horizon cohort differences and overlapping targets limit comparisons; the conceptual timeline has no scale or quantitative interpretation.
- The wide metric-definition table requires horizontal scrolling at mobile widths. Tables and source drawers are keyboard accessible; extended screen-reader testing remains outstanding.
- Automated browser QA uses Windows Chromium. Safari/Firefox, physical devices, frontend Linux hosting and formal accessibility certification were not verified in this batch.
- Production Render revision, authenticated failure evidence, production caching/headers and deployment readiness remain unverified; no Render work or production change occurred.
- The existing 20.68% source-reconciliation issue remains unresolved and unchanged.

Recommendation: approve or request focused visual corrections for Batch 4. Stop here. Do not begin the three remaining detail pages, GitHub integration or deployment without explicit authorization.

## Subsequent scope status

Batch 4 is accepted for local migration with documented limitations. This remains its historical review record. See BATCH5_REPORT.md for the current Numerical Stability review; Forecast Horizons data and behavior remain preserved.
