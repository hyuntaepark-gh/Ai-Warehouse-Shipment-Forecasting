"""Public research design tokens and consistent Plotly model semantics."""
from __future__ import annotations
import re
import streamlit as st

COLORS = {"ink":"#20334f", "muted":"#52647a", "accent":"#167d8d", "canvas":"#f4f6fa", "surface":"#ffffff", "border":"#dce4ee", "soft":"#edf4f6", "warning":"#98651f", "danger":"#a5424b", "success":"#2a7460"}
MODEL_COLORS = {"Naive":"#7b879b", "Seasonal Naive":"#b1843f", "ARIMA":"#8b718d", "SARIMA":"#8765aa", "SARIMAX":"#66578d", "ETS":"#b96448", "Random Forest":"#365f9c", "XGBoost":"#167d8d", "TimesFM 3.0":"#37755a", "Prophet":"#985168", "N-BEATS":"#766841", "N-HiTS":"#636c78"}
WAREHOUSE_COLORS = {"A":"#365f9c", "C":"#167d8d", "J":"#8765aa", "S":"#b1843f"}
CHART_CONFIG = {"responsive":True,"displaylogo":False,"displayModeBar":"hover","scrollZoom":False,"modeBarButtonsToRemove":["toImage","lasso2d","select2d"]}
FONT = '"Segoe UI", Inter, system-ui, -apple-system, sans-serif'

