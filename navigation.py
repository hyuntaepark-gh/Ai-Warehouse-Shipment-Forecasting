"""Grouped native-widget navigation. One route state; styling never drives routing."""
from dataclasses import dataclass

import streamlit as st


@dataclass(frozen=True)
class Destination:
    route: str
    label: str
    icon: str
    group: str


RESEARCH_OVERVIEW = "Research Overview"
FORECAST_HORIZONS = "Forecast Horizons"
NUMERICAL_STABILITY = "Numerical Stability"
MODEL_STRATEGIES = "Model Strategies"
RESEARCH_VALIDATION = "Research Validation"
WAREHOUSE_HOME = "Executive Overview"
RESEARCH_DESTINATIONS = (
    Destination(RESEARCH_OVERVIEW, "Research Overview", "science", "FINAL RESEARCH"),
    Destination(FORECAST_HORIZONS, "Forecast Horizons", "timeline", "FINAL RESEARCH"),
    Destination(NUMERICAL_STABILITY, "Numerical Stability", "tune", "FINAL RESEARCH"),
    Destination(MODEL_STRATEGIES, "Model Strategies", "account_tree", "FINAL RESEARCH"),
    Destination(RESEARCH_VALIDATION, "Research Validation", "fact_check", "FINAL RESEARCH"),
)
WAREHOUSE_DESTINATIONS = (
    Destination("Executive Overview", "Capstone Overview", "dashboard", "WORKSPACE"),
    Destination("Historical Demand", "Demand Trends", "show_chart", "ANALYTICS"),
    Destination("Warehouse Analytics", "Warehouse Explorer", "warehouse", "ANALYTICS"),
    Destination("Model Comparison", "Model Performance", "bar_chart", "ANALYTICS"),
    Destination("Future Forecasting", "Demand Outlook", "trending_up", "FORECAST & PLANNING"),
    Destination("Operational Insights", "Planning Insights", "assignment", "FORECAST & PLANNING"),
    Destination("Model Validation", "Forecast Reliability", "verified_user", "RESEARCH"),
    Destination("Data Foundation", "Data Foundation", "database", "RESEARCH"),
)
DESTINATIONS = (*RESEARCH_DESTINATIONS, *WAREHOUSE_DESTINATIONS)
ROUTES = [item.route for item in DESTINATIONS]
RESEARCH_ROUTES = [item.route for item in RESEARCH_DESTINATIONS]
WAREHOUSE_ROUTES = [item.route for item in WAREHOUSE_DESTINATIONS]
LABELS = {item.route: item.label for item in DESTINATIONS}

CSS = """<style>
[aria-label="Sidebar"]:has(.st-key-wiq_navigation){width:242px!important;min-width:242px!important;max-width:242px!important;background:#fbfcfe!important;border-right:1px solid var(--wiq-border);}
.st-key-wiq_navigation{gap:4px!important;padding-bottom:20px;}.wiq-brand{display:flex;align-items:center;gap:11px;padding:3px 5px 18px;}.wiq-logo{width:34px;height:37px;border-radius:8px;display:grid;place-items:center;background:var(--wiq-ink);color:white;}.wiq-brand strong{font-size:18px;color:var(--wiq-ink);letter-spacing:-.04em;}.wiq-brand small{display:block;color:var(--wiq-muted);font-size:11px;margin-top:3px;}
.wiq-section{font-size:10px;font-weight:750;letter-spacing:.11em;color:var(--wiq-muted);margin:15px 9px 4px;}.wiq-section-note{font-size:11px;color:var(--wiq-muted);margin:0 9px 10px;line-height:1.5;}
.st-key-wiq_navigation button{justify-content:flex-start!important;text-align:left!important;width:100%;min-height:37px!important;padding:7px 10px!important;border:0!important;border-left:3px solid transparent!important;border-radius:6px!important;color:#4b5b70!important;background:transparent!important;box-shadow:none!important;}.st-key-wiq_navigation button p{font-size:12px!important;white-space:nowrap;}.st-key-wiq_navigation button>div{justify-content:flex-start!important;}.st-key-wiq_navigation button:hover{background:#edf2f7!important;color:var(--wiq-ink)!important;}.st-key-wiq_active button{background:#e7f1f5!important;border-left-color:var(--wiq-accent)!important;color:#116879!important;}.st-key-wiq_active button p{font-weight:700!important;}
.wiq-current{font-size:11px;line-height:1.65;color:var(--wiq-muted);padding:12px 8px 4px;border-top:1px solid var(--wiq-border);margin-top:17px;}.wiq-current strong{color:var(--wiq-ink);}.wiq-study{font-size:10px;color:var(--wiq-muted);padding:12px 8px;line-height:1.6;}.st-key-wiq_navigation [data-testid="stLinkButton"] a{font-size:11px!important;min-height:30px!important;}
@media(max-width:640px){[aria-label="Sidebar"]:has(.st-key-wiq_navigation){width:242px!important;min-width:242px!important;max-width:85vw!important;}}
</style>"""
REPOSITORY_URL = "https://github.com/hyuntaepark-gh/Ai-Warehouse-Shipment-Forecasting"

