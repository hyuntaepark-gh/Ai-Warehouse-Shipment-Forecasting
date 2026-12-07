# Warehouse IQ production release report

Date: 2026-12-07, America/New_York. This report records the actual release attempt and production incident, rather than treating the preceding local audit as production acceptance.

## Executive summary and decision

**DEPLOYMENT FAILED.** The reviewed release was committed, pushed and integrated into GitHub main through PR #6. The public application then displayed the new navigation but failed to render the body on all 13 routes. Its health endpoint still returned HTTP 200. No successful production release or exact deployed SHA is claimed.

A normal revert commit and PR #7 restored remote main to the exact pre-release source tree. The enhancement and release commits remain intact on their branches and in history. No force push or history rewrite occurred. The previous public presentation subsequently recovered and all 13 routes rendered without server exceptions. Authenticated Render access is still required to inspect the failed revision’s logs, establish the exact deployed commit and complete a corrected deployment.

## GitHub release and rollback record

| Item | Verified value |
|---|---|
| Repository | https://github.com/hyuntaepark-gh/Ai-Warehouse-Shipment-Forecasting |
| Intended production branch | main; actual Render branch setting not yet inspected |
| Feature commit | `257fc3c1e95bd815a77c17aee99dfe332d35bc34` |
| Feature message | `feat: finalize Warehouse IQ research platform and production readiness` |
| Release PR | [#6](https://github.com/hyuntaepark-gh/Ai-Warehouse-Shipment-Forecasting/pull/6), merged |
| Integrated application revision | `c4caba53789e03a426738259a95760d712260d8c` |
| Pre-release source revision | `e7fe59b2450f129613ccbce0f30f5847810920e5` |
| Revert commit | `3af62b9971ed9a11e910d0c8336286b62123777e` |
| Rollback PR | [#7](https://github.com/hyuntaepark-gh/Ai-Warehouse-Shipment-Forecasting/pull/7), merged |
| Remote main after rollback | `bd81ec40bf5e5009037155e2f54f1aae465b34b7` |
| Rollback tree comparison | Zero changed paths against pre-release `e7fe59b` |
| Deployment URL | https://ai-warehouse-shipment-forecasting.onrender.com/ |
| Render deployed SHA / deploy ID | Not verified; no authenticated deploy record available |

The failed platform remains preserved on `enhancement/research-platform` at `257fc3c` and on the old `release/research-platform` branch at `b46adc6`. This replacement documentation branch, `docs/production-release-recovery`, starts from restored main `bd81ec4` and changes only README and this report. The application revision above identifies the attempted release, not a new deployed revision.

The repository description and homepage were updated through the existing authorized GitHub account. The description now identifies retrospective forecasting research and protected advanced methodology, without implying measured cost or shipment-delay improvements. GitHub reports main unprotected; the existing PR/merge workflow was nevertheless followed. No GitHub Actions checks, commit-status entries or GitHub deployment records were present for the integrated revision. The API’s empty aggregate “pending” status is not evidence of a running CI check or Render deployment.

## Pre-release and integration validation

- Pre-release full suite: **48 tests passed**, 16.442 seconds.
- Full suite on the actual integrated main revision: **48 tests passed**, 16.568 seconds.
- Public verifier: 101 reviewed source files and all three pinned public reports passed before release.
- The 101 audited source hashes matched before staging. Final staged whitespace inspection found two surplus EOF blank lines in `report_components.py` and `tests/test_public_artifacts.py`; only those lines were removed. Staged diff checks and the sensitive-pattern/source-boundary scan then passed.
- Exactly 35 platform/audit paths were included in the feature commit. Private data, credentials, notebook/CSV exports, QA stages and screenshots were excluded.
- The preceding independent audit’s clean Linux execution, 25-file deployment package, 28 chart fingerprints, 23 native KPI values and desktop/mobile checks remain valid local evidence. They did not establish parity with the existing Render service.

The old report-follow-up branch also passed 48 tests and added a report to its enhanced source allowlist. Those counts describe the failed enhanced candidate, not the restored-main test suite. The replacement documentation PR deliberately does not carry that Python allowlist change or any enhanced runtime file.

## Production observations

At approximately 10:16 AM America/New_York (15:16 UTC), the public application showed the new “Forecasting research” navigation. The original error was redacted in the UI. Every route below was selected in the actual browser; the current-page label updated but no research title, charts or tables rendered.

| Route | Actual result | Charts / tables |
|---|---|---|
| Capstone Overview | Failed: redacted server error | 0 / 0 |
| Demand Trends | Failed: redacted server error | 0 / 0 |
| Warehouse Explorer | Failed: redacted server error | 0 / 0 |
| Model Performance | Failed: redacted server error | 0 / 0 |
| Demand Outlook | Failed: redacted server error | 0 / 0 |
| Planning Insights | Failed: redacted server error | 0 / 0 |
| Forecast Reliability | Failed: redacted server error | 0 / 0 |
| Data Foundation | Failed: redacted server error | 0 / 0 |
| Research Overview | Failed: redacted server error | 0 / 0 |
| Forecast Horizons | Failed: redacted server error | 0 / 0 |
| Numerical Stability | Failed: redacted server error | 0 / 0 |
| Model Strategies | Failed: redacted server error | 0 / 0 |
| Research Validation | Failed: redacted server error | 0 / 0 |

A desktop capture at 1280px and mobile capture at 390px record the actual failure, not a local preview. Mobile document width equaled viewport width; responsive layout acceptance is not claimed for missing page content. Browser-console errors were zero in that session, while the application visibly reported a server exception. Console and health checks therefore do not substitute for rendered research evidence.

The raw health response was `ok`, HTTP 200, measured at 0.203 seconds. The root HTML response was HTTP 200, 0.128 seconds. These are two lightweight warm HTTP observations, not cold-start or successful page-loading measurements. Route selection/error observations ranged from 293 to 1,039ms; they measure the observed error path, not successful research navigation. No aggressive load test was performed. Production memory consumption, instance resources, cold start, server logs and hosting-plan limits were inaccessible and are not estimated from the local Linux smoke.

After the main-branch revert, the first browser reload still displayed the candidate error. At approximately **10:19 AM America/New_York**, another reload displayed the previous public presentation and its Summary evidence. All 13 routes were then revisited and rendered without native exceptions or server-error alerts. The restored Summary also rendered nine charts at 390px, with no document overflow. This verifies service recovery at the browser surface, while the exact deployed SHA still requires the Render record.

| Restored route | Charts | Tables | Error |
|---|---:|---:|---|
| Capstone Overview | 9 | 10 | None |
| Demand Trends | 1 | 2 | None |
| Warehouse Explorer | 2 | 2 | None |
| Model Performance | 2 | 2 | None |
| Demand Outlook | 3 | 4 | None |
| Planning Insights | 2 | 4 | None |
| Forecast Reliability | 4 | 4 | None |
| Data Foundation | 2 | 5 | None |
| Research Overview | 0 | 3 | None |
| Forecast Horizons | 0 | 2 | None |
| Numerical Stability | 0 | 3 | None |
| Model Strategies | 0 | 3 | None |
| Research Validation | 0 | 3 | None |

Local evidence is retained outside Git in `pre-release-tests.txt`, `post-integration-tests.txt`, `staged-release.diff`, `github-pr.json`, `github-merge.json`, `rollback-pr.json`, `rollback-merge.json`, `github-deployment-observation.json`, `production-browser-checks.json`, `production-error-snapshot.txt`, `production-http-observations.json`, `production-error-desktop.jpg` and `production-error-mobile.jpg`, `production-restored-checks.json`, `production-restored-desktop.jpg` and `production-restored-mobile.jpg`. Screenshots are intentionally excluded from the public source commit.

## Render configuration and access limits

The audited candidate declares Python 3.12.10, public mode, Render-assigned PORT, a health path and manual-only deploy trigger in `render.yaml`. Desired build command:

```text
python -m pip install -r requirements.txt -c deployment/linux-constraints.txt && python -m pip check && python verify_public_stage.py --stage .render-preview
```

Desired start command:

```text
python .render-preview/run_dashboard.py render
```

These are source declarations, not verified settings of the existing service. The actual connected branch, build/start commands, Python version, dependency versions, environment, deployed SHA, automatic-deploy setting and resource plan could not be read. A Blueprint file alone does not prove an already-created service adopted those settings. No service, infrastructure, plan or paid resource was created or changed.

The in-app Render dashboard required login. A logged-in-looking existing Render tab was present in Chrome, but automatic approval review twice rejected the native tab selection: it could not establish that the click would reach the intended target and considered possible external effects uncertain. A fresh accessibility observation did not resolve that rejection. The blocked action was not replaced with coordinate, keyboard, cookie, credential-file or indirect UI workarounds. No authenticated Render API/CLI connection was available. Manual account access is required.

The exact server exception remains unknown. Differences in the installed Python/dependencies or build/start configuration are hypotheses to investigate, not confirmed causes. No speculative patch was published as a fix.

## Research freeze and disclosure

The three public payloads and manifest are unchanged in the feature commit, integrated commit and rollback source. Their SHA-256 values remain:

- `capstone_summary.json`: `2aa25925c09a72ddb7f6797c9487d03fd29c63438ed29cad187a5cc29345aa04`
- `warehouse_operations.json`: `02c6711997082bb4ef2e0213f69ea66c519e9a4d12b332ec5e7df3d2ff599302`
- `final_research_methods.json`: `c22b52714eeeb9c61f32047ef53f2874915189997a630c69784aada32ebdadde`
- `manifest.json`: `cfc07a3f785c3fe84db7e908267736bf39932925160b9032558dd7a56786d2d5`

No training, new empirical result, advanced numerical clearance, publication grant or private source copy was introduced. Staged source scanning found no credential, private workstation path or email literal in the release delta. Existing CFS gates/specification were unchanged. Original user worktrees and research sources were preserved.

The observed public failure message contains no stack trace, path, credential or research payload. However, successful production chart/tooltip/download/static-boundary acceptance could not be completed during the rendering failure. Local 25-file/static-probe evidence remains separate from production verification. Historical repository distribution rights remain the owner-review limitation documented in the independent audit.

## Required recovery and subsequent release procedure

1. Open the existing [Render dashboard](https://dashboard.render.com/) and select the service whose public URL is exactly the deployment URL above. Do not create a new service or change its plan. Record the current live deploy ID, SHA and runtime error from its logs; do not copy secrets into Git or chat.
2. On the service’s **Deploys** page, choose the last verified successful deploy and **Rollback**, then **Rollback to this deploy**. Confirm its code matches the previous healthy source. The previous repository tree is `e7fe59b`; remote main’s rollback commit `bd81ec4` has the same tree. Verify the actual target from deploy history rather than guessing a deployed SHA from the UI.
3. If that artifact is unavailable, use **Manual Deploy → Deploy a specific commit**, select `bd81ec40bf5e5009037155e2f54f1aae465b34b7` (the restored source), and **Deploy Commit**, subject to checking the actual service configuration first. Dashboard rollback/specific-commit deployment disables automatic deploys; verify it remains disabled while diagnosing. See [Render rollback instructions](https://render.com/docs/rollbacks) and [specific-commit deployment](https://render.com/docs/deploys).
4. Confirm the previous public application actually renders after recovery. Health 200 alone is insufficient. Inspect the exact exception and compare Python/dependency/build/start settings with the audited candidate. Python version configuration is documented in [Render’s Python guide](https://render.com/docs/python-version). Do not change publication gates or add private files to address availability.
5. Fix only the evidence-backed deployment mismatch. Because main contains a revert, merely merging the unchanged enhancement branch again will not restore its changes. Prepare a new integration branch from current main and revert the revert commit `3af62b9`, or explicitly reapply the reviewed release changes; include any verified fix, rerun tests, stage checks and Linux/browser checks, then use a new PR. No force push/history rewrite is needed.
6. Deploy the new reviewed integration SHA to the existing service with the exact verified settings. Confirm the Render deploy record SHA, then visit all 13 routes on desktop/mobile, exercise filters and method controls, check public metrics and restricted-output boundaries, inspect runtime/console logs and record actual production screenshots. If acceptance fails, use the recorded previous successful deploy again.
7. Update this report with the confirmed cause, exact deployed revision and completed production evidence before declaring **PRODUCTION READY** or **PRODUCTION READY WITH MINOR LIMITATIONS**.

## Maintenance and remaining work

Keep automatic deployment under explicit review until the service’s configuration matches the repository. Add a production smoke that verifies rendered headline evidence over the Streamlit session, not just HTTP health, using the existing public-only QA script. Preserve artifact/schema/manifest checks, chronological experiment boundaries and restricted-output controls. Review dependency updates and resource measurements against the actual hosting environment. Full research reproduction, prospective business validation and historical Git disclosure clearance remain separate work.

Completed: frozen-source release checks, feature commit/push, GitHub PR integration, actual 13-route failure detection, sensitive-output containment observation and history-preserving main rollback and browser-verified restoration of all 13 previous production pages. Pending: authenticated Render diagnosis, evidence-backed correction, final deployment-SHA confirmation and successful acceptance of the enhanced production revision. The production decision for the enhanced candidate remains **DEPLOYMENT FAILED** until those checks pass. The restored previous service is a separate, browser-verified recovery.

## Documentation PR conflict resolution

PR #8 (`release/research-platform` to `main`) used the failed release merge `c4caba5` as its merge base. Main subsequently reverted that platform in PR #7. The report commit `b46adc6` then modified files that main had restored or removed. A read-only merge-tree check reproduced three conflicts: content conflicts in `README.md` and `verify_public_stage.py`, and a modify/delete conflict in `docs/DEPLOYMENT.md`.

GitHub’s merge-base PR diff contains four paths, including the executable `verify_public_stage.py`; a direct tip-to-main comparison contains 36 platform paths because main reverted their common ancestor. The four-path PR diff does not mean it adds all 36 paths, but resolving it by accepting the old branch wholesale would risk restoring failed application/deployment behavior. No such resolution was applied.

The replacement branch is based on latest restored `origin/main` (`bd81ec40bf5e5009037155e2f54f1aae465b34b7`). It selectively retains only this release/recovery report and an additive README link. It omits `docs/DEPLOYMENT.md`, the Python source-allowlist edit, enhanced UI code, dependencies, schemas and all deployment/configuration changes. The old branches remain available for investigation and were not rebased, reset or force-pushed. The replacement PR is for review only; no main merge or production deployment is authorized by this documentation task.

Baseline regression evidence was recorded before these Markdown edits. The restored-main legacy suite runs 10 tests but already has eight failure records and eight error records, including subtests. Its stale held-page/gate expectations conflict with the existing public authored pages. The unmodified source-stage verifier already rejects `capstone_summary.py`. These are pre-existing restored-main limitations, not fixes included in a documentation-only PR. The enhanced branch’s 48 passing tests must not be substituted for this baseline.

The applicable behavior regression independently renders all 13 public routes with raw CSV reads forbidden, and compares complete chart, KPI and rendered-content fingerprints before and after the documentation change. The 13 routes passed with zero exceptions and zero raw CSV reads; all rendered-content fingerprints, 28 charts and 53 tables exactly match baseline. The legacy-suite failure/error signatures are identical before and after. The replacement changes only two Markdown files; every tracked non-Markdown file and all four public JSON assets remain byte-identical to restored main. The source-stage verifier still fails on the same pre-existing `capstone_summary.py` entry. No application/build fix is bundled. Actual Render logs are still required before assigning a deployment root cause; missing Python/dependency/configuration parity remains a hypothesis until confirmed by those logs.
