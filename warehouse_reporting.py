"""Public Warehouse Operations research reports. No private analysis loaders or CSV reads."""
from pathlib import Path

import plotly.graph_objects as go
import streamlit as st
from capstone_summary import (html, card, comparison_figure, advanced_figures,
    advanced_table, load_reporting, alert_outcomes)
from navigation import LABELS, navigate

ASSETS=Path(__file__).resolve().parent/'public_reporting'
ROUTES=('Historical Demand','Warehouse Analytics','Model Comparison','Future Forecasting',
        'Operational Insights','Model Validation','Data Foundation')
TEAL,NAVY,MUTED='#087f8c','#182e4c','#8498ae'
OBJECTIVES={
 'Historical Demand':'Understand the seasonal structure and relative variability of recorded product order demand, and the limits of the historical evidence.',
 'Warehouse Analytics':'Compare the four warehouses on matched model errors and demand variability without confusing local errors with a network aggregate.',
 'Model Comparison':'Compare forecast errors within one selected origin, target and evaluation cohort.',
 'Future Forecasting':'Understand what rolling, annual and recursive forecasts know at their origins, and what the archived outlook can support.',
 'Operational Insights':'Translate forecast errors, uncertainty and alert behavior into cautious staffing, capacity and replenishment review.',
 'Model Validation':'Assess historical robustness, interval reliability, feature sensitivity and alert usefulness before considering prospective use.',
 'Data Foundation':'Trace source records, quality decisions, weekly aggregation and past-only features into the original Capstone evidence.'}


def load_operations_reporting():
    from public_assets import load_public
    d,manifest=load_reporting();op,_=load_public("warehouse_operations.json",ASSETS)
    return d,op,manifest


from research_ui import WAREHOUSE_COLORS,MODEL_COLORS,metrics,finding,evidence,plot as shared_plot,figure,header,boundary,method_flow

def table(rows,source,label='Evidence table'): evidence(rows,source,label)
def plot(fig,key): shared_plot(fig,'ops_'+key)
def style(fig,height=320): return figure(fig,height)


def cv_figure(op,selected):
    v=op['volatility']; values=[v['cv'][v['warehouses'].index(w)] for w in selected]
    fig=go.Figure(go.Bar(x=values,y=['Warehouse '+w for w in selected],orientation='h',
        text=[f'{v:.6f}' for v in values],textposition='outside',cliponaxis=False,marker_color=[WAREHOUSE_COLORS[w] for w in selected],
        hovertemplate='%{y}<br>CV: %{x:.6f}<extra></extra>'))
    fig.update_layout(xaxis=dict(title='Coefficient of variation · dimensionless',range=[0,.65]),yaxis=dict(autorange='reversed'))
    return style(fig)


def category_figure(d):
    c=d['category'];fig=go.Figure()
    for model,color in [('Seasonal Naive',MUTED),('XGBoost',TEAL)]:
        fig.add_bar(name=model,x=c['years'],y=c[model],marker_color=color,
                    text=[f'{v:.2f}%' for v in c[model]],textposition='outside',cliponaxis=False)
    fig.update_layout(barmode='group',yaxis=dict(title='Category-week WAPE (%)',range=[0,30]),xaxis=dict(type='category',title='Backtest year'))
    return style(fig)


def category_report(d,key):
    st.header('Category forecasting across years')
    st.caption(d['category']['scope'])
    plot(category_figure(d),key)
    table([{'Year':y,'Seasonal Naive WAPE (%)':sn,'XGBoost WAPE (%)':x} for y,sn,x in zip(d['category']['years'],d['category']['Seasonal Naive'],d['category']['XGBoost'])],d['category']['reference'])
    finding('XGBoost improves on seasonal naive in 2014 and 2016 but is worse in 2015. Historical folds informed development; these are retrospective comparisons, not untouched future validation.')


