# Warehouse IQ — Phase 8 final remediation and release readiness

December 9, 2026. Baseline: accepted migration batches, Phase 7 integrated QA, feature-parity matrix and screenshot review package.

## Recommendation

**Code readiness: READY FOR REVIEW WITH LIMITATIONS.**

**Independent production cutover: NO-GO.** Missing approved public exhibits have been restored and local regression/build checks pass. Actual frontend hosting, production security/cache behavior, release coordination and rollback rehearsal remain mandatory unexecuted gates. Literal one-for-one Streamlit/Plotly interaction parity is not certified.

No commit, push, PR, merge, deployment, Render setting or production-service change was performed. Branch remains enhancement/professional-ui-v2 at badac73331ef4406ef22e51e9f4319633ecf15f2, with zero staged files. Earlier uncommitted work remains preserved.

## Remediation completed

### Public evidence restoration

- Model Performance includes the original earlier annual-origin WAPE chart: TimesFM 3.0, ETS and Seasonal Naive at 2014/2015, all six original observations.
- The yearly evidence table restores all six rows and seven columns: Model, WAPE (%), MAE, RMSE, Year, Train_Weeks and Forecast_Weeks.
- The pooled evidence table restores all three rows and four columns. It uses the exact source values over 104 network weeks/model; it is not an average of annual percentages.
- Native highlight, source/year/model ordering, reset and keyboard-scroll controls work without altering populations or results. Parent model reset and experiment changes clear supporting filters.
- Original research questions/design/boundary and model-family/role tables are restored in Research Overview.
- Forecast Reliability restores the original Change (pp) ablation column beside unchanged means.
- Visual review caught unreadable wrapping of numerical annual-table cells at 390px. A scoped minimum width and single-line numerical tokens now preserve readable values inside a keyboard-scrollable region; the document does not overflow. Narrow chart scrolling is explicitly explained.

### Python 3.11 compatibility

The original production incident was already confirmed in Phase 7: an unguarded Path.is_junction call on Python 3.11. The original protected public loader already uses a compatibility guard.

Actual Python 3.11.18 Linux execution found a separate unguarded call in deployment/validate_public_data_package.py, producing two original-suite errors. This helper is outside the protected 15-file runtime allowlist. It now guards the optional method and explicitly rejects a package root whose absolute and resolved paths differ. Exact membership, authorization, digest and linked-path checks remain intact.

The missing-method condition was reproduced, all three guarded public loaders succeeded, the 15-file runtime stage succeeded, and the complete Python/frontend suites now pass in Python 3.11. New tests cover exact bytes and rejection of a linked root. No Python research calculation or protected runtime file was changed.

### Practical accessibility corrections

Expanded axe review found additional small-text contrast failures, duplicate unnamed complementary landmarks, an invalid definition-list child, and labels on generic containers. Scoped colors, explicit landmark names, valid dt/dd grouping and named group roles resolve the confirmed findings without redesigning components.

Keyboard navigation, evidence focus trap/restore, query history, filter reset, loading/HTTP failure/retry, empty and restricted-evidence states remain verified. No accessibility certification is claimed.

## Final executed verification

| Check | Executed result |
|---|---|
| Windows Python 3.12.10 original suite | 39 passed |
| Windows frontend suite | 62 executed: 61 passed, 1 skipped (symlink creation privilege unavailable) |
| Linux Python 3.11.18 original suite | 39 passed |
| Linux Python 3.11.18 frontend suite | 62 passed; no skips |
| Retained browser suites | 103 groups passed across all eight suites |
| Integrated browser suite | 36 groups; 156 page/width/engine scenarios; zero final semantic or geometry findings |
| Phase 8 targeted browser suite | 21 groups; restored chart, exact tables, selectors/reset and unknown-field rejection |
| TypeScript / optimized Windows static build | Passed |
| Clean Linux install / TypeScript / optimized static build | Passed; 151 reviewed source inputs; 23 distributable files |
| Actual Linux static serving | 78 visits / 156 direct-and-reload loads across three engines; zero JS/CSP violations |
| Additional Linux checks | Expanded annual chart/table and static 404 pass strict CSP; unknown paths return HTTP 404 |
| axe-core accessibility | 26 page/width audits; zero automatic violations |
| Authored-text contrast | 2,141 samples; minimum 4.51:1; zero findings |
| Production-dependency npm advisory audit | Zero reported vulnerabilities at check time; not a security guarantee |
| Public-data/build disclosure | Passed on Windows and Linux; no detected restricted files, secret/path matches or source maps |

