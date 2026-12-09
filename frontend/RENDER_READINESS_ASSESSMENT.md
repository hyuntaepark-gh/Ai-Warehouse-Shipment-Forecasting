# Phase 7 — Render readiness assessment

Evidence reviewed December 8–9, 2026. Local QA only; no release is authorized.

## Authenticated effective configuration

Read-only authenticated Render dashboard review; no environment values accessed, settings changed or deployment initiated.

| Setting | Verified value |
|---|---|
| Service | Ai-Warehouse-Shipment-Forecasting / srv-dbbfge0m7kps73eq9l6g |
| Type / region | Python 3 web service, Free, Ohio US East |
| Repository | hyuntaepark-gh/Ai-Warehouse-Shipment-Forecasting |
| Branch / root | main / repository root |
| Build | pip install -r requirements.txt |
| Start | streamlit run app.py --server.address 0.0.0.0 --server.port $PORT --server.headless true |
| Auto-Deploy / PR previews | On Commit / Off |
| Health check path | Blank in effective dashboard |

Current live SHA: **ebaf8fa7faba5d966a53049066655780ed9a8976**.
[Live deployment](https://dashboard.render.com/web/srv-dbbfge0m7kps73eq9l6g/deploys/dep-dcc2e43tqb8s7383ta60): December 8, 2026, 10:49:36 AM EST, Auto-Deploy. Old prefix 4b7116badb34 does not match. Uncommitted Next.js migration is not claimed deployed.

## Confirmed original runtime failure

[Incident deploy](https://dashboard.render.com/web/srv-dbbfge0m7kps73eq9l6g/deploys/dep-dcbco929lscs73blvh80), SHA c4caba53789e03a426738259a95760d712260d8c, was marked Deploy succeeded December 7, 2026, 10:09:24 AM EST. Runtime exceptions followed at 10:16:15 and 10:16:38 AM EST:

    reporting_assets.py:28, _read_file
    if folder.is_symlink() or folder.is_junction():
    AttributeError: 'PosixPath' object has no attribute 'is_junction'

Authenticated stack paths and cp311 wheels establish Python 3.11; exact patch not captured. The unguarded API was unavailable: [Path.is_junction was added in Python 3.12](https://docs.python.org/3.12/library/pathlib.html#pathlib.Path.is_junction). Manifest loading failed through Capstone and Advanced Research call chains. Successful deployment/process health did not prove functioning pages.

This exception is not attributed to pandas, Streamlit or missing credentials. Logs separately show Streamlit 1.68.0, pandas 2.3.3 and numpy 2.4.6. Recovery deploy dep-dcbcr1kipgvc73bf6q7g at bd81ec40bf5e5009037155e2f54f1aae465b34b7 succeeded after PR #7's Git revert; this is Git restoration, not a claimed Render artifact rollback.

Current public_assets.py and source gate already guard is_junction with getattr. No new Python fix was necessary in Phase 7; failed platform code was not reapplied.

## Configuration drift

Repository blueprint describes Python 3.12.10, guarded constrained staging, auto-deploy off and a health path. Effective dashboard differs. Do not treat blueprint as proof of actual configuration. Reconciliation needs separate approval. Main Auto-Deploy On Commit means a future merge may deploy the Python service.

## Release prerequisites and procedure

1. Resolve P1 public parity gaps or explicitly approve reduced-scope hybrid behavior.
2. Obtain separate Git publication and hosting approvals; freeze reviewed commit/artifact, hashes and configuration.
3. Reconfirm authenticated live SHA/settings immediately before release. Today's SHA is evidence, not a guaranteed future rollback target.
4. Preserve the Python companion; separately approve a static preview following LINUX_HOSTING_VALIDATION.md. No replacement service exists.
5. Validate actual build toolchain, public companion URL, root-origin assets, route refresh/404, real CSP/cache/security headers, mobile and assistive technology.
6. Archive a known-good artifact and routing configuration; rehearse rollback. Obtain explicit production cutover approval.
7. Coordinate main auto-deploy carefully; smoke-test analytical populations/private boundaries and inspect actual browser/host logs.

## Rollback

Keep Streamlit accessible throughout. Restore the prior approved static artifact/origin if frontend verification fails; restore UI and matching public data atomically. If the companion is affected, stop cutover, inspect logs and restore its immediately pre-release approved revision through an authorized procedure. Do not assume PR #7's historical SHA remains today's rollback target.

## Recommendation

**NO-GO for standalone cutover.** Current SHA and original root cause are now verified, superseding earlier access blockers. Missing public parity and unconfigured/unverified frontend hosting remain blockers. No deployment or production change is authorized or performed.
