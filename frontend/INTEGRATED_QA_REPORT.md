# Warehouse IQ — Phase 7 final integrated QA

Evidence reviewed December 8–9, 2026. Local QA only; no release is authorized.

## Executive summary

**NO-GO for standalone production cutover.** Integrated local QA passes after four narrow fixes. All 13 destinations work, but original feature parity is incomplete: an earlier annual-origin chart and two public tables are a P1 gap. Actual static-host release configuration also requires approval and verification.

Authenticated Render evidence now establishes current live SHA and original runtime failure; access is no longer the diagnosis blocker. No commit, push, PR, merge, deployment or production/settings change was performed.

## Confirmed fixes

- Clear stale global evidence when history changes analytical context.
- Add column scopes to archived forecast headers.
- Use supported Zod jitless validation under strict no-eval CSP.
- Correct 45 sampled small-text contrast failures using scoped existing colors.

No redesign, additional analysis or dataset revision. Original Python/Streamlit runtime and accepted public presentation bytes unchanged.

## Final verification after fixes

| Check | Result |
|---|---|
| Python regression | 39 passed |
| Frontend contract suite | 52 passed |
| TypeScript / optimized Windows build | Passed |
| Retained browser groups | 103 passed |
| Integrated browser groups | 36 passed across Chromium, Firefox, WebKit |
| Responsive route scenarios | 156: 13 pages × 4 widths × 3 engines |
| Semantic/geometry findings | Zero in exercised scenarios after fixes |
| Contrast sample | 1,923; minimum 4.51:1; zero findings |
| Clean Linux install/typecheck/static build | Passed |
| Actual Linux static serving | 78 visits / 156 direct+reload loads, zero JS/CSP errors |
| Output disclosure audit | 23 files per build; no detected restricted payload/secrets/paths/source maps |
| Frozen JSON / original runtime | Four JSON and 15 runtime hashes unchanged |
| Accepted Next.js presentation | Byte-identical schema 7, 71,615 bytes |

No tests removed or weakened. Browser groups contain multiple assertions. Later changes are documentation only. Actual Safari and real screen-reader speech remain unverified.

## Verified route inventory

Existing query-based routing contract; no invented file-route structure.

| Workspace | Destination | Widths |
|---|---|---|
| Capstone Overview | ?page=overview | 1440 / 1280 / 768 / 390 |
| Model Performance | ?page=model-performance | 1440 / 1280 / 768 / 390 |
| Research Overview | ?page=research-overview | 1440 / 1280 / 768 / 390 |
| Data Foundation | ?page=data-foundation | 1440 / 1280 / 768 / 390 |
| Demand Trends | ?page=demand-trends | 1440 / 1280 / 768 / 390 |
| Warehouse Explorer | ?page=warehouse-explorer | 1440 / 1280 / 768 / 390 |
| Forecast Reliability | ?page=forecast-reliability | 1440 / 1280 / 768 / 390 |
| Demand Outlook | ?page=demand-outlook | 1440 / 1280 / 768 / 390 |
| Planning Insights | ?page=planning-insights | 1440 / 1280 / 768 / 390 |
| Forecast Horizons | ?page=forecast-horizons | 1440 / 1280 / 768 / 390 |
| Numerical Stability | ?page=numerical-stability | 1440 / 1280 / 768 / 390 |
| Model Strategies | ?page=model-strategies | 1440 / 1280 / 768 / 390 |
| Research Validation | ?page=research-validation | 1440 / 1280 / 768 / 390 |

Internal navigation, global search/no-match feedback, history, state isolation, filter reset, linked chart/table interactions, empty selection, loading, HTTP 503/retry and restricted states passed. Exercised dialogs passed keyboard dismissal and focus restoration.

## Parity and research integrity

Charts: 17 fully migrated, 10 functionally represented, one missing. Tables: 30 fully migrated, 11 functionally represented, two Streamlit-only, five intentionally excluded private publication registers, three missing. Original 28 chart datasets and 51 table datasets remain preserved in Streamlit. Route existence is not full parity.

Populations remain separate; methodology-only pages expose no unsupported results. All frozen JSON resources and values remain unchanged, including unresolved 20.68%. Hash integrity is not independent reproduction.

## Render and hosting

Authenticated live SHA: ebaf8fa7faba5d966a53049066655780ed9a8976, not old prefix 4b7116badb34. Original failure: unguarded PosixPath.is_junction on Python 3.11 in reporting_assets.py:28. Existing source already guards this API; no new Python patch.

Production remains a main-linked Python/Streamlit service, Auto-Deploy On Commit, PR previews Off. Static frontend requires a separately approved host/release plan. Root-origin Linux hosting passes; prefix-only hosting fails. Proposed headers were tested locally, not applied to production.

## Reports and review package

- [Feature-parity matrix](FEATURE_PARITY_MATRIX.md)
- [Research integrity](RESEARCH_INTEGRITY_REPORT.md)
- [Visual/accessibility findings](ACCESSIBILITY_QA.md)
- [Linux hosting validation](LINUX_HOSTING_VALIDATION.md)
- [Authenticated Render assessment and rollback plan](RENDER_READINESS_ASSESSMENT.md)
- [Prioritized remaining issues](REMAINING_ISSUES.md)

The single review ZIP contains these seven reports, a 52-image page/width gallery, relevant interaction screenshots, sanitized verification metadata and checksums. Application bundles, caches, credentials, private registers and raw authenticated dashboard screenshots are excluded.

Next gate: approve focused public parity remediation or an explicit reduced-scope hybrid release; separately authorize Git publication and static-host preview. Complete actual-host verification and rollback rehearsal before production approval.
