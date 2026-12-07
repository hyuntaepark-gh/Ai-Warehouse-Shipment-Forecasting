"""Shared presentation components for both Warehouse IQ research tracks.

These components display supplied values only. Data contracts and calculations
remain in the existing *_data modules.
"""
from contextlib import contextmanager
from html import escape
import streamlit as st

PLOT_CONFIG = {"displaylogo": False, "responsive": True, "scrollZoom": False,
               "modeBarButtonsToRemove": ["lasso2d", "select2d", "autoScale2d"]}

CSS = """<style>
[data-testid="stElementContainer"]:has([data-testid="stMarkdownContainer"]>style:only-child){display:none;}
:root{--wiq-navy:#182e4c;--wiq-teal:#087f8c;--wiq-muted:#526278;--wiq-line:#e2e8f0;}
[data-testid="stMainBlockContainer"]{max-width:1480px!important;padding:3.65rem 2rem 3rem!important;}
[data-testid="stMainBlockContainer"] [data-testid="stVerticalBlock"]{gap:11px;}
[data-testid="stAppHeader"]{background:transparent;}
h1{font-size:32px!important;line-height:1.18!important;letter-spacing:-.045em!important;padding:0!important;}
h3{font-size:17px!important;line-height:1.35!important;margin:0!important;padding:0!important;}
.st-key-workspace_header{gap:3px!important;}
.st-key-workspace_header [data-testid="stMarkdownContainer"]:has(>.wiq-eyebrow){margin-bottom:0!important;}
.st-key-workspace_title [data-testid="stHeading"]{min-width:0;}
.st-key-workspace_title .st-key-wiq_data_access{flex-shrink:0;}
.wiq-hero{margin:0 0 5px;}
.bi-finding{padding:10px 14px!important;margin:5px 0!important;}.bi-finding strong{font-size:15px!important;}.bi-finding p{font-size:12px!important;}
.wiq-eyebrow{display:block;min-height:24px;padding-bottom:6px;font-size:11px!important;font-weight:750;line-height:15px!important;letter-spacing:.1em;color:#087f8c;text-transform:uppercase;margin:0;}
.wiq-lead{font-size:16px;line-height:1.45;color:#34465f;max-width:900px;margin:0;}
.wiq-chips{display:flex;gap:6px;flex-wrap:wrap;margin:5px 0 2px;}
.wiq-chip{font-size:10px;font-weight:650;color:#40536d;background:#eaf0f6;border:1px solid #dce5ef;border-radius:5px;padding:4px 8px;white-space:nowrap;}
.wiq-chip:first-child{color:#16606b;background:#e7f3f2;border-color:#cde5e2;}
[class*="st-key-wiq_panel_"]{background:#fff;border:1px solid #e2e8f0;border-radius:13px;padding:18px 20px;}
[class*="st-key-wiq_panel_"] [data-testid="stPlotlyChart"]{border:0;padding:0;border-radius:0;}
.wiq-panel-title{font-size:16px;font-weight:720;color:#182e4c;margin:0;letter-spacing:-.02em;}
.wiq-panel-sub{font-size:11px;color:#526278;margin:3px 0 8px;}
[class*="st-key-wiq_toolbar"]{background:#edf2f8;border:1px solid #e0e7ef;border-radius:10px;padding:10px 14px;}
[class*="st-key-wiq_toolbar"] [data-testid="stWidgetLabel"] p{font-size:11px!important;}
.wiq-insight-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:2px 0 8px;}
.wiq-insight{background:#fff;border:1px solid #e2e8f0;border-top:3px solid #087f8c;border-radius:10px;padding:13px 16px;}
.wiq-insight:nth-child(2){border-top-color:#b08a48;}
.wiq-insight:nth-child(3){border-top-color:#5168ac;}
.wiq-insight small{font-size:9px;font-weight:750;text-transform:uppercase;letter-spacing:.09em;color:#526278;}
.wiq-insight strong{display:block;font-size:14px;line-height:1.4;color:#182e4c;margin:5px 0;}
.wiq-insight p{font-size:12px;line-height:1.5;color:#526278;margin:0;}
.wiq-mini-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(145px,1fr));gap:10px;}
.wiq-mini{min-width:0;padding:10px 13px;background:#fff;border:1px solid #e2e8f0;border-radius:10px;}
.wiq-mini small{font-size:11px;color:#526278;display:block;}
.wiq-mini b{font-size:23px;letter-spacing:-.035em;color:#182e4c;display:block;margin:3px 0;}
.wiq-mini span{font-size:11px;color:#526278;}
.wiq-boundary{font-size:13px!important;line-height:1.45;padding:8px 12px;background:#fff8ea;border:1px solid #eee1c7;border-radius:7px;color:#68532c;margin:0;}
.wiq-scope{font-size:13px!important;color:var(--wiq-muted);line-height:1.45;margin:0;}
[data-testid="stMetric"]{min-height:91px!important;padding:13px 16px!important;border-radius:11px!important;}
[data-testid="stMetricValue"]{font-size:27px!important;}
[data-testid="stMetricLabel"] p{font-size:11px!important;}
[data-testid="stCaptionContainer"]{opacity:1!important;}
[data-testid="stCaptionContainer"] p{font-size:12px!important;line-height:1.4!important;}
[data-testid="stTabs"] [role="tablist"]{gap:8px;border-bottom:1px solid #dfe6ef;padding-bottom:5px;}
[data-testid="stTabs"] [role="tab"]{font-size:12px;background:#eaf0f6;border-radius:6px;padding:7px 13px;height:36px;}
[data-testid="stTabs"] [aria-selected="true"]{background:#182e4c;color:#fff;}
[data-testid="stTabs"] [data-baseweb="tab-highlight"]{display:none;}
[data-testid="stExpander"] summary{font-size:12px!important;}
[data-testid="stAlert"]{padding:9px 12px!important;}
[data-testid="stAlert"] p{font-size:12px!important;line-height:1.5!important;}
[data-testid="stPlotlyChart"] .modebar{opacity:0;transition:opacity .15s;}
[data-testid="stPlotlyChart"]:hover .modebar,[data-testid="stPlotlyChart"]:focus-within .modebar{opacity:1;}
.st-key-wiq_hero_row [data-testid="stColumn"]{min-width:0!important;}
@media(min-width:1000px){.st-key-executive_pilot [data-testid="stHorizontalBlock"]:has(.exec-kpi-marker){grid-template-columns:repeat(4,minmax(0,1fr))!important;}.exec-warehouse-grid{grid-template-columns:repeat(4,minmax(0,1fr))!important;}}
.st-key-executive_pilot [class*="st-key-exec_kpi_"]{gap:5px!important;}
.st-key-executive_pilot [class*="st-key-exec_kpi_"] [data-testid="stVerticalBlock"]{gap:5px!important;}
.exec-warehouse-grid p,.exec-warehouse-grid span,.exec-warehouse-grid small{font-size:11px!important;}
.exec-warehouse-grid strong{margin:2px 0!important;}

.st-key-wiq_explore [data-testid="stButton"] button{justify-content:flex-start;padding:15px 17px;min-height:66px;border:1px solid #dce5ef;background:#fff;}
@media(min-width:1000px){.st-key-wiq_hero_row>[data-testid="stVerticalBlock"]>[data-testid="stHorizontalBlock"]{flex-direction:row!important;}}
@media(max-width:920px){[data-testid="stMainBlockContainer"]{padding:3.65rem 1.15rem 2rem!important;}.wiq-insight-grid{grid-template-columns:1fr;}.wiq-mini-grid{grid-template-columns:repeat(2,minmax(0,1fr));}.st-key-wiq_hero_row [data-testid="stHorizontalBlock"]{flex-direction:column;}.st-key-wiq_hero_row [data-testid="stColumn"]{width:100%!important;}}
@media(max-width:600px){h1{font-size:25px!important;}.wiq-lead{font-size:14px;}[class*="st-key-wiq_panel_"]{padding:12px;}.wiq-mini b{font-size:20px;}.wiq-mini{padding:8px 10px;}.st-key-workspace_title button p{font-size:12px!important;}.st-key-workspace_title button{min-height:34px!important;padding:4px 7px!important;}.st-key-workspace_title [data-testid="stIconMaterial"]{font-size:16px!important;}}
@media(prefers-reduced-motion:reduce){[data-testid="stPlotlyChart"] .modebar{transition:none;}}
</style>"""

