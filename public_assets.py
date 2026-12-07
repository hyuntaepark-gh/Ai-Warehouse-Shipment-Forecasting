"""Load only the three frozen public reports; never inspect private study inputs."""
import hashlib
import json
import math
from pathlib import Path
import streamlit as st

ROOT = Path(__file__).resolve().parent
NAMES = ("capstone_summary.json", "warehouse_operations.json", "final_research_methods.json")

FROZEN = {
 "capstone_summary.json":"2aa25925c09a72ddb7f6797c9487d03fd29c63438ed29cad187a5cc29345aa04",
 "warehouse_operations.json":"02c6711997082bb4ef2e0213f69ea66c519e9a4d12b332ec5e7df3d2ff599302",
 "final_research_methods.json":"c22b52714eeeb9c61f32047ef53f2874915189997a630c69784aada32ebdadde",
 "manifest.json":"cfc07a3f785c3fe84db7e908267736bf39932925160b9032558dd7a56786d2d5",
}

class PublicReportUnavailable(ValueError):
    def __init__(self, asset, code):
        self.asset, self.code = asset, code
        super().__init__("The approved public report is unavailable.")

def _json(raw):
    def pairs(items):
        out = {}
        for key, value in items:
            if key in out: raise ValueError("duplicate JSON key")
            out[key] = value
        return out
    def invalid(_): raise ValueError("non-finite JSON")
    data = json.loads(raw, object_pairs_hook=pairs, parse_constant=invalid)
    def finite(value):
        if isinstance(value, float) and not math.isfinite(value): raise ValueError("non-finite value")
        if isinstance(value, dict):
            for item in value.values(): finite(item)
        elif isinstance(value, list):
            for item in value: finite(item)
    finite(data)
    return data

@st.cache_data(show_spinner=False, max_entries=12)
def _parse(name, payload):
    data = _json(payload)
    if not isinstance(data, dict): raise ValueError("object required")
    if name == "capstone_summary.json":
        for field in ("dataset", "experiments", "category", "methodology", "advanced", "coverage"):
            if field not in data: raise ValueError("incomplete summary")
        if {e["id"] for e in data["experiments"]} != {"rolling", "annual", "m5", "recursive"}: raise ValueError("experiment contract")
        for e in data["experiments"]:
            if len(e["models"]) != len(e["wape"]) or any(type(x) not in (int,float) or x < 0 for x in e["wape"]): raise ValueError("score contract")
        a = data["advanced"]["alerts"]
        if not 0 <= a["captured"] <= min(a["triggered"], a["actual_high"]) <= a["observations"]: raise ValueError("alert contract")
        ci = data["advanced"]["interval"]
        if ci["observations"] <= 0 or abs(100*ci["covered"]/ci["observations"]-ci["observed"]) > .005: raise ValueError("coverage contract")
    else:
        status = "cleared_authored_summary" if name == "warehouse_operations.json" else "cleared_authored_methodology"
        if data.get("schema_version") != 1 or data.get("publication_status") != status: raise ValueError("publication contract")
        if name == "warehouse_operations.json" and not all(k in data for k in ("metric_tables","volatility","seasonality","archive")): raise ValueError("operations contract")
        if name == "final_research_methods.json" and len(data.get("pages", {})) != 5: raise ValueError("method pages")
    return data

def load_public(name, folder=None):
    if name not in NAMES: raise PublicReportUnavailable("public_reports", "unreviewed_asset")
    folder = Path(folder) if folder is not None else ROOT / "public_reporting"
    try:
        if folder.resolve() != folder.absolute(): raise ValueError("linked folder")
        paths = [folder / "manifest.json", folder / name]
        if any(p.is_symlink() or getattr(p,"is_junction",lambda:False)() for p in paths): raise ValueError("linked report")
        raw = paths[0].read_bytes(); payload = paths[1].read_bytes()
        if len(raw) > 1000000 or len(payload) > 1000000: raise ValueError("oversized report")
        if hashlib.sha256(raw).hexdigest()!=FROZEN["manifest.json"] or hashlib.sha256(payload).hexdigest()!=FROZEN[name]:raise ValueError("frozen release bytes changed")
        manifest = _json(raw)
        pins = {p["path"]:p for p in manifest["assets"]}
        if len(pins) != 3 or set(pins) != set(NAMES): raise ValueError("asset inventory")
        if hashlib.sha256(payload).hexdigest() != pins[name]["sha256"]: raise ValueError("integrity mismatch")
        return _parse(name, payload), manifest
    except (OSError,ValueError,KeyError,TypeError,IndexError,RecursionError) as error:
        raise PublicReportUnavailable(name, "verification_failed") from error