def experiment(d,id,key):
    e=next(x for x in d['experiments'] if x['id']==id)
    st.header(e['title']);st.caption(e['scope']);plot(comparison_figure(e),key)
    table([{'Model':m,'WAPE (%)':v} for m,v in zip(e['models'],e['wape'])],e['reference'])
    st.write(e['protocol'])


def score_report(op,id,metric,key):
    rows=op['metric_tables'][id]
    values=[x[metric] for x in rows]
    fig=go.Figure(go.Bar(x=values,y=[x['Model'] for x in rows],orientation='h',
        text=[f'{v:,.2f}'+('%' if metric=='WAPE (%)' else '') for v in values],textposition='outside',cliponaxis=False,
        marker_color=[next((color for model,color in MODEL_COLORS.items() if model in row['Model']),MUTED) for row in rows]))
    fig.update_layout(xaxis=dict(title=metric,range=[0,max(values)*1.45]),yaxis=dict(autorange='reversed'))
    plot(style(fig,max(290,40*len(rows)+90)),key)
    table(rows,op['sources'][id])


def annual_robustness(op,key):
    st.header('Earlier annual origins · development evidence')
    fig=go.Figure(); rows=op['metric_tables']['yearly']
    for model,color in [('TimesFM 3.0',TEAL),('ETS',NAVY),('Seasonal Naive',MUTED)]:
        selected=sorted([x for x in rows if x['Model']==model],key=lambda x:x['Year'])
        fig.add_scatter(name=model,x=[str(x['Year']) for x in selected],y=[x['WAPE (%)'] for x in selected],
                        mode='lines+markers',line=dict(color=color),hovertemplate='%{x}: %{y:.2f}%<extra>'+model+'</extra>')
    fig.update_layout(yaxis=dict(title='Fixed-origin annual WAPE (%)'),xaxis=dict(type='category',title='Evaluation year'))
    plot(style(fig),key)
    table(rows,op['sources']['yearly'])
    with st.expander('Pooled earlier-year results · different aggregation'):
        table(op['metric_tables']['pooled'],op['sources']['pooled'])
    finding('TimesFM is lower in 2014 and ETS in 2015. ETS configuration selection reused these folds; a favorable retrospective mean is not independent post-selection validation.')


def intervals(d,key):
    a=d['advanced'];ci=a['interval']
    st.header('Empirical prediction-interval reliability')
    st.caption(ci['scope']);plot(advanced_figures(a)['interval'],key)
    table([{'Warehouse':w,'Warehouse-weeks':n,'Coverage (%)':v} for w,n,v in zip(ci['warehouses'],ci['warehouse_observations'],ci['coverage'])]+[{'Warehouse':'Overall','Warehouse-weeks':ci['observations'],'Coverage (%)':ci['observed']}],ci['reference'])
    finding('188 / 207 outcomes fall inside the empirical intervals, giving 90.82% coverage against a 90% target. A and C fall below target. Coverage measures containment, not point accuracy; wider intervals may be less precise for planning.')
    st.write('Ranges were calibrated on 2015 errors and assessed retrospectively in 2016. Future coverage is not guaranteed. The separate narrower quantile-calibrated method achieved 83.09% coverage; it is not blended with the empirical score (Main report §5.3; weekly cell[825]).')


def alerts(d,key):
    a=d['advanced'];e=a['alerts'];out=alert_outcomes(e)
    st.header('High-demand alerts · sensitivity versus selectivity')
    st.caption(e['scope']);plot(advanced_figures(a)['alerts'],key)
    table([{'Outcome':k.replace('_',' '),'Warehouse-weeks':v} for k,v in out.items()],e['reference']+'; false alerts / non-alerts are arithmetic from published counts.')
    finding('Recall is 100%, yet precision is 11.88%: 24 actual high-demand warehouse-weeks were captured among 202 alerts. The 178 false alarms make automatic operational escalation unreliable.')
    st.write('The threshold is the warehouse-specific P90 of historical training demand, not verified physical capacity. Treat it as a review signal that needs prospective calibration, incident data and an explicit missed-peak / false-alert trade-off.')


