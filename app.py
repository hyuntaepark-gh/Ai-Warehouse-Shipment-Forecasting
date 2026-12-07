"""Warehouse IQ public research platform; no training or private dataset loading."""
import logging
import os
import streamlit as st
from navigation import LABELS, RESEARCH_ROUTES, render_navigation, navigate
from platform_theme import apply_theme
from reporting_assets import PublicArtifactError
from report_components import page_header

logger=logging.getLogger("warehouse_iq.public")

def optional_cfs_exhibit():
    from deployment.cfs_area_gate import load_approved_cfs
    payload=load_approved_cfs(os.environ)
    if payload is None:return
    from cfs_area_coverage import parse_coverage,render_coverage
    try:coverage=parse_coverage(payload)
    except (ValueError,TypeError,KeyError):
        logger.warning("optional_exhibit_unavailable code=cfs_schema")
        return
    render_coverage(*coverage)


def main():
    st.set_page_config(page_title="Warehouse IQ · Forecasting Research",page_icon="📦",layout="wide")
    st.session_state.setdefault("portfolio_reading_view",True)
    apply_theme()
    page=render_navigation()
    try:
        if page=="Executive Overview":
            from capstone_summary import render_capstone_summary
            render_capstone_summary()
        elif page in RESEARCH_ROUTES:
            from final_research_reporting import render_final_research
            render_final_research(page)
        else:
            from warehouse_reporting import render_warehouse_report
            render_warehouse_report(page)
            if page=="Data Foundation":optional_cfs_exhibit()
    except PublicArtifactError as error:
        logger.error("public_report_unavailable code=%s asset=%s",error.code,error.asset)
        page_header(LABELS[page],"The approved reporting file could not be verified.","RESEARCH AVAILABILITY",status="Report temporarily unavailable")
        st.warning("This report is temporarily unavailable. Its research evidence has not been replaced with sample values. Other reports may still be available.")
        if page!="Executive Overview":st.button("Return to Capstone Overview",on_click=navigate,args=("Executive Overview",),key="unavailable_home")

if __name__=="__main__":main()