TOKENS = """<style>
:root{--wiq-ink:#20334f;--wiq-muted:#52647a;--wiq-accent:#167d8d;--wiq-canvas:#f4f6fa;--wiq-surface:#fff;--wiq-border:#dce4ee;--wiq-soft:#edf4f6;--wiq-success:#2a7460;--wiq-warning:#98651f;--wiq-danger:#a5424b;--wiq-radius:10px;--wiq-space-1:4px;--wiq-space-2:8px;--wiq-space-3:12px;--wiq-space-4:16px;--wiq-space-6:24px;--wiq-space-8:32px;--wiq-text-xs:12px;--wiq-text-sm:13px;--wiq-text-base:15px;--wiq-text-lg:20px;--wiq-title:30px;}
html,body,.stApp{font-family:"Segoe UI",Inter,system-ui,sans-serif;color:var(--wiq-ink);background:var(--wiq-canvas);}
.stMainBlockContainer{max-width:1280px!important;padding:28px 30px 64px!important;min-width:0;}
h1,h2,h3{color:var(--wiq-ink);letter-spacing:-.025em;}h1{font-size:var(--wiq-title)!important;line-height:1.2!important;margin-bottom:8px!important;}h2{font-size:23px!important;line-height:1.3!important;}h3{font-size:18px!important;line-height:1.4!important;}
p,li{line-height:1.65;}[data-testid="stCaptionContainer"]{color:var(--wiq-muted);font-size:12px;line-height:1.55;}
a{color:#1b657d;text-underline-offset:3px;}a:focus-visible,button:focus-visible,summary:focus-visible,[tabindex="0"]:focus-visible{outline:3px solid var(--wiq-accent)!important;outline-offset:3px;}
[data-testid="stPlotlyChart"]{background:var(--wiq-surface);border:1px solid var(--wiq-border);border-radius:var(--wiq-radius);padding:8px 5px;min-width:0;max-width:100%;overflow:hidden;}
[data-testid="stVerticalBlockBorderWrapper"]{border-color:var(--wiq-border)!important;box-shadow:none!important;}
[data-testid="stExpander"] details{border-color:var(--wiq-border);background:var(--wiq-surface);border-radius:var(--wiq-radius);}
.portfolio-links{display:flex;flex-wrap:wrap;gap:8px 16px;margin:10px 0 2px;}.portfolio-links a{font-size:12px;padding:4px 0;}
.report-eyebrow{font-size:11px;letter-spacing:.1em;font-weight:700;color:var(--wiq-muted);margin:0 0 10px;}
.report-objective{max-width:970px;color:var(--wiq-muted);font-size:15px;line-height:1.65;margin:0 0 18px;}
.report-context{border-left:3px solid var(--wiq-accent);padding:12px 16px;background:var(--wiq-soft);color:var(--wiq-ink);font-size:13px;line-height:1.65;margin:12px 0 20px;border-radius:0 7px 7px 0;}
.report-status{display:inline-block;border:1px solid var(--wiq-border);border-radius:30px;padding:3px 9px;font-size:11px;font-weight:650;background:var(--wiq-surface);color:var(--wiq-muted);}
.report-footer{border-top:1px solid var(--wiq-border);margin-top:32px;padding-top:16px;font-size:12px;color:var(--wiq-muted);line-height:1.65;}
.report-table-scroll,.ops-table-scroll,.cap-evidence-scroll{max-width:100%;overflow-x:auto;overscroll-behavior-x:contain;border-radius:7px;scrollbar-width:thin;}
.ops-table,.cap-table,.cap-advanced-table{width:100%;border-collapse:collapse;background:var(--wiq-surface);font-size:12px;line-height:1.65;font-variant-numeric:tabular-nums;}
.ops-table th,.cap-table th,.cap-advanced-table th{background:#edf1f6;text-align:left;color:var(--wiq-ink);font-weight:650;}
.ops-table th,.ops-table td,.cap-table th,.cap-table td,.cap-advanced-table th,.cap-advanced-table td{border-bottom:1px solid var(--wiq-border);padding:10px 12px;vertical-align:top;}
.ops-table td.numeric,.cap-table td.numeric,.cap-advanced-table td.numeric{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums;}
.st-key-report_metrics [data-testid="stMetric"]{background:var(--wiq-surface);border:1px solid var(--wiq-border);border-top:3px solid var(--wiq-accent);border-radius:9px;padding:14px;min-height:98px;}
.st-key-report_metrics [data-testid="stMetricLabel"]{font-size:12px;color:var(--wiq-muted);}
.st-key-report_metrics [data-testid="stMetricValue"]{font-size:27px;color:var(--wiq-ink);font-weight:650;letter-spacing:-.025em;}
.report-flow{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;margin:16px 0 22px;list-style:none;padding:0;counter-reset:step;}
.report-flow article{background:var(--wiq-surface);border:1px solid var(--wiq-border);border-top:3px solid var(--wiq-accent);border-radius:9px;padding:15px;min-width:0;counter-increment:step;}
.report-flow article:before{content:counter(step,decimal-leading-zero);display:block;font-size:11px;letter-spacing:.08em;font-weight:700;color:var(--wiq-accent);margin-bottom:8px;}
.report-flow strong{display:block;font-size:14px;margin-bottom:6px;}.report-flow p{font-size:12px;color:var(--wiq-muted);line-height:1.65;margin:0;}
.report-derived{padding:12px 16px;background:var(--wiq-surface);border:1px solid var(--wiq-border);border-radius:8px;color:var(--wiq-ink);font-size:13px;line-height:1.65;margin:14px 0;}
.cap-hero{background:var(--wiq-ink)!important;padding:23px 26px!important;border-radius:12px!important;border-top:4px solid var(--wiq-accent)!important;margin-bottom:14px!important;}
.cap-hero:after{display:none!important;}.cap-hero h1{font-size:32px!important;line-height:1.2!important;margin:0 0 8px!important;}.cap-subtitle{font-size:15px!important;margin-bottom:9px!important;}.cap-hero p{font-size:13px!important;margin:7px 0!important;line-height:1.6!important;}.cap-overline{font-size:10px!important;letter-spacing:.1em!important;margin-bottom:10px!important;}
.cap-kpis{display:grid!important;grid-template-columns:repeat(4,minmax(0,1fr))!important;gap:10px!important;margin:14px 0!important;}.cap-kpis .cap-card{padding:14px!important;border-top:3px solid var(--wiq-accent)!important;}.cap-kpis b{font-size:29px!important;line-height:1.2;}.cap-kpis small{font-size:11px!important;}.cap-kpis p{font-size:11px!important;margin:5px 0 0!important;}
.cap-overview-facts{display:flex;flex-wrap:wrap;gap:8px 20px;margin:14px 0 18px;padding:12px 0;border-bottom:1px solid var(--wiq-border);font-size:12px;color:var(--wiq-muted);}.cap-overview-facts strong{color:var(--wiq-ink);font-size:14px;}
.cap-section{margin-top:30px!important;margin-bottom:14px!important;}.cap-questions .cap-card{padding:15px!important;}.cap-card{box-shadow:none!important;border-color:var(--wiq-border)!important;}.cap-note{font-size:13px!important;line-height:1.65!important;}
.ops-context{background:var(--wiq-soft)!important;color:var(--wiq-ink)!important;border:0!important;border-left:3px solid var(--wiq-accent)!important;padding:12px 16px!important;font-size:13px!important;border-radius:0 7px 7px 0!important;}.ops-context strong{color:var(--wiq-ink)!important;}
.fr-cards{margin:14px 0!important;gap:10px!important;}.fr-context{padding:14px!important;border-top:3px solid var(--wiq-accent)!important;}.fr-context strong{font-size:20px!important;}.fr-flow{margin-bottom:22px!important;}.fr-stage{padding:15px!important;}
@media(max-width:1000px){.stMainBlockContainer{padding:24px 22px 48px!important;}.report-flow{grid-template-columns:repeat(2,minmax(0,1fr));}}
@media(max-width:640px){.stMainBlockContainer{padding:24px 16px 40px!important;}h1{font-size:27px!important;}h2{font-size:21px!important;}.cap-hero{padding:18px!important;}.cap-hero h1{font-size:25px!important;}.cap-kpis{grid-template-columns:repeat(2,minmax(0,1fr))!important;}.cap-kpis b{font-size:26px!important;}.cap-overview-facts{gap:8px 14px;font-size:11px;}.st-key-report_metrics [data-testid="stHorizontalBlock"]{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;}.st-key-report_metrics [data-testid="stColumn"]{width:100%!important;min-width:0!important;}.st-key-report_metrics [data-testid="stMetricValue"]{font-size:21px;}.report-flow{grid-template-columns:1fr;}.report-table-scroll table,.ops-table-scroll table,.cap-evidence-scroll table{min-width:0;}.ops-table th,.ops-table td{padding:9px 10px;}.report-table-scroll:has(th:nth-child(3)) table,.ops-table-scroll:has(th:nth-child(3)) table,.cap-evidence-scroll:has(th:nth-child(3)) table{min-width:470px;}}
@media(prefers-reduced-motion:reduce){*{scroll-behavior:auto!important;transition:none!important;}}
</style>"""

