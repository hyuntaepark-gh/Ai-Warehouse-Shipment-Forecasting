"""Shared public research presentation. No private loaders or experimental execution."""
from html import escape
import os
import re
import streamlit as st

COLORS = {"ink":"#20344d", "muted":"#52657b", "teal":"#147d86", "border":"#dce4eb", "canvas":"#f5f7fa", "warning":"#966b27"}
MODEL_COLORS = {"SARIMA":"#65768d","XGBoost":"#147d86", "Random Forest":"#41699b", "Naive":"#8495a8", "Seasonal Naive":"#8495a8", "TimesFM 3.0":"#776198", "ETS":"#41699b"}
WAREHOUSE_COLORS = {"A":"#41699b", "C":"#147d86", "J":"#776198", "S":"#966b27"}
CSS = """<style>
.st-key-research_navigation{gap:4px!important}.st-key-research_navigation button{justify-content:flex-start!important;text-align:left!important;min-height:34px!important;padding:6px 12px!important}.st-key-research_navigation button p{font-size:.82rem!important}.st-key-research_navigation button:not([kind="primary"]):hover{background:#edf3f5}
.st-key-research_workspace{max-width:1440px;margin:auto}
:root{--rq-ink:#20344d;--rq-muted:#52657b;--rq-border:#dce4eb;--rq-accent:#147d86}
h1{font-size:clamp(1.6rem,2.3vw,2.1rem)!important;letter-spacing:-.035em;line-height:1.2!important}h2{font-size:1.4rem!important}h3{font-size:1.12rem!important}
.rq-overline{font-size:.72rem;font-weight:700;letter-spacing:.12em;color:var(--rq-accent);margin:0 0 .35rem}.rq-status{font-size:.76rem;color:var(--rq-muted);margin:.2rem 0 .8rem}
.rq-kpis{display:grid;grid-template-columns:repeat(var(--rq-columns,4),minmax(0,1fr));gap:12px;margin:12px 0 18px}.rq-kpi{min-width:0;border-bottom:2px solid var(--rq-accent);background:white;padding:12px 14px;border-radius:6px}.rq-kpi small{display:block;color:var(--rq-muted);font-size:.75rem}.rq-kpi strong{display:block;color:var(--rq-ink);font-size:1.65rem;line-height:1.3;font-variant-numeric:tabular-nums;overflow-wrap:anywhere}.rq-kpi p{font-size:.73rem;line-height:1.45;color:var(--rq-muted);margin:5px 0 0}
.ops-findings,.rq-finding{border-left:3px solid var(--rq-accent);background:#edf5f5;padding:11px 15px;margin:12px 0;color:var(--rq-ink);font-size:.92rem;line-height:1.6}.rq-boundary{font-size:.79rem;line-height:1.55;color:var(--rq-muted);margin:8px 0 14px}
.ops-table-scroll,.cap-evidence-scroll,.cap-prep-wrap,.cap-table-wrap{overflow-x:auto;max-width:100%;outline-offset:2px}table{border-collapse:collapse;width:100%;font-size:.78rem;font-variant-numeric:tabular-nums}th,td{padding:9px 11px;border-bottom:1px solid var(--rq-border);text-align:left;vertical-align:top}th{background:#edf2f6;color:var(--rq-ink)}caption{text-align:left;color:var(--rq-muted)}
.cap-horizons,.cap-alert-kpis,.ops-flow,.fr-flow,.cap-workflow-v2,.cap-protocols,.cap-features,.cap-grid,.cap-questions,.cap-dataset-roles{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;padding:0;list-style:none}.ops-flow article,.fr-stage,.cap-card,.cap-workflow-v2 li{padding:12px;border:1px solid var(--rq-border);border-radius:6px;min-width:0;background:white}.ops-flow p,.fr-stage p,.cap-card p,.cap-workflow-v2 p{font-size:.82rem;line-height:1.55;color:var(--rq-muted)}.cap-stage-no{display:block;color:var(--rq-accent);font:700 .75rem monospace}.fr-flow{counter-reset:stage}.fr-stage:before{counter-increment:stage;content:counter(stage,decimal-leading-zero);display:block;color:var(--rq-accent);font-size:.75rem;margin-bottom:7px}.cap-note{font-size:.84rem;color:#765626;background:#fff8e9;padding:10px 13px;margin:10px 0}.cap-footer{font-size:.75rem;color:var(--rq-muted);margin-top:24px}.rq-links{display:flex;gap:8px;flex-wrap:wrap;margin:12px 0}.rq-links a{padding:7px 10px;border:1px solid var(--rq-border);border-radius:5px;color:var(--rq-ink);text-decoration:none}.rq-links a:hover{border-color:var(--rq-accent)}a:focus-visible,button:focus-visible,[tabindex]:focus-visible{outline:3px solid #41699b;outline-offset:2px}
@media(max-width:900px){.ops-flow,.fr-flow,.cap-workflow-v2,.cap-protocols,.cap-features{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:600px){.rq-kpis{grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}.rq-kpi{padding:9px}.rq-kpi strong{font-size:1.3rem}.cap-horizons,.cap-alert-kpis,.ops-flow,.fr-flow,.cap-workflow-v2,.cap-protocols,.cap-features,.cap-grid,.cap-questions,.cap-dataset-roles{grid-template-columns:1fr}}
</style>"""