PORTFOLIO_CSS = """<style>
:root{--portfolio-ink:#182e4c;--portfolio-teal:#087f8c;--portfolio-muted:#526278;--portfolio-line:#dce5ee;}
:root .cap-hero{border-radius:12px;padding:32px 34px;box-shadow:none;}
:root .cap-hero:after{display:none;}
:root .cap-hero h1{font-size:36px!important;max-width:850px;}
:root .cap-subtitle{font-size:17px;max-width:760px;}
:root .cap-section{margin:36px 0 15px;padding-bottom:12px;align-items:center;}
:root .cap-section h2{font-size:23px!important;line-height:1.35!important;}
:root .cap-section>span{background:#e4f1f1;padding:6px 8px;border-radius:5px;}
:root .cap-card{padding:18px 20px;border-radius:9px;}
:root .cap-kpis{gap:12px;margin:8px 0 12px;}
:root .cap-kpis .cap-card{background:#fff;}
:root .cap-kpis small{min-height:31px;font-weight:600;line-height:1.5;}
:root .cap-kpis b{font-size:32px;line-height:1.2;margin:10px 0;}
:root .cap-kpis p{font-size:12px;line-height:1.6;}
:root .cap-note{background:#f0f5f8;color:#354a63;border-left-color:#8498ae;padding:13px 16px;}
:root .cap-questions{grid-template-columns:repeat(3,minmax(0,1fr));}
:root .cap-questions .cap-card{padding:16px 18px;}
:root .cap-questions .cap-card h3{font-size:15px!important;}
:root .cap-questions .cap-card p{font-size:13px;line-height:1.65;}
:root .cap-profile,:root .ops-context{border-radius:9px;}
:root .ops-context{background:#edf4f6;color:#354a63;border:1px solid #d8e6e9;border-left:3px solid #087f8c;padding:17px 20px;font-size:13px;}
:root .ops-context strong{color:#086a76;}
:root .ops-findings{border-radius:0 7px 7px 0;line-height:1.65;padding:14px 18px;}
:root .fr-cards{margin:8px 0 14px;}
:root .fr-context{border-top:3px solid #087f8c;padding:16px 18px;}
:root .fr-context strong{font-size:19px;}
:root .fr-flow{gap:10px;}
:root .fr-stage{background:#edf4f6;border-top-width:2px;}
:root .cap-table,:root .cap-advanced-table,:root .ops-table{font-size:12px;line-height:1.65;border:1px solid #dce5ee;border-radius:7px;}
:root .cap-table th,:root .cap-advanced-table th,:root .ops-table th{font-size:11px;color:#354a63;background:#edf3f8;font-weight:650;}
:root .cap-table td,:root .cap-table th,:root .cap-advanced-table td,:root .cap-advanced-table th,:root .ops-table td,:root .ops-table th{padding:11px 12px;vertical-align:top;}
:root .cap-table td:not(:first-child),:root .cap-table th:not(:first-child),:root .ops-table .numeric{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap;}
:root .cap-table tbody tr:nth-child(even),:root .cap-advanced-table tbody tr:nth-child(even),:root .ops-table tbody tr:nth-child(even){background:#f8fafc;}
:root .cap-evidence-scroll,:root .ops-table-scroll,:root .cap-prep-wrap{border-radius:7px;max-width:100%;overflow-x:auto;overscroll-behavior-inline:contain;}
:root .portfolio-links{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0;}
:root .portfolio-links a{border:1px solid #cbdce2;border-radius:6px;color:#086a76;padding:8px 12px;text-decoration:none;font-size:12px;background:white;line-height:1.5;}
:root .portfolio-links a:hover{background:#e9f3f4;border-color:#087f8c;}
:root .portfolio-links a:focus-visible,:root .cap-hero a:focus-visible{outline:3px solid #2866c9;outline-offset:3px;}
:root .portfolio-status{display:inline-flex;align-items:center;gap:8px;color:#526278;font-size:12px;border:1px solid #dce5ee;border-radius:6px;padding:9px 12px;margin:5px 0 12px;background:#fff;}
:root .portfolio-status strong{color:#086a76;}
:root .portfolio-links a,:root .wiq-current{overflow-wrap:anywhere;}
[data-testid="stPlotlyChart"]{box-sizing:border-box;border:1px solid #dce5ee;border-radius:9px;padding:8px;background:#fff;}
[data-testid="stExpander"]{border-color:#dce5ee;border-radius:8px;}
[data-testid="stMainBlockContainer"]{max-width:1280px!important;}
[data-testid="stMainBlockContainer"] p{line-height:1.65;}
[data-testid="stMainBlockContainer"] h3{margin-top:12px!important;margin-bottom:3px!important;}
.st-key-wiq_navigation .wiq-section{font-size:9px;letter-spacing:.08em;line-height:1.7;}
.st-key-wiq_navigation .wiq-study{margin:16px 8px 0;font-size:10px;white-space:normal;}
.st-key-wiq_navigation .wiq-current{font-size:10px!important;line-height:1.7;}
.st-key-wiq_navigation .st-key-wiq_active button{background:#e6f1f2!important;color:#086a76!important;border-left-color:#087f8c!important;}
@media(max-width:1000px){:root .cap-questions{grid-template-columns:repeat(2,minmax(0,1fr));}}
@media(max-width:600px){
 [data-testid="stMainBlockContainer"]{padding:3.8rem 1rem 2rem!important;}
 :root .cap-hero{padding:23px 20px;}
 :root .cap-hero h1{font-size:28px!important;line-height:1.18!important;}
 :root .cap-subtitle{font-size:15px;}
 :root .cap-hero p{font-size:13px;}
 :root .cap-section{margin-top:28px;gap:10px;}
 :root .cap-section h2{font-size:20px!important;}
 :root .cap-kpis{grid-template-columns:repeat(2,minmax(0,1fr));gap:9px;}
 :root .cap-kpis .cap-card{padding:14px 12px;}
 :root .cap-kpis b{font-size:27px;}
 :root .cap-kpis small{min-height:37px;font-size:10px;}
 :root .cap-kpis p{font-size:11px;}
 :root .cap-questions{grid-template-columns:1fr;}
 :root .cap-grid,:root .fr-cards{gap:10px;}
 :root .cap-advanced-table{min-width:420px;}
 :root .ops-table{min-width:0;}
 :root .ops-table:has(thead tr>:nth-child(3)){min-width:520px;}
 :root .cap-table td,:root .cap-table th{padding:9px 8px;font-size:11px;}
 :root .portfolio-links a{min-height:42px;box-sizing:border-box;display:flex;align-items:center;}
 .st-key-wiq_navigation button{min-height:44px!important;}
 [data-testid="stPlotlyChart"]{padding:3px;}
}
@media(prefers-reduced-motion:reduce){*{scroll-behavior:auto!important;}}
</style>"""



