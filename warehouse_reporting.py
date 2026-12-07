"""Public Warehouse Operations research reports. No private analysis loaders or CSV reads."""
import hashlib
import json
from pathlib import Path
from html import escape

import plotly.graph_objects as go
import streamlit as st
from capstone_summary import (CSS, html, card, comparison_figure, advanced_figures,
    advanced_table, load_reporting, alert_outcomes)
from navigation import LABELS, navigate

ASSETS=Path(__file__).resolve().parent/'public_reporting'
ROUTES=('Historical Demand','Warehouse Analytics','Model Comparison','Future Forecasting',
        'Operational Insights','Model Validation','Data Foundation')
TEAL,NAVY,MUTED='#087f8c','#182e4c','#8498ae'
OBJECTIVES={
 'Historical Demand':'Understand the seasonal structure and relative variability of recorded product order demand, and the limits of the historical evidence.',
 'Warehouse Analytics':'Compare the four warehouses on matched model errors and demand variability without confusing local errors with a network aggregate.',
 'Model Comparison':'Evaluate forecasting methods within matched origins, target populations and horizons; inspect earlier-year robustness and separate retail replication.',
 'Future Forecasting':'Understand what rolling, annual and recursive forecasts know at their origins, and what the archived outlook can support.',
 'Operational Insights':'Translate forecast errors, uncertainty and alert behavior into cautious staffing, capacity and replenishment review.',
 'Model Validation':'Assess historical robustness, interval reliability, feature sensitivity and alert usefulness before considering prospective use.',
 'Data Foundation':'Trace source records, quality decisions, weekly aggregation and past-only features into the original Capstone evidence.'}
STYLE='<style>\n.ops-table-scroll{overflow-x:auto;margin:12px 0;}.ops-table{width:100%;border-collapse:collapse;font-size:12px;line-height:1.6;background:#fff;font-variant-numeric:tabular-nums;}.ops-table th{background:#edf3f8;color:#354a63;text-align:left;}.ops-table th,.ops-table td{padding:10px 12px;border-bottom:1px solid #dce5ee;vertical-align:top;}.ops-table td{overflow-wrap:normal;}\n.ops-context{background:#182e4c;color:#e3edf6;border-top:3px solid #087f8c;border-radius:9px;padding:18px 22px;margin:8px 0 22px;line-height:1.65;font-size:14px;}\n.ops-context strong{color:#9ce2dc;}.ops-findings{border-left:3px solid #087f8c;background:#edf5f6;padding:13px 17px;margin:12px 0;font-size:14px;line-height:1.65;color:#354a63;}\n.ops-flow{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:15px 0;}.ops-flow article{background:white;border:1px solid #dce5ee;border-top:3px solid #087f8c;border-radius:8px;padding:16px;min-width:0;}.ops-flow h3{font-size:16px!important;}.ops-flow p{font-size:13px;line-height:1.65;color:#526278;}\n.st-key-ops_report [data-testid="stMetric"]{background:white;border:1px solid #dce5ee;border-radius:8px;padding:13px;}\n@media(max-width:600px){.ops-flow{grid-template-columns:1fr;}}\n</style>'


def load_operations_reporting():
    d,manifest=load_reporting()
    pin=next(x for x in manifest['assets'] if x['path']=='warehouse_operations.json')
    if pin.get('publication_status')!='cleared_authored_summary':
        raise ValueError('Warehouse summary publication status is not cleared.')
    content=(ASSETS/'warehouse_operations.json').read_bytes()
    if hashlib.sha256(content).hexdigest()!=pin['sha256']:
        raise ValueError('Warehouse reporting asset integrity mismatch.')
    op=json.loads(content)
    if op.get('schema_version')!=1 or op.get('publication_status')!='cleared_authored_summary':
        raise ValueError('Unsupported or uncleared Warehouse Operations report.')
    return d,op,manifest


def metrics(items):
    cols=st.columns(len(items))
    for col,(name,value) in zip(cols,items):
        with col:st.metric(name,value)


def finding(text):
    html('<div class="ops-findings">'+escape(text)+'</div>')


