# Public pilot data contract

The local workspace consumes one deterministic allowlisted presentation model. It does not import original research files, run training or expose a Python API.

## Inputs and authority

Only the four frozen files in `public_reporting/` are read: `capstone_summary.json`, `warehouse_operations.json`, `final_research_methods.json` and `manifest.json`. Their exact SHA-256 pins are checked before parsing. Linked, missing, changed, duplicate-key or non-finite inputs fail closed. No directory discovery or private source lookup is performed.

## Output inventory

`public/data/pilot.json` contains schema version/evidence policy, public artifact provenance, the matched executive comparison, four separate experiment comparisons and authored retail methodology. It is emitted with sorted keys, UTF-8 and a final LF, without a generation timestamp or workstation path. Identical inputs produce identical bytes.

| View | Allowed source | Contract |
|---|---|---|
| Executive metrics | Capstone rolling exhibit | 12.48% XGBoost, 19.00% naive, 6.52 percentage points and 51 matched network weeks |
| Four-model chart | Rolling models/WAPE arrays | Exact four model labels and values; explicit mapping to detail model identifiers |
| Detailed comparisons | Public rolling/annual metric tables; M5/recursive summary arrays | Exact rows/units; MAE/RMSE only when present; no cross-cohort pooling |
| Comparison summaries | Same deterministic calculations already used by Model Performance | Best and baseline scores; within-experiment relative reduction; WAPE difference in percentage points; no significance claim |
| Interval/alert context | Cleared Capstone interval/alert summaries | Separate 207 warehouse-week populations with their own definitions and source references |
| Research context | Public dataset descriptions and four authored method pages | Questions, flows, interpretation, limitations and references only; no withheld result register or quantitative payload |

## Disclosure boundary

Every shipped field is public, including fields inside closed drawers. Restricted score files, dated demand/forecast/interval arrays, residuals, SHAP magnitudes, p-values, private notebooks and source directories never enter the export. A hidden control is not access control. The original four resources remain byte-identical inputs and are not copied wholesale to `public/`.

Python constructs the response field-by-field rather than passing through a source object. TypeScript independently parses a strict Zod schema. The static build runs `--check` and the artifact audit rejects unauthorized public files, private file extensions, workstation paths and credential literals. Original scientific calculations remain in Python; React only sorts, scales a chart, changes selection and formats approved numbers.

## State and routes

The original three pilot views retain validated `page`, `experiment`, `metric` and `model` query identifiers. Unsupported metric/experiment combinations resolve to a supported metric. Selections never redefine the cohort or recalculate a network WAPE. All thirteen page destinations are internal Next.js routes. The original Streamlit workspace remains linked through provenance for its preserved supporting exhibits. Batch 1, Batch 2 and Batch 3 state fields are defined below. Research dataset selection changes methodology context only.

## Validation

Run `python export_public_data.py --check` and `python -m unittest discover -s tests`. Tests compare every exported score row with its frozen source, verify deterministic bytes and reject tampering. Browser QA separately validates linked selection, drawers, filters, keyboard operation and actual unavailable-data recovery.

## Batch 1 presentation schema

The local `pilot.json` presentation schema is now version 2, adding `batch1.foundation` and `batch1.trends`. This is a versioned local static presentation artifact, not a change to Python APIs or the original four public JSON resources. Existing Overview, Model Performance, Research Overview and provenance sections are identical to the approved pilot; a fixed canonical hash regression verifies their complete contents.

