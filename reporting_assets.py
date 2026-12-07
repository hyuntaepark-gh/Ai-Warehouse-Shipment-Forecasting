"""Read only the three reviewed public reports; private research is never cached."""
from __future__ import annotations
import hashlib
import json
import math
import re
from datetime import date
from pathlib import Path
from typing import Any

import streamlit as st
from jsonschema import Draft202012Validator, FormatChecker
from jsonschema.exceptions import SchemaError

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "public_reporting"
ASSET_NAMES = ("capstone_summary.json", "warehouse_operations.json", "final_research_methods.json")
STATUSES = {"capstone_summary.json": "cleared_authored_summary", "warehouse_operations.json": "cleared_authored_summary", "final_research_methods.json": "cleared_authored_methodology"}
MAX_BYTES = 1_000_000

class PublicArtifactError(ValueError):
    """Safe diagnostic identifier, without source paths, values or payload text."""
    def __init__(self, code: str, asset: str = "public_reports") -> None:
        self.code, self.asset = code, asset
        super().__init__(f"Public report verification failed ({code}).")

def _read_file(folder: Path, name: str) -> bytes:
    if folder.is_symlink() or folder.is_junction():
        raise PublicArtifactError("linked_report_directory", name)
    path = folder / name
    try:
        if path.is_symlink() or path.is_junction() or path.resolve() != path.absolute():
            raise PublicArtifactError("linked_report_file", name)
        with path.open("rb") as stream:
            data = stream.read(MAX_BYTES + 1)
        if len(data) > MAX_BYTES:
            raise PublicArtifactError("oversized_report", name)
        return data
    except OSError as error:
        raise PublicArtifactError("report_unavailable", name) from error

def strict_json(data: bytes, asset: str) -> Any:
    def pairs(items):
        obj = {}
        for key, value in items:
            if key in obj:
                raise ValueError("duplicate key")
            obj[key] = value
        return obj
    def constant(_):
        raise ValueError("non-finite JSON constant")
    try:
        return json.loads(data, object_pairs_hook=pairs, parse_constant=constant)
    except (UnicodeError, ValueError, TypeError, RecursionError) as error:
        raise PublicArtifactError("invalid_json", asset) from error

def read_manifest(folder: Path = ASSETS) -> dict:
    folder = Path(folder).absolute()
    manifest = strict_json(_read_file(folder, "manifest.json"), "manifest.json")
    if not isinstance(manifest, dict) or type(manifest.get("schema_version")) is not int or manifest["schema_version"] != 1:
        raise PublicArtifactError("unsupported_manifest")
    pins = manifest.get("assets")
    if (not isinstance(pins, list) or len(pins) != len(ASSET_NAMES) or
            any(not isinstance(x, dict) or not isinstance(x.get("path"), str) for x in pins) or
            {x.get("path") for x in pins} != set(ASSET_NAMES) or
            not isinstance(manifest.get("authorization_basis"), str) or not manifest["authorization_basis"].strip()):
        raise PublicArtifactError("unreviewed_asset_inventory")
    references = manifest.get("references")
    exhibits = manifest.get("exhibits")
    if (not isinstance(references, dict) or
            any(not isinstance(references.get(key), str) or not references[key].strip()
                for key in ("dataset", "coverage", "rolling", "annual", "m5", "recursive", "category")) or
            not isinstance(manifest.get("source_availability"), str) or
            not isinstance(exhibits, list) or len(exhibits) != 5 or
            any(not isinstance(item, dict) or not isinstance(item.get("id"), str) for item in exhibits)):
        raise PublicArtifactError("invalid_manifest_references")
    if ({item["id"] for item in exhibits} != {"warehouse", "ablation", "interval", "alerts", "horizons"} or
            any(item.get("publication_status") != "cleared_authored_summary" for item in exhibits)):
        raise PublicArtifactError("report_not_cleared")
    for pin in pins:
        name = pin["path"]
        if not isinstance(pin.get("sha256"), str) or not re.fullmatch(r"[0-9a-f]{64}", pin["sha256"]):
            raise PublicArtifactError("invalid_integrity_pin", name)
        if name != "capstone_summary.json" and pin.get("publication_status") != STATUSES[name]:
            raise PublicArtifactError("report_not_cleared", name)
    return manifest

def _finite(value: Any, asset: str) -> None:
    if isinstance(value, float) and not math.isfinite(value):
        raise PublicArtifactError("non_finite_value", asset)
    if isinstance(value, dict):
        for item in value.values():
            _finite(item, asset)
    elif isinstance(value, list):
        for item in value:
            _finite(item, asset)

