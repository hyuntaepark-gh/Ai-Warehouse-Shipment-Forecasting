"""Public research workspace, original vector identity and shared presentation tokens."""
from html import escape
from pathlib import Path
from urllib.parse import quote
import hashlib
import os
import re
import textwrap
import streamlit as st

PROJECT_NAME = "AI Warehouse Shipment Forecasting"
SUBTITLE = "Supply Chain Forecasting & Decision Intelligence"
CLASSIFICATION = "Capstone & Advanced Research Platform"
LOGO = Path(__file__).parent / "assets" / "brand-mark.svg"
COLORS = {"ink":"#172033", "muted":"#475569", "teal":"#087f8c", "border":"#e2e8f0", "canvas":"#f6f8fb", "warning":"#946016", "success":"#16805a", "error":"#c24141", "info":"#2563eb", "nav":"#111c2d"}
MODEL_COLORS = {"Seasonal Naive":"#8895a7","Naive":"#8895a7","SARIMA":"#52647c","XGBoost":"#087f8c","Random Forest":"#3566ad","TimesFM 3.0":"#7960a5","ETS":"#3566ad"}
WAREHOUSE_COLORS = {"A":"#3566ad", "C":"#087f8c", "J":"#7960a5", "S":"#946016"}
# Original geometric line icons. No icon font or external asset requests.
ICON_PATHS = {
 "overview":"M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z",
 "demand-trends":"M3 19V5m0 14h18M6 14l4-5 4 3 6-7",
 "warehouse-explorer":"M3 10l9-6 9 6v10H3zM8 20V11h8v9M8 15h8",
 "model-performance":"M4 20h17M5 16h3v-5H5zM11 16h3V7h-3zM17 16h3V3h-3z",
 "demand-outlook":"M3 18h18M4 14l5-5 4 3 7-7m-5 0h5v5",
 "planning-insights":"M8 5H5v16h14V5h-3M8 3h8v4H8zM8 12h8m-8 4h5",
 "forecast-reliability":"M12 3l8 3v6c0 4-4 7-8 9-4-2-8-5-8-9V6zM8 12l3 3 5-6",
 "data-foundation":"M4 6c0-4 16-4 16 0s-16 4-16 0Zm0 0v12c0 4 16 4 16 0V6M4 12c0 4 16 4 16 0",
 "research-overview":"M9 3h6m-5 0v6l-6 10c-1 2 0 2 2 2h12c2 0 3 0 2-2L14 9V3M8 14h8",
 "forecast-horizons":"M3 12h18M5 8v8m7-10v12m7-10v8",
 "numerical-stability":"M3 6h18M3 12h18M3 18h18M8 3v6m8 0v6m-5 0v6",
 "model-strategies":"M9 3h6v5H9zM3 16h6v5H3zM15 16h6v5h-6zM12 8v4M6 16v-4h12v4",
 "research-validation":"M5 3h14v18H5zM8 8l2 2 4-4M8 15h8m-8 3h5",
}

def icon(name, size=18):
    return '<svg aria-hidden="true" width="'+str(size)+'" height="'+str(size)+'" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="'+ICON_PATHS[name]+'"/></svg>'