| New view | Exact inputs | Exported fields and meanings |
|---|---|---|
| Foundation populations | `capstone_summary.json: dataset.original_records, dataset.modeling_rows, methodology.population.dated_observations` | Original 1,048,575 records; 1,037,336 usable-date records; 1,036,643 complete-year rows. No training-row count is inferred. |
| Preparation evidence | `capstone_summary.json: methodology.preparation` | Every check, all population-specific counts, original retention/exclusion decision and source. Negative counts 10,469 raw / 5,899 dated stay separate. |
| Dataset and feature roles | `capstone_summary.json: methodology.fields, dataset_roles, features, references` | Explicitly constructed definitions and prepared roles reproduce the original `warehouse_reporting.py` Data Foundation dictionaries; original dataset/feature roles and references are retained. |
| Study lineage | Same population/preparation/feature references; existing authored Data Foundation lineage in `warehouse_reporting.py` | Six presentation stages distinguish source, usable dates, complete years, weekly aggregation, origin-available features and public reporting. Stage labels organize the documented process; they are not execution telemetry. Only the three published record populations receive counts. |
| CFS boundary | `warehouse_operations.json: cfs.status, metric, restriction` | Unavailability text only; no CFS payload, counts or replacement heatmap. |
| Variability | `warehouse_operations.json: volatility.warehouses, cv, population, reference` | A/C/J/S and their exact six-decimal CV. Warehouse selection filters existing rows; it never recomputes CV from missing raw data. |
| Seasonal diagnostics | `warehouse_operations.json: seasonality` | Exact STL strength 0.602, Lag-52 correlation 0.523316, 208 training and 52 test weeks, original training-population description and source. These stay fixed under warehouse selection. |

The exporter selects fields explicitly and retains the four exact source hash checks. Runtime Zod validation requires the new sections, unique stage/population/warehouse identifiers and the published quality counts needed by the UI. Changed/missing inputs or malformed presentation data fail closed; the browser never substitutes zeros.

New valid page identifiers are `data-foundation` and `demand-trends`. Foundation uses a validated `stage` identifier. Demand Trends uses canonical warehouse IDs in `warehouses`, explicit `none` for an empty selection, and optional `warehouse` for linked highlighting. Copy-link output contains validated identifiers only. Eight other destinations remain external Streamlit links.

Unavailable material: raw records, dated weekly/monthly demand traces, growth indicators, unapproved product/date filters, CFS heatmaps, private predictions/residuals and advanced quantitative research. No such fields are added to hidden JSON or bundles.

## Batch 2 presentation schema

The local presentation artifact is schema version 3. `batch2.explorer` and `batch2.reliability` are additive presentation sections; all accepted five-page payload sections remain identical, verified by the canonical hash regression. This is a local frontend artifact update, not a change to the four original JSON resources or Python APIs. Reload the matching static build when reviewing a new presentation version.

| View | Exact cleared source | Contract and population |
|---|---|---|
| Warehouse accuracy | `capstone_summary.json: advanced.warehouse` | A/C/J/S, 52/52/51/52 observed warehouse-weeks, twelve exact Naive/RF/XGBoost WAPE values, original scope/reference. Lowest-model labels select an existing source score; no local-average/network WAPE is calculated. |
| Warehouse variability | Existing `batch1.trends`, from `warehouse_operations.json: volatility` | Same four saved CV rows and complete 2012–2016 EDA population. Model-observation counts are omitted from this view; no CV is recomputed. |
| Empirical intervals | `capstone_summary.json: advanced.interval` | Target 90%, observed 90.82%, 188/207, exact warehouse coverage and 52/52/51/52 observation counts, calibration/assessment scope and source. No per-warehouse covered numerators are inferred. |
| Separate quantile evidence | `advanced.interval.quantile_separate_observed` and its source | Coverage 83.09% only. No target, denominator, warehouse breakdown or dated bounds are assigned from the empirical method. |
| Category backtests | `capstone_summary.json: category` | Exact three annual pairs, reported means, scope, protocol and reference. Annual means retain the published values; they are not pooled WAPE or rolling warehouse results. |
| Feature sensitivity | `capstone_summary.json: advanced.ablation` | Five variants and exact mean annual WAPE, original category-model scope/source; no SHAP magnitude or causal effect. |
| Alert evidence | `capstone_summary.json: advanced.alerts` | Exact precision/recall, captured/actual/triggered counts, 207 warehouse-week scope and source. Python exports captured 24, false alerts 178, missed 0 and correct non-alerts 5 using the original `alert_outcomes` arithmetic. |
| Validation scope | Existing `warehouse_reporting.py: forecast_reliability` public interpretation table | Five authored statements retain historical development, reused 2016, separate retail replication, recursive-cohort and absent prospective-validation boundaries. |