def _aligned(*sequences) -> bool:
    return len({len(x) for x in sequences}) == 1

def validate_semantics(name: str, data: dict) -> None:
    """Check mathematical domains and cohort alignment, without recomputing research."""
    _finite(data, name)
    if name == "capstone_summary.json":
        experiments = data["experiments"]
        if {x["id"] for x in experiments} != {"rolling", "annual", "m5", "recursive"}:
            raise PublicArtifactError("experiment_registry_mismatch", name)
        for experiment in experiments:
            if (not experiment["models"] or len(set(experiment["models"])) != len(experiment["models"]) or
                    not _aligned(experiment["models"], experiment["wape"]) or any(x < 0 for x in experiment["wape"])):
                raise PublicArtifactError("invalid_model_comparison", name)
        facts, population = data["dataset"], data["methodology"]["population"]
        if facts["original_records"] - population["missing_dates"] != population["dated_observations"] or population["dated_observations"] < facts["modeling_rows"]:
            raise PublicArtifactError("population_contract_mismatch", name)
        category = data["category"]
        if not _aligned(category["years"], category["Seasonal Naive"], category["XGBoost"]) or len(set(category["years"])) != len(category["years"]):
            raise PublicArtifactError("category_cohort_mismatch", name)
        for model in ("Seasonal Naive", "XGBoost"):
            values = category[model]
            if not values or any(x < 0 for x in values) or abs(sum(values)/len(values) - category["mean"][model]) > .010000001:
                raise PublicArtifactError("reported_precision_mismatch", name)
        advanced = data["advanced"]
        warehouse = advanced["warehouse"]
        if not _aligned(warehouse["warehouses"], warehouse["observations"], *(warehouse[k] for k in ("Naive", "Random Forest", "XGBoost"))):
            raise PublicArtifactError("warehouse_cohort_mismatch", name)
        if len(set(warehouse["warehouses"])) != len(warehouse["warehouses"]) or any(n <= 0 for n in warehouse["observations"]):
            raise PublicArtifactError("invalid_warehouse_population", name)
        if any(x < 0 for key in ("Naive", "Random Forest", "XGBoost") for x in warehouse[key]):
            raise PublicArtifactError("negative_warehouse_error", name)
        ablation = advanced["ablation"]
        if not _aligned(ablation["variants"], ablation["wape"]) or any(x < 0 for x in ablation["wape"]):
            raise PublicArtifactError("ablation_shape_mismatch", name)
        interval = advanced["interval"]
        if (not _aligned(interval["warehouses"], interval["coverage"], interval["warehouse_observations"]) or
                set(interval["warehouses"]) != set(warehouse["warehouses"]) or len(set(interval["warehouses"])) != len(interval["warehouses"]) or
                any(x <= 0 for x in interval["warehouse_observations"]) or
                interval["observations"] <= 0 or sum(interval["warehouse_observations"]) != interval["observations"] or
                not 0 <= interval["covered"] <= interval["observations"] or
                any(not 0 <= x <= 100 for x in interval["coverage"] + [interval["target"], interval["observed"], interval["quantile_separate_observed"]]) or
                format(100*interval["covered"]/interval["observations"], ".2f") != format(interval["observed"], ".2f")):
            raise PublicArtifactError("interval_contract_mismatch", name)
        if (data["coverage"]["observed"] != interval["observed"] or data["coverage"]["warehouse_weeks"] != interval["observations"] or data["coverage"]["target"] != interval["target"]):
            raise PublicArtifactError("coverage_reference_mismatch", name)
        implied_covered = [round(n * value / 100) for n, value in zip(interval["warehouse_observations"], interval["coverage"])]
        if (sum(implied_covered) != interval["covered"] or
                any(abs(100 * covered / n - value) > .005000001
                    for covered, n, value in zip(implied_covered, interval["warehouse_observations"], interval["coverage"]))):
            raise PublicArtifactError("warehouse_coverage_mismatch", name)
        alert = advanced["alerts"]
        if (not 0 <= alert["captured"] <= min(alert["actual_high"], alert["triggered"]) <= alert["observations"] or
                alert["observations"] <= 0 or alert["triggered"] <= 0 or alert["actual_high"] <= 0 or
                alert["observations"] - alert["triggered"] - (alert["actual_high"]-alert["captured"]) < 0 or
                format(100*alert["captured"]/alert["triggered"], ".2f") != format(alert["precision"], ".2f") or
                format(100*alert["captured"]/alert["actual_high"], ".2f") != format(alert["recall"], ".2f")):
            raise PublicArtifactError("alert_count_mismatch", name)
    elif name == "warehouse_operations.json":
        for rows in data["metric_tables"].values():
            if not rows or any(row[k] < 0 for row in rows for k in ("WAPE (%)", "MAE", "RMSE")):
                raise PublicArtifactError("invalid_error_metric", name)
        volatility = data["volatility"]
        if not _aligned(volatility["warehouses"], volatility["cv"]) or any(x < 0 for x in volatility["cv"]):
            raise PublicArtifactError("invalid_variability", name)
        archive = data["archive"]
        origin, start, end = (date.fromisoformat(archive[k]) for k in ("origin", "start", "end"))
        if not origin < start <= end or (start-origin).days != 7 or (end-start).days % 7 or (end-start).days//7+1 != archive["horizon_weeks"]:
            raise PublicArtifactError("invalid_archive_dates", name)
        if any(row[k] < 0 for row in data["scenario_assumptions"] for k in ("Demand multiplier", "Underforecast weight", "Overforecast weight")):
            raise PublicArtifactError("invalid_scenario_assumption", name)
    elif name == "final_research_methods.json":
        routes = {"Research Overview", "Forecast Horizons", "Numerical Stability", "Model Strategies", "Research Validation"}
        if set(data["pages"]) != routes or set(data["datasets"]) != {"M5", "Favorita"} or any(x["publication_status"] != "cleared_authored_methodology" for x in data["exhibits"]):
            raise PublicArtifactError("methodology_scope_mismatch", name)

