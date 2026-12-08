"""Production public dispatcher. Legacy analytical modules remain unimported."""
import logging
import streamlit as st
from navigation import render_navigation,RESEARCH_ROUTES,LABELS
from public_assets import PublicReportUnavailable
from research_ui import apply_theme,header,about,PROJECT_NAME,LOGO

def main():
    st.set_page_config(page_title=PROJECT_NAME,page_icon=str(LOGO),layout="wide")
    apply_theme();route=render_navigation()
    with st.container(key='research_workspace'):
        try:
            if route=="Executive Overview":
                from capstone_summary import render_capstone_summary
                render_capstone_summary()
            elif route in RESEARCH_ROUTES:
                from final_research_reporting import render_final_research
                render_final_research(route)
            else:
                from warehouse_reporting import render_warehouse_report
                render_warehouse_report(route)
        except PublicReportUnavailable as error:
            logging.getLogger("warehouse_iq.public").error("public_report_unavailable asset=%s code=%s",error.asset,error.code)
            header(LABELS[route],"The approved research evidence could not be verified.",route in RESEARCH_ROUTES)
            st.warning("Report temporarily unavailable. No sample results or zero values have been substituted. Other research pages may still be available.")
    about()

if __name__=="__main__":main()