CSS = """<style>
:root{--rq-ink:#172033;--rq-muted:#475569;--rq-border:#e2e8f0;--rq-accent:#087f8c;--rq-surface:#fff;--rq-canvas:#f6f8fb;--rq-space-1:4px;--rq-space-2:8px;--rq-space-3:12px;--rq-space-4:16px;--rq-space-6:24px;--rq-space-8:32px;--rq-space-12:48px;--rq-radius:10px;--rq-focus:#2563eb;--rq-success:#16805a;--rq-warning:#946016;--rq-error:#c24141}
html,body,button,input,select,textarea{font-family:Inter,ui-sans-serif,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}
[data-testid="stMainBlockContainer"]{padding:3.5rem 2.3rem 2rem;max-width:none}
.st-key-research_workspace{max-width:1480px;margin:auto;gap:16px}
[aria-label="Sidebar"]{background:#111c2d!important;color:#f1f5f9!important;min-width:264px!important;width:264px!important;border-right:1px solid #22364a}
[aria-label="Sidebar"] button,[aria-label="Sidebar"] summary,[aria-label="Sidebar"] a{color:#c5d1e0!important}
[aria-label="Sidebar"] [data-testid="stCaptionContainer"]{color:#acbcd0!important}
[aria-label="Sidebar"] details{border-color:#33465d!important;background:#152338}
[aria-label="Sidebar"] details p{color:#d6e0ec!important}
.st-key-research_navigation{gap:4px!important}.st-key-research_navigation button{min-height:37px!important;padding:7px 10px!important;border-radius:6px!important;justify-content:flex-start!important;gap:10px!important;text-align:left!important;transition:background .12s}.st-key-research_navigation button p{font-size:.81rem!important;line-height:1.35!important;font-weight:450!important}.st-key-research_navigation button[kind="primary"]{background:#223b4b!important;color:#efffff!important;border:1px solid #355867!important;border-left:3px solid #5bc4bd!important}.st-key-research_navigation button:hover{background:#22364a!important}.st-key-research_navigation button:focus-visible{outline-color:#9cf1d8!important}
.rq-brand{display:flex;align-items:flex-start;gap:10px;margin:0 0 18px}.rq-brand svg{width:39px;height:39px;flex-shrink:0}.rq-brand strong{display:block;font-size:15px;line-height:1.3;color:#f8fafc;letter-spacing:-.025em}.rq-brand small{display:block;color:#a8b6c8;font-size:10px;line-height:1.5;margin-top:7px}.rq-nav-heading{font-size:10px;font-weight:650;letter-spacing:.12em;text-transform:uppercase;color:#91a6bd;padding:17px 10px 8px}.rq-nav-current{font-size:11px;color:#a8b6c8;margin:18px 10px 4px}.rq-nav-footer{border-top:1px solid #304258;margin-top:18px;padding:14px 8px 0;font-size:11px;line-height:1.6;color:#a8b6c8}.rq-nav-footer a{color:#dce8f5;text-decoration:none}
h1{font-size:clamp(1.65rem,2.2vw,2.3rem)!important;font-weight:690!important;line-height:1.14!important;letter-spacing:-.045em!important;margin:0!important;padding:0 0 8px!important;overflow-wrap:break-word}h2{font-size:1.35rem!important;letter-spacing:-.02em!important}h3{font-size:1rem!important;letter-spacing:-.01em!important;font-weight:650!important}p{line-height:1.6}
.rq-breadcrumb{display:flex;align-items:center;gap:8px;font-size:11px;color:#52647c;margin:0 0 16px}.rq-breadcrumb a{color:#475569;text-decoration:none}.rq-breadcrumb span{color:#a3afbe}.rq-heading-meta{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:8px;border-bottom:1px solid var(--rq-border);padding:4px 0 18px;margin-bottom:2px}.rq-heading-meta small{font-size:11px;color:#52647c}.rq-status{display:inline-flex;align-items:center;gap:6px;border:1px solid #bcdedb;border-radius:20px;background:#edf7f6;color:#17636a;font-size:10px;font-weight:600;padding:4px 9px}.rq-status.restricted{background:#f5f2fa;border-color:#ddd4ed;color:#665083}.rq-status:before{content:"";width:5px;height:5px;border-radius:50%;background:currentColor}
.rq-kpis{display:grid;grid-template-columns:repeat(var(--rq-columns,4),minmax(0,1fr));border:1px solid var(--rq-border);background:#fff;border-radius:var(--rq-radius);overflow:hidden;margin:4px 0 8px}.rq-kpi{min-width:0;padding:18px 20px;border-right:1px solid var(--rq-border);position:relative;display:flex;flex-direction:column}.rq-kpi:last-child{border-right:0}.rq-kpi small{color:#52647c;font-size:11px;line-height:1.4}.rq-kpi strong{display:block;color:#172033;font-size:clamp(1.5rem,2.1vw,2rem);line-height:1.3;font-weight:650;letter-spacing:-.035em;white-space:normal;overflow-wrap:anywhere;font-variant-numeric:tabular-nums;margin-top:6px}.rq-kpi:first-child strong{color:#087f8c}.rq-kpi-text strong{font-size:1.1rem;line-height:1.5;letter-spacing:-.01em}.rq-kpi p{color:#52647c;font-size:10px;line-height:1.5;margin:7px 0 0}.rq-kpi .rq-unit{font-size:.58em;font-weight:500;letter-spacing:0}
.rq-insight{background:#f0f6f8;border:1px solid #d9e7eb;border-radius:8px;padding:14px 16px;font-size:12px;line-height:1.65;color:#334b5e}.rq-insight-label{display:block;font-size:10px;letter-spacing:.08em;text-transform:uppercase;color:#17636a;font-weight:650;margin-bottom:5px}.rq-boundary{font-size:11px;color:#52647c;line-height:1.6;padding-left:10px;border-left:2px solid #c5d2df;margin:0 0 4px}.rq-aside{border-left:1px solid var(--rq-border);padding:8px 0 8px 20px}.rq-aside h3{margin:0 0 12px!important}.rq-aside dl{margin:0}.rq-aside dt{font-size:11px;color:#52647c;margin-top:14px}.rq-aside dd{margin:3px 0 0;font-size:13px;color:#172033;line-height:1.65}.rq-aside dd strong{font-variant-numeric:tabular-nums;color:#087f8c}.rq-aside .rq-caution{border-top:1px solid var(--rq-border);padding-top:14px;margin-top:16px;font-size:11px;color:#765620;line-height:1.7}
[class*="st-key-chart_"]{background:white;border:1px solid var(--rq-border)!important;border-radius:10px;padding:16px 16px 8px;box-shadow:0 2px 4px #17203303}.rq-chart-meta{display:flex;align-items:center;justify-content:space-between;font-size:10px;color:#52647c;letter-spacing:.06em;text-transform:uppercase;border-bottom:1px solid #eff2f6;padding:0 0 10px;margin-bottom:0}.rq-chart-meta span:last-child{letter-spacing:0;text-transform:none}
.ops-table-scroll,.cap-evidence-scroll,.cap-prep-wrap,.cap-table-wrap{max-width:100%;overflow-x:auto;outline-offset:3px}table{border-collapse:collapse;width:100%;font-size:11px;font-variant-numeric:tabular-nums;background:white}th,td{padding:11px 13px;border-bottom:1px solid #e9eef4;text-align:left;vertical-align:top;line-height:1.6}th{font-size:10px;font-weight:650;background:#edf2f7;color:#475569;white-space:nowrap}td.numeric{text-align:right}tbody tr:hover{background:#f5f9fc}caption{text-align:left;color:#52647c}.rq-table-meta{font-size:10px;color:#52647c;margin:8px 0}
.rq-method{display:grid;grid-template-columns:repeat(auto-fit,minmax(175px,1fr));gap:0;list-style:none;padding:0;margin:0;border:1px solid var(--rq-border);border-radius:10px;background:#fff;overflow:hidden}.rq-method li{min-width:0;position:relative;padding:20px 18px;border-right:1px solid var(--rq-border)}.rq-method li:last-child{border-right:0}.rq-method .rq-step{display:flex;align-items:center;gap:8px;font-size:10px;color:#087f8c;margin-bottom:16px;letter-spacing:.08em}.rq-method .rq-step:before{content:"";height:6px;width:6px;border:1.5px solid #087f8c;border-radius:50%}.rq-method strong{display:block;font-size:13px;line-height:1.5;color:#172033}.rq-method p{font-size:11px;line-height:1.7;color:#52647c;margin:8px 0 0}.rq-method li:not(:last-child):after{content:"→";position:absolute;right:-8px;top:16px;z-index:1;color:#7592a7;background:#fff;font-size:15px}.rq-timeline{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 10px}.rq-timeline span{font-size:11px;color:#52647c;border:1px solid #dce4ee;border-radius:5px;padding:6px 12px;background:#fff}.rq-timeline .selected{color:#065c66;background:#e6f4f3;border-color:#8bc9c5;font-weight:650}
.cap-horizons,.cap-alert-kpis,.ops-flow,.fr-flow,.cap-workflow-v2,.cap-protocols,.cap-features,.cap-grid,.cap-questions,.cap-dataset-roles{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;padding:0;list-style:none}.ops-flow article,.fr-stage,.cap-card,.cap-workflow-v2 li{padding:16px;border:1px solid var(--rq-border);border-radius:8px;min-width:0;background:white}.ops-flow p,.fr-stage p,.cap-card p,.cap-workflow-v2 p{font-size:12px;line-height:1.6;color:#52647c}.cap-stage-no{font:650 11px ui-monospace,monospace;color:#087f8c}.cap-note{padding:12px;background:#fff8e9;color:#765620;font-size:12px}.cap-footer,.rq-footer{font-size:10px;color:#52647c;line-height:1.7;border-top:1px solid var(--rq-border);padding-top:14px;margin-top:22px}.rq-explore{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border:1px solid var(--rq-border);border-radius:8px;overflow:hidden}.rq-explore a{display:flex;gap:12px;align-items:flex-start;background:#fff;padding:15px;color:#172033;text-decoration:none;border-right:1px solid var(--rq-border);font-size:12px;font-weight:600}.rq-explore svg{color:#087f8c;flex-shrink:0}.rq-explore small{display:block;color:#52647c;font-size:10px;font-weight:400;margin-top:4px}.rq-explore a:hover{background:#edf7f6}.rq-links{display:flex;gap:8px;flex-wrap:wrap}.rq-links a{border:1px solid var(--rq-border);padding:7px 10px;border-radius:6px;color:#334b5e;text-decoration:none;font-size:12px}a:focus-visible,button:focus-visible,[tabindex]:focus-visible{outline:3px solid var(--rq-focus)!important;outline-offset:3px!important}button:disabled{opacity:.6}
@media(max-width:1100px){.rq-method{grid-template-columns:repeat(2,minmax(0,1fr))}.rq-method li{border-bottom:1px solid var(--rq-border)}.rq-kpi{padding:16px}.rq-explore{grid-template-columns:1fr}}
@media(max-width:700px){[data-testid="stMainBlockContainer"]{padding:3.5rem 1rem 1.5rem}.rq-kpis{grid-template-columns:repeat(2,minmax(0,1fr))}.rq-kpi{border-bottom:1px solid var(--rq-border);padding:13px}.rq-kpi strong{font-size:1.5rem}.rq-kpi-text strong{font-size:1.05rem}.rq-aside{border-left:0;border-top:1px solid var(--rq-border);padding:16px 0 0}.cap-horizons,.cap-alert-kpis,.ops-flow,.fr-flow,.cap-workflow-v2,.cap-protocols,.cap-features,.cap-grid,.cap-questions,.cap-dataset-roles{grid-template-columns:1fr}.rq-method{grid-template-columns:1fr}.rq-method li{padding:16px;border-right:0}.rq-method .rq-step{margin-bottom:8px}.rq-method li:not(:last-child):after{display:none}.rq-heading-meta{align-items:flex-start}.rq-explore a{border-right:0;border-bottom:1px solid var(--rq-border)}}
@media(prefers-reduced-motion:reduce){*{scroll-behavior:auto!important;transition:none!important}}
</style>"""

