# Warehouse IQ architecture

December 9, 2026. Thirteen local Next.js destinations; production cutover remains NO-GO.

## Responsibilities and data flow

The original Python engine owns research calculations. Streamlit retains original analytical behavior and all 28 chart / 51 table datasets. The frontend does not retrain, forecast or infer private results.

Four hash-pinned public resources feed export_public_data.py. The exporter maps approved fields explicitly into public/data/pilot.json; it never copies source dictionaries wholesale. lib/contracts.ts validates the strict typed presentation before rendering. Unknown fields fail closed. Next.js exports static HTML, JavaScript and CSS, with no private server API or runtime Python dependency.

Schema 8 adds phase8 only: earlier annual-origin rows and sources, two original research methodology tables, and source-equivalent ablation changes. All schema-7 sections remain semantically identical. The four authoritative source JSON files remain byte-identical.

## Repository map

| Area | Responsibility |
|---|---|
| Original root Python modules | Preserved Streamlit research application and analytical engine |
| public_reporting | Four frozen source resources and manifest; never edited for UI fixes |
| frontend/app | Static entry, shared layout and scoped design tokens |
| frontend/components | Thirteen workspaces, analytical/evidence components and accessible dialogs |
| frontend/lib/contracts.ts | Strict runtime validation and typed display contracts |
| frontend/export_public_data.py | Deterministic public-only presentation export |
| frontend/tests | Original contract regressions plus focused Phase 8 parity/security tests |
| frontend/scripts/audit_artifact.py | Distributable-only disclosure audit |
| deployment | Existing gated packaging/publication helpers; no new service configuration |
| reports and frontend QA reports | Historical evidence, acceptance boundaries and current readiness |

verify_public_stage.py registers reviewed source files separately from its unchanged 15-file Python runtime allowlist. Phase 8 changes the non-runtime package validator to support Python 3.11 while rejecting linked roots; no protected runtime file changes.

## Routing and interaction

The static entry uses validated query destinations, for example ?page=model-performance. Internal navigation and back/forward history retain the query contract. Page-local filters are presentation state; they do not change saved data or scientific populations. Earlier annual-origin supporting filters are local state and reset with the parent model view. Unknown paths must return a real 404; they are not additional analytical routes.

Shared source dialogs use accessible focus management. Drawers clear on analytical context boundaries. Charts provide semantic labels and exact-value tables; native selectors, keyboard interaction and disclosure remain available on narrow layouts.

## Hosting boundary

Use a separately approved root-origin static host for frontend/out, with build-specific CSP hashes, atomic artifacts and verified cache policy. Preserve the existing Streamlit web service as a companion. Source and .next development caches are not publish targets. Subpath-only hosting is unsupported. See HOSTING.md.

Artifact integrity, workflow replay, independent reproduction, inference and prospective validation are distinct evidence claims. No migration or hash match elevates those claims.