def horizon_flow():
    html('<div class="ops-flow">'+card('Rolling one week','Observed history → next-week prediction → update with the next observed outcome.')+card('Fixed-origin annual','History at end of 2015 → issue the full-year forecast → no weekly actual-demand refresh.')+card('Recursive multi-week','History at one origin → predict → feed predictions into later lags → repeat.')+'</div>')


def demand_trends(d,op):
    v=op['volatility'];season=op['seasonality']
    selected=st.multiselect('Warehouses in the EDA comparison',v['warehouses'],default=v['warehouses'],key='ops_trend_warehouses')
    metrics([('Study years','2012–2016','Complete modeling years'),('STL seasonal strength',f"{season['stl_strength']:.3f}",'Pre-2016 training series'),('Lag-52 correlation',f"{season['lag52_autocorrelation']:.6f}",'Training diagnostic; not accuracy')])
    st.header('Relative weekly-demand variability')
    st.caption('Selected warehouses only · complete 2012–2016 modeling population; distinct from lag-model training rows.')
    if selected:
        plot(cv_figure(op,selected),'trends_cv')
        ranked=sorted(selected,key=lambda w:v['cv'][v['warehouses'].index(w)])
        finding(('Within this selection, '+ranked[-1]+' has the highest saved CV and '+ranked[0]+' the lowest.' if len(selected)>1 else 'One warehouse is selected; no cross-warehouse ranking is implied.')+' CV measures relative dispersion, not demand volume or capacity.')
    else:st.info('Select at least one warehouse to compare variability. No demand value has been set to zero.')
    table([{'Warehouse':w,'Weekly-demand CV':cv} for w,cv in zip(v['warehouses'],v['cv']) if w in selected],v['reference'])
    with st.expander('Seasonality, trend evidence and unavailable traces'):
        st.write('Robust annual STL and Lag-52 correlation describe the 208-week training series. They do not establish a causal seasonal effect or forecast accuracy. Exact dated weekly/monthly demand curves and growth indicators are restricted; time-range or category filters cannot be supported by these scalar summaries.')
        st.caption(season['population']+' Source: '+season['reference'])
        table([{'Evidence':'Weekly and monthly historical curves','Status':'Original outputs retained; dated demand traces restricted.'},{'Evidence':'Seasonality and variability','Status':'Approved scalar and CV summaries displayed.'},{'Evidence':'Order demand','Status':'Shipment proxy; physical outbound volumes unavailable.'}],'Main report §§3–5; weekly cells88–90,270–278,610–613')


def warehouse_explorer(d,op):
    w=d['advanced']['warehouse'];selected=st.multiselect('Warehouses',w['warehouses'],default=w['warehouses'],key='ops_explorer_warehouses')
    metrics([('Selected warehouses',str(len(selected)),'Filter scope'),('Evaluated warehouse-weeks',str(sum(w['observations'][w['warehouses'].index(x)] for x in selected)),'2016 local model cohort'),('Network reference WAPE','12.48%','Separate 51-week total-demand task')])
    view=st.selectbox('Warehouse analysis',('Forecast accuracy','Demand variability'),key='ops_warehouse_view')
    if not selected:st.info('Select at least one warehouse. No selected rows.');return
    if view=='Forecast accuracy':
        st.header('Warehouse-specific model errors');st.caption(w['scope'])
        naive=st.checkbox('Show naive benchmark in chart',value=True,key='ops_explorer_naive')
        plot(advanced_figures(d['advanced'],selected,naive)['warehouse'],'warehouse_accuracy')
        table([{'Warehouse':x,'Weeks':w['observations'][w['warehouses'].index(x)],**{model+' WAPE (%)':w[model][w['warehouses'].index(x)] for model in ('Naive','Random Forest','XGBoost')}} for x in selected],w['reference'])
    else:
        st.header('Relative demand variability');plot(cv_figure(op,selected),'warehouse_cv');v=op['volatility']
        table([{'Warehouse':x,'Weekly-demand CV':v['cv'][v['warehouses'].index(x)]} for x in selected],v['reference'])
    finding('Across the full reported comparison, Random Forest has lower local error at A/J and XGBoost at C/S. Network aggregation can offset local errors. Warehouse demand and variability do not measure capacity or productivity.')


