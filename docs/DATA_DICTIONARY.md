# Data dictionary and lineage

The main source is Historical Product Demand. The table describes prepared analytical roles, not a claim about the original CSV's pandas dtypes.

| Source field | Prepared type | Role and treatment |
|---|---|---|
| Product_Code | Categorical identifier | Product grouping; 2,160 source products |
| Warehouse | Categorical identifier | A, C, J and S grouping; keep local and aggregate errors separate |
| Product_Category | Categorical identifier | 33 source categories; grouping and model feature where specified |
| Date | Parsed date/time | Weekly chronology; 11,239 records lack usable dates |
| Order_Demand | Numeric, signed quantity | Original target retains signs, zeros and repeated records; proxy for shipments |

There are 1,048,575 source records, 1,037,336 dated observations and 1,036,643 core modeling rows in complete years 2012–2016. Boundary-year exclusion follows usable-date filtering. Repeated-row, zero and negative checks refer to different, overlapping populations; subtracting them as successive cleaning losses would be incorrect. Repeated order lines are not proven erroneous duplicates.

```mermaid
flowchart LR
    R[Original order lines] --> D[Parse usable dates]
    D --> Y[Keep complete study years]
    Y --> W[Weekly signed-demand aggregation]
    W --> F[Origin-available lags and shifted rolling features]
    F --> E[Chronological experiment-specific evaluation]
    E --> A[Reviewed aggregate reporting assets]
```

Lag-52 and shifted rolling statistics use earlier demand; calendar indicators describe target dates without using future demand. Not every model uses every feature. Rolling evaluation may refresh inputs with earlier observed test demand. Recursive evaluation feeds predictions into later lag inputs instead. These are different information sets.

Available public summaries include model errors, per-warehouse WAPE, EDA CV, seasonal diagnostics, aggregate interval coverage and alert counts. Dated targets, predictions, interval bounds, residual sequences, SHAP contributions, capacity, inventory, staffing, lead times and measured costs are unavailable in this package. A selected warehouse count of zero represents an empty UI selection, not measured zero demand.

M5 and Favorita are independent retail datasets; they are not merged with the warehouse target. CFS contextual coverage is independently governed and does not become a training label. Source references, notebook hashes and population-specific preparation details are in `public_reporting/manifest.json` and `capstone_summary.json`.
