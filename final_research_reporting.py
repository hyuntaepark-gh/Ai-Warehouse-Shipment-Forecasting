"""Public Advanced Research methodology; numerical results remain restricted."""
from pathlib import Path
from html import escape
import streamlit as st
from navigation import RESEARCH_ROUTES,LABELS,navigate
from public_assets import load_public
from research_ui import header,boundary,finding,evidence,html,method_flow,horizon_timeline
ASSETS=Path(__file__).resolve().parent/'public_reporting'
def load_final_methods():return load_public('final_research_methods.json',ASSETS)[0]

def selected_rows(route,rows,dataset,horizon,protocol):
    if route=='Forecast Horizons':
        return [{'Setting':'Dataset','Selected design':dataset},
            {'Setting':'Forecast distance','Selected design':f'{horizon} {"week" if horizon==1 else "weeks"}; supported saved horizon'},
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
    if route not in RESEARCH_ROUTES:raise ValueError('Unknown Advanced Research route')
    data=load_final_methods();page=data['pages'][route]
    header(LABELS[route],page['objective'],advanced=True)
    boundary(page['context'])
    cols=st.columns(2)
    with cols[0]:dataset=st.selectbox('Dataset context',tuple(data['datasets']),key='fr_dataset_'+route)
    horizon=52;protocol='V3';family='V3';block=2;configuration=None
    with cols[1]:
        if route in ('Forecast Horizons','Numerical Stability'):horizon=st.selectbox('Forecast horizon · weeks',(1,4,12,26,52),index=4,key='fr_horizon_'+route)
        elif route=='Model Strategies':protocol=st.radio('Experimental protocol',('V3','R16'),horizontal=True,key='fr_protocol')
        elif route=='Research Validation':family=st.radio('Inference family',('V3','R19'),horizontal=True,key='fr_family')
    if route=='Numerical Stability':
        configurations=[r['Configuration'] for item in page['tables'] for r in item['rows'] if 'Configuration' in r]
        if configurations:configuration=st.selectbox('Saved preprocessing configuration',configurations,key='fr_configuration')
    if route=='Research Validation':block=st.radio('Block length · disjoint origins',(2,4),horizontal=True,key='fr_block')
    st.caption(data['datasets'][dataset])
    stages=page['flow']
    if route=='Forecast Horizons':stages=[('Freeze '+dataset+' origin','Use only origin-available information.'),(f'Direct: {horizon}-week target','Use the saved horizon-specific design.'),(f'Recursive: {horizon} '+('step' if horizon==1 else 'steps'),'Feed prior predictions into later lag inputs.'),('Match the evaluation','Retain dataset/horizon-specific complete cases.')]
    elif route=='Numerical Stability':stages=[('Select '+dataset+' / '+str(horizon)+(' week' if horizon==1 else ' weeks'),'Keep origins and cohort fixed.'),('Preprocessing: '+(configuration or 'saved method'),'Follow the recorded transformation, scaling and regularization.'),('Propagate predictions','Inspect recursive feedback and inverse transformations.'),('Verify before scoring','Require finite values and matched cases; no improvement is assumed.')]
    elif route=='Model Strategies':stages=[('Freeze '+dataset+' / '+protocol,'Keep this protocol separate from other comparison families.'),('Form eligible candidates','V3 fixed/blended references.' if protocol=='V3' else 'R16 adapted meta-models require eligible development windows.'),('Select before scoring','Use development evidence; avoid hindsight selection.'),('Evaluate the saved cohort','Pooled WAPE and mean-origin WAPE are distinct quantities.')]
    elif route=='Research Validation':stages=[('Select '+dataset+' / '+family,'Preserve the original comparison family.'),('Pair disjoint origins','Resample matched origin blocks, not arbitrary weekly points.'),('Primary block 2' if block==2 else 'Sensitivity block 4','Holm adjustment where estimable.' if block==2 else 'No primary Holm p-value is assigned.'),('Separate evidence claims','Saved-artifact review, replay, reproduction and prospective validation differ.')]
    st.header('Research framework' if route=='Research Overview' else 'Selected method')
    if route in ('Forecast Horizons','Numerical Stability'):horizon_timeline(horizon)
    method_flow(stages)
    if route=='Research Overview':
        with st.expander('How this extends the Capstone'):
            evidence([{'Track':'Capstone Research','Question':'Forecast accuracy, warehouse variation and uncertainty','Population':'Historical warehouse order demand'},{'Track':'Advanced Research','Question':'Horizon-aware strategies, numerical stability and paired inference','Population':'Separate M5 / Favorita retail benchmarks'}],'Original Capstone and authored advanced methodology','Research scope comparison',expanded=True)
    finding(page['interpretation'])
    limitation=page['limitations'].removeprefix('Research limitations:').strip()
    st.markdown('**Research limitation:** '+limitation)
    with st.expander('Method definitions, configurations and exact sources'):
        st.caption('Public method scope: '+' · '.join(k+': '+v for k,v in page['cards']))
        for item in page['tables']:
            rows=selected_rows(route,item['rows'],dataset,horizon,protocol) if not item['rows'] else item['rows']
            evidence(rows,item['source'],item['title'],expanded=True)
            st.caption('Asset '+item['id']+' · authored methodology')
        for source in page['sources']:st.caption(source)
    with st.expander('Restricted numerical evidence register'):
        evidence([{'Withheld result':x,'Status':'Restricted; source-specific publication clearance required'} for x in page['withheld']],'Existing research distribution register','Exact excluded result references',expanded=True)
        st.write('Restriction does not imply the research is incomplete or unsuccessful. Scores, empirical horizon curves, inference values, private files and original figures are not loaded by these pages.')
        st.caption(data['authorization_basis'])
    st.button('Back to Capstone Overview',key='fr_back_'+route,on_click=navigate,args=('Executive Overview',))