def html(text): st.markdown(text, unsafe_allow_html=True)

def apply_theme():
    html(CSS)
    rules=[]
    for slug,path in ICON_PATHS.items():
        svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="'+path+'"/></svg>'
        rules.append('.st-key-navrow_'+slug+' button:before{content:"";display:block;flex:0 0 16px;width:16px;height:16px;background:currentColor;mask:url("data:image/svg+xml,'+quote(svg)+'") center/contain no-repeat}')
    html('<style>'+''.join(rules)+'</style>')

def brand():
    html('<div class="rq-brand">'+LOGO.read_text(encoding='utf-8')+'<div><strong>AI Warehouse<br>Shipment Forecasting</strong><small>Capstone &amp; Advanced<br>Research Platform</small></div></div>')

def header(title, purpose, advanced=False):
    group='Advanced Research' if advanced else 'Capstone Research'
    html('<nav class="rq-breadcrumb" aria-label="Breadcrumb"><a href="?page=overview" target="_self">Research workspace</a><span>/</span>'+group+'</nav>')
    st.title(PROJECT_NAME if title=="Capstone Overview" else title)
    st.write(purpose)
    html('<div class="rq-heading-meta"><span class="rq-status'+(' restricted' if advanced else '')+'">'+('Public methodology · quantitative results restricted' if advanced else 'Public historical results · retrospective research')+'</span><small>'+('M5 / Favorita · separate retail extension' if advanced else 'Historical Product Demand · 2012–2016')+'</small></div>')

