"""Public advanced-research methodology; numerical publication gates remain closed."""
import hashlib
import json
from pathlib import Path
from html import escape
import streamlit as st
from navigation import RESEARCH_ROUTES, LABELS, navigate
from warehouse_reporting import STYLE, table, finding
from capstone_summary import CSS, html

ASSETS=Path(__file__).resolve().parent/'public_reporting'
FLOW_STYLE="""<style>
.fr-cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:20px 0;}
.fr-context{background:white;border:1px solid #dce5ee;border-radius:9px;padding:17px;min-width:0;}
.fr-context small{display:block;color:#617087;font-size:12px;margin-bottom:7px;}
.fr-context strong{color:#182e4c;font-size:20px;overflow-wrap:anywhere;}
.fr-flow{display:flex;gap:12px;margin:18px 0 26px;flex-wrap:wrap;counter-reset:stage;}
.fr-stage{flex:1 1 145px;min-width:0;background:#edf5f6;border-top:3px solid #087f8c;border-radius:8px;padding:16px;counter-increment:stage;}
.fr-stage::before{content:counter(stage,decimal-leading-zero);display:block;color:#087f8c;font-size:11px;font-weight:700;letter-spacing:.12em;margin-bottom:10px;}
.fr-stage strong{display:block;color:#182e4c;font-size:14px;margin-bottom:7px;}
.fr-stage p{font-size:12px;color:#526278;line-height:1.65;margin:0;}
@media(max-width:600px){.fr-cards{grid-template-columns:1fr;}.fr-stage{flex-basis:100%;}}
</style>"""

def load_final_methods():
    manifest=json.loads((ASSETS/'manifest.json').read_bytes())
    pin=next(p for p in manifest['assets'] if p['path']=='final_research_methods.json')
    if pin.get('publication_status')!='cleared_authored_methodology':
        raise ValueError('Final Research methodology is not cleared.')
    content=(ASSETS/pin['path']).read_bytes()
    if hashlib.sha256(content).hexdigest()!=pin['sha256']:
        raise ValueError('Final Research methodology integrity mismatch.')
    data=json.loads(content)
    if data.get('schema_version')!=1 or data.get('publication_status')!='cleared_authored_methodology':
        raise ValueError('Unsupported or uncleared Final Research methodology.')
    if set(data['pages'])!=set(RESEARCH_ROUTES):
        raise ValueError('Incomplete Final Research page registry.')
    return data

def selected_rows(route,rows,dataset,horizon,protocol):
    if route=='Forecast Horizons':
        return [{'Setting':'Dataset','Selected design':dataset},
            {'Setting':'Forecast distance','Selected design':f'{horizon} week(s); supported saved horizon'},
            {'Setting':'DirectRidge','Selected design':'Predict horizon target from origin-available information'},
            {'Setting':'RecursiveRidge','Selected design':'Advance one step at a time using earlier predictions'},
            {'Setting':'Matched population','Selected design':'complete_all_origins within this dataset/horizon; exact counts withheld'},
            {'Setting':'Measured relative performance','Selected design':'Pending source-specific publication clearance'}]
    if route=='Model Strategies':
        names=('HorizonOnly, HorizonRegime, EqualWeight, SeasonalBlend, DevConvexBlend, DirectPooledHGB, DirectRidge, RecursiveRidge'
               if protocol=='V3' else 'MetaHardClassifier, MetaLossBlend, HorizonOnly, HorizonRegime, EqualWeight, SeasonalBlend, DevConvexBlend')
        return [{'Setting':'Dataset / protocol','Selected design':dataset+' / '+protocol},
            {'Setting':'Candidates','Selected design':names},
            {'Setting':'Eligibility','Selected design':'Frozen complete-case reference; R16 meta-models additionally require eligible development windows'},
            {'Setting':'Reporting metric','Selected design':'Pooled WAPE on the protocol-specific complete store-week cohort'},
            {'Setting':'Comparison boundary','Selected design':'No V3/R16 pooled ranking; no substitution for a missing score'}]
    return rows

def render_final_research(route):
    if route not in RESEARCH_ROUTES:raise ValueError('Unknown Final Research route.')
    data=load_final_methods();page=data['pages'][route]
    html(CSS);html(STYLE);html(FLOW_STYLE)
    with st.container(key='fr_report'):
        st.caption('WAREHOUSE IQ / FINAL RESEARCH / '+page['kicker'])
        st.title(LABELS[route]);st.write(page['objective'])
        st.button('Back to Capstone Summary',key='fr_back_'+route,on_click=navigate,args=('Executive Overview',))
        html('<div class="ops-context"><strong>Experimental context.</strong> '+escape(page['context'])+'</div>')
        html('<div class="fr-cards">'+''.join('<article class="fr-context"><small>'+escape(k)+'</small><strong>'+escape(v)+'</strong></article>' for k,v in page['cards'])+'</div>')
        st.info('Methodology is available. Numerical exhibits await source-specific publication clearance.')
        dataset=st.selectbox('Dataset context',tuple(data['datasets']),key='fr_dataset_'+route)
        st.caption(data['datasets'][dataset])
        horizon=52;protocol='V3'
        if route in ('Forecast Horizons','Numerical Stability'):
            horizon=st.selectbox('Forecast horizon · weeks',(1,4,12,26,52),index=4,key='fr_horizon_'+route)
            st.caption(f'Selected design: {dataset} · {horizon} weeks. This control explains a saved configuration; it does not reveal a withheld score.')
        if route=='Model Strategies':
            protocol=st.radio('Experimental protocol',('V3','R16'),horizontal=True,key='fr_protocol')
        if route=='Research Validation':
            family=st.radio('Inference family',('V3','R19'),horizontal=True,key='fr_family')
            block=st.radio('Block length · disjoint origins',(2,4),horizontal=True,key='fr_block')
            st.caption(f'{family} · block {block}: '+('primary family with Holm-adjusted p-values, when estimable.' if block==2 else 'sensitivity analysis; no primary Holm p-value is assigned to this block.'))
        st.subheader('Research workflow' if route=='Research Overview' else 'Experimental design')
        html('<div class="fr-flow" role="list" aria-label="Research protocol schematic">'+''.join('<article class="fr-stage" role="listitem"><strong>'+escape(k)+'</strong><p>'+escape(v)+'</p></article>' for k,v in page['flow'])+'</div>')
        st.caption('Authored methodology schematic · no measured values or implied performance ranking.')
        for item in page['tables']:
            st.subheader(item['title'])
            rows=selected_rows(route,item['rows'],dataset,horizon,protocol) if not item['rows'] else item['rows']
            table(rows,item['source'])
            st.caption('Asset '+item['id']+' · verified methodology · cleared authored explanation')
        st.subheader('Research interpretation');finding(page['interpretation'])
        st.subheader('Research limitations');st.write(page['limitations'])
        with st.expander('Numerical evidence awaiting publication clearance',expanded=False):
            table([{'Withheld result':x,'Publication status':'Pending source-specific clearance; excluded from public package'} for x in page['withheld']], 'Existing Final Research distribution register; docs/FINAL_RESEARCH_DATA_MANIFEST.md')
            st.write('Original CSVs, score derivatives, inference values and original figures are excluded. Local review does not confer public distribution rights. The approved CFS package is a separate integration item.')
        with st.expander('Research source references and reporting provenance'):
            for ref in page['sources']:st.write('• '+ref)
            st.caption('All displayed figures are methodology diagrams. Public performance charts: 0. Source references identify provenance; private files are not browser dependencies.')
            st.caption('Publication basis: '+data['authorization_basis'])
