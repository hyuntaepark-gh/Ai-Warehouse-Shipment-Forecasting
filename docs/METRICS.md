# Metric definitions and permitted derivations

| Metric | Definition | Domain and interpretation |
|---|---|---|
| WAPE | 100 × sum absolute forecast errors / sum absolute actual demand on the stated cohort | Nonnegative; may exceed 100%. Undefined with zero denominator; lower is better. |
| MAE | Mean absolute forecast error | Nonnegative, target units; cohort/scale dependent |
| RMSE | Square root of mean squared error | Nonnegative, target units; emphasizes larger errors |
| Observed interval coverage | 100 × covered observations / evaluated observations | 0–100%; assess with nominal target, calibration and width |
| Alert precision | 100 × captured high-demand cases / triggered alerts | 0–100%; undefined with no alerts |
| Alert recall | 100 × captured high-demand cases / actual high-demand cases | 0–100%; undefined with no actual positives |
| Derived F1 | 200 × TP / (2TP + FP + FN) | Percent harmonic mean; undefined if denominator is zero |
| CV | Standard deviation / mean in the stated EDA population | Dimensionless; not capacity, volume or a forecast score |

The application reads approved WAPE/MAE/RMSE statistics rather than recomputing them from unavailable target arrays. Pooled WAPE is not mean-origin WAPE or an unweighted mean of warehouse percentages. A relative reduction is `100 × (baseline_error − model_error) / baseline_error`; positive means less error, negative means more error. A percentage-point change is subtraction of percentage values. Both use the published rounded scores and are explicitly labeled derived; neither measures operational savings.

The approved alert counts imply TP=24, FP=178, FN=0 and TN=5. Derived F1 rounds to 21.24%. This adds arithmetic interpretation of existing counts, not a new experiment. Only one approved threshold operating point is available; a threshold sensitivity curve, precision-recall curve or calibrated threshold slider cannot be reconstructed.

The empirical intervals cover 188/207 outcomes (90.82%) against a 90% nominal target. The separate quantile method's observed coverage is not combined with this result. Interval-width arrays and residual diagnostics remain unavailable. The category Seasonal Naive mean remains the source-reported 20.68%; do not overwrite it with an average computed from rounded annual display values.

Numeric schemas reject invalid types and non-finite numbers, while semantics check denominators, cohort alignment, coverage and count arithmetic. Missing data is shown as unavailable, not zero. Model comparison helpers refuse invalid denominators and mismatched experiment contracts.