def metrics(items):
    cells=[]
    for name,value,*extra in items:
        cells.append('<article class="rq-kpi'+(' rq-kpi-text' if len(str(value))>18 else '')+'"><small>'+escape(str(name))+'</small><strong>'+escape(str(value))+'</strong><p>'+escape(str(extra[0]) if extra else '')+'</p></article>')
    html('<div class="rq-kpis" style="--rq-columns:'+str(min(len(items),4))+'">'+''.join(cells)+'</div>')

def finding(text,label='Key finding'):
    html('<aside class="rq-insight" role="note" aria-label="'+escape(label)+'"><span class="rq-insight-label">'+escape(label)+'</span>'+escape(text)+'</aside>')

def boundary(text='Historical order demand is a shipment proxy, not verified outbound volume. The 2016 evaluation period was reused across retrospective analyses.'):
    html('<div class="rq-boundary">'+escape(text)+'</div>')

def figure(fig,height=None):
    fig.update_layout(paper_bgcolor='white',plot_bgcolor='white',font=dict(family='Inter, Segoe UI, sans-serif',color=COLORS['ink'],size=12),margin=dict(l=8,r=64,t=48,b=50),height=height or fig.layout.height or 340,legend=dict(orientation='h',y=1.14,x=0,font=dict(size=11)),hoverlabel=dict(bgcolor='#172033',font_color='white',font_size=12))
    fig.update_xaxes(gridcolor='#edf1f6',zerolinecolor='#e2e8f0',title_font_size=11,tickfont_size=11,automargin=True)
    fig.update_yaxes(gridcolor='#edf1f6',title_font_size=11,tickfont_size=11,automargin=True)
    for trace in fig.data:
        labels=list(trace.y) if trace.type=='bar' and trace.y is not None else []
        if labels and any(isinstance(label,str) and len(label)>22 for label in labels):
            fig.update_yaxes(tickmode='array',tickvals=labels,ticktext=['<br>'.join(escape(part) for part in textwrap.wrap(str(label),width=22,break_long_words=False,break_on_hyphens=False)) for label in labels])
        if labels and any(any(model in str(label) for model in MODEL_COLORS) for label in labels):trace.marker.color=[next((color for model,color in MODEL_COLORS.items() if model in str(label)),COLORS['muted']) for label in labels]
        if trace.name in MODEL_COLORS:
            if trace.type=='bar':trace.marker.color=MODEL_COLORS[trace.name]
            elif trace.type=='scatter':trace.line.color=MODEL_COLORS[trace.name]
    return fig

