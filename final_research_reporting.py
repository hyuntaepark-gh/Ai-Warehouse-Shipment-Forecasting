"""Public advanced-research methodology; numerical publication gates remain closed."""
from report_components import html, record_table as table, finding, page_header
from reporting_assets import load_public_asset
from platform_theme import semantic_css
from pathlib import Path
from html import escape
import streamlit as st
from navigation import RESEARCH_ROUTES, LABELS, navigate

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

FLOW_STYLE = semantic_css(FLOW_STYLE).replace("!important", "")

def load_final_methods():
    return load_public_asset("final_research_methods.json", ASSETS)[0]

def selected_rows(route,rows,dataset,horizon,protocol):
    if route=='Forecast Horizons':
        return [{'Setting':'Dataset','Selected design':dataset},
            {'Setting':'Forecast distance','Selected design':f'{horizon} {"week" if horizon == 1 else "weeks"}; supported saved horizon'},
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
    html(FLOW_STYLE)
    with st.container(key='fr_report'):
        page_header(LABELS[route],page['objective'],'ADVANCED RESEARCH',context=page['context'],status='Methodology available · numerical results restricted')
        st.button('Back to Capstone Summary',key='fr_back_'+route,on_click=navigate,args=('Executive Overview',))
        html('<div class="fr-cards">'+''.join('<article class="fr-context"><small>'+escape(k)+'</small><strong>'+escape(v)+'</strong></article>' for k,v in page['cards'])+'</div>')
        dataset=st.selectbox('Dataset context',tuple(data['datasets']),key='fr_dataset_'+route)
        st.caption(data['datasets'][dataset])
        horizon=52;protocol='V3';configuration='Full Ridge';family='V3';block=2
        if route in ('Forecast Horizons','Numerical Stability'):
            horizon=st.selectbox('Forecast horizon · weeks',(1,4,12,26,52),index=4,key='fr_horizon_'+route)
            st.caption(f'Saved method configuration: {dataset} · {horizon} {"week" if horizon == 1 else "weeks"}.')
        if route=='Numerical Stability':
            configurations=[row['Configuration'] for row in page['tables'][0]['rows']]
            configuration=st.selectbox('Preprocessing configuration',configurations,key='fr_stability_configuration')
        if route=='Model Strategies':
            protocol=st.radio('Experimental protocol',('V3','R16'),horizontal=True,key='fr_protocol')
        if route=='Research Validation':
            family=st.radio('Inference family',('V3','R19'),horizontal=True,key='fr_family')
            block=st.radio('Block length · disjoint origins',(2,4),horizontal=True,key='fr_block')
            st.caption(f'{family} · block {block}: '+('primary family with Holm-adjusted p-values, when estimable.' if block==2 else 'sensitivity analysis; no primary Holm p-value is assigned to this block.'))
        st.subheader('Research workflow' if route=='Research Overview' else 'Experimental design')
        stages=page['flow']
        if route=='Forecast Horizons':
            stages=[('Freeze the '+dataset+' origin','Use only information available at that origin.'),('Direct: '+str(horizon)+'-week target','Use the saved horizon-specific prediction design.'),('Recursive: '+str(horizon)+(' step' if horizon == 1 else ' steps'),'Feed prior predictions into later lag inputs.'),('Match the evaluation','Compare the same dataset, horizon and eligible complete-case population.')]
        elif route=='Numerical Stability':
            stages=[('Select '+dataset+' / '+str(horizon)+(' week' if horizon == 1 else ' weeks'),'Keep the target, origins and score population fixed.'),('Preprocessing: '+configuration,'Follow the recorded transformation, scaling and regularization configuration.'),('Propagate predictions','Inspect recursive feedback and inverse transformations, without assuming improvement.'),('Verify before comparing','Require finite outputs, matched cases and the separately cleared diagnostics.')]
        elif route=='Model Strategies':
            stages=[('Freeze '+dataset+' / '+protocol,'Retain the protocol-specific development and evaluation boundaries.'),('Form eligible candidates','Use V3 fixed/blended references.' if protocol=='V3' else 'Use R16 adapted meta-models only when their development windows are eligible.'),('Select before scoring','Use the frozen development rule; avoid hindsight selection.'),('Evaluate the saved cohort','Keep this protocol separate from the other comparison family.')]
        elif route=='Research Validation':
            stages=[('Freeze '+dataset+' / '+family,'Record the exact saved artifacts and matched forecast cases.'),('Resample disjoint blocks','Selected block length: '+str(block)+' origins; preserve temporal dependence.'),('Retain the inference family','Use primary Holm adjustment where estimable.' if block==2 else 'Sensitivity block: do not assign a primary Holm result.'),('Interpret the evidence','Artifact verification, replay, independent reproduction and prospective validation are different claims.')]
        html('<div class="fr-flow" role="list" aria-label="Selected research protocol schematic">'+''.join('<article class="fr-stage" role="listitem"><strong>'+escape(k)+'</strong><p>'+escape(v)+'</p></article>' for k,v in stages)+'</div>')
        st.caption('Authored methodology schematic · no measured values or implied performance ranking.')
        for item in page['tables']:
            st.subheader(item['title'])
            rows=selected_rows(route,item['rows'],dataset,horizon,protocol) if not item['rows'] else item['rows']
            table(rows,item['source'])
            st.caption('Asset '+item['id']+' · verified methodology · cleared authored explanation')
        if route=='Research Overview':
            st.subheader('How the extension changes the research question')
            table([{'Dimension':'Target','Capstone':'Historical product order demand, a shipment proxy','Advanced research':'Separate M5 and Favorita retail-sales experiments'},{'Dimension':'Forecasting question','Capstone':'Matched rolling, annual, warehouse and category comparisons','Advanced research':'Direct/recursive horizon behavior, preprocessing stability and selection rules'},{'Dimension':'Evidence boundary','Capstone':'Selected approved summary measurements','Advanced research':'Methodology is public; quantitative comparisons remain restricted'},{'Dimension':'Operational transfer','Capstone':'Retrospective planning interpretation','Advanced research':'Retail methodology does not validate warehouse capacity, labor or business savings'}], 'Original Capstone report; final notebook manuscript methodology; existing public dataset-role and protocol contracts')
            st.caption('The extension tests whether forecast distance, preprocessing and model-selection rules change behavior. These research questions are not confirmed findings in the public package.')
        if route=='Model Strategies':
            st.subheader('Design trade-offs to assess')
            table([{'Design':'Direct forecasting','Consideration':'Separate horizon targets can avoid recursive feedback; fitted model count and data needs depend on the saved setup.','Evidence status':'Methodological trade-off; no public accuracy or runtime ranking'},{'Design':'Recursive forecasting','Consideration':'Reuse one-step structure while earlier prediction errors can enter later features.','Evidence status':'Quantitative stability/performance evidence remains restricted'},{'Design':'Development selection and blends','Consideration':'Additional fitting or selection increases eligibility and overfitting checks.','Evidence status':'No implied winner, savings or generalization advantage'}], 'Existing V3/R16 method definitions and public model-strategy design')
        st.subheader('Research interpretation');finding(page['interpretation'])
        st.subheader('Research limitations');st.write(page['limitations'])
        with st.expander('Numerical evidence awaiting publication clearance',expanded=False):
            table([{'Withheld result':x,'Publication status':'Pending source-specific clearance; excluded from public package'} for x in page['withheld']], 'Existing Final Research distribution register; docs/FINAL_RESEARCH_DATA_MANIFEST.md')
            st.write('Original CSVs, score derivatives, inference values and original figures are excluded. Local review does not confer public distribution rights. The approved CFS package is a separate integration item.')
        with st.expander('Research source references and reporting provenance'):
            for ref in page['sources']:st.write('• '+ref)
            st.caption('All displayed figures are methodology diagrams. Public performance charts: 0. Source references identify provenance; private files are not browser dependencies.')
            st.caption('Publication basis: '+data['authorization_basis'])
