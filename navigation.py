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
    Destination(RESEARCH_OVERVIEW, "Research Overview", "science", "ADVANCED RESEARCH"),
    Destination(FORECAST_HORIZONS, "Forecast Horizons", "timeline", "ADVANCED RESEARCH"),
    Destination(NUMERICAL_STABILITY, "Numerical Stability", "tune", "ADVANCED RESEARCH"),
    Destination(MODEL_STRATEGIES, "Model Strategies", "account_tree", "ADVANCED RESEARCH"),
    Destination(RESEARCH_VALIDATION, "Research Validation", "fact_check", "ADVANCED RESEARCH"),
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

SLUGS = {item.route: item.label.lower().replace(" ", "-") for item in DESTINATIONS}
SLUGS[WAREHOUSE_HOME] = "overview"

def resolve_page(values):
    if not values: return None
    if len(values) != 1: return WAREHOUSE_HOME
    return next((route for route,slug in SLUGS.items() if slug == values[0]), WAREHOUSE_HOME)

def navigate(route):
    if route not in ROUTES: raise ValueError("Unknown research route")
    st.session_state["navigation"] = route
    st.session_state["last_research_route" if route in RESEARCH_ROUTES else "last_warehouse_route"] = route
    st.query_params["page"] = SLUGS[route]

def render_navigation():
    incoming=resolve_page(st.query_params.get_all("page"))
    if incoming is not None: st.session_state["navigation"]=incoming
    if st.session_state.get("navigation") not in ROUTES:st.session_state["navigation"]=WAREHOUSE_HOME
    current=st.session_state["navigation"]
    with st.sidebar, st.container(key='research_navigation'):
        from research_ui import brand,html
        brand()
        for heading,items in (("Capstone Research",WAREHOUSE_DESTINATIONS),("Advanced Research",RESEARCH_DESTINATIONS)):
            html('<div class="rq-nav-heading">'+heading+'</div>')
            for item in items:
                with st.container(key="navrow_"+SLUGS[item.route]):
                    st.button(item.label,key="nav_"+item.route,width="stretch",type="primary" if item.route==current else "tertiary",on_click=navigate,args=(item.route,),help=item.label+" · "+heading)
        html('<div class="rq-nav-current">Current page: '+LABELS[current]+'</div>')
    return current