Grouped bars preserve exact model/warehouse/year tuples and units. Coverage reference lines apply only to the empirical method. Hiding naive chart bars never removes published naive values from the supporting table. Selected warehouse observation totals add only source counts; they are not a forecast metric or new observation.

The reported seasonal-naive category mean is preserved at 20.68%. Recomputing from the three displayed annual values yields 20.6867% (20.69% to two decimal places). The public summary does not reconcile that display-level difference. The UI labels the mean as published rather than recalculated; this batch does not adjust original research outputs.

New internal page IDs are `warehouse-explorer` and `forecast-reliability`. Explorer validates `analysis=accuracy|variability`, `baseline=shown|hidden`, warehouse membership and selected warehouse. Reliability validates `evidence=intervals|category|ablation|alerts` and view-specific `evidenceItem` IDs. Unknown fields/identifiers are excluded from copied links. Six remaining destinations still open Streamlit.

Runtime validation rejects duplicate source identifiers, missing required sections, mismatched warehouse/coverage counts, inconsistent alert outcomes and unexpected quantile fields. Export/build auditing continues to exclude raw demand, dated predictions, interval arrays, residuals, private research scores and workstation/credential disclosures.

## Batch 3 presentation schema

The local static presentation artifact is schema version 4. It adds `batch3.outlook` and `batch3.planning`; all accepted seven-page data sections remain identical, verified by a fixed canonical hash regression. Original Python APIs and all four frozen JSON resources remain unchanged. Review the matching static build after a presentation version change.

| View | Exact source authority | Presentation contract |
|---|---|---|
| Outlook exhibits | `capstone_summary.json: experiments[rolling|annual|recursive]` | Exact original title, scope, protocol, reference, model labels/order and WAPE. Rolling retains Naive/SARIMA/Random Forest/XGBoost (4); annual retains Seasonal Naive/ETS/TimesFM 3.0 (3); recursive retains Seasonal Naive/XGBoost (2). Detailed Model Performance rows are never substituted. |
| Horizons and populations | Same source experiments plus existing `warehouse_reporting.py: demand_outlook` settings | Rolling 1-week horizon / 51 matched network weeks; annual 52-week horizon / 52 network weeks; recursive 12-week horizon / 36 warehouse-weeks, J excluded. Exact historical periods and information rules remain separate. |
| Archive | `warehouse_operations.json: archive` and `sources.archive` | Origin 2016-12-25, start 2017-01-01, end 2017-03-19, horizon 12 weeks, original archived-status text and source only. No forecast quantities, thresholds or validation claim is added. |
| Planning alert/interval evidence | Existing `batch2.reliability.alerts` and `.interval`, from `capstone_summary.json: advanced` | Reuses the same approved source objects and shared chart components. All counts, coverage, targets, cohort/calibration definitions and source references remain unchanged. |
| Saved assumptions | `warehouse_operations.json: scenario_assumptions` and `sources.scenario` | Exact source labels, multipliers 1.0/1.1/1.2 and under-/overforecast weights 2.0/1.0 for every scenario. Only selected presentation state changes; no forecast or analytical output is recalculated. |
| Monitoring priorities | Existing cleared `warehouse_reporting.py: planning_insights` table, Main report §§5–7 | Local accuracy, uncertainty, alert quality and horizon retain their original evidence wording. These are review questions, not live monitoring or staffing actions. |

Runtime validation requires all three distinct protocols, exact 4/3/2 source rosters and order, supported horizons/counts/units, and the exact three saved multiplier/weight combinations. Reordered or substituted detailed rosters, cross-population units and unapproved scenario multipliers fail closed. Archive metadata is field-selected; private dated forecasts, intervals, loss outputs and quantities remain excluded.

Demand Outlook uses validated `protocol` and `outlookModel` identifiers. Planning Insights uses `planningView=risk|intervals|scenarios`, `scenario=baseline|demand-10|demand-20` and view-specific `planningItem` IDs. Copy links contain validated state only. Four Advanced Research detail pages remain external Streamlit destinations.

