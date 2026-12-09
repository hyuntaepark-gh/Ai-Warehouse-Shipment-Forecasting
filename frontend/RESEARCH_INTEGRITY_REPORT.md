# Phase 7 — Research data integrity

Evidence reviewed December 8–9, 2026. Local QA only; no release is authorized.

## Verified preservation

- All 15 original runtime files retain baseline hashes. Python engine and Streamlit application unchanged.
- All 28 original chart datasets retain golden-fixture compatibility.
- All 51 original tables retained: 50 identical baseline hashes; one existing empty-cell display normalization with populated values unchanged.
- Accepted Batch 6 Next.js schema-7 presentation is byte-identical: 71,615 bytes.
- Published seasonal-naive mean **20.68%** and its unresolved source-reconciliation issue remain unchanged.

## Frozen public JSON resources

| Resource | SHA-256 |
|---|---|
| capstone_summary.json | 2aa25925c09a72ddb7f6797c9487d03fd29c63438ed29cad187a5cc29345aa04 |
| final_research_methods.json | c22b52714eeeb9c61f32047ef53f2874915189997a630c69784aada32ebdadde |
| manifest.json | cfc07a3f785c3fe84db7e908267736bf39932925160b9032558dd7a56786d2d5 |
| warehouse_operations.json | 02c6711997082bb4ef2e0213f69ea66c519e9a4d12b332ec5e7df3d2ff599302 |

Presentation SHA-256: 255dbeebda615f8e3ce9f81c22cf643c3338e269e7c45f1672ee968784bd5e1c

## Scientific boundaries

Rolling evaluation uses 51 matched network weeks; annual evaluation uses 52 network weeks; recursive comparison uses 36 warehouse-weeks excluding Warehouse J. Protocol rosters, scores and ordering remain distinct. Warehouse metrics are not merged with network aggregates.

Forecast Horizons preserves pooled versus mean-origin WAPE, complete_all_origins and cross-horizon cohort differences. Numerical Stability separates V1-to-V2 correction from component-removal ablation and complete-row controls. Model Strategies retains protocol-specific candidate membership and development eligibility. Research Validation retains method-minus-comparator sign, matched disjoint-origin resampling and inference families; block 4 has no primary Holm-adjusted p-value. Methodology selectors change approved context only.

Planning scenarios change saved assumptions, not predictions. P90 is a historical training-demand threshold, not verified capacity. Archived forecasts are not current predictions.

## Disclosure audit

Typed allowlists exclude private numerical results and publication filename registers before serialization. Windows and clean Linux output audits scanned 23 files each; no detected restricted payload, secret, workstation path or source map. Browser QA observed no write requests. Source gate verifies 145 reviewed source files. The review package excludes raw authenticated dashboard screenshots, private registers, caches and build bundles.

Pattern scans alone cannot prove every conceivable disclosure absent. Explicit allowlists and frozen-payload comparison are the primary boundary. Hash agreement establishes artifact integrity, not independent research reproduction. Missing public exhibits are recorded in FEATURE_PARITY_MATRIX.md rather than misclassified as restricted data.