READING_CSS = """<style>
/* Optional document scrolling for long reports and full-page review captures. */
[data-testid="stApp"],[data-testid="stAppViewContainer"]{position:relative!important;height:auto!important;min-height:100vh;overflow:visible!important;}
[data-testid="stAppViewContainer"]{align-items:flex-start;}
[data-testid="stAppViewContainer"]>div:has(>main){height:auto!important;min-width:0;flex:1;}
main[data-testid="stMain"]{height:auto!important;overflow:visible!important;min-height:100vh;}
[data-testid="stSidebar"]{position:sticky!important;top:0;height:100vh!important;align-self:flex-start;}
/* Keep the full desktop contents stable during document capture/printing. */
@media(min-width:1000px){
 [data-testid="stSidebar"]{left:0!important;margin-left:0!important;transform:none!important;transition:none!important;}
 [data-testid="stSidebar"] button[aria-label="Collapse sidebar"]{display:none;}
 [data-testid="stSidebarCollapsedControl"]{display:none!important;}
}
@media(max-width:640px){[data-testid="stSidebar"]{position:fixed!important;z-index:1000000;}}
</style>"""


def apply_product_theme():
    st.markdown(CSS + PORTFOLIO_CSS, unsafe_allow_html=True)
    if st.session_state.get("portfolio_reading_view",False):
        st.markdown(READING_CSS,unsafe_allow_html=True)