`EmpiricalCoverageChart` and `AlertOutcomeChart` in `components/reliability-evidence.tsx` are shared by Forecast Reliability and Planning Insights. Extraction retains the original chart markup, values, target geometry and interactions; existing reliability regression checks remain passing. Scenario controls issue no write request and do not accept arbitrary multipliers or run simulations.

The historical alert reference remains explicitly labeled on all Planning views. Scenario changes do not alter its 100% recall, 11.88% precision, 178 false alerts, 24 actual/captured high-demand cases, 202 triggered alerts or 207 warehouse-week population. P90 remains a historical warehouse-specific training-demand threshold, not verified physical capacity.

The published seasonal-naive category mean remains 20.68%; its previously documented source-reconciliation issue is retained without adjustment.

## Batch 4 presentation schema — current version 5

The additive `batch4.horizons` contract supports exactly M5/Favorita × 1/4/12/26/52 weeks. All accepted nine-page fields (including Batch 3) remain byte-equivalent under canonical JSON hashing. The four frozen input resources and their SHA-256 pins are unchanged. Original Python APIs are unchanged.

| Field | Approved source and serialization rule |
|---|---|
| protocol, objective, context, interpretation, limitations | `final_research_methods.json: pages[Forecast Horizons]`; named fields only, protocol V2 |
| datasets | Only M5/Favorita identifiers and authored dataset descriptions; both are retail benchmarks, not warehouse shipment datasets |
| supportedHorizons | Exactly 1, 4, 12, 26, 52; design parameters, never measured scores |
| flow | Four public title/body pairs for origin, direct, recursive and evaluation mask |
| metricsTable | FR-HZ-METRICS id/title/source plus exact field/meaning/comparison-rule strings; four definition rows only |
| selectionTable | FR-HZ-SELECTION id/title/source metadata only |
| configurations | Ten named dataset/horizon contexts with the six original `final_research_reporting.selected_rows` public setting/selected-design rows |
| sources | Three authored public source references; source names are citations, not files fetched by the frontend |

The exporter reads only the pinned public JSON inputs and explicitly constructs each field. It never copies the source page object, its withheld register, arbitrary exhibits or unknown fields. Canary tests inject score/count fields and withheld objects into the source and verify that they are absent before JSON serialization. Only horizon parameters are numeric within the Batch 4 subtree. Existing quantitative summaries in the other nine public pages remain intact.

Runtime strict Zod validation rejects extra properties, unsupported horizons, duplicate or missing dataset/horizon combinations, incorrect metric identities and mismatched selected-design dataset/distance rows. Missing/invalid data fails closed with recovery; no example metrics or zero values render.

Pooled WAPE is pooled absolute error / pooled actual demand × 100. Mean-origin WAPE is the arithmetic mean of origin-level pooled WAPE. They are different quantities and are not substituted. Pairwise comparisons require identical complete_all_origins observations within the selected dataset/horizon. Counts remain withheld. Cross-horizon cohorts/target coverage can change; overlapping targets are not independent samples, and no interpolation or same-cohort causal claim is implied.

The conceptual timeline uses t and t + H as design labels only. At one week the recursive path has no later feedback step. At longer distances intermediate steps are schematic, without a measured trajectory. There is no performance chart, confidence interval, empirical horizon curve or private sample count on this page.

`page=forecast-horizons`, `dataset=M5|Favorita`, `horizon=1|4|12|26|52` are validated display state. Defaults are M5/52. Canonical copied links contain only these fields. Selection does not mutate source evidence or invoke a research calculation. Research Overview links internally with dataset context; the three unimplemented detail pages retain their external Streamlit routes.

## Batch 5 presentation schema — current version 6

The additive `batch5.stability` section contains public methodology only. All ten accepted page sections remain unchanged under a fixed canonical SHA-256 regression. The four pinned source resources, original research calculations and Python APIs are unchanged.

| Contract field | Approved source / serialization boundary |
|---|---|
| objective, context, interpretation, limitations | Named text fields from `final_research_methods.json: pages[Numerical Stability]` |
| datasets | Only M5/Favorita identifiers and their exact authored retail-benchmark descriptions |
| supportedHorizons | Exactly 1, 4, 12, 26, 52; design parameters only |
| flow | Four public title/body pairs; review labels, not measured outcome values |
| componentsTable | FR-NS-COMPONENTS exact id/title/source and configuration/meaning rows |
| checksTable | FR-NS-CHECKS exact id/title/source and check/required-evidence rows |
| sources | Three exact authored public references; citations only, not frontend fetch targets |