Browser versions: Chromium 158.0.8127.108, Firefox 159.0 and Playwright WebKit 27.2. All 13 destinations were tested at 1440, 1280, 768 and 390px. Browser group counts are grouped checks, not assertion totals.

No existing test was removed. One existing golden comparison excludes the new additive phase8 section; its expected hash is unchanged. Ten new frontend tests cover restored source values, aggregation rules, private-canary exclusion, package compatibility/link rejection and a complete schema-7 golden hash.

A retained browser locator was made specific to the accessible ranking-control name after new legend buttons made its generic CSS locator ambiguous; the assertion remains intact. Some concurrent browser runs hit boot-screen timeouts during heavy builds. All eight retained suites were then executed serially with unchanged assertions/timeouts and passed. Failure evidence is retained outside the repository; it is not silently counted as a pass.

## Updated parity assessment

[Complete 28-chart / 51-table matrix](PHASE8_FEATURE_PARITY.md).

| Inventory | Fully migrated | Functionally represented | Intentionally excluded | Missing public exhibit |
|---|---:|---:|---:|---:|
| Original 28 chart datasets | 18 | 10 | 0 | 0 |
| Original 51 table datasets | 35 | 11 | 5 | 0 |

The five exclusions are publication filename registers, not newly withheld approved public results. Original Streamlit retains all 28 charts and 51 tables.

This establishes approved public **evidence coverage**. Relocated exhibits and purpose-specific controls account for functionally represented entries. Generic all-column ordering and original Plotly pan/zoom/hover workflows are not identical on every page. An exhaustive control-for-control parity certification remains unavailable; workflow acceptance or focused remediation is required before claiming literal full functional parity. Preserving Streamlit is part of the current boundary.

## Research integrity

All four frozen source JSON resources retain their Phase 7 hashes. All 15 protected runtime files retain their Phase 7 hashes. The original chart fixture is unchanged. Every schema-7 presentation section is semantically identical; only schemaVersion and the explicit new phase8 section change.

Schema 8 is 76,382 bytes, SHA-256:
8fd65b3289fa26a41b13add9d63bac12ec8e9e4ea689a75724a9934333e4dd0f

Rolling remains 51 matched network weeks; annual remains 52 network weeks; recursive remains 36 warehouse-weeks excluding Warehouse J. Earlier development origins are separate from these comparisons. Original earlier-year row membership, order, precision, training windows and pooled definitions are preserved.

Methodology workspaces still expose no private empirical scores, sample counts, confidence intervals, effect sizes, significance, rankings or winners. Saved scenario selection changes assumptions only. P90 remains a historical training-demand threshold, not capacity. The unresolved published seasonal-naive mean of 20.68% remains unchanged.

Strict allowlists exclude unknown fields before serialization; runtime schemas reject nested private canaries and recover through the real retry flow. Build audits provide additional checks, not a mathematical guarantee of every possible confidential-value absence. Artifact hashes do not establish independent reproduction.

## Hosting and performance

Clean Node 26.13.1/npm 11.20 Linux build ran as UID 1000 with read-only public inputs/root and fresh temporary dependencies/cache. The official pinned image and Python compatibility evidence are retained in local QA metadata. Python 3.11.18 tests use freshly resolved public dependencies, not an exact reconstruction of the historical production environment.

Root-origin hosting passes. Prefix-only /warehouse/ fails due to root-relative chunks, data and branding; this is a documented unsupported configuration, not a passing base-path test. No base-path redesign was made.

The local Linux profile verifies revalidation for HTML/data, immutable fingerprinted assets, self/hash-only scripts without unsafe-eval or script unsafe-inline, nosniff, frame denial, referrer and permissions policies. CSP hashes include error HTML bootstraps. These are tested requirements, not production settings.

Final artifact: 23 files / 1,150,058 bytes; all JavaScript 917,486 bytes. Public presentation gzip estimate: 14,687 bytes (compression estimate, not a verified production response). Local unthrottled page-ready measurements: median 52.0ms, maximum 205.1ms across 26 visits. These are not Core Web Vitals, real-device performance, a load test or a network SLA. No speculative performance architecture changes were introduced.

