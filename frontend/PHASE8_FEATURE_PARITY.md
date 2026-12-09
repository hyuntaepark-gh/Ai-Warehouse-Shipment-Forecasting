# Phase 8 — Updated feature-parity matrix

December 9, 2026. Phase 7 remains the historical baseline.

All approved public chart datasets and table exhibits are now represented. This is **public evidence parity**, not a claim of identical Streamlit/Plotly controls or complete standalone production readiness. No missing public exhibit remains in the Phase 7 inventory.

## Chart Counts

- Fully migrated: 18
- Functionally represented in Next.js: 10

## Table Counts

- Fully migrated: 35
- Intentionally excluded due to public-data restrictions: 5
- Functionally represented in Next.js: 11

## Restored gaps

C16: original TimesFM 3.0 / ETS / Seasonal Naive annual WAPE at 2014 and 2015. T32: six source-order rows with all seven original columns. T33: three source-order pooled rows with all four columns. Pooled 2014–2015 WAPE is the original reported value, not an arithmetic average.

T01/T02: exact original research question/design/boundary and model-family/role tables. T25: exact decimal-difference Change (pp) column alongside unchanged mean WAPE. Values are not new research analyses.

## Original charts inventory

| ID | Original workspace / exhibit | Status | Next.js destination | Assessment |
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
| C16 | Model Comparison — Earlier annual origins | Fully migrated | Model Performance: Earlier annual origins | Original three series, two years, exact six WAPE observations; yearly and pooled evidence separate. Native highlight and source-order tables. |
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

| ID | Original workspace / exhibit | Status | Next.js destination | Assessment |
|---|---|---|---|---|
| T01 | Research Overview — Questions and experimental design | Fully migrated | Research Overview: original research questions | Restored exact approved public exhibit, columns and definitions. Source membership/values covered by Phase 8 regressions; no private inputs. |
| T02 | Research Overview — Model families | Fully migrated | Research Overview: original model families | Restored exact approved public exhibit, columns and definitions. Source membership/values covered by Phase 8 regressions; no private inputs. |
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
| T25 | Executive Overview — Feature-removal means and change (pp) | Fully migrated | Forecast Reliability: feature sensitivity | Restored exact approved public exhibit, columns and definitions. Source membership/values covered by Phase 8 regressions; no private inputs. |
| T26 | Executive Overview — Warehouse/aggregate empirical coverage | Functionally represented in Next.js | Forecast Reliability: intervals (aggregate in summary) | All warehouse rows remain; the original aggregate row is represented by separately scoped summary indicators. |
| T27 | Executive Overview — Alert confusion outcomes | Functionally represented in Next.js | Forecast Reliability: alerts | Published content is represented on the listed page, with changed table structure, source summaries or relocated detailed evidence; not a byte-for-byte table/workflow migration. |
| T28 | Historical Demand — Evidence table | Fully migrated | Demand Trends | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T29 | Historical Demand — Evidence table | Fully migrated | Demand Trends: unavailable traces | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T30 | Warehouse Analytics — Evidence table | Fully migrated | Warehouse Explorer: accuracy | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T31 | Model Comparison — Evidence table | Fully migrated | Model Performance: rolling | Original public rows/definitions, values, population and source contract retained; formatting/control presentation may differ. |
| T32 | Model Comparison — Earlier annual origins: six detailed rows | Fully migrated | Model Performance: Earlier annual origins / yearly | Restored exact approved public exhibit, columns and definitions. Source membership/values covered by Phase 8 regressions; no private inputs. |
| T33 | Model Comparison — Earlier annual origins: three pooled rows | Fully migrated | Model Performance: Earlier annual origins / pooled | Restored exact approved public exhibit, columns and definitions. Source membership/values covered by Phase 8 regressions; no private inputs. |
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

## Full functional-parity limits

The 10 functionally represented charts and 11 functionally represented tables use relocated or purpose-specific presentations. Generic all-column row ordering and original Plotly pan/zoom/hover workflows are not reproduced identically across every page. These are explicit interaction differences, not missing scientific datasets. All 13 destinations and exercised public workflows pass existing and targeted browser regressions. An exhaustive one-for-one control inventory is not certified; obtain workflow acceptance or approve focused control remediation before claiming literal full functional parity.

Five publication filename registers remain intentionally excluded from serialization. Private numerical results, dated prediction traces and forecast quantities are not parity targets. Original Streamlit remains intact for accepted legacy interaction needs. See FEATURE_PARITY_MATRIX.md for Phase 7 page-purpose/control descriptions and historical gaps; this matrix supersedes its missing-public-exhibit classification only.
