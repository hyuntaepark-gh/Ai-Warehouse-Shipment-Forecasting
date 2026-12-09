# Phase 7 — Complete feature-parity matrix

Evidence reviewed December 8–9, 2026. Local QA only; no release is authorized.

All 13 destinations exist; standalone functional parity remains incomplete. Original Streamlit charts and tables remain preserved. Classification applies to Next.js, not scientific validation.

## Chart Counts

- Fully migrated: 17
- Functionally represented in Next.js: 10
- Missing and requiring migration: 1

## Table Counts

- Still available only in Streamlit: 2
- Intentionally excluded due to public-data restrictions: 5
- Fully migrated: 30
- Functionally represented in Next.js: 11
- Missing and requiring migration: 3

## Classification policy

- **Fully migrated**: Complete source dataset/definition and equivalent control behavior reachable on the corresponding workspace. Reformatting is permitted.
- **Functionally represented in Next.js**: Data/purpose represented through another page, summary or different structure; this does not certify exact original exhibit/workflow parity.
- **Still available only in Streamlit**: Exact public supporting exhibit remains only in Streamlit; related navigation does not replace its original rows.
- **Intentionally excluded due to public-data restrictions**: Do not migrate private outputs or publication filename registers; preserve generic disclosure and approved citations.
- **Missing and requiring migration**: Public chart/table/column absent from Next.js; explicit migration or review-approved deferral is required before standalone cutover.

## Page workflows

| Page | Workflow / coverage | Limitation |
|---|---|---|
| Capstone Overview | KPIs, rolling comparison, exact evidence, dedicated-page links | Original complete-record exhibits relocated |
| Model Performance | Experiment/model/metric selection, chart/table and evidence | Category/feature evidence relocated to Reliability; generic Plotly tools differ |
| Research Overview | Dataset/workstream selection, four accessible workstreams | Exact questions/design and model-family tables remain Streamlit-only |
| Data Foundation | Coverage, feature definitions, filters, evidence | No private input rows exported |
| Demand Trends | Historical aggregate exploration and evidence | No invented observations or prospective curves |
| Warehouse Explorer | Warehouse selection, supported model comparisons | Warehouse evaluation remains separate from network metrics |
| Forecast Reliability | Empirical coverage, nominal targets, interval methods, feature evidence | Complete-record feature-ablation Change (pp) column absent |
| Demand Outlook | Separate rolling, annual and recursive protocols with archived status | Earlier annual-origin chart and two public tables missing |
| Planning Insights | Saved assumptions, alerts, reliability and monitoring | Scenario selection changes assumptions only; no simulations |
| Forecast Horizons | M5/Favorita and five horizons, direct/recursive methodology | Restricted numerical evidence intentionally excluded |
| Numerical Stability | Two datasets, five horizons, five configurations | Correction and component removal remain distinct |
| Model Strategies | Dataset and V3/R16 selectors, candidate eligibility and evidence | No rankings or private scores |
| Research Validation | Dataset, V3/R19 and block 2/4 selection, evidence definitions | No private inference values; hashes are not reproduction |

## Original charts inventory