def model_performance(d,op):
    titles={'rolling':'Rolling one week','annual':'Fixed-origin annual','m5':'M5 retail replication','recursive':'Recursive 12 weeks'}
    filters=st.columns(3)
    with filters[2]:view=st.selectbox('Analytical view',('Selected experiment','Earlier annual origins','Category backtests','Feature removal'),key='ops_model_view')
    with filters[0]:setting=st.selectbox('Evaluation setting',tuple(titles),format_func=titles.get,key='ops_experiment')
    e=next(x for x in d['experiments'] if x['id']==setting)
    with filters[1]:metric=st.selectbox('Error metric · selected experiment',('WAPE (%)','MAE','RMSE') if setting in ('rolling','annual') else ('WAPE (%)',),key='ops_performance_metric_'+setting,disabled=view!='Selected experiment')
    rows=op['metric_tables'][setting] if setting in ('rolling','annual') else [{'Model':m,'WAPE (%)':v} for m,v in zip(e['models'],e['wape'])]
    best=min(rows,key=lambda r:r[metric]);baseline=next((r for r in rows if r['Model'] in ('Overall Naive','Naive','Seasonal Naive')),rows[-1]);reduction=100*(baseline[metric]-best[metric])/baseline[metric] if baseline[metric] else None
    suffix='%' if metric=='WAPE (%)' else ' units'
    if view=='Selected experiment':
        metrics([('Lowest '+metric,f"{best[metric]:,.2f}"+suffix,best['Model']),('Baseline',f"{baseline[metric]:,.2f}"+suffix,baseline['Model']),('Relative error reduction',f'{reduction:.2f}%' if reduction is not None else 'Unavailable','Derived within selected experiment')])
        if metric=='WAPE (%)':st.caption(f"Error reduction: {baseline[metric]-best[metric]:.2f} percentage points. Relative reduction uses the baseline denominator; neither measures cost savings.")
    else:st.caption('This supporting view has its own population. Selected-experiment KPIs are omitted; its metric is the stated WAPE.')
    if view=='Selected experiment':
        st.header(titles[setting]);st.caption(e['scope'])
        st.caption({'rolling':'Weekly origins; earlier observed outcomes update lag inputs.','annual':'One end-2015 origin; no weekly actual-demand refresh.','m5':'Separate retail sales holdout; earlier observed sales update inputs.','recursive':'One origin; predicted outcomes feed later inputs; three eligible warehouses.'}[setting])
        if setting in ('rolling','annual'):score_report(op,setting,metric,'performance_'+setting)
        else:plot(comparison_figure(e),'performance_'+setting);table(rows,e['reference'])
    elif view=='Earlier annual origins':annual_robustness(op,'performance_earlier')
    elif view=='Category backtests':category_report(d,'performance_category')
    else:
        a=d['advanced']['ablation'];st.caption(a['scope']);plot(advanced_figures(d['advanced'])['ablation'],'performance_ablation');table([{'Variant':v,'Mean annual WAPE (%)':x} for v,x in zip(a['variants'],a['wape'])],a['reference'])
    with st.expander('Exact selected-experiment information rule'):st.write(e['protocol']);st.caption(e['reference'])
    finding('Compare within one target, information set and matched cohort. The 2016 period was reused; earlier folds informed development. A low aggregate error can hide local misses, and short-horizon performance does not establish recursive reliability.')