def html(text): st.markdown(text, unsafe_allow_html=True)
def apply_theme(): html(CSS)
def header(title, purpose, advanced=False):
    html('<div class="rq-overline">WAREHOUSE IQ / '+('ADVANCED RESEARCH' if advanced else 'CAPSTONE RESEARCH')+'</div>')
    st.title(title);st.write(purpose)
    html('<div class="rq-status">'+('Public methodology · quantitative results restricted' if advanced else 'Public historical results · retrospective research')+'</div>')
def metrics(items):
    html('<div class="rq-kpis" style="--rq-columns:'+str(min(len(items),4))+'">'+''.join('<article class="rq-kpi"><small>'+escape(str(name))+'</small><strong>'+escape(str(value))+'</strong>'+('<p>'+escape(str(context))+'</p>' if context else '')+'</article>' for name,value,*extra in items for context in [extra[0] if extra else ''])+'</div>')
def finding(text): html('<div class="rq-finding">'+escape(text)+'</div>')
def boundary(text='Historical order demand is a shipment proxy, not verified outbound volume. The 2016 evaluation period was reused across retrospective analyses.'):
    html('<div class="rq-boundary">'+escape(text)+'</div>')
def figure(fig,height=None):
    fig.update_layout(paper_bgcolor='white',plot_bgcolor='white',font=dict(color=COLORS['ink'],size=12),margin=dict(l=12,r=60,t=65,b=55),height=height or fig.layout.height or 340,legend=dict(orientation='h',y=1.12,x=0,font=dict(size=11)),hoverlabel=dict(font_size=12))
    for trace in fig.data:
        labels=list(trace.y) if trace.type=='bar' and trace.y is not None else []
        if labels and any(any(model in str(label) for model in MODEL_COLORS) for label in labels):
            trace.marker.color=[next((color for model,color in MODEL_COLORS.items() if model in str(label)),COLORS['muted']) for label in labels]
        if trace.name in MODEL_COLORS:
            if trace.type=='bar':trace.marker.color=MODEL_COLORS[trace.name]
            elif trace.type=='scatter':trace.line.color=MODEL_COLORS[trace.name]
    return fig

def plot(fig,key,height=None):
    st.plotly_chart(figure(fig,height),width='stretch',key=key,config={'responsive':True,'displaylogo':False,'modeBarButtonsToRemove':['toImage','lasso2d','select2d'],'scrollZoom':False})

def evidence(rows,source,label='Evidence table',expanded=False):
    with st.expander(label,expanded=expanded):
        columns=list(dict.fromkeys(k for r in rows for k in r))
        def value(k,v):
            if isinstance(v,float): return f'{v:.6f}' if 'CV' in k else f'{v:,.2f}'
            if isinstance(v,int): return str(v) if k=='Year' else f'{v:,}'
            return str(v)
        if columns:
            html('<div class="ops-table-scroll" role="region" aria-label="Research evidence table; scroll for all columns" tabindex="0"><table><thead><tr>'+''.join('<th scope="col">'+escape(k)+'</th>' for k in columns)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+escape(value(k,r.get(k,'')))+'</td>' for k in columns)+'</tr>' for r in rows)+'</tbody></table></div>')
        else:st.caption('No selected reporting rows.')
        st.caption('Source: '+source)

def release_identity(env=None):
    env=os.environ if env is None else env
    raw=env.get('RENDER_GIT_COMMIT','')
    revision=raw if re.fullmatch(r'[0-9a-fA-F]{40,64}',raw) else None
    return {'revision':revision,'context':'Render source revision' if revision and env.get('RENDER')=='true' else 'Source revision' if revision else 'Local preview · revision not supplied'}

def about():
    from pathlib import Path
    import hashlib
    identity=release_identity()
    with st.sidebar.expander('About this research'):
        st.caption('Historical research · no live forecasting')
        st.caption(identity['context']+(': '+identity['revision'][:12] if identity['revision'] else ''))
        try:st.caption('Public artifact manifest: '+hashlib.sha256((Path(__file__).parent/'public_reporting/manifest.json').read_bytes()).hexdigest()[:12])
        except OSError:st.caption('Public manifest unavailable')
        st.markdown('[Research repository](https://github.com/hyuntaepark-gh/Ai-Warehouse-Shipment-Forecasting)')