| ID | Original page / exhibit | Classification | Next.js destination | Evidence / limitation |
|---|---|---|---|---|
| C01 | Executive Overview — Matched rolling four-model WAPE | Fully migrated | Capstone Overview | Exact published dataset, population and supported interactions retained. |
| C02 | Executive Overview — Fixed-origin annual exhibit | Functionally represented in Next.js | Demand Outlook: annual | Evidence moved to the listed dedicated page; native interaction/encoding replaces the original Overview/Plotly exhibit. |
| C03 | Executive Overview — M5 retail replication | Functionally represented in Next.js | Model Performance: M5 | Evidence moved to the listed dedicated page; native interaction/encoding replaces the original Overview/Plotly exhibit. |
| C04 | Executive Overview — Recursive 12-week comparison | Functionally represented in Next.js | Demand Outlook: recursive | Evidence moved to the listed dedicated page; native interaction/encoding replaces the original Overview/Plotly exhibit. |
| C05 | Executive Overview — Category annual folds and published mean | Functionally represented in Next.js | Forecast Reliability: category | Analytical evidence is reachable on a dedicated Next.js page; original combined exhibit/workflow is not reproduced in place. Category mean is separate from annual-fold bars. |
| C06 | Executive Overview — Warehouse-specific model WAPE | Functionally represented in Next.js | Warehouse Explorer: accuracy | Evidence moved to the listed dedicated page; native interaction/encoding replaces the original Overview/Plotly exhibit. |
| C07 | Executive Overview — Category feature-removal WAPE | Functionally represented in Next.js | Forecast Reliability: feature sensitivity | Evidence moved to the listed dedicated page; native interaction/encoding replaces the original Overview/Plotly exhibit. |
| C08 | Executive Overview — Warehouse empirical interval coverage | Functionally represented in Next.js | Forecast Reliability: intervals | Evidence moved to the listed dedicated page; native interaction/encoding replaces the original Overview/Plotly exhibit. |
| C09 | Executive Overview — Historical alert outcomes | Functionally represented in Next.js | Forecast Reliability: alerts | Evidence moved to the listed dedicated page; native interaction/encoding replaces the original Overview/Plotly exhibit. |
| C10 | Historical Demand — Warehouse weekly-demand CV | Fully migrated | Demand Trends | Exact published dataset, population and supported interactions retained. |
| C11 | Warehouse Analytics — Warehouse grouped accuracy | Fully migrated | Warehouse Explorer: accuracy | Exact published dataset, population and supported interactions retained. |
| C12 | Warehouse Analytics — Warehouse CV comparison | Fully migrated | Warehouse Explorer: variability | Exact published dataset, population and supported interactions retained. |
| C13 | Model Comparison — Detailed rolling comparison | Fully migrated | Model Performance: rolling | Exact published dataset, population and supported interactions retained. |
| C14 | Model Comparison — Detailed annual comparison | Fully migrated | Model Performance: annual | Exact published dataset, population and supported interactions retained. |
| C15 | Model Comparison — Category backtests | Functionally represented in Next.js | Forecast Reliability: category | Analytical evidence is reachable on a dedicated Next.js page; original combined exhibit/workflow is not reproduced in place. Category mean is separate from annual-fold bars. |
| C16 | Model Comparison — Earlier annual origins | Missing and requiring migration | No Next.js earlier-annual-origin view | Approved yearly and pooled annual-origin results are absent from the presentation contract. Original chart remains intact in Streamlit. |
| C17 | Model Comparison — M5 comparison | Fully migrated | Model Performance: M5 | Exact published dataset, population and supported interactions retained. |
| C18 | Future Forecasting — Rolling outlook exhibit | Fully migrated | Demand Outlook: rolling | Exact published dataset, population and supported interactions retained. |
| C19 | Future Forecasting — Annual outlook exhibit | Fully migrated | Demand Outlook: annual | Exact published dataset, population and supported interactions retained. |
| C20 | Future Forecasting — Recursive outlook exhibit | Fully migrated | Demand Outlook: recursive | Exact published dataset, population and supported interactions retained. |
| C21 | Operational Insights — Planning alert outcomes | Fully migrated | Planning Insights: risk | Exact published dataset, population and supported interactions retained. |
| C22 | Operational Insights — Planning interval evidence | Fully migrated | Planning Insights: interval reliability | Exact published dataset, population and supported interactions retained. |
| C23 | Model Validation — Reliability category backtests | Functionally represented in Next.js | Forecast Reliability: category | Analytical evidence is reachable on a dedicated Next.js page; original combined exhibit/workflow is not reproduced in place. Category mean is separate from annual-fold bars. |
| C24 | Model Validation — Reliability empirical coverage | Fully migrated | Forecast Reliability: intervals | Exact published dataset, population and supported interactions retained. |
| C25 | Model Validation — Reliability feature sensitivity | Fully migrated | Forecast Reliability: feature sensitivity | Exact published dataset, population and supported interactions retained. |
| C26 | Model Validation — Reliability alert outcomes | Fully migrated | Forecast Reliability: alerts | Exact published dataset, population and supported interactions retained. |
| C27 | Data Foundation — Source/dated/modeling populations | Fully migrated | Data Foundation: lineage | Exact published dataset, population and supported interactions retained. |
| C28 | Data Foundation — Overlapping data-quality flags | Fully migrated | Data Foundation: quality | Exact published dataset, population and supported interactions retained. |

## Original tables inventory

