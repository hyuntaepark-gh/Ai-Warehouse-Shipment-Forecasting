# Public research architecture

`app.py` sets the page configuration, shared theme and navigation. Capstone Overview uses `capstone_summary.py`; seven warehouse pages use `warehouse_reporting.py`; five advanced pages use `final_research_reporting.py`. Optional CFS loading occurs only after Data Foundation renders. The public dispatcher imports no legacy analytical readers and performs no model fitting.

`reporting_assets.py` accepts exactly three filenames. It reads the manifest by asset name rather than list position, verifies exact SHA-256 bytes, rejects duplicate/non-finite JSON, validates JSON Schema 2020-12 and checks mathematical/cohort invariants. Build verification also checks shared summary/operations WAPE references. Payloads and schema bytes form the cache key; every load still reads and verifies the current manifest and file bytes. Cached return values are copied by Streamlit, so a page cannot mutate another page's cached object. Private CFS payloads do not enter this cache.

`PublicArtifactError` contains a diagnostic code and approved asset identifier. The UI shows an availability message without sample numbers, raw payloads, absolute paths or a stack trace. Logs include only the code and public asset name. An unavailable summary affects the warehouse pages that depend on it; advanced methods remain independently available.

```mermaid
flowchart TD
    P[Restricted research execution] -->|Author review and approved transcription| J[public_reporting payload + manifest]
    S[schemas] --> L[reporting_assets]
    J --> L
    L --> K[Public content-keyed cache]
    K --> A[capstone_summary]
    K --> W[warehouse_reporting]
    K --> F[final_research_reporting]
    R[research_registry] --> A
    R --> W
    T[platform_theme + report_components] --> A
    T --> W
    T --> F
    V[verify_public_stage] -->|Explicit 25-file allowlist| D[Minimal production runtime]
```

Source retains the original analytical modules and gates without activating them. Production excludes those private readers, tests, historical documents, raw datasets and notebook exports. `verify_public_stage.py` lists source files separately from runtime files. Its current-tree pattern scan is a useful boundary check, not a comprehensive secret detector or historical disclosure audit.

No external application service, paid database, account system, upload endpoint or new infrastructure is introduced. Research controls select existing public evidence or method definitions. They do not retrain models, interpolate withheld results or change publication scope.