def demand_outlook(d,op):
    ids=('rolling','annual','recursive');selected=st.selectbox('Forecast protocol',ids,format_func=lambda x:next(e['title'] for e in d['experiments'] if e['id']==x),key='ops_outlook_protocol')
    settings={'rolling':('1 week','51 total-demand weeks','2016-01-10–2016-12-25'),'annual':('52 weeks','52 total-demand weeks','2016-01-03–2016-12-25'),'recursive':('12 weeks','36 warehouse-weeks','End-2015 origin')}
    horizon,cohort,dates=settings[selected];metrics([('Forecast horizon',horizon,'Historical experiment'),('Evaluation cohort',cohort,'Experiment-specific population'),('Evaluation period',dates,'Not a live forecast')])
    experiment(d,selected,'outlook_'+selected)
    finding('Recursive XGBoost WAPE 59.39% and seasonal naive 70.62% use a separate three-warehouse cohort. They cannot be ranked against the 51-week rolling network result. Dated actual/predicted traces and interval arrays remain restricted.')
    with st.expander('Information available at each origin'):horizon_flow()
    st.header('Archived outlook · no current predictions')
    st.caption('Origin '+op['archive']['origin']+' · '+op['archive']['start']+' to '+op['archive']['end'])
    table([op['archive']],op['sources']['archive'])
    st.write('Saved 2017 quantities and thresholds are private. Sparse later observations do not establish complete projected-period accuracy.')


def planning_insights(d,op):
    a=d['advanced']['alerts'];out=alert_outcomes(a)
    metrics([('High-demand recall',f"{a['recall']:g}%",'24 captured of 24 high-demand cases'),('Alert precision',f"{a['precision']:.2f}%",'24 captured among 202 alerts'),('False alerts',str(out['false_alerts']),'2016 ·207 warehouse-weeks')])
    finding('Capturing every high-demand week required 202 alerts. The 178 false alarms limit automatic escalation; training-demand P90 is not verified physical capacity.')
    view=st.selectbox('Planning evidence',('Risk detection','Interval reliability','Scenario assumptions'),key='ops_planning_view')
    if view=='Risk detection':alerts(d,'planning_alerts')
    elif view=='Interval reliability':intervals(d,'planning_intervals')
    else:
        scenario=st.selectbox('Research scenario',[r['Scenario'] for r in op['scenario_assumptions']],key='ops_planning_scenario');chosen=next(r for r in op['scenario_assumptions'] if r['Scenario']==scenario)
        st.write(f"Hypothetical demand multiplier: {chosen['Demand multiplier']}×. Unitless underforecast weight: {chosen['Underforecast weight']}; overforecast weight: {chosen['Overforecast weight']}.")
        table(op['scenario_assumptions'],op['sources']['scenario'])
        st.caption('Saved forecasts remain fixed. These assumptions do not measure demand growth, currency, optimized staffing or realized savings.')
    with st.expander('Operational implications and monitoring priorities'):
        table([{'Review':'Local accuracy','Evidence':'Warehouse errors can differ from network errors.'},{'Review':'Uncertainty','Evidence':'Track coverage and width together; future coverage is not guaranteed.'},{'Review':'Alert quality','Evidence':'Match false alarms and missed peaks to observed incidents before escalation.'},{'Review':'Horizon','Evidence':'Evaluate the actual decision horizon before operational use.'}],'Main report §§5–7')
        st.write('The research supports review of staffing, capacity, inventory and replenishment scenarios. It does not establish realized improvements.')