The five configurations, in source order, are FullControl (all safeguards), NoLog, NoStoreScale, NoStandardization and NoUpperCap. FullControl is a reference, not a removal. Other selections change the saved single-removal specification only. The cross-product of two datasets, five horizons and five configurations supports 50 contexts without shipping duplicated measurements.

The four original conditions remain separate and exact: Matched correction, V3 FullControl, Single-component removal, Invalid or missing configuration. A matched V1→V2 correction needs the pinned prior run, matching complete-row count, target keys, actuals and masks and a verified saved difference. V3 FullControl retains the V2 complete-case reference, original horizon and strategy. A single-removal full-cohort score requires a matching reference, zero failed eligible rows and a complete successful fraction. These are prerequisites, not statistics observed or verified by the frontend. Missing/invalid results remain null/unavailable, never zero error or success.

The explicit exporter reads only the four pinned public JSON inputs. It constructs each object field by field and does not copy the source page, withheld register, arbitrary row properties or other unknown fields. Canary regressions inject scores, deltas, failure counts and success percentages and verify their exclusion before JSON serialization. Only the horizon list contains numeric values inside this subtree; V1/V2/V3 and configuration names remain methodological identifiers. The existing nine-page numerical summaries and Forecast Horizons methodology remain intact.

Strict runtime Zod contracts require exactly two dataset contexts, the five ordered horizon values, five unique ordered configuration identifiers and four exact ordered condition identifiers. Unknown properties, unsupported names, duplicate configurations, missing conditions and unavailable sections fail closed before any design renders. TypeScript discriminates horizon and configuration choices. Malformed contracts and HTTP failures display the existing unavailable state with recovery; no fallback research values are substituted.

The correction diagram and ablation diagram are independent conceptual representations. Selector changes do not recompute a correction, predict an effect or reveal a private result. Observed saved numerical changes do not establish a general causal mechanism. The design is not factorial, single removals do not estimate interactions, and failed-row subsets cannot be ranked against the full reference cohort. No numerical chart or error-distribution trace is migrated.

Validated display state is `page=numerical-stability`, `dataset=M5|Favorita`, `horizon=1|4|12|26|52` and `configuration=FullControl|NoLog|NoStoreScale|NoStandardization|NoUpperCap`. Defaults are M5/52/FullControl. Unknown display identifiers resolve to known methodology defaults and are excluded from canonical copied links; this does not substitute a result for a missing experiment. Browser history/reload/reset preserve supported state. Research Overview links internally with dataset context; Model Strategies and Research Validation remain external.

## Batch 6 presentation schema — current version 7

The additive `batch6.strategies` and `batch6.validation` sections contain public methodology only. All eleven accepted page sections retain their fixed canonical hash. Original Python APIs, calculations, four frozen source JSON resources and source pins are unchanged. There is no new research endpoint, download or private-file reader.

| Section / field | Approved source and allowlist |
|---|---|
| Both sections: objective, context, interpretation, limitations | Named text fields from the corresponding `final_research_methods.json: pages` entry |
| Both: datasets / sources | Only M5/Favorita authored descriptions and the three exact public citations for that page |
| strategies.familiesTable | FR-MS-FAMILIES id/title/source plus six exact strategy/rule rows |
| strategies.protocolTable | FR-MS-PROTOCOL id/title/source metadata |
| strategies.protocols | V3/R16 identifiers, original ordered candidate membership and four dataset/protocol contexts; each context has the five exact original `selected_rows` setting/selected-design rows |
| validation.families / blockLengths | V3/R19 and 2/4 design parameters only |
| validation.evidenceTable | FR-RV-EVIDENCE id/title/source; four rows with evidence, establishes, and exactly one of doesNotEstablish/currentClaim |
| validation.protocolTable | FR-RV-PROTOCOL id/title/source; seven exact item/protocol rows |

