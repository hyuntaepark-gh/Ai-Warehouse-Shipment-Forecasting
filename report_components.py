"""Shared public reporting surfaces. No private inputs, downloads or model execution."""
from __future__ import annotations
from html import escape
import math
import re
import streamlit as st
from platform_theme import CHART_CONFIG, apply_chart_theme


def html(text: str) -> None:
    st.markdown(text,unsafe_allow_html=True)


def format_cell(value, column: str = "") -> str:
    if value is None:return "Unavailable"
    if isinstance(value,bool):return str(value)
    if isinstance(value,int):return str(value) if column=="Year" else f"{value:,}"
    if isinstance(value,float):
        if not math.isfinite(value):return "Unavailable"
        if "CV" in column:return f"{value:.6f}"
        if "WAPE" in column or column in ("MAE","RMSE"):return f"{value:,.2f}"
    return str(value)


def render_table(headers, rows, *, table_class="ops-table", source=None):
    rows=list(rows)
    if not rows:
        st.info("No reporting rows match this selection. Choose at least one available group.")
    else:
        def cell(value,column):
            text=format_cell(value,column)
            numeric=isinstance(value,(int,float)) and not isinstance(value,bool) or bool(re.fullmatch(r"[+−-]?[\d,]+(?:\.\d+)?%?",text))
            return '<td'+(' class="numeric"' if numeric else '')+'>'+escape(text)+'</td>'
        html('<div class="report-table-scroll" role="region" tabindex="0" aria-label="Research evidence table; scroll horizontally for all columns"><table class="'+table_class+'"><thead><tr>'+''.join('<th scope="col">'+escape(str(x))+'</th>' for x in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(cell(v,k) for k,v in zip(headers,row))+'</tr>' for row in rows)+'</tbody></table></div>')
    if source:st.caption('Source: '+source)


def record_table(rows, source):
    columns=list(dict.fromkeys(k for row in rows for k in row))
    render_table(columns,([row.get(k) for k in columns] for row in rows),source=source)


def metrics(items):
    with st.container(key="report_metrics"):
        columns=st.columns(len(items))
        for column,(label,value) in zip(columns,items):
            with column:st.metric(label,value)


def chart(fig, *, key, **_):
    st.plotly_chart(apply_chart_theme(fig),width="stretch",key=key,config=CHART_CONFIG)


def finding(text):
    html('<div class="ops-findings">'+escape(text)+'</div>')


def page_header(title,objective,section,context=None,status="Verified retrospective reporting"):
    html('<div class="report-eyebrow">WAREHOUSE IQ / '+escape(section)+'</div>')
    st.title(title)
    html('<p class="report-objective">'+escape(objective)+'</p>')
    html('<span class="report-status">'+escape(status)+'</span>')
    if context:html('<div class="report-context">'+escape(context)+'</div>')


def workflow(stages,*,label="Research workflow"):
    html('<div class="report-flow" role="list" aria-label="'+escape(label)+'">'+''.join('<article role="listitem"><strong>'+escape(title)+'</strong><p>'+escape(detail)+'</p></article>' for title,detail in stages)+'</div>')