| ID | Original page / exhibit | Classification | Next.js destination | Evidence / limitation |
|---|---|---|---|---|
| T01 | Research Overview — Questions and experimental design | Still available only in Streamlit | Research Overview / method workspaces (purpose represented) | Related workstream navigation/family visualization exists, but this exact public source table is not exported. Retain Streamlit or approve an explicit deferral/migration. |
| T02 | Research Overview — Model families | Still available only in Streamlit | Model Strategies (related families only) | Related workstream navigation/family visualization exists, but this exact public source table is not exported. Retain Streamlit or approve an explicit deferral/migration. |
| T03 | Research Overview — Exact excluded result references | Intentionally excluded due to public-data restrictions | Restricted publication metadata excluded | Private-output filename register intentionally not serialized; generic restriction and authored public citations remain. No restricted result has been migrated. |
| T04 | Forecast Horizons — Error and sample-coverage contract | Fully migrated | Forecast Horizons | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T05 | Forecast Horizons — Selected forecast configuration | Fully migrated | Forecast Horizons | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T06 | Forecast Horizons — Exact excluded result references | Intentionally excluded due to public-data restrictions | Restricted publication metadata excluded | Private-output filename register intentionally not serialized; generic restriction and authored public citations remain. No restricted result has been migrated. |
| T07 | Numerical Stability — Saved preprocessing configurations | Fully migrated | Numerical Stability | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T08 | Numerical Stability — Conditions for a controlled numerical claim | Fully migrated | Numerical Stability | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T09 | Numerical Stability — Exact excluded result references | Intentionally excluded due to public-data restrictions | Restricted publication metadata excluded | Private-output filename register intentionally not serialized; generic restriction and authored public citations remain. No restricted result has been migrated. |
| T10 | Model Strategies — Candidate-selection rules | Fully migrated | Model Strategies | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T11 | Model Strategies — Selected experimental protocol | Fully migrated | Model Strategies: V3 | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T12 | Model Strategies — Exact excluded result references | Intentionally excluded due to public-data restrictions | Restricted publication metadata excluded | Private-output filename register intentionally not serialized; generic restriction and authored public citations remain. No restricted result has been migrated. |
| T13 | Model Strategies — Selected experimental protocol | Fully migrated | Model Strategies: R16 | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T14 | Research Validation — What each kind of validation establishes | Fully migrated | Research Validation | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T15 | Research Validation — Inference and leakage safeguards | Fully migrated | Research Validation | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T16 | Research Validation — Exact excluded result references | Intentionally excluded due to public-data restrictions | Restricted publication metadata excluded | Private-output filename register intentionally not serialized; generic restriction and authored public citations remain. No restricted result has been migrated. |
| T17 | Executive Overview — Comparison data and evaluation source | Functionally represented in Next.js | Overview chart and Model Performance | Published content is represented on the listed page, with changed table structure, source summaries or relocated detailed evidence; not a byte-for-byte table/workflow migration. |
| T18 | Executive Overview — Complete record table | Functionally represented in Next.js | Data Foundation: complete quality methodology | Published content is represented on the listed page, with changed table structure, source summaries or relocated detailed evidence; not a byte-for-byte table/workflow migration. |
| T19 | Executive Overview — Complete-record rolling summary | Functionally represented in Next.js | Overview chart / Model Performance | Published content is represented on the listed page, with changed table structure, source summaries or relocated detailed evidence; not a byte-for-byte table/workflow migration. |
| T20 | Executive Overview — Complete-record annual summary | Functionally represented in Next.js | Demand Outlook: annual | Published content is represented on the listed page, with changed table structure, source summaries or relocated detailed evidence; not a byte-for-byte table/workflow migration. |
| T21 | Executive Overview — Complete-record M5 summary | Functionally represented in Next.js | Model Performance: M5 | Published content is represented on the listed page, with changed table structure, source summaries or relocated detailed evidence; not a byte-for-byte table/workflow migration. |
| T22 | Executive Overview — Complete-record recursive summary | Functionally represented in Next.js | Demand Outlook: recursive | Published content is represented on the listed page, with changed table structure, source summaries or relocated detailed evidence; not a byte-for-byte table/workflow migration. |
| T23 | Executive Overview — Category folds and published mean | Functionally represented in Next.js | Forecast Reliability: category | Published content is represented on the listed page, with changed table structure, source summaries or relocated detailed evidence; not a byte-for-byte table/workflow migration. |
| T24 | Executive Overview — Warehouse weeks and model errors | Functionally represented in Next.js | Warehouse Explorer: accuracy | Published content is represented on the listed page, with changed table structure, source summaries or relocated detailed evidence; not a byte-for-byte table/workflow migration. |
| T25 | Executive Overview — Feature-removal means and change (pp) | Missing and requiring migration | Forecast Reliability: feature sensitivity (means only) | Mean WAPE is represented, but the original Change (pp) column is not displayed. Original complete table remains in Streamlit; explicit parity gap. |
| T26 | Executive Overview — Warehouse/aggregate empirical coverage | Functionally represented in Next.js | Forecast Reliability: intervals (aggregate in summary) | All warehouse rows remain; the original aggregate row is represented by separately scoped summary indicators. |
| T27 | Executive Overview — Alert confusion outcomes | Functionally represented in Next.js | Forecast Reliability: alerts | Published content is represented on the listed page, with changed table structure, source summaries or relocated detailed evidence; not a byte-for-byte table/workflow migration. |
| T28 | Historical Demand — Evidence table | Fully migrated | Demand Trends | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T29 | Historical Demand — Evidence table | Fully migrated | Demand Trends: unavailable traces | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T30 | Warehouse Analytics — Evidence table | Fully migrated | Warehouse Explorer: accuracy | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T31 | Model Comparison — Evidence table | Fully migrated | Model Performance: rolling | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T32 | Model Comparison — Earlier annual origins: six detailed rows | Missing and requiring migration | Absent from Next.js | Cleared historical yearly/pooled results remain in Streamlit only. Missing from Next.js exporter and UI; critical standalone-cutover parity gap. |
| T33 | Model Comparison — Earlier annual origins: three pooled rows | Missing and requiring migration | Absent from Next.js | Cleared historical yearly/pooled results remain in Streamlit only. Missing from Next.js exporter and UI; critical standalone-cutover parity gap. |
| T34 | Model Comparison — Evidence table | Fully migrated | Forecast Reliability: category | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T35 | Model Comparison — Evidence table | Fully migrated | Forecast Reliability: feature sensitivity | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T36 | Model Comparison — Evidence table | Fully migrated | Model Performance: annual | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T37 | Model Comparison — Evidence table | Fully migrated | Model Performance: M5 | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T38 | Model Comparison — Evidence table | Fully migrated | Model Performance: recursive | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T39 | Future Forecasting — Evidence table | Fully migrated | Demand Outlook: archive | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T40 | Future Forecasting — Evidence table | Fully migrated | Demand Outlook: annual | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T41 | Operational Insights — Evidence table | Fully migrated | Planning Insights: risk | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T42 | Operational Insights — Evidence table | Fully migrated | Planning Insights: monitoring | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T43 | Operational Insights — Evidence table | Functionally represented in Next.js | Planning Insights: intervals (aggregate in summary) | All warehouse rows remain; the original aggregate row is represented by separately scoped summary indicators. |
| T44 | Operational Insights — Evidence table | Fully migrated | Planning Insights: saved assumptions | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T45 | Model Validation — Evidence table | Fully migrated | Forecast Reliability: validation scope | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T46 | Data Foundation — Data dictionary | Fully migrated | Data Foundation: prepared roles | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T47 | Data Foundation — Dataset roles | Fully migrated | Data Foundation: dataset roles | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T48 | Data Foundation — Evidence table | Fully migrated | Data Foundation: lineage populations | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T49 | Data Foundation — Evidence table | Fully migrated | Data Foundation: preparation decisions | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T50 | Data Foundation — Evidence table | Fully migrated | Data Foundation: original dictionary | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T51 | Data Foundation — Evidence table | Fully migrated | Data Foundation: feature roles | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |

## Cutover gates and comparison limits

C16 and T32/T33 are approved public earlier annual-origin exhibits: six detailed yearly rows and three pooled rows in warehouse_operations.json. Their omission is a P1 standalone-cutover gap. T01/T02 and T25 are additional supporting parity limitations. Approve focused migration or explicitly accept a reduced-scope hybrid release with a functioning Streamlit companion. Route coverage is not parity.

All 51 original tables remain: 50 exact baseline hashes; one existing blank-cell-to-Not reported display normalization preserves populated values. A 52nd nonnumerical scope comparison is an already-reviewed addition, excluded from the original denominator. Generic all-column sorting and Plotly zoom/pan are not uniformly replicated; native controls and exact-value tables represent selected workflows only.