## Unavailable/manual verification

- Actual Safari is unavailable on the Windows host; Playwright WebKit is compatibility evidence, not Safari certification.
- No actual VoiceOver/NVDA/JAWS/Narrator speech-output journey was completed. Narrator is present but no supported speech-output testing path was available. No screen-reader pass is claimed.
- axe retains eight page/width incomplete color-contrast review entries (overlap/background/SVG situations); zero automatic violations does not convert those entries to passes. Sampled authored-text checks and screenshots supplement them, but actual assistive-technology and graphical/selected-state review remain release work.
- Physical touch hardware, high-zoom combinations, production throttling/load and actual HTTPS/CDN/HSTS/header behavior are unverified.

## Portfolio and repository presentation

Root README now distinguishes Warehouse IQ product branding from original research metadata, introduces the Next.js workspace, links architecture/parity/hosting reports and corrects obsolete deployment-cause claims. Frontend README gives current thirteen-page setup, test commands and source boundaries. Architecture and hosting documents separate preserved research logic from static presentation. Historical batch/Phase 7 reports remain unchanged as dated evidence; the roadmap points to current Phase 8 status.

## Future commit hygiene — no staging performed

Eligible after separate review: intended frontend source, deterministic public presentation, pinned package/lockfile, contract tests and relevant documentation; root README/source allowlist; the narrowly fixed non-runtime package validator.

Exclude frontend/node_modules, .next, out and tsbuildinfo; Python caches; environment/secret files; private research inputs and approval packages; raw authenticated Render logs/screenshots; external QA browser binaries, dependency caches, scripts with workstation paths, duplicate screenshots and ZIP/build outputs. Existing ignore rules and the explicit source gate cover those locations; review the exact staged list again before any future commit.

Earlier uncommitted Streamlit/runtime/design changes predate Phase 8 and were not modified here. They must not be accidentally included by a blanket stage operation. Existing runtime/public integrity guarantees are measured against the accepted Phase 7 baseline, not against the older HEAD tree.

## Remaining issues and release gates

| Priority | Remaining blocker / limitation | Required evidence |
|---|---|---|
| P1 | Actual frontend host/release architecture not configured or verified | Approved separate static preview, correct build/publish/toolchain and public companion URL; preserve Streamlit |
| P1 | Production routing/assets/JSON/HTTPS/CDN/CSP/cache/header behavior unverified | Actual-host direct refresh, 404, asset and disclosure checks; atomic publish proof |
| P1 | Effective Render/blueprint drift and main auto-deploy coordination | Fresh authenticated pre-release settings/live-SHA snapshot and approved release procedure |
| P1 | Production rollback not rehearsed | Known-good immutable artifact/domain plan and retained functioning companion |
| P2 | Literal legacy interaction parity not certified | Explicit workflow acceptance or focused public control remediation |
| P2 | Actual Safari and speech-output accessibility unavailable; incomplete manual axe review | Supported environment/device checks or explicit acceptance of remaining limits |
| P2 | Root-origin-only architecture | Approved root-origin host; separately scope any future subpath implementation |
| P2 | Existing 20.68% source reconciliation | Authoritative source resolution; retain disclosure until then |

No confirmed P0 disclosure or destructive production change was found within tested scope.

The Phase 7 authenticated Render snapshot recorded live SHA ebaf8fa7faba5d966a53049066655780ed9a8976 on December 8, 2026, and a main-linked Python web service with Auto-Deploy On Commit and PR previews Off. Phase 8 did not re-inspect or modify the service; that snapshot is not a claim about a freshly verified current revision.

## Exact next gate

Review this remediation and the updated matrix. Decide required legacy-control acceptance and complete Safari/assistive-technology review where supported. Separately authorize Git preservation and an actual static-host preview. Reconfirm effective production settings/revision, validate the preview and rehearse rollback before requesting production approval. Do not replace the existing Streamlit start command with static output.

[Hosting and rollback procedure](HOSTING.md) · [Architecture](ARCHITECTURE.md) · [Public data contract](DATA_CONTRACT.md) · [Phase 7 historical baseline](INTEGRATED_QA_REPORT.md).

Independent production cutover remains **NO-GO**.
