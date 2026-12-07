"""Metric definitions and experiment boundaries for the approved public reports."""
from __future__ import annotations
from dataclasses import dataclass
import math

@dataclass(frozen=True)
class MetricDefinition:
    label: str
    unit: str
    interpretation: str
    lower_is_better: bool | None

METRICS = {
    "WAPE (%)": MetricDefinition("WAPE", "%", "Sum absolute error divided by sum absolute actual demand. Lower is better; values can exceed 100%.", True),
    "MAE": MetricDefinition("MAE", "order-demand units", "Mean absolute forecast error on the stated target and cohort.", True),
    "RMSE": MetricDefinition("RMSE", "order-demand units", "Square root of mean squared error; larger misses receive more weight.", True),
    "coverage": MetricDefinition("Observed coverage", "%", "Share of outcomes inside an interval. Interpret relative to its nominal target and width, not as point accuracy.", None),
    "precision": MetricDefinition("Alert precision", "%", "Captured high-demand outcomes divided by all alerts.", False),
    "recall": MetricDefinition("Alert recall", "%", "Captured high-demand outcomes divided by all actual high-demand outcomes.", False),
    "f1": MetricDefinition("Derived F1", "%", "Harmonic mean of precision and recall, calculated from the approved confusion counts.", False),
    "cv": MetricDefinition("Coefficient of variation", "dimensionless", "Standard deviation divided by mean demand in the stated EDA population; not a volume or capacity measure.", None),
}

@dataclass(frozen=True)
class Experiment:
    id: str
    dataset: str
    target: str
    protocol: str
    cohort: str
    origin_information: str
    source: str


def experiments(summary: dict) -> dict[str, Experiment]:
    records = {}
    for item in summary["experiments"]:
        records[item["id"]] = Experiment(item["id"], "M5 retail sales" if item["id"] == "m5" else "Historical Product Demand", "Store-level retail sales" if item["id"] == "m5" else "Warehouse-week order demand" if item["id"] == "recursive" else "Total order demand", item["title"], item["scope"], item["protocol"], item["reference"])
    return records


def require_comparable(left: Experiment, right: Experiment) -> None:
    if left != right:
        raise ValueError("Compare scores only within the same dataset, target, origin protocol and matched cohort.")


def experiment(summary: dict, identifier: str) -> dict:
    return next(item for item in summary["experiments"] if item["id"] == identifier)


def reported_score(summary: dict, identifier: str, model: str) -> float:
    item = experiment(summary, identifier)
    return item["wape"][item["models"].index(model)]


def percent(value: float, decimals: int = 2) -> str:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        return "Unavailable"
    return f"{value:.{decimals}f}%"


def relative_error_reduction(baseline: float, candidate: float) -> float | None:
    """Derived from displayed errors; negative values honestly indicate deterioration."""
    if any(isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x) or x < 0 for x in (baseline, candidate)):
        raise ValueError("Errors must be finite, nonnegative numbers.")
    return None if baseline == 0 else 100 * (baseline-candidate) / baseline


def alert_confusion(alerts: dict) -> dict[str, int]:
    tp = alerts["captured"]
    fp = alerts["triggered"] - tp
    fn = alerts["actual_high"] - tp
    tn = alerts["observations"] - tp - fp - fn
    if any(type(x) is not int or x < 0 for x in (tp, fp, fn, tn)):
        raise ValueError("Confusion counts must be nonnegative integers.")
    return {"captured": tp, "false_alerts": fp, "missed": fn, "correct_non_alerts": tn}


def derived_f1(alerts: dict) -> float | None:
    counts = alert_confusion(alerts)
    denominator = 2*counts["captured"] + counts["false_alerts"] + counts["missed"]
    return None if denominator == 0 else 200*counts["captured"]/denominator


def headline_cards(summary: dict) -> list[tuple[str, str, str]]:
    return [(percent(reported_score(summary, "rolling", "XGBoost")), "Rolling XGBoost WAPE", "2016 · 51 matched total-demand weeks"),
            (percent(reported_score(summary, "annual", "TimesFM 3.0")), "Annual TimesFM 3.0 WAPE", "2016 · fixed origin · 52 weeks"),
            (percent(reported_score(summary, "m5", "XGBoost")), "M5 XGBoost WAPE", "Separate retail task · 10 stores"),
            (percent(summary["coverage"]["observed"]), "Observed interval coverage", f'{summary["coverage"]["target"]:g}% target · {summary["coverage"]["warehouse_weeks"]} warehouse-weeks')]