def forecast_reliability(d,op):
    ci=d['advanced']['interval'];metrics([('Empirical coverage',f"{ci['observed']:.2f}%",'188 of 207 outcomes'),('Nominal target',f"{ci['target']:g}%",'Calibrated on 2015 errors'),('Lowest warehouse coverage',f"{min(ci['coverage']):.2f}%",'Warehouse A; not point accuracy')])
    finding('A and C fall below the 90% nominal interval target. Wide intervals can improve containment while reducing planning precision. Future calibration is unverified; alert precision remains 11.88%.')
    view=st.selectbox('Reliability evidence',('Prediction intervals','Category backtests','Feature sensitivity','Alert performance'),key='ops_reliability_view')
    if view=='Prediction intervals':intervals(d,'reliability_intervals')
    elif view=='Category backtests':category_report(d,'reliability_category')
    elif view=='Feature sensitivity':
        a=d['advanced']['ablation'];st.caption(a['scope']);plot(advanced_figures(d['advanced'])['ablation'],'reliability_ablation');table([{'Variant':v,'Mean annual WAPE (%)':x} for v,x in zip(a['variants'],a['wape'])],a['reference']);finding('Removing Lag-52 gives the largest mean degradation. Feature removal and SHAP association do not establish causality.')
    else:alerts(d,'reliability_alerts')
    with st.expander('Validation scope and failure cases'):
        table([{'Evidence':'Historical backtests','Interpretation':'Earlier folds informed development.'},{'Evidence':'Reused 2016 evaluation','Interpretation':'Retrospective, not an untouched final confirmation.'},{'Evidence':'M5 replication','Interpretation':'Separate retail sales, not physical warehouse shipments.'},{'Evidence':'Recursive horizon','Interpretation':'Feedback errors and a different cohort.'},{'Evidence':'Prospective validation','Interpretation':'Not performed; observed decision impacts are unavailable.'}],'Main report §§4–7')
def complete_data_foundation(d,op):
    facts=d['dataset'];m=d['methodology'];pop=m['population']
    metrics([('Original records',f'{facts["original_records"]:,}'),('Dated observations',f'{pop["dated_observations"]:,}'),('Core modeling rows',f'{facts["modeling_rows"]:,}')])
    left,right=st.columns(2)
    with left:
        st.header('From raw records to the modeling population')
        labels=['Original records','Usable dates','2012–2016 model rows'];values=[facts['original_records'],pop['dated_observations'],facts['modeling_rows']]
        fig=go.Figure(go.Bar(y=labels,x=values,orientation='h',marker_color=[MUTED,NAVY,TEAL],text=[f'{v:,}' for v in values],textposition='outside',cliponaxis=False))
        fig.update_layout(xaxis=dict(title='Records',range=[0,max(values)*1.45]),yaxis=dict(autorange='reversed'));plot(style(fig),'foundation_population')
        table([{'Population':a,'Records':b} for a,b in zip(labels,values)],m['references']['population'])
    with right:
        st.header('Raw-record quality checks · overlapping counts')
        checks=[q for q in m['preparation'] if q['counts']]
        fig=go.Figure(go.Bar(y=[q['check'] for q in checks],x=[q['counts'][0]['value'] for q in checks],orientation='h',marker_color=TEAL,
                            text=[f'{q["counts"][0]["value"]:,}' for q in checks],textposition='outside',cliponaxis=False))
        fig.update_layout(xaxis=dict(title='Raw records flagged · do not add',range=[0,170000]),yaxis=dict(autorange='reversed'));plot(style(fig),'foundation_quality')
        table([{'Check':q['check'],'Population counts':'; '.join(f'{c["value"]:,} {c["population"]}' for c in q['counts']),'Decision':q['decision']} for q in m['preparation']],m['references']['population'])
    finding('Missing-date exclusions and the complete-year filter define different populations. Repeated records, zeros and signed quantities were retained. The raw 10,469 negative rows and the dated 5,899 negative rows must not be treated as one population. Quality counts overlap and are not sequential row losses.')
    st.header('Original field definitions')
    table([{'Field':'Product_Code','Definition':'Source product identifier; not a physical shipment identifier.'},{'Field':'Warehouse','Definition':'Warehouse group used in the original demand study.'},{'Field':'Product_Category','Definition':'Product category for grouped forecasting.'},{'Field':'Date','Definition':'Recorded order date; unusable dates excluded from time-series preparation.'},{'Field':'Order_Demand','Definition':'Recorded order quantity, including signed values; shipment proxy, not verified outbound volume.'}], 'Main report §3; weekly notebook cells[14], [19–20]')
    st.header('Dataset inventory and analytical roles')
    table([{'Dataset':name,'Role':role,'Scope':detail} for name,role,detail in m['dataset_roles']],m['references']['dataset_roles'])
    st.header('Weekly aggregation, features and chronology')
    html('<div class="ops-flow">'+card('Aggregate','Use recorded signed demand to build overall, warehouse-week and category-week series.')+card('Engineer past-only inputs','Shift demand before rolling statistics; use lag history, variability, calendar variables and group indicators where relevant.')+card('Separate information in time','Train before each forecast origin. Rolling tests may update with earlier actuals; recursive tests feed back predictions.')+'</div>')
    table([{'Feature group':x,'Role':y} for x,y in m['features']],m['references']['features'])
    st.header('CFS Area Record Coverage · integration status')
    st.warning(op['cfs']['restriction'])
    st.write(op['cfs']['metric'])
    st.write('The original Data Foundation analytical module is preserved. No CFS heatmap is reconstructed from notebook prose or assigned an assumed publication status. The approved asset and its exact integrity/publication requirements are needed to activate this section.')