def table(rows,source):
    def value(key,v):
        if isinstance(v,int): return str(v) if key=='Year' else f'{v:,}'
        if isinstance(v,float):
            if 'CV' in key: return f'{v:.6f}'
            if 'WAPE' in key or key in ('MAE','RMSE'): return f'{v:,.2f}'
        return str(v)
    columns=list(dict.fromkeys(key for row in rows for key in row))
    if columns:
        html('<div class="ops-table-scroll"><table class="ops-table"><thead><tr>'+''.join(
            f'<th scope="col">{escape(k)}</th>' for k in columns)+'</tr></thead><tbody>'+''.join(
            '<tr>'+''.join((f'<td class="numeric">{escape(value(k,row.get(k,"")))}</td>' if isinstance(row.get(k), (int,float)) else f'<td>{escape(value(k,row.get(k,"")))}</td>') for k in columns)+'</tr>' for row in rows)+'</tbody></table></div>')
    else: st.caption('No selected reporting rows.')
    st.caption('Source: '+source)


def plot(fig,key):
    st.plotly_chart(fig,width='stretch',key='ops_'+key,
                    config={'displayModeBar':False,'responsive':True})


def style(fig,height=320):
    fig.update_layout(height=height,paper_bgcolor='white',plot_bgcolor='white',
        font=dict(color=NAVY,size=11),margin=dict(l=5,r=55,t=50,b=55),
        xaxis=dict(gridcolor='#edf1f6',zeroline=False),yaxis=dict(automargin=True),
        legend=dict(orientation='h',y=1.05,yanchor='bottom',font=dict(size=10)))
    return fig


