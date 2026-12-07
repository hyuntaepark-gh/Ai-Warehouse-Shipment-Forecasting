# Research methods and experiment registry

The public registry in `research_registry.py` binds a result to its dataset, target, protocol, cohort, origin information and source. `require_comparable` refuses changes to that contract. UI baseline arithmetic selects one existing experiment, never a cross-dataset leaderboard. MAE/RMSE also depend on target scale and cannot be ranked across unrelated targets.

| Experiment ID | Target and cohort | Origin information | Public reference |
|---|---|---|---|
| rolling | Total order demand; 51 matched 2016 network weeks | Rolling one-week evaluation; observed history refreshes lags | Main report §5.1 Table 1; weekly notebook cell 645 |
| annual | Total order demand; separate 52-week 2016 annual test | One origin at the end of 2015; no actual-demand refresh | Academic slide 10; weekly cells 699, 1531 |
| m5 | Separate retail sales; ten stores, 520 store-weeks | Separate replication contract; exact calendar dates unavailable in public summary | Main report §5.4; weekly cells 1315, 1336 |
| recursive | Warehouse-week order demand; three eligible warehouses, 36 warehouse-weeks | 12 steps from the end-2015 origin; predictions feed later features | Main report §6; weekly cell 1407 |

Other evidence has its own population: local warehouse WAPE uses 207 warehouse-weeks; EDA CV describes 2012–2016; category-year errors cover 2014–2016; earlier annual results and their pooled statistics use separate development folds. A mean of annual WAPE differs from pooled WAPE. Published category means retain their original precision, even where averaging displayed rounded yearly values gives a slightly different result.

## Temporal evaluation

```mermaid
flowchart LR
    T[Earlier training observations] --> V[Historical development folds]
    V --> C[Choose configuration using development evidence]
    C --> F[Freeze experiment origin and eligible cohort]
    F --> P[Generate later forecasts with permitted information]
    P --> S[Score matched target observations]
    S --> I[Interpret retrospectively]
```

This diagram expresses the intended evaluation boundary, not a new proof of leak-free independent validation. The 2016 period was reused across analyses; earlier folds informed configuration choices. The source review checked shifted features and origin conventions but did not rerun all experiments. Retrospective selection, saved artifact verification, replay, independent reproduction and prospective business validation are distinct claims.

## Advanced extension

The public methods define five horizons (1, 4, 12, 26, 52 weeks), DirectRidge and RecursiveRidge, preprocessing configurations, V3 references and separate R16 meta-comparators. V3 and R19 inference families use paired blocks of disjoint origins, 5,000 bootstrap draws in the saved method, primary block length 2 with Holm adjustment where estimable, and block length 4 as sensitivity without a primary Holm assignment.

Horizon comparisons require the same dataset and horizon-specific complete-case cohort. They do not imply one common population across all horizons. V3 and R16 are separate families. Selection quantities such as mean-origin WAPE are not substituted for pooled reporting WAPE. Numerical-stability correction and component ablation answer different questions. Retail gross-demand/transformation choices in the extension do not replace the original signed warehouse target.

No advanced effect size, sample count, confidence interval, p-value, strategy score or empirical horizon curve is published here. Diagram changes explain the selected design only. Exact method/source locators are retained in `final_research_methods.json`.