DOCUMENT_CSS = """<style>
.stApp,.stAppViewContainer,[data-testid="stApp"],[data-testid="stAppViewContainer"]{position:relative!important;height:auto!important;min-height:100vh;overflow:visible!important;}
.stAppViewContainer,[data-testid="stAppViewContainer"]{align-items:flex-start!important;}
.stAppViewContainer>div:has(>main),[data-testid="stAppViewContainer"]>div:has(>main){height:auto!important;min-width:0;flex:1;}
main.stMain,main[data-testid="stMain"]{position:relative!important;height:auto!important;overflow:visible!important;min-height:100vh;}
[data-testid="stSidebar"]{position:sticky!important;top:0;height:100vh!important;align-self:flex-start;}
[data-testid="stSidebarCollapseButton"],[data-testid="stSidebarCollapseButton"] button{visibility:visible!important;}
[data-testid="stSidebar"][data-collapsed="true"]{position:fixed!important;}
@media(max-width:1000px){[data-testid="stSidebar"]{position:fixed!important;z-index:1000000;}}
</style>"""

def semantic_css(css: str) -> str:
    """Map legacy public component colors to shared tokens while preserving layout."""
    groups = {
        "ink":{"#182e4c","#172b4d","#354a63","#192f4b","#1d3552"},
        "muted":{"#526278","#617087","#536278","#68768a","#4d5d73"},
        "accent":{"#087f8c","#1da7a5"}, "border":{"#dce5ee","#e5ebf2","#dbe3ed"},
        "soft":{"#edf5f6","#edf3f8","#edf1f6"}, "surface":{"#ffffff","#fff"},
    }
    lookup={color:f"var(--wiq-{token})" for token,colors in groups.items() for color in colors}
    return re.sub(r"#[0-9a-fA-F]{3,8}\b",lambda m:lookup.get(m[0].lower(),m[0]),css)


def model_id(label: str) -> str | None:
    text=label.lower()
    for model in ("Seasonal Naive","TimesFM 3.0","Random Forest","XGBoost","SARIMAX","SARIMA","ARIMA","N-BEATS","N-HiTS","Prophet","Naive","ETS"):
        if model.lower() in text or model=="Random Forest" and re.search(r"\brf\b",text):
            return model
    return None


def apply_chart_theme(fig):
    """Change presentation only; preserve trace data and experimental labels."""
    for trace in fig.data:
        model=model_id(trace.name or "")
        if model:
            if hasattr(trace,"marker"):trace.marker.color=MODEL_COLORS[model]
            if hasattr(trace,"line"):trace.line.color=MODEL_COLORS[model]
        elif trace.type=="bar":
            categories=trace.y if trace.orientation=="h" else trace.x
            if categories is not None:
                models=[model_id(str(x)) for x in categories]
                if models and all(models):trace.marker.color=[MODEL_COLORS[m] for m in models]
                else:
                    warehouses=[str(x).replace("Warehouse ","") for x in categories]
                    if warehouses and all(w in WAREHOUSE_COLORS for w in warehouses):trace.marker.color=[WAREHOUSE_COLORS[w] for w in warehouses]
    fig.update_layout(font=dict(family="Segoe UI, Inter, sans-serif",size=12,color=COLORS['ink']),paper_bgcolor=COLORS['surface'],plot_bgcolor=COLORS['surface'],hoverlabel=dict(bgcolor=COLORS['surface'],font=dict(color=COLORS['ink'],size=12)))
    return fig


def apply_theme():
    st.markdown(TOKENS,unsafe_allow_html=True)
    if st.session_state.get("portfolio_reading_view",True):st.markdown(DOCUMENT_CSS,unsafe_allow_html=True)