def cv_figure(op,selected):
    v=op['volatility']; values=[v['cv'][v['warehouses'].index(w)] for w in selected]
    fig=go.Figure(go.Bar(x=values,y=['Warehouse '+w for w in selected],orientation='h',
        text=[f'{v:.6f}' for v in values],textposition='outside',cliponaxis=False,marker_color=TEAL,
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
    st.subheader('Category forecasting across years')
    st.caption(d['category']['scope'])
    plot(category_figure(d),key)
    table([{'Year':y,'Seasonal Naive WAPE (%)':sn,'XGBoost WAPE (%)':x} for y,sn,x in zip(d['category']['years'],d['category']['Seasonal Naive'],d['category']['XGBoost'])],d['category']['reference'])
    finding('XGBoost improves on seasonal naive in 2014 and 2016 but is worse in 2015. Historical folds informed development; these are retrospective comparisons, not untouched future validation.')


def experiment(d,id,key):
    e=next(x for x in d['experiments'] if x['id']==id)
    st.subheader(e['title']);st.caption(e['scope']);plot(comparison_figure(e),key)
    table([{'Model':m,'WAPE (%)':v} for m,v in zip(e['models'],e['wape'])],e['reference'])
    st.write(e['protocol'])


def score_report(op,id,metric,key):
    rows=op['metric_tables'][id]
    st.caption(op['sources'][id])
    values=[x[metric] for x in rows]
    fig=go.Figure(go.Bar(x=values,y=[x['Model'] for x in rows],orientation='h',
        text=[f'{v:,.2f}'+('%' if metric=='WAPE (%)' else '') for v in values],textposition='outside',cliponaxis=False,
        marker_color=[TEAL if v==min(values) else MUTED for v in values]))
    fig.update_layout(xaxis=dict(title=metric,range=[0,max(values)*1.45]),yaxis=dict(autorange='reversed'))
    plot(style(fig,max(290,40*len(rows)+90)),key)
    table(rows,op['sources'][id])


def annual_robustness(op,key):
    st.subheader('Earlier annual origins · development evidence')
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
    st.subheader('Empirical prediction-interval reliability')
    st.caption(ci['scope']);plot(advanced_figures(a)['interval'],key)
    table([{'Warehouse':w,'Warehouse-weeks':n,'Coverage (%)':v} for w,n,v in zip(ci['warehouses'],ci['warehouse_observations'],ci['coverage'])]+[{'Warehouse':'Overall','Warehouse-weeks':ci['observations'],'Coverage (%)':ci['observed']}],ci['reference'])
    finding('188 / 207 outcomes fall inside the empirical intervals, giving 90.82% coverage against a 90% target. A and C fall below target. Coverage measures containment, not point accuracy; wider intervals may be less precise for planning.')
    st.write('Ranges were calibrated on 2015 errors and assessed retrospectively in 2016. Future coverage is not guaranteed. The separate narrower quantile-calibrated method achieved 83.09% coverage; it is not blended with the empirical score (Main report §5.3; weekly cell[825]).')


def alerts(d,key):
    a=d['advanced'];e=a['alerts'];out=alert_outcomes(e)
    st.subheader('High-demand alerts · sensitivity versus selectivity')
    st.caption(e['scope']);plot(advanced_figures(a)['alerts'],key)
    table([{'Outcome':k.replace('_',' '),'Warehouse-weeks':v} for k,v in out.items()],e['reference']+'; false alerts / non-alerts are arithmetic from published counts.')
    finding('Recall is 100%, yet precision is 11.88%: 24 actual high-demand warehouse-weeks were captured among 202 alerts. The 178 false alarms make automatic operational escalation unreliable.')
    st.write('The threshold is the warehouse-specific P90 of historical training demand, not verified physical capacity. Treat it as a review signal that needs prospective calibration, incident data and an explicit missed-peak / false-alert trade-off.')


def horizon_flow():
    html('<div class="ops-flow">'+card('Rolling one week','Observed history → next-week prediction → update with the next observed outcome.')+card('Fixed-origin annual','History at end of 2015 → issue the full-year forecast → no weekly actual-demand refresh.')+card('Recursive multi-week','History at one origin → predict → feed predictions into later lags → repeat.')+'</div>')


def demand_trends(d,op):
    s=op['seasonality'];v=op['volatility']
    metrics([('Main study','2012–2016'),('STL seasonal strength',str(s['stl_strength'])),('Lag-52 correlation',str(s['lag52_autocorrelation']))])
    st.subheader('Relative weekly-demand variability')
    selected=st.multiselect('Warehouses in the EDA comparison',v['warehouses'],default=v['warehouses'],key='ops_trend_warehouses')
    st.caption(v['population'])
    if selected:plot(cv_figure(op,selected),'history_cv')
    else:st.caption('Select a warehouse to display the saved CV summary.')
    table([{'Warehouse':w,'Weekly-demand CV':cv} for w,cv in zip(v['warehouses'],v['cv']) if w in selected],v['reference'])
    finding('C has the highest saved relative weekly variability and J the lowest. CV describes dispersion relative to the mean, not a demand-volume ranking or an explanation of forecast errors.')
    st.subheader('Annual seasonality and demand spikes')
    st.write('The saved robust STL diagnostic finds annual seasonal structure. Its strength of 0.602 and Lag-52 autocorrelation of 0.523316 describe the 208-week pre-2016 training series. They do not establish forecast accuracy or a causal seasonal effect.')
    st.caption(s['population']+' Source: '+s['reference'])
    html('<div class="ops-flow">'+card('Weekly observations','The original study aggregates signed order quantities by week and examines spikes without inventing missing observations.')+card('Monthly patterns','Monthly plots and seasonal decomposition distinguish recurring structure from unusual movements. The original numeric traces remain restricted.')+card('Planning implication','Review seasonal baselines alongside local volatility; exceptional peaks can be harder than average-demand weeks.')+'</div>')
    table([{'Evidence':'Weekly and monthly historical curves','Status':'Saved original outputs exist; exact dated demand traces are not cleared in this reporting package.'},{'Evidence':'Seasonality / relative variability','Status':'Verified scalar and CV summaries displayed above.'},{'Evidence':'Order demand','Status':'Proxy for shipments; confirmed outbound volumes are not observed.'}], 'Main report §§3–5; weekly cells[88–90], [270–278], [610–613]')


def warehouse_explorer(d,op):
    w=d['advanced']['warehouse'];selected=st.multiselect('Warehouses',w['warehouses'],default=w['warehouses'],key='ops_explorer_warehouses')
    metrics([('Warehouses',str(len(selected))),('Evaluated warehouse-weeks',str(sum(n for x,n in zip(w['warehouses'],w['observations']) if x in selected))),('Network XGBoost WAPE','12.48%')])
    st.caption('The network reference uses 51 matched total-demand weeks. Warehouse rows below use their own 2016 populations; these scores are not averages of one another.')
    left,right=st.columns(2)
    with left:
        st.subheader('Warehouse-specific model errors');st.caption(w['scope'])
        include=st.checkbox('Include naive benchmark',value=True,key='ops_explorer_naive')
        if selected:plot(advanced_figures(d['advanced'],selected,include)['warehouse'],'explorer_wape')
        table([{'Warehouse':x,'Weeks':n,**{k+' WAPE (%)':w[k][i] for k in ('Naive','Random Forest','XGBoost')}} for i,(x,n) in enumerate(zip(w['warehouses'],w['observations'])) if x in selected],w['reference'])
    with right:
        st.subheader('Demand variability · separate EDA population');st.caption(op['volatility']['population'])
        if selected:plot(cv_figure(op,selected),'explorer_cv')
        table([{'Warehouse':x,'CV':v} for x,v in zip(op['volatility']['warehouses'],op['volatility']['cv']) if x in selected],op['volatility']['reference'])
    finding('Random Forest is lower at A and J; XGBoost is lower at C and S. Aggregation can offset signed forecast errors, so a good network WAPE does not guarantee useful local accuracy. The CV population differs from the model test cohort; no causal link is inferred.')


def model_performance(d,op):
    metrics([('Rolling XGBoost WAPE','12.48%'),('Annual TimesFM WAPE','12.35%'),('M5 XGBoost WAPE','4.57%')])
    metric=st.selectbox('Error metric for rolling and annual comparisons',['WAPE (%)','MAE','RMSE'],key='ops_performance_metric')
    left,right=st.columns(2)
    with left:
        st.subheader('Rolling one-week-ahead · matched total demand');score_report(op,'rolling',metric,'performance_rolling')
    with right:
        st.subheader('Fixed-origin annual · separate 52-week test');score_report(op,'annual',metric,'performance_annual')
    st.caption(op['score_precision_note'])
    left,right=st.columns(2)
    with left:category_report(d,'performance_category')
    with right:annual_robustness(op,'performance_earlier')
    experiment(d,'m5','performance_m5')
    finding('Compare methods within each experiment. Different forecast origins, information sets, targets and cohorts preclude a universal leaderboard. Additional annual Prophet/N-BEATS/N-HiTS results do not imply equivalent validation across all tasks.')


def demand_outlook(d,op):
    metrics([('Rolling matched weeks','51'),('Annual forecast weeks','52'),('Recursive warehouse-weeks','36')])
    horizon_flow()
    for id in ('rolling','annual','recursive'):
        experiment(d,id,'outlook_'+id)
    finding('The 12-week recursive XGBoost score of 59.39% and seasonal-naive score of 70.62% belong to a restricted three-warehouse cohort. They cannot be ranked directly against 12.48% on the rolling matched network task.')
    st.subheader('Archived projections · not a current forecast')
    table([{'Origin':op['archive']['origin'],'Forecast start':op['archive']['start'],'Forecast end':op['archive']['end'],'Weeks':op['archive']['horizon_weeks'],'Status':op['archive']['status']}],op['sources']['archive'])
    st.write('Archived forecasts are retained in the private workspace. Their dated quantities and historical demand thresholds are not cleared for this reporting package. Sparse later observations do not establish complete projected-period accuracy. No current demand prediction or new model run is implied.')


def planning_insights(d,op):
    metrics([('Actual high-demand warehouse-weeks','24 / 207'),('Alerts','202'),('Recall','100%'),('Precision','11.88%')])
    left,right=st.columns(2)
    with left:alerts(d,'planning_alerts')
    with right:intervals(d,'planning_intervals')
    st.subheader('Hypothetical demand-growth assumptions')
    scenario=st.selectbox('Research scenario',[r['Scenario'] for r in op['scenario_assumptions']],key='ops_planning_scenario')
    chosen=next(x for x in op['scenario_assumptions'] if x['Scenario']==scenario)
    html('<div class="ops-flow">'+card('Assumed demand',str(chosen['Demand multiplier'])+' × historical demand; a hypothetical multiplier, not an observed increase.')+card('Forecast plan','Original saved forecasts remain fixed; the scenario probes sensitivity rather than optimizing a new plan.')+card('Illustrative loss weights','Underforecast weight '+str(chosen['Underforecast weight'])+'; overforecast weight '+str(chosen['Overforecast weight'])+'. These are unitless assumptions, not currency.')+'</div>')
    table(op['scenario_assumptions'],op['sources']['scenario'])
    finding('Use local error and coverage reviews to prioritize staffing, capacity, inventory and replenishment discussions. Neither these assumptions nor the retrospective errors establish realized savings, optimized staffing or measured operational improvements.')
    st.subheader('Monitoring priorities')
    table([{'Review':'Local accuracy','Evidence':'Warehouse WAPE differs substantially; inspect errors by warehouse rather than relying on the network score.'},{'Review':'Uncertainty','Evidence':'Track coverage and interval width together; recalibrate if demand changes.'},{'Review':'Alert quality','Evidence':'Review false alarms and missed peaks against observed service incidents before automatic escalation.'},{'Review':'Horizon','Evidence':'Reassess recursive performance at the decision horizon; short-horizon skill does not transfer automatically.'}], 'Main report §§5–7; existing warehouse, interval, alert and recursive result references')


def forecast_reliability(d,op):
    metrics([('Empirical coverage','90.82%'),('Nominal target','90%'),('Alert precision','11.88%'),('Recursive XGBoost WAPE','59.39%')])
    left,right=st.columns(2)
    with left:category_report(d,'reliability_category')
    with right:intervals(d,'reliability_intervals')
    left,right=st.columns(2)
    with left:
        st.subheader('Feature-removal sensitivity');e=d['advanced']['ablation'];st.caption(e['scope'])
        plot(advanced_figures(d['advanced'])['ablation'],'reliability_ablation')
        table([{'Variant':v,'Mean annual WAPE (%)':x} for v,x in zip(e['variants'],e['wape'])],e['reference'])
        finding('Lag-52 removal produces the largest mean degradation. Attribution and ablation describe prediction behavior, not causal effects.')
    with right:alerts(d,'reliability_alerts')
    st.subheader('What these validation results establish')
    table([{'Evidence':'Historical chronological backtests','Interpretation':'Descriptive robustness across periods; earlier folds informed model development.'},{'Evidence':'Reused 2016 evaluation','Interpretation':'Retrospective assessment of several analyses, not an untouched final confirmation.'},{'Evidence':'M5 external replication','Interpretation':'Independent retail population; not independent validation of physical warehouse shipments.'},{'Evidence':'Long recursive horizon','Interpretation':'Prediction feedback can accumulate errors; the restricted cohort differs from rolling network evaluation.'},{'Evidence':'Prospective deployment validation','Interpretation':'Not performed; requires new verified outcomes and decision-impact measurements.'}], 'Main report §§4.3–4.4, §§5–7')
    finding('Average WAPE can conceal peak errors and local failures because aggregate errors can offset. Prediction intervals, unusual-demand review and alert precision are complementary evidence, not proof of future performance.')


def data_foundation(d,op):
    facts=d['dataset'];m=d['methodology'];pop=m['population']
    metrics([('Original records',f'{facts["original_records"]:,}'),('Dated observations',f'{pop["dated_observations"]:,}'),('Core modeling rows',f'{facts["modeling_rows"]:,}')])
    left,right=st.columns(2)
    with left:
        st.subheader('From raw records to the modeling population')
        labels=['Original records','Usable dates','2012–2016 model rows'];values=[facts['original_records'],pop['dated_observations'],facts['modeling_rows']]
        fig=go.Figure(go.Bar(y=labels,x=values,orientation='h',marker_color=[MUTED,NAVY,TEAL],text=[f'{v:,}' for v in values],textposition='outside',cliponaxis=False))
        fig.update_layout(xaxis=dict(title='Records',range=[0,max(values)*1.45]),yaxis=dict(autorange='reversed'));plot(style(fig),'foundation_population')
        table([{'Population':a,'Records':b} for a,b in zip(labels,values)],m['references']['population'])
    with right:
        st.subheader('Raw-record quality checks · overlapping counts')
        checks=[q for q in m['preparation'] if q['counts']]
        fig=go.Figure(go.Bar(y=[q['check'] for q in checks],x=[q['counts'][0]['value'] for q in checks],orientation='h',marker_color=TEAL,
                            text=[f'{q["counts"][0]["value"]:,}' for q in checks],textposition='outside',cliponaxis=False))
        fig.update_layout(xaxis=dict(title='Raw records flagged · do not add',range=[0,170000]),yaxis=dict(autorange='reversed'));plot(style(fig),'foundation_quality')
        table([{'Check':q['check'],'Population counts':'; '.join(f'{c["value"]:,} {c["population"]}' for c in q['counts']),'Decision':q['decision']} for q in m['preparation']],m['references']['population'])
    finding('Missing-date exclusions and the complete-year filter define different populations. Repeated records, zeros and signed quantities were retained. The raw 10,469 negative rows and the dated 5,899 negative rows must not be treated as one population. Quality counts overlap and are not sequential row losses.')
    st.subheader('Original field definitions')
    table([{'Field':'Product_Code','Definition':'Source product identifier; not a physical shipment identifier.'},{'Field':'Warehouse','Definition':'Warehouse group used in the original demand study.'},{'Field':'Product_Category','Definition':'Product category for grouped forecasting.'},{'Field':'Date','Definition':'Recorded order date; unusable dates excluded from time-series preparation.'},{'Field':'Order_Demand','Definition':'Recorded order quantity, including signed values; shipment proxy, not verified outbound volume.'}], 'Main report §3; weekly notebook cells[14], [19–20]')
    st.subheader('Dataset inventory and analytical roles')
    table([{'Dataset':name,'Role':role,'Scope':detail} for name,role,detail in m['dataset_roles']],m['references']['dataset_roles'])
    st.subheader('Weekly aggregation, features and chronology')
    html('<div class="ops-flow">'+card('Aggregate','Use recorded signed demand to build overall, warehouse-week and category-week series.')+card('Engineer past-only inputs','Shift demand before rolling statistics; use lag history, variability, calendar variables and group indicators where relevant.')+card('Separate information in time','Train before each forecast origin. Rolling tests may update with earlier actuals; recursive tests feed back predictions.')+'</div>')
    table([{'Feature group':x,'Role':y} for x,y in m['features']],m['references']['features'])
    st.subheader('CFS Area Record Coverage · integration status')
    st.warning(op['cfs']['restriction'])
    st.write(op['cfs']['metric'])
    st.write('The original Data Foundation analytical module is preserved. No CFS heatmap is reconstructed from notebook prose or assigned an assumed publication status. The approved asset and its exact integrity/publication requirements are needed to activate this section.')


def render_warehouse_report(route):
    if route not in ROUTES:raise ValueError('Unknown Warehouse Operations reporting route.')
    d,op,manifest=load_operations_reporting()
    html(CSS);html(STYLE)
    with st.container(key='ops_report'):
        st.caption('WAREHOUSE IQ / ORIGINAL WAREHOUSE OPERATIONS / RUTGERS MITA CAPSTONE')
        st.title(LABELS[route]);st.write(OBJECTIVES[route])
        st.button('Back to Capstone Summary',on_click=navigate,args=('Executive Overview',),key='ops_back_'+route)
        html('<div class="ops-context"><strong>Study boundary.</strong> Historical product order demand is a proxy for shipments. These are saved retrospective research summaries; they are not confirmed physical shipment outcomes or live operational forecasts.</div>')
        with st.expander('Research context, metric definitions and evaluation boundaries'):
            st.write(op['sources']['metrics'])
            st.write('Compare scores only within matching targets, horizons, origins and observations. The 2016 period was reused; historical folds informed development. M5 is a separate retail experiment. No models were retrained for this page.')
        renderers={'Historical Demand':demand_trends,'Warehouse Analytics':warehouse_explorer,'Model Comparison':model_performance,
                   'Future Forecasting':demand_outlook,'Operational Insights':planning_insights,'Model Validation':forecast_reliability,'Data Foundation':data_foundation}
        renderers[route](d,op)
        with st.expander('Source attribution, provenance and unavailable exhibits'):
            st.write('Primary source: Felix Zhao, Historical Product Demand (Kaggle). Research: Main Capstone report, academic presentation and hashed available weekly notebook. M5 credits: University of Nicosia / Makridakis Open Forecasting Center, Walmart and M5 organizers. Source links identify provenance and do not expand raw-data redistribution rights.')
            st.markdown('[Historical Product Demand](https://www.kaggle.com/datasets/felixzhao/productdemandforecasting) · [M5 Forecasting – Accuracy](https://www.kaggle.com/competitions/m5-forecasting-accuracy)')
            for item in op['restrictions'][route]:st.write('Unavailable: '+item+'. The exact source-derived output is not part of the cleared reporting package.')
            st.write('Original data, analytical modules and private controls are retained. The public reporting layer offers no raw-data or derived-array downloads. Scenarios do not prove business savings; prospective validation remains necessary.')
        st.caption('Original Capstone research · Authored summary reporting · Source-specific restrictions retained')