def plot(fig,key,height=None):
    with st.container(key='chart_'+key):
        html('<div class="rq-chart-meta"><span>Research evidence</span><span>Hover to inspect · same-cohort comparisons</span></div>')
        st.plotly_chart(figure(fig,height),width='stretch',key=key,config={'responsive':True,'displaylogo':False,'modeBarButtonsToRemove':['toImage','lasso2d','select2d'],'scrollZoom':False})

def method_flow(stages,label='Conceptual methodology · no empirical scores'):
    html('<ol class="rq-method" aria-label="'+escape(label)+'">'+''.join('<li><span class="rq-step">'+str(i+1).zfill(2)+'</span><strong>'+escape(str(title))+'</strong><p>'+escape(str(context))+'</p></li>' for i,(title,context) in enumerate(stages))+'</ol>')
    st.caption(label)

def horizon_timeline(selected):
    st.caption('Saved horizons · selected configuration below; use the horizon selector to change it')
    html('<div class="rq-timeline" aria-label="Saved forecast horizons">'+''.join('<span'+(' class="selected" aria-current="true"' if n==selected else '')+'>'+str(n)+' '+('week' if n==1 else 'weeks')+'</span>' for n in (1,4,12,26,52))+'</div>')

def ordered_rows(rows,column):
    if column=='Source order':return rows
    def key(row):
        value=row.get(column)
        if value is None:return (2,0,'')
        if isinstance(value,(int,float)):return (0,float(value),'')
        return (1,0,str(value).casefold())
    return sorted(rows,key=key)

