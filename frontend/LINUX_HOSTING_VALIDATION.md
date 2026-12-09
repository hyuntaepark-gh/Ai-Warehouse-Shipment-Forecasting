# Phase 7 — Linux/frontend hosting validation

Evidence reviewed December 8–9, 2026. Local QA only; no release is authorized.

## Clean build: PASS

Official node:26.13.1-bookworm pinned to sha256:893ea48106e988a5f91e69629d6472600daa9d0494adf7db87eb0b886ce82255. Linux x86_64, UID 1000, read-only root/input, fresh temporary install/cache; no host node_modules, credentials or private inputs. Only 145 reviewed source files entered the build.

Fresh npm ci (56 packages), Node 26.13.1/npm 11.20, TypeScript, optimized static export and disclosure audit passed. Build-time Python 3.11.2 with a python alias supports existing export scripts. Static frontend runtime needs no Python. Original Python tests passed on Windows, not inside this Node image. This is production-equivalent local evidence, not an actual Render build.

## Actual Linux artifact serving: PASS at root origin

Final artifact served from a read-only Linux container. Three engines passed 78 visits (13 routes × two widths × three engines) and 156 direct/reload loads, without JavaScript errors or CSP violations. NEXT_PUBLIC_STREAMLIT_URL was explicitly set to the public HTTPS companion origin and verified through provenance links.

Prefix-only /warehouse/ hosting is a documented negative test: root-relative assets/data/branding fail. Root-origin deployment is required unless a separately approved base-path change is implemented and retested.

## Tested proposed headers, not production settings

QA server tested HTML/data revalidation, one-year immutable fingerprinted assets, nosniff, frame denial, strict-origin referrer, disabled camera/microphone/geolocation, and self plus generated SHA-256 CSP bootstrap hashes. No unsafe-eval or script unsafe-inline. Existing chart style attributes remain permitted. Regenerate hashes each build and publish HTML/data/assets atomically.

Actual Render HTTPS/HSTS/CDN headers and host error behavior remain unverified. No header/configuration was applied to production.

## Proposed static-host configuration

Preserve the existing Python service as the Streamlit companion. Separately approve a root-origin static host; none was created.

- Root: repository root.
- Pin Node 26.13.1; provide build-time python executable.
- Build: npm ci --prefix frontend && npm --prefix frontend run typecheck && npm --prefix frontend run build
- Publish: frontend/out
- Start: none for a static site; never replace the Streamlit command with this export.
- Set public NEXT_PUBLIC_STREAMLIT_URL to the approved HTTPS companion origin before building. Unset local builds may use loopback, unsuitable for production.
- Verify all 13 destinations, direct refresh, 404, public resources, companion URL, real headers and atomic cache behavior on an approved preview.

See [Next.js static export](https://nextjs.org/docs/app/guides/static-exports) and [Render Next.js hosting](https://render.com/docs/deploy-nextjs-app). This project uses output=export, not an assumed Node runtime.