V3 candidate order is HorizonOnly, HorizonRegime, EqualWeight, SeasonalBlend, DevConvexBlend, DirectPooledHGB, DirectRidge, RecursiveRidge. R16 order is MetaHardClassifier, MetaLossBlend, HorizonOnly, HorizonRegime, EqualWeight, SeasonalBlend, DevConvexBlend. The family visualization groups this membership for readability while the original saved order and exact protocol table remain visible. It does not merge the two sets. The public family table describes the adapted meta-rules together; no unsupported individual algorithm formula or effect is inferred.

Selection uses eligible development evidence and is frozen before protocol-specific complete store-week outer evaluation. R16 meta-models additionally require eligible development windows; non-estimable candidates have no score. The fixed V3 references and DirectPooledHGB are not substituted into R16.

Research Validation retains paired matched disjoint-origin blocks and the saved method-minus-comparator WAPE convention. A negative difference favors the named method under that convention, without supplying any empirical difference. Block 2 uses Holm within the full estimable primary family, keeping V3 and R19 separate. Block 4 is sensitivity design and receives no primary Holm-adjusted p-value.

All nominal/protocol parameters remain exact public text: 5,000 bootstrap draws, pointwise 95% interval interpretation, minimum 12 disjoint origins and 6 blocks. These are design requirements, not measured intervals, observed sample counts or claims of estimability. Past-only features, development-target chronology, selection freezing and origin-available later rolling actuals remain explicit.

Artifact verification, workflow replay, independent reproduction and prospective validation preserve their exact four-row source evidence table. Statistical inference is a separate fifth workspace category, not a fabricated row in that table. For A/B the boundary is labeled Does not establish; C/D retain Current claim. Matching hashes does not establish independent reproduction, predictive validity or prospective validation. Unavailable inference is distinct from non-significance.

The exporter constructs each field explicitly and never serializes a complete source-page object, withheld register, numerical result artifact, unapproved row property or private file. Public source filenames are citations only; they are not fetched. Canary tests inject scores, effects, interval and p-value fields; these are absent before JSON serialization. Only the supported block-length list has numeric values within the Batch 6 subtree; approved methodological numbers embedded in original protocol text remain unchanged.

Strict runtime models validate ordered protocol, candidate and dataset registries, selected-context identities, evidence-label identities/boundary kinds, both inference families, both block lengths, all required table rows and unknown-property rejection. Malformed or unavailable payloads fail closed with the existing recovery state, not sample scores or zeros.

Canonical display routes are `page=model-strategies&dataset=M5|Favorita&strategyProtocol=V3|R16` and `page=research-validation&dataset=M5|Favorita&inferenceFamily=V3|R19&block=2|4`. Defaults are M5/V3 and M5/V3/2. Candidate/claim inspection is transient local UI state and does not mutate evidence. A strategy protocol switch clears inapplicable candidate selection. All four Advanced Research overview links are now internal and preserve only relevant dataset/design context.


## Phase 8 — additive schema 8 public evidence

The four frozen input files remain unchanged. Existing schema-7 sections remain semantically identical. New phase8 contains only:

- annual.yearly: six explicit model/WAPE/MAE/RMSE/year/trainWeeks/forecastWeeks records.
- annual.pooled: three original model/WAPE/MAE/RMSE records, with a separate source and aggregation rule.
- questions: exact FR-OV-QUESTIONS identity/source and four question/design/boundary rows.
- families: exact FR-OV-MODELS identity/source and four family/role rows.
- ablationChanges: original five labels and decimal-equivalent Change (pp) values relative to the existing full-model mean.

Yearly origins remain 2014/2015 with 104/156 training weeks and 52 forecast weeks each. Pooled evaluation uses its original source values, not averages of the yearly percentages. No additional forecast protocol, private result or numerical advanced-research finding is introduced.

Strict nested schemas reject unknown keys and invalid membership. Tests compare all restored source values/columns and inject private canaries before export and at browser load. Existing golden assertions retain their hashes; the Batch 5 preservation test excludes only the new additive phase8 section in addition to its existing exclusions.