def evidence(rows,source,label='Evidence table',expanded=False):
    with st.expander(label,expanded=expanded):
        columns=list(dict.fromkeys(k for row in rows for k in row))
        if columns:
            seed=hashlib.sha256((source+label+repr(rows)).encode()).hexdigest()[:12]
            order=st.selectbox('Order rows by',('Source order',*columns),key='evidence_order_'+seed)
            ordered=ordered_rows(rows,order)
            def value(k,v):
                if v is None:return 'Not reported'
                if isinstance(v,float):return f'{v:.6f}' if 'CV' in k else f'{v:,.2f}'
                if isinstance(v,int):return str(v) if k=='Year' else f'{v:,}'
                return str(v)
            html('<div class="ops-table-scroll" role="region" aria-label="'+escape(label)+'; scroll for all columns" tabindex="0"><table><thead><tr>'+''.join('<th scope="col">'+escape(k)+'</th>' for k in columns)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td'+(' class="numeric"' if isinstance(row.get(k),(float,int)) else '')+'>'+escape(value(k,row.get(k)))+'</td>' for k in columns)+'</tr>' for row in ordered)+'</tbody></table></div>')
            html('<div class="rq-table-meta">'+str(len(rows))+' reporting rows · '+('Original source order' if order=='Source order' else 'Sorted by '+escape(order))+'</div>')
        else:st.caption('No selected reporting rows.')
        st.caption('Source: '+source)

def release_identity(env=None):
    env=os.environ if env is None else env
    raw=env.get('RENDER_GIT_COMMIT','')
    revision=raw if re.fullmatch(r'[0-9a-fA-F]{40,64}',raw) else None
    return {'revision':revision,'context':'Render source revision' if revision and env.get('RENDER')=='true' else 'Source revision' if revision else 'Local preview · revision not supplied'}

def about():
    identity=release_identity()
    with st.sidebar.expander('About this research'):
        st.caption(PROJECT_NAME)
        st.caption(SUBTITLE)
        st.caption('Historical research · no live forecasting')
        st.caption(identity['context']+(': '+identity['revision'][:12] if identity['revision'] else ''))
        try:st.caption('Public artifact manifest: '+hashlib.sha256((Path(__file__).parent/'public_reporting/manifest.json').read_bytes()).hexdigest()[:12])
        except OSError:st.caption('Public manifest unavailable')
        st.caption('Public summaries only. Advanced quantitative outputs and independent CFS records retain their separate disclosure requirements.')
    with st.sidebar:
        html('<div class="rq-nav-footer"><a href="https://github.com/hyuntaepark-gh/Ai-Warehouse-Shipment-Forecasting" target="_blank" rel="noopener noreferrer">Research repository ↗</a><br>Public results &amp; methodology<br>No private research downloads</div>')
    with st.container(key='research_footer'):
        html('<footer class="rq-footer">AI Warehouse Shipment Forecasting · Supply Chain Forecasting &amp; Decision Intelligence<br>Capstone &amp; Advanced Research Platform · Historical research, no live monitoring</footer>')
