# Reproducibility and artifact provenance

## What can be reproduced

The checked-in public application can render and validate the approved report views without private study data. Its three JSON payloads and their existing manifest are preserved byte for byte. Their hashes, source documents and zero-based notebook cell locators are recorded in `public_reporting/manifest.json`. Validation proves consistency with that reporting package, not correctness of every original experiment or independent retraining.

| Public artifact | Original analytical source | Packaging procedure |
|---|---|---|
| capstone_summary.json | Main Capstone report, academic slides, protected weekly notebook and saved summary | Selected authored transcription at published precision; includes population-labeled preparation and permitted aggregate exhibits |
| warehouse_operations.json | Weekly notebook saved model comparisons, seasonal/EDA diagnostics and archive metadata | Selected error/CV/scalar summaries and hypothetical assumptions; no dated series |
| final_research_methods.json | Later final notebook manuscript and existing protocol definitions | Authored methods only; advanced empirical values remain excluded |

The weekly source is `AI_Warehouse_Shipment_Forecasting_Weekly_Presentation_Final_Protected.ipynb`; the later extension is `AI_Warehouse_Shipment_Forecasting_Final.ipynb`. Accessible copies matched the manifest hashes during the audit. They were inspected, not executed or copied into deployment. Requested suffixed variants were not present in the earlier source review, as the manifest already states.

## Research execution requirements

A full rerun would require authorized copies of Historical Product Demand, M5 and Favorita, their precise input versions, the original research dependencies and model checkpoints, temporal aggregation/calendars, fitted configurations and saved outputs. The audit found seeds 42 and 2026 in different notebook experiments; this does not establish one universal seed or deterministic execution. The public runtime constraints pin the app environment, not the complete training environment. The source names TimesFM 3.0, but a complete externally reproducible checkpoint/configuration lock is not supplied here.

The documented research order is source/target validation, date/population preparation, weekly aggregation, shifted features, chronological development selection, frozen-origin prediction, cohort-matched scoring and authorized artifact review. Exact runnable notebook sequencing and every external dependency are not fully established by this package. Do not execute notebook cells out of context or substitute new outcomes into approved results.

## Reporting validation and future updates

```console
python -m reporting_assets verify
python -m unittest discover -s tests -v
python verify_public_stage.py
```

These commands do not generate research scores. A future reporting update requires source-specific review, exact experiment/cohort/source references, a verified payload, a new reviewed manifest pin and updated regression contracts. There is deliberately no tool that automatically promotes private notebook outputs into public JSON. A checksum change alone does not grant distribution rights.

The production process performs no training, raw CSV loading or private-output caching. Independent retraining, prospective operational validation and full research-environment reproduction remain outstanding. See [methods](RESEARCH_METHODS.md) for selection/reuse caveats and [disclosure](PUBLIC_DISCLOSURE.md) for publication boundaries.

The [final independent release-readiness audit](../reports/final_release_readiness_report.md) records the latest corrections, executed checks and remaining verification limits.