@st.cache_data(show_spinner=False, max_entries=12)
def _parse_verified(payload: bytes, asset: str, expected_sha: str, schema_bytes: bytes) -> dict:
    if hashlib.sha256(payload).hexdigest() != expected_sha:
        raise PublicArtifactError("integrity_mismatch", asset)
    data = strict_json(payload, asset)
    schema = strict_json(schema_bytes, "public_schema")
    try:
        Draft202012Validator.check_schema(schema)
    except SchemaError as error:
        raise PublicArtifactError("invalid_schema", asset) from error
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    if next(validator.iter_errors(data), None) is not None:
        raise PublicArtifactError("schema_mismatch", asset)
    validate_semantics(asset, data)
    return data

def load_public_asset(name: str, folder: Path = ASSETS, *, schema_folder: Path | None = None) -> tuple[dict, dict]:
    if name not in ASSET_NAMES:
        raise PublicArtifactError("unreviewed_asset")
    manifest = read_manifest(folder)
    pin = next(p for p in manifest["assets"] if p["path"] == name)
    payload = _read_file(Path(folder).absolute(), name)
    schema = _read_file(ROOT / "schemas" if schema_folder is None else Path(schema_folder).absolute(), name.replace(".json", ".schema.json"))
    return _parse_verified(payload, name, pin["sha256"], schema), manifest

def verify_public_reports(folder: Path = ASSETS) -> dict:
    """Validate the complete approved package for builds; never read private inputs."""
    records = {name: load_public_asset(name, folder, schema_folder=Path(folder).absolute().parent / "schemas")[0] for name in ASSET_NAMES}
    summary, operations = records[ASSET_NAMES[0]], records[ASSET_NAMES[1]]
    core = {e["id"]: dict(zip(e["models"], e["wape"])) for e in summary["experiments"]}
    aliases = {"Warehouse XGBoost - Aggregated": "XGBoost", "Warehouse RF - Aggregated": "Random Forest", "Overall SARIMA Refined - Rolling": "SARIMA", "Overall Naive": "Naive"}
    for row in operations["metric_tables"]["rolling"]:
        if row["Model"] in aliases and format(row["WAPE (%)"], ".2f") != format(core["rolling"][aliases[row["Model"]]], ".2f"):
            raise PublicArtifactError("cross_report_metric_mismatch", ASSET_NAMES[1])
    for row in operations["metric_tables"]["annual"]:
        if row["Model"] in core["annual"] and format(row["WAPE (%)"], ".2f") != format(core["annual"][row["Model"]], ".2f"):
            raise PublicArtifactError("cross_report_metric_mismatch", ASSET_NAMES[1])
    return {name: {"sha256": hashlib.sha256(_read_file(Path(folder).absolute(), name)).hexdigest(), "publication_status": STATUSES[name]} for name in ASSET_NAMES}

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("verify",), nargs="?", default="verify")
    args = parser.parse_args()
    print(json.dumps(verify_public_reports(), indent=2))