def navigate(route):
    if route not in ROUTES:
        raise ValueError("Unknown research route.")
    if route in WAREHOUSE_ROUTES:st.session_state["last_warehouse_route"]=route
    else:st.session_state["last_research_route"]=route
    st.session_state["navigation"]=route


def _render_destination(item,index,current):
    with st.container(key="wiq_active" if item.route==current else f"wiq_item_{index}"):
        st.button(item.label,key="nav_"+item.route,icon=f":material/{item.icon}:",type="tertiary",width="stretch",on_click=navigate,args=(item.route,))


def render_navigation():
    if st.session_state.get("navigation") not in ROUTES:st.session_state["navigation"]=WAREHOUSE_HOME
    current=st.session_state["navigation"]
    st.session_state["last_research_route" if current in RESEARCH_ROUTES else "last_warehouse_route"]=current
    st.markdown(CSS,unsafe_allow_html=True)
    with st.sidebar,st.container(key="wiq_navigation"):
        st.markdown('<div class="wiq-brand"><span class="wiq-logo" aria-hidden="true"><svg width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M3 20V8l9-5 9 5v12H3Z"/><path d="M7 20v-9h10v9M7 14h10M7 17h10"/></svg></span><div><strong>Warehouse IQ</strong><small>Forecasting research</small></div></div>',unsafe_allow_html=True)
        for heading,note,items in [("CAPSTONE RESEARCH","Historical order-demand evidence",WAREHOUSE_DESTINATIONS),("ADVANCED RESEARCH","Retail extension · methods available",RESEARCH_DESTINATIONS)]:
            st.markdown('<div class="wiq-section" role="heading" aria-level="2">'+heading+'</div><div class="wiq-section-note">'+note+'</div>',unsafe_allow_html=True)
            for item in items:_render_destination(item,ROUTES.index(item.route),current)
        st.markdown(f'<div class="wiq-current"><strong>Current page: {LABELS[current]}</strong><br>Retrospective research · no live forecasting</div>',unsafe_allow_html=True)
        with st.expander("Reading and navigation"):
            st.toggle("Full-page reading view",key="portfolio_reading_view",help="Use browser scrolling for the complete report, including print and review captures.")
            research=st.session_state.get("last_research_route");warehouse=st.session_state.get("last_warehouse_route")
            st.button("Return to advanced research",key="nav_research_track",type="tertiary",on_click=navigate,args=(research if research in RESEARCH_ROUTES else RESEARCH_OVERVIEW,))
            st.button("Return to warehouse study",key="nav_warehouse_track",type="tertiary",on_click=navigate,args=(warehouse if warehouse in WAREHOUSE_ROUTES else WAREHOUSE_HOME,))
        st.link_button("Project documentation",REPOSITORY_URL+"#readme",width="stretch")
        st.link_button("GitHub repository",REPOSITORY_URL,width="stretch")
        st.markdown('<div class="wiq-study">Rutgers MITA Capstone<br>Advanced numerical results remain restricted.</div>',unsafe_allow_html=True)
    return current