def chips(*items):
    st.markdown('<div class="wiq-chips">' + ''.join(
        f'<span class="wiq-chip">{escape(str(item))}</span>' for item in items) + '</div>', unsafe_allow_html=True)


def workspace_header(title, track, *, include_downloads=True):
    from chart_access import start_data_center
    with st.container(key="workspace_header", gap="xsmall"):
        st.markdown(f'<div class="wiq-eyebrow">{escape(track)}</div>', unsafe_allow_html=True)
        with st.container(key="workspace_title", horizontal=True, horizontal_alignment="distribute",
                          vertical_alignment="center", gap="xsmall"):
            st.title(title, width="content")
            start_data_center(title, include_downloads=include_downloads)


def header(takeaway, *context):
    st.markdown(f'<p class="wiq-lead">{escape(takeaway)}</p>', unsafe_allow_html=True)
    if context:
        chips(*context)


def scope(text):
    st.markdown(f'<p class="wiq-scope">{escape(str(text))}</p>', unsafe_allow_html=True)


def research_unavailable(error):
    from data_loading import DataIssue
    message = str(error) if isinstance(error, DataIssue) else "The pinned source files could not be read."
    st.warning(f"Local research data unavailable. {message} See the local setup notes.")


def insights(items):
    # Keep distinct numerical findings; omit repeated navigation/caveat cards.
    item = None
    if items and "lower WAPE vs baseline" in str(items[0][1]):
        item = items[1]  # The TimesFM/ETS gap adds evidence beyond the KPI row.
    elif items and items[0][0] == "Selected outlook":
        item = ("Selected outlook", items[1][1], items[0][2])
    if item:
        _, title, body = item
        st.markdown('<div class="wiq-insight-grid"><p class="wiq-compact-finding"><strong>' + escape(str(title)) + '</strong> · ' + escape(str(body)) + '</p></div>',unsafe_allow_html=True)



def mini_cards(items):
    st.markdown('<div class="wiq-mini-grid">' + ''.join(
        f'<article class="wiq-mini"><small>{escape(str(label))}</small><b>{escape(str(value))}</b><span>{escape(str(context))}</span></article>'
        for label, value, context in items) + '</div>', unsafe_allow_html=True)


@contextmanager
def panel(key, title, subtitle=''):
    with st.container(key='wiq_panel_' + key):
        pass  # The chart toolbar owns its title; the panel provides its surface only.
        yield


def boundary(text):
    st.markdown(f'<p class="wiq-boundary">{escape(text)}</p>', unsafe_allow_html=True)
