# Warehouse IQ static hosting and release gate

December 9, 2026. Proposed architecture and locally executed evidence; no hosting settings were changed.

## Supported configuration

Publish frontend/out at an origin root. The app uses query destinations, root-relative chunks, /brand-mark.svg and /data/pilot.json. Direct reloads pass; prefix-only /warehouse/ fails by design of the current build. Do not use a subpath without separately approved implementation and regression work.

Pin Node 26.13.1 and use the lockfile with npm ci. Provide build-time python; the validated Linux build uses Python 3.11.2 for stdlib-only export scripts. Frontend serving needs no Python/Next Node runtime.

From repository root:

    npm ci --prefix frontend
    npm --prefix frontend run typecheck
    npm --prefix frontend run build

Set the public build variable NEXT_PUBLIC_STREAMLIT_URL to the approved HTTPS companion origin before build. The tested value is https://ai-warehouse-shipment-forecasting.onrender.com. No research credential or private environment file is required. The loopback development fallback must not enter a production artifact.

Publish directory: frontend/out. Static-site start command: none. The existing Python service keeps its current Streamlit command. A static site is not a drop-in replacement for a Streamlit web-service start command.

## Asset, cache and security policy

- Publish matching HTML, public JSON and chunks atomically.
- Revalidate HTML and nonfingerprinted data; the local tested profile uses Cache-Control: no-cache.
- Fingerprinted assets may use one-year immutable caching. Verify actual CDN responses.
- Use self-only scripts plus build-specific SHA-256 hashes of every inline bootstrap in index and error HTML. No unsafe-eval or script unsafe-inline.
- Permit only required style attributes; current native chart geometry uses inline styles.
- Deny framing and objects; limit base URI, forms and connections to approved origins.
- Verify nosniff, strict-origin referrer and disabled camera/microphone/geolocation.
- Verify HTTPS/HSTS, compression, 404/error behavior and production headers on the actual host. A local QA HTTP server is not a production configuration.

Clean Linux builds and read-only Linux serving passed in three engines. The restored chart and static 404 also pass strict CSP. Unknown paths return HTTP 404 in the local profile. Actual Render CDN/error mapping/header settings are not verified.

## Existing production and required approval

Phase 7 authenticated snapshot recorded a main-linked Python/Streamlit service, Auto-Deploy On Commit, PR previews Off. Its effective build and start differ from the repository blueprint. Phase 8 did not reconfigure or freshly revalidate production. A future main merge may trigger its deployment.

Before any release: resolve literal interaction-parity acceptance; authorize Git publication; separately approve the static host/preview and configuration; record the then-live Streamlit revision/settings; test actual-host routes/assets/JSON/headers; complete unavailable browser/assistive-technology checks or explicitly accept their limitations; rehearse rollback; obtain explicit cutover approval.

## Rollback

Keep the existing Streamlit origin available. Archive the previous static artifact, source/data hashes and domain configuration. Restore the prior approved frontend artifact/origin atomically if verification fails. If the Python companion is affected, stop cutover and restore its immediately pre-release approved revision through an authorized procedure. Do not assume a historical PR #7 revision is today's rollback target.

Independent production cutover remains **NO-GO** until mandatory actual deployment checks are complete.