def data_foundation(d,op):
    facts=d['dataset'];metrics([('Original records',f"{facts['original_records']:,}",'Source population'),('Dated observations',f"{d['methodology']['population']['dated_observations']:,}",'After usable-date filtering'),('Modeling rows',f"{facts['modeling_rows']:,}",'Complete years 2012–2016')])
    st.header('Research data lineage')
    method_flow([('Original order records','Historical signed order demand; no verified shipments.'),('Date and quality review','Dates, signed quantities and overlapping checks.'),('Weekly signed-demand aggregation','Warehouse/category series with chronological boundaries.'),('Origin-available modeling inputs','Past-only lags, rolling features and calendar terms.'),('Reviewed research summaries','Separate evaluation cohorts and failure cases.'),('Public reporting dashboard','Frozen authored summaries; no private raw data.')], 'Research data lineage · authored process, not live execution')
    finding('Quality counts overlap. Repeated rows, zero quantities and signed demand were retained; missing-date and complete-year exclusions describe separate populations. No raw records are public.')
    details=st.selectbox('Data foundation view',('Dataset summary','Complete data and methodology'),key='ops_foundation_view')
    if details=='Dataset summary':
        table([{'Field':x,'Prepared role':y} for x,y in [('Product_Code','Categorical product ID'),('Warehouse','A/C/J/S group'),('Product_Category','Category group'),('Date','Parsed weekly chronology'),('Order_Demand','Signed numeric target; shipment proxy')]],d['methodology']['references']['population'],'Data dictionary')
        table([{'Dataset':a,'Role':b,'Scope':c} for a,b,c in d['methodology']['dataset_roles']],d['methodology']['references']['dataset_roles'],'Dataset roles')
        st.caption('CFS Area coverage is independently governed. No CFS payload or approval is loaded by these public study summaries.')
    else:complete_data_foundation(d,op)


def render_warehouse_report(route):
    if route not in ROUTES:raise ValueError('Unknown public research route')
    d,op,manifest=load_operations_reporting()
    header(LABELS[route],OBJECTIVES[route]);boundary()
    renderers={'Historical Demand':demand_trends,'Warehouse Analytics':warehouse_explorer,'Model Comparison':model_performance,'Future Forecasting':demand_outlook,'Operational Insights':planning_insights,'Model Validation':forecast_reliability,'Data Foundation':data_foundation}
    renderers[route](d,op)
    with st.expander('Research methods, sources and unavailable evidence'):
        st.write(op['sources']['metrics'])
        st.write('Historical Product Demand: Felix Zhao / Kaggle. M5 is an independent retail experiment. Compare errors only within a matched target, origin and cohort; no prospective business improvements were measured.')
        for item in op['restrictions'][route]:st.caption('Restricted or unavailable: '+item)
        st.caption('No raw-data, dated-forecast, residual or private-output downloads are provided.')
    st.button('Back to Capstone Overview',on_click=navigate,args=('Executive Overview',),key='ops_back_'+route)
