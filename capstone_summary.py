"""Public authored research reporting. Never imports analytical data loaders."""
from html import escape
from pathlib import Path

import plotly.graph_objects as go
import streamlit as st

ASSETS = Path(__file__).resolve().parent / 'public_reporting'
TEAL, NAVY, MUTED = '#087f8c', '#182e4c', '#8498ae'


def load_reporting():
    from public_assets import load_public
    return load_public("capstone_summary.json", ASSETS)


from research_ui import CSS, figure



def html(text):
    st.markdown(text, unsafe_allow_html=True)


def section(number, title):
    anchor='cap-'+''.join(c.lower() if c.isalnum() else '-' for c in title).strip('-')
    html(f'<div class="cap-section" id="{anchor}"><span>{number:02}</span><h2>{escape(title)}</h2></div>')


def card(title, text):
    return f'<article class="cap-card"><h3>{escape(title)}</h3><p>{escape(text)}</p></article>'


def table(headers, rows):
    html('<table class="cap-table"><thead><tr>'+''.join(f'<th scope="col">{escape(h)}</th>' for h in headers)+
         '</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{escape(str(v))}</td>' for v in row)+'</tr>' for row in rows)+'</tbody></table>')


def comparison_figure(experiment):
    values = experiment['wape']
    fig = go.Figure(go.Bar(x=values, y=experiment['models'], orientation='h',
        text=[f'{v:.2f}%' for v in values], textposition='outside', cliponaxis=False,
        marker_color=[TEAL if v == min(values) else MUTED for v in values],
        hovertemplate='%{y}<br>WAPE: %{x:.2f}%<extra></extra>'))
    fig.update_layout(height=245, margin=dict(l=0,r=52,t=15,b=40), paper_bgcolor='white',plot_bgcolor='white',
        font=dict(family='Arial, sans-serif',color=NAVY,size=12), showlegend=False,
        xaxis=dict(title='WAPE (%) · lower is better',range=[0,max(values)*1.26],gridcolor='#edf1f6',zeroline=False),
        yaxis=dict(autorange='reversed',automargin=True),bargap=.4)
    return fig


def render_comparison(e):
    with st.container(border=True):
        st.subheader(e['title'])
        st.caption(e['scope'])
        st.plotly_chart(comparison_figure(e), width='stretch', key='cap_chart_'+e['id'],
                        config={'displayModeBar':False,'responsive':True})
        st.write(e['protocol'])
        table(['Model','WAPE (%)'],zip(e['models'],[f'{v:.2f}%' for v in e['wape']]))
        st.caption('Source: '+e['reference'])



def methodology_label(title):
    html(f'<div class="cap-method-label">{escape(title)}</div>')


def render_dataset_methodology(d):
    m = d['methodology']
    html('<div class="cap-profile"><h3>Historical Product Demand</h3>'
         '<p>Source: Felix Zhao · Kaggle, Forecasts for Product Demand. Each source row records a product order quantity, date, warehouse and category. Repeated rows can represent separate order lines; these are not verified physical shipments.</p>'
         '<div class="cap-fields" aria-label="Available source fields">'+
         ''.join(f'<code>{escape(field)}</code>' for field in m['fields'])+'</div></div>')
    methodology_label('FROM SOURCE RECORDS TO THE MODELING POPULATION')
    stages = [
        ('Original population', d['dataset']['original_records'], 'Raw product-order records, including incomplete boundary years.'),
        ('Usable dates', m['population']['dated_observations'], f"After excluding {m['population']['missing_dates']:,} records without usable dates."),
        ('Core modeling window', d['dataset']['modeling_rows'], 'Restrict dated observations to complete years 2012–2016; incomplete 2011 and 2017 are outside this window.'),
    ]
    html('<div class="cap-population" aria-label="Sequential dataset preparation">'+
         ''.join(f'<article class="cap-card"><small>STEP {i:02}</small><h4>{escape(title)}</h4><b>{value:,}</b><p>{escape(detail)}</p></article>'
                 for i,(title,value,detail) in enumerate(stages,1))+'</div>')
    st.caption('Source: Main report §3; academic presentation slides 4–5. Population-specific references are included in the preparation details.')
    with st.expander('Data preparation · decisions and population definitions', expanded=False):
        html('<div class="cap-note">Counts below refer to explicitly labeled populations. The quality checks overlap; their counts must not be added or subtracted as a cleaning funnel.</div>')
        rows=[]
        for item in m['preparation']:
            population='<br>'.join(f"{c['value']:,} · {escape(c['population'])}" for c in item['counts']) or 'Series / protocol step'
            rows.append('<tr><th scope="row">'+escape(item['check'])+'</th><td data-label="Count and population">'+population+'</td><td data-label="Treatment and source">'+escape(item['decision'])+'<small>'+escape(item['reference'])+'</small></td></tr>')
        html('<div class="cap-prep-wrap"><table class="cap-prep-table"><caption>Preparation decisions in the original Capstone</caption><thead><tr><th scope="col">Check</th><th scope="col">Count and population</th><th scope="col">Treatment and source</th></tr></thead><tbody>'+''.join(rows)+'</tbody></table></div>')
        st.write('The original study retains signed demand and repeated records. Later nonnegative gross-demand variants answer a different question and are not substituted for the original study target here.')
    with st.expander('Dataset roles · primary study, replication and later extension', expanded=False):
        html('<div class="cap-dataset-roles">'+''.join(
            f'<article class="cap-card"><small>{escape(role)}</small><h3>{escape(name)}</h3><p>{escape(detail)}</p></article>'
            for name,role,detail in m['dataset_roles'])+'</div>')
        st.write('These datasets have independent analytical roles. They were not all joined into one training table. Retail sales, warehouse order demand and physical shipments are distinct targets.')
        st.caption('Source: '+m['references']['dataset_roles'])


def render_research_methodology(m):
    html('<ol class="cap-workflow-v2" aria-label="Capstone research workflow">'+''.join(
        f'<li><span class="cap-stage-no">{i:02} →</span><strong>{escape(title)}</strong><p>{escape(detail)}</p></li>'
        for i,(title,detail) in enumerate(m['workflow'],1))+'</ol>')
    st.caption('Source: '+m['references']['workflow'])
    with st.expander('Feature engineering · using information available at the forecast origin', expanded=False):
        html('<div class="cap-features">'+''.join(card(*f) for f in m['features'])+'</div>')
        st.write('Demand features are shifted before rolling calculations: for a target week, the rolling window ends in an earlier week. Calendar values describe the target date without using its demand. In rolling one-week tests, earlier test observations may update later inputs; recursive forecasts instead feed back predictions. Feature sets differ by model and experiment; every model did not use every feature.')
        st.caption('Source: '+m['references']['features'])
    methodology_label('HOW THE EXPERIMENTS DIFFER')
    html('<div class="cap-protocols">'+''.join(
        f'<article class="cap-card"><h3>{escape(title)}</h3><small>{escape(rule)}</small><p>{escape(detail)}</p></article>'
        for title,rule,detail in m['protocols'])+'</div>')
    html('<div class="cap-note">Compare WAPE only when targets, horizons, forecast information and test cohorts match. Rolling, fixed-origin, recursive, category and retail results cannot be ranked together. The study is retrospective: the 2016 period was reused across analyses, and earlier validation folds informed model choices.</div>')
    st.caption('Source: '+m['references']['evaluation'])



def advanced_table(headers, rows):
    html('<div class="cap-evidence-scroll"><table class="cap-advanced-table"><thead><tr>'+''.join(
        f'<th scope="col">{escape(h)}</th>' for h in headers)+'</tr></thead><tbody>'+''.join(
        '<tr>'+''.join(f'<td>{escape(str(v))}</td>' for v in row)+'</tr>' for row in rows)+'</tbody></table></div>')


def alert_outcomes(a):
    """Arithmetic from the published aggregate counts; no inferred time series."""
    return {'captured':a['captured'], 'false_alerts':a['triggered']-a['captured'],
            'missed':a['actual_high']-a['captured'],
            'correct_non_alerts':a['observations']-a['triggered']-(a['actual_high']-a['captured'])}


def advanced_figures(a, selected=None, include_naive=True):
    selected = a['warehouse']['warehouses'] if selected is None else selected
    w, ab, ci, alerts = (a[k] for k in ('warehouse','ablation','interval','alerts'))
    warehouse = go.Figure()
    for model,color in [('Naive',MUTED),('Random Forest','#5168ac'),('XGBoost',TEAL)]:
        if model == 'Naive' and not include_naive: continue
        values=[w[model][w['warehouses'].index(x)] for x in selected]
        warehouse.add_bar(name=model,y=['Warehouse '+x for x in selected],x=values,orientation='h',
            marker_color=color,text=[f'{v:.2f}%' for v in values],textposition='outside',cliponaxis=False,
            hovertemplate='%{y}<br>'+model+': %{x:.2f}% WAPE<extra></extra>')
    warehouse.update_layout(barmode='group',xaxis=dict(range=[0,70],title='Warehouse WAPE (%) · lower is better'),
                            yaxis=dict(autorange='reversed'),bargap=.25)
    ablation=go.Figure(go.Bar(y=['Full XGBoost','No Lag-52','No rolling','No category ID','No calendar'],
        x=ab['wape'],orientation='h',text=[f'{v:.2f}%' for v in ab['wape']],textposition='outside',
        cliponaxis=False,marker_color=[TEAL,'#b1773c',MUTED,MUTED,MUTED],
        hovertemplate='%{y}<br>Mean annual WAPE: %{x:.2f}%<extra></extra>'))
    ablation.add_vline(x=ab['wape'][0],line_dash='dot',line_color=TEAL,line_width=1)
    ablation.update_layout(xaxis=dict(title='Mean annual WAPE (%)',range=[0,27]),yaxis=dict(autorange='reversed'))
    coverage=go.Figure(go.Scatter(x=ci['coverage']+[ci['observed']],y=['Warehouse '+x for x in ci['warehouses']]+['Overall'],
        mode='markers+text',text=[f'{v:.2f}%' for v in ci['coverage']+[ci['observed']]],textposition='middle left',cliponaxis=False,
        customdata=ci['warehouse_observations']+[ci['observations']],
        marker=dict(size=[11,11,11,11,14],color=[TEAL]*4+[NAVY],symbol=['circle']*4+['diamond']),
        hovertemplate='%{y}<br>Coverage: %{x:.2f}%<br>%{customdata} warehouse-weeks<extra></extra>'))
    coverage.add_vline(x=ci['target'],line_dash='dash',line_color='#b1773c',line_width=1)
    coverage.add_annotation(x=ci['target'],xref='x',y=1.08,yref='paper',text=f"{ci['target']:g}% target",showarrow=False,yanchor='bottom')
    coverage.update_layout(xaxis=dict(title='Observed coverage (%)',range=[0,118],tickvals=[0,25,50,75,100]),
                           yaxis=dict(autorange='reversed'),showlegend=False)
    outcomes=alert_outcomes(alerts)
    alert=go.Figure()
    for name,values,color in [
        ('Captured high demand',[outcomes['captured'],0],TEAL),
        ('False alert',[outcomes['false_alerts'],0],'#b1773c'),
        ('Missed high demand',[0,outcomes['missed']],'#a34d5a'),
        ('Correct non-alert',[0,outcomes['correct_non_alerts']],MUTED)]:
        alert.add_bar(name=name,y=['Alert','No alert'],x=values,orientation='h',marker_color=color,
                      text=[str(v) if v else '' for v in values],textposition=['inside' if v>=20 else 'outside' for v in values],cliponaxis=False,
                      hovertemplate='%{y}<br>'+name+': %{x} warehouse-weeks<extra></extra>')
    alert.update_layout(barmode='stack',xaxis=dict(title='Evaluated warehouse-weeks',range=[0,207]),
                        yaxis=dict(autorange='reversed'))
    figures={'warehouse':warehouse,'ablation':ablation,'interval':coverage,'alerts':alert}
    for key,fig in figures.items():
        fig.update_layout(height=355 if key!='alerts' else 320,margin=dict(l=5,r=45,t=80 if key=='alerts' else 55,b=55),
            paper_bgcolor='white',plot_bgcolor='white',font=dict(family='Arial, sans-serif',size=11,color=NAVY),
            legend=dict(orientation='h',x=0,y=1.05,yanchor='bottom',font=dict(size=10)),
            xaxis=dict(gridcolor='#edf1f6',zeroline=False),yaxis=dict(automargin=True),
            showlegend=key in ('warehouse','alerts'))
    return figures


def render_advanced_findings(d, manifest):
    a=d['advanced']
    # Summary-level release status is independent of private analytical authorization.
    approved={e['id'] for e in manifest['exhibits'] if e['publication_status']=='cleared_authored_summary'}
    if not {'warehouse','ablation','interval','alerts','horizons'}.issubset(approved):
        st.warning('An advanced reporting exhibit has no recorded summary publication clearance.')
        return
    section(7,'Warehouse, uncertainty and alert findings')
    html('<p class="cap-advanced-intro">Four research exhibits explain where model rankings change, which historical features matter, and why a useful forecast needs both uncertainty and selective alerts. Each exhibit retains its original evaluation population.</p>')
    first=st.columns(2)
    with first[0],st.container(border=True):
        html('<div class="cap-exhibit-tag">01 / LOCAL PERFORMANCE</div>')
        st.subheader('A network score can hide local misses')
        w=a['warehouse'];st.caption(w['scope'])
        selected=st.multiselect('Warehouses',w['warehouses'],default=w['warehouses'],key='cap_advanced_warehouses')
        naive=st.checkbox('Show naive benchmark in chart',value=True,key='cap_advanced_naive')
        if selected:
            st.plotly_chart(advanced_figures(a,selected,naive)['warehouse'],width='stretch',key='cap_advanced_warehouse',config={'displayModeBar':False,'responsive':True})
        else: st.caption('Select a warehouse to view its model comparison.')
        st.write('Across the full reported comparison, Random Forest has lower WAPE than XGBoost at A and J; XGBoost has lower WAPE at C and S. At A, XGBoost also trails the naive benchmark. Model choice varies by warehouse.')
        with st.expander('Warehouse results and aggregation caveat'):
            advanced_table(['Warehouse','Weeks','Naive','RF','XGBoost'],[(x,str(n),*[f'{w[k][i]:.2f}%' for k in ('Naive','Random Forest','XGBoost')]) for i,(x,n) in enumerate(zip(w['warehouses'],w['observations'])) if x in selected])
            st.write('Each row is warehouse-specific WAPE. The headline 12.48% score sums XGBoost warehouse forecasts before scoring total demand on 51 matched weeks. Errors can offset after aggregation. It is neither the mean of these percentages nor the same 207-observation cohort.')
        st.caption('The chart and local evidence rows follow the warehouse selection; full-study interpretation and network references retain their original cohorts. Source: '+w['reference'])
    with first[1],st.container(border=True):
        html('<div class="cap-exhibit-tag">02 / FEATURE REMOVAL</div>')
        st.subheader('Annual demand history matters')
        ab=a['ablation'];st.caption(ab['scope'])
        st.plotly_chart(advanced_figures(a)['ablation'],width='stretch',key='cap_advanced_ablation',config={'displayModeBar':False,'responsive':True})
        st.write('Removing Lag-52 raises mean WAPE from 19.11% to 21.14%, a 2.03 percentage-point increase. Removing rolling features changes the mean only slightly. This is model sensitivity, not a causal effect on demand.')
        with st.expander('Ablation evidence and SHAP publication status'):
            advanced_table(['XGBoost variant','Mean WAPE','Change (pp)'],[(v,f'{score:.2f}%',f'{score-ab["wape"][0]:+.2f}') for v,score in zip(ab['variants'],ab['wape'])])
            st.write('Differences are calculated from the published rounded scores. The mean is across 2014–2016 annual WAPE, not a pooled score. Earlier folds informed development; 2016 was reused.')
            st.write('The original SHAP analysis emphasizes historical demand and category identity. Feature contributions describe predictive associations rather than causal relationships. Exact saved SHAP magnitudes exist, but the original output and its demand-unit contributions remain outside the cleared summary package; no SHAP image or reconstructed values are displayed.')
        st.caption('Source: '+ab['reference'])
    second=st.columns(2)
    with second[0],st.container(border=True):
        html('<div class="cap-exhibit-tag">03 / FORECAST UNCERTAINTY</div>')
        st.subheader('Average coverage hides uneven reliability')
        ci=a['interval'];st.caption(ci['scope'])
        st.plotly_chart(advanced_figures(a)['interval'],width='stretch',key='cap_advanced_interval',config={'displayModeBar':False,'responsive':True})
        st.write('The empirical intervals contain 188 of 207 observations (90.82%), close to the 90% target overall. Coverage is lower at A and C. A prediction interval expresses a range of plausible demand outcomes; coverage is not point-forecast accuracy.')
        with st.expander('Coverage, interval width and the separate quantile method'):
            advanced_table(['Warehouse','Weeks','Coverage'],[(x,str(n),f'{v:.2f}%') for x,n,v in zip(ci['warehouses'],ci['warehouse_observations'],ci['coverage'])]+[('Overall',str(ci['observations']),f'{ci["observed"]:.2f}%')])
            st.write('The report describes wide empirical intervals. Wider intervals can cover more outcomes while providing less precise planning guidance. Retrospective calibration on earlier errors does not guarantee future coverage under changing demand.')
            st.write('Separate method: the narrower quantile-calibrated intervals achieved 83.09% overall observed coverage, below the same 90% target (Main report §5.3; weekly cell[825]). This is not combined with the empirical-method score. The saved dated interval plot remains restricted; the exhibit reports coverage only.')
        st.caption('Source: '+ci['reference'])
    with second[1],st.container(border=True):
        html('<div class="cap-exhibit-tag">04 / ALERT DISCRIMINATION</div>')
        st.subheader('Capturing every peak can mean too many alerts')
        alerts=a['alerts'];st.caption(alerts['scope'])
        cards=[('Actual high demand',f'{alerts["actual_high"]} / {alerts["observations"]}'),('Alerts triggered',str(alerts['triggered'])),('Recall',f'{alerts["recall"]:.0f}%'),('Precision',f'{alerts["precision"]:.2f}%')]
        html('<div class="cap-alert-kpis">'+''.join(f'<div class="cap-card"><small>{label}</small><b>{value}</b></div>' for label,value in cards)+'</div>')
        st.plotly_chart(advanced_figures(a)['alerts'],width='stretch',key='cap_advanced_alerts',config={'displayModeBar':False,'responsive':True})
        outcomes=alert_outcomes(alerts)
        st.write(f'All {outcomes["captured"]} high-demand weeks were captured, but {outcomes["false_alerts"]} alerts were false alarms. Alerting almost every week provides little discrimination and makes automatic operational escalation unreliable.')
        with st.expander('Alert arithmetic and threshold meaning'):
            advanced_table(['Outcome','Warehouse-weeks'],[('Captured high demand',outcomes['captured']),('False alerts',outcomes['false_alerts']),('Missed high demand',outcomes['missed']),('Correct non-alerts',outcomes['correct_non_alerts'])])
            st.write('False alerts = 202 − 24 = 178; correct non-alerts = 207 − 202 = 5; missed high demand = 24 − 24 = 0. These are arithmetic derivations from the saved summary counts. Recall = 24 / 24 = 100%; precision = 24 / 202 = 11.88% after rounding.')
            st.write('An alert occurs when the empirical interval upper bound reaches the warehouse-specific historical training-demand P90 threshold. This is a historical high-demand reference, not a verified physical capacity limit. It requires prospective validation and a more selective decision rule.')
        st.caption('Source: '+alerts['reference'])
    methodology_label('05 / THE FORECAST ORIGIN CHANGES WHAT THE MODEL KNOWS')
    horizon_panels=[
        ('Rolling one week','Observed demand history','Predict the next week','Refresh with the next observed outcome','The headline network score uses 51 matched 2016 weeks; observed history refreshes the lags.','rolling'),
        ('Fixed-origin annual','History available at end of 2015','Issue the annual forecast','No weekly actual-demand refresh','The separate 52-week total-demand experiment uses one forecast origin.','annual'),
        ('Recursive multi-week','History available at end of 2015','Predict; feed predictions into lags','Repeat across the forecast horizon','The restricted 12-week test covers three eligible warehouses and 36 warehouse-weeks. XGBoost: 59.39%; seasonal naive: 70.62% WAPE.','recursive')]
    html('<div class="cap-horizons">'+''.join(f'<article class="cap-horizon"><h3>{escape(title)}</h3><div class="cap-information"><span>{escape(start)}</span><em>↓</em><span>{escape(step)}</span><em>↓</em><span>{escape(update)}</span></div><p>{escape(detail)}</p></article>' for title,start,step,update,detail,_ in horizon_panels)+'</div>')
    st.caption('Sources: '+ ' | '.join(e['reference'] for e in d['experiments'] if e['id'] in ('rolling','annual','recursive')))
    html('<div class="cap-note">Strong one-week performance does not guarantee strong recursive performance. The information sets, targets and test cohorts differ; these scores must not be ranked as one experiment.</div>')
    with st.expander('Original figures withheld from this public reporting package'):
        for item in a['excluded_original_outputs']:
            st.write(item['title']+': '+item['availability']+' '+item['restriction'])


def render_complete_research_record():
    from navigation import navigate, WAREHOUSE_DESTINATIONS, RESEARCH_DESTINATIONS
    d, manifest = load_reporting()
    section(1,'Research questions')
    questions=[('Forecast performance','How do statistical and machine learning methods compare across forecast horizons and aggregation levels?'),
               ('Explainability','Which historical demand and seasonal features contribute to predictions?'),
               ('Reliability & uncertainty','How stable are errors over time, and how well do prediction intervals cover outcomes?'),
               ('External validation','Can the modeling workflow replicate on a separate retail-sales dataset?'),
               ('Operational implications','How might forecasts inform staffing, capacity and inventory scenarios?')]
    html('<div class="cap-questions">'+''.join(card(*q) for q in questions)+'</div>')
    st.caption('Source: academic presentation slide 3; Main report §1. The report groups these themes into three broader research questions.')

    section(2,'Headline results · separate evaluation protocols')
    experiments = {e['id']: e for e in d['experiments']}
    def score(experiment, model):
        e = experiments[experiment]
        return f"{e['wape'][e['models'].index(model)]:.2f}%"

    kpis=[(score('rolling','XGBoost'),'Rolling XGBoost WAPE','2016 · 51 matched total-demand weeks'),
          (score('annual','TimesFM 3.0'),'Annual TimesFM 3.0 WAPE','2016 · fixed origin · 52 weeks'),
          (score('m5','XGBoost'),'M5 XGBoost WAPE','Separate retail task · 10 stores'),
          (f"{d['coverage']['observed']:.2f}%",'Observed interval coverage','90% target · 207 warehouse-weeks')]
    html('<div class="cap-kpis">'+''.join(f'<div class="cap-card"><small>{label}</small><b>{value}</b><p>{scope}</p></div>' for value,label,scope in kpis)+'</div>')
    st.caption('WAPE = Σ|forecast − actual| / Σ|actual| × 100. Lower is better. Coverage measures the share of observations inside an interval and is not an accuracy score.')
    section(3,'The study at a glance')
    st.write('Historical Product Demand is the primary study dataset. Complete years form the core modeling window; weekly series support analysis at multiple levels.')
    facts=d['dataset']
    cards=[('Original records',f"{facts['original_records']:,}"),('Warehouses',str(facts['warehouses'])),
           ('Products',f"{facts['products']:,}"),('Product categories',str(facts['categories'])),
           ('Primary study period',facts['period']),('Core modeling rows',f"{facts['modeling_rows']:,}")]
    html('<div class="cap-grid">'+''.join(f'<div class="cap-card"><small>{a}</small><b>{b}</b></div>' for a,b in cards)+'</div>')
    st.caption('Source: Main report §3, Data and Preparation; academic presentation slides 4–5. Data credit: Felix Zhao, Historical Product Demand (Kaggle).')
    render_dataset_methodology(d)

    section(4,'From historical records to planning evidence')
    render_research_methodology(d['methodology'])
    st.write('Demand lags, rolling summaries, calendar variables and group identity describe historical patterns. Chronological evaluation keeps future targets out of earlier prediction inputs. SHAP contributions describe predictive associations, not causal effects.')

    with st.expander('Forecasting model families · baseline, machine learning and exploratory'):
        html('<div class="cap-grid">'+card('Statistical & baseline','Naive · Seasonal Naive · ARIMA / SARIMA / SARIMAX · ETS. Simple references anchor the core matched comparisons; ETS and SARIMAX also appear in the separate annual benchmark.')+
             card('Machine learning','Random Forest · XGBoost form the core matched rolling comparison. LightGBM is a supplementary benchmark, with its own test setting; it does not have equivalent validation across all tasks.')+
             card('Advanced & exploratory','TimesFM 3.0 is evaluated in the separate fixed-origin annual benchmark. LSTM / GRU, N-BEATS / N-HiTS and Prophet are documented supplementary or exploratory methods; they are not equally validated.')+'</div>')
        st.caption('Sources: Main report §4; academic presentation slides 8 and 10; saved Capstone README, Forecasting Models and Analytical Methods. No models were retrained for this portfolio.')


    section(5,'Verified results, with the task attached')
    html('<div class="cap-note">Compare models <strong>within each experiment</strong>. Forecast origins, targets, test cohorts and information sets differ across panels. These results do not form a global model leaderboard.</div>')
    for row in [d['experiments'][:2],d['experiments'][2:]]:
        cols=st.columns(2)
        for col,e in zip(cols,row):
            with col: render_comparison(e)

    section(6,'Category backtests show year-to-year variation')
    c=d['category']
    st.caption(c['scope'])
    fig=go.Figure()
    for model,color in [('Seasonal Naive',MUTED),('XGBoost',TEAL)]:
        fig.add_bar(name=model,x=c['years'],y=c[model],marker_color=color,
                    text=[f'{v:.2f}%' for v in c[model]],textposition='outside',
                    hovertemplate='%{x}<br>WAPE: %{y:.2f}%<extra>%{fullData.name}</extra>')
    fig.update_layout(barmode='group',height=330,paper_bgcolor='white',plot_bgcolor='white',
        margin=dict(l=20,r=20,t=30,b=35),font=dict(color=NAVY),
        yaxis=dict(title='Category-level WAPE (%)',range=[0,30],gridcolor='#e5ebf2'),
        xaxis=dict(title='Evaluation year',type='category'),legend=dict(orientation='h',y=1.14))
    st.plotly_chart(figure(fig),width='stretch',key='cap_chart_category',config={'displayModeBar':False,'responsive':True})
    table(['Evaluation','Seasonal Naive WAPE','XGBoost WAPE'],
          [(year,f'{sn:.2f}%',f'{x:.2f}%') for year,sn,x in zip(c['years'],c['Seasonal Naive'],c['XGBoost'])]+
          [('Mean of annual WAPE',f"{c['mean']['Seasonal Naive']:.2f}%",f"{c['mean']['XGBoost']:.2f}%")])
    st.write(c['protocol'])
    st.caption('Source: '+c['reference'])
    st.write('XGBoost improves on seasonal naive in 2014 and 2016, but performs worse in 2015. The three-year mean advantage is smaller than the favorable 2016 comparison suggests.')

    render_advanced_findings(d, manifest)

    section(8,'What the evidence means for planning')
    html('<div class="cap-grid">'+card('Match the planning horizon','Machine learning improves certain matched short-term tasks. A strong one-week forecast does not imply reliable recursive forecasts over a longer planning horizon; the separate 12-week XGBoost diagnostic reaches 59.39% WAPE.')+
         card('Inspect local errors and historical signals','Errors can offset after warehouse forecasts are summed. Network-level accuracy can hide local misses. Historical demand, especially the annual lag, matters in the feature-removal and SHAP analyses.')+
         card('Carry uncertainty into decisions','Empirical 90% intervals cover 90.82% of observed warehouse-weeks, but are wide and vary by warehouse. Forecasts can guide review and buffers; the study does not demonstrate realized cost savings.')+'</div>')
    st.caption('Sources: Main report §§5–7. Interval reference: '+d['coverage']['reference'])
    st.write('Use warehouse-specific error reviews, select models for the planning horizon, and examine uncertain periods before adjusting resources. Historical warning thresholds can generate excessive alerts; treat them as review prompts. Capacity, staffing and inventory scenarios remain hypothetical, with no demonstrated business savings.')

    section(9,'Research limitations')
    for text in [
        'Order demand is a proxy for shipments; verified outbound volumes, staffing and cost outcomes are unavailable.',
        'The study is retrospective. The 2016 evaluation period was reused for several experiments; historical folds also informed model choices.',
        'M5 evaluates separate retail sales and supports workflow replication; it does not validate physical warehouse shipments.',
        'Long-horizon uncertainty remains substantial. Short-horizon, aggregate and warehouse-level scores answer different questions.',
        'Scenario analysis illustrates possible planning choices and does not prove real operational savings.',
        'Saved source results were verified for reporting, not independently reproduced by retraining. Exact M5 calendar dates and category cohort details remain unavailable in the reporting sources.',
    ]: st.markdown('• '+text)

    st.write('The study supports task-specific forecast selection and careful review of uncertainty. Operational applications require prospective evaluation and observed business outcomes.')

    section(10,'Explore the research')
    st.write('Continue into the existing analytical pages. Detailed study outputs retain their existing access and publication controls.')
    with st.container(key='wiq_explore'):
        for title,items in [('Original Warehouse Operations',WAREHOUSE_DESTINATIONS[1:]),('Advanced Research · separate M5 / Favorita extension',RESEARCH_DESTINATIONS)]:
            st.subheader(title)
            cols=st.columns(3)
            for i,item in enumerate(items):
                with cols[i%3]:
                    st.button(item.label,icon=f':material/{item.icon}:',key='cap_explore_'+item.route,
                              width='stretch',on_click=navigate,args=(item.route,))

    with st.expander('Source references and public reporting scope'):
        st.write('Numerical values are transcribed at the published precision from the Main Capstone report, academic presentation and saved notebook outputs. Each result panel includes its exact source locator.')
        st.json({'dataset':manifest['references']['dataset'],**manifest['references']},expanded=False)
        st.write('Packaged asset: public_reporting/capstone_summary.json. It contains summary metrics and dataset facts only. Raw records, dated actual/prediction arrays, private notebooks and original exports are not included in this reporting layer.')
        st.write(manifest['source_availability'])
        st.caption('The original report and presentation are cited throughout. Approved public download destinations have not been registered; private documents are not linked here.')
        st.markdown('[Historical Product Demand — Felix Zhao](https://www.kaggle.com/datasets/felixzhao/productdemandforecasting) · [M5 Forecasting – Accuracy](https://www.kaggle.com/competitions/m5-forecasting-accuracy) · [Favorita Store Sales](https://www.kaggle.com/competitions/store-sales-time-series-forecasting)')
    html('<div class="cap-footer">AI Warehouse Shipment Forecasting · Rutgers MITA Capstone · Authored research summary<br>Original Capstone study; the later horizon-aware retail extension is available through Advanced Research.</div>')


def render_capstone_summary():
    from research_ui import header,metrics,boundary,plot,evidence,html,icon,SUBTITLE,method_flow
    from navigation import SLUGS
    d,manifest=load_reporting()
    header("Capstone Overview",SUBTITLE)
    view=st.session_state.get("cap_depth","Executive view")
    if view=="Complete research record":
        st.selectbox("Research depth",("Executive view","Complete research record"),key="cap_depth")
        boundary();render_complete_research_record();return
    facts=d['dataset'];e=next(x for x in d['experiments'] if x['id']=='rolling')
    best=e['wape'][e['models'].index('XGBoost')];baseline=e['wape'][e['models'].index('Naive')]
    metrics([('Rolling XGBoost WAPE',f'{best:.2f}%','2016 · 51 matched network weeks'),('Source order records',f"{facts['original_records']:,}",'Historical Product Demand'),('Error reduction',f'{baseline-best:.2f} pp',f'Versus naive {baseline:.2f}% · same cohort'),('Empirical coverage','90.82%','188 of 207 warehouse-weeks · separate task')])
    primary,insights=st.columns([2.15,1],gap='large')
    with primary:
        st.header('Forecast accuracy · matched rolling evaluation')
        st.caption(e['scope']+' · WAPE (%) · lower is better')
        plot(comparison_figure(e),'overview_primary',350)
    with insights:
        html('''<aside class="rq-aside" aria-label="Research findings and limitations"><h2>What the evidence says</h2><dl><dt>Forecast performance</dt><dd><strong>12.48% WAPE</strong> for aggregated XGBoost versus 19.00% naive.</dd><dt>Local reliability</dt><dd>Network accuracy can conceal local misses. Warehouses A and C fall below the 90% coverage target.</dd><dt>Operational trade-off</dt><dd><strong>100% recall</strong> comes with 11.88% precision and 178 false alerts.</dd></dl><div class="rq-caution">Retrospective order-demand research. These results do not verify physical shipments, future accuracy or realized savings.</div></aside>''')
    boundary()
    evidence([{'Model':m,'WAPE (%)':v} for m,v in zip(e['models'],e['wape'])],e['reference'],'Comparison data and evaluation source')
    st.header('Explore the research')
    modules=[('Model Performance','Model Comparison','Compare matched forecasting experiments','model-performance'),('Warehouse Explorer','Warehouse Analytics','Inspect local error and variability','warehouse-explorer'),('Advanced Research','Research Overview','Explore methods, horizons and validation','research-overview')]
    html('<nav class="rq-explore" aria-label="Research pages">'+''.join('<a href="?page='+SLUGS[route]+'" target="_self">'+icon(svg)+'<span>'+label+'<small>'+description+'</small></span></a>' for label,route,description,svg in modules)+'</nav>')
    st.selectbox('Research depth',('Executive view','Complete research record'),key='cap_depth')
    with st.expander('Study design, provenance and limitations'):
        method_flow([('Historical records','Signed order demand; complete years 2012–2016.'),('Chronological evaluation','Rolling, annual and recursive experiments remain separate.'),('Reviewed reporting','Frozen public evidence; private traces excluded.')])
        st.write('Primary source: Historical Product Demand, Felix Zhao / Kaggle. Core modeling rows: 1,036,643; 2,160 products, four warehouses and 33 categories. Signed quantities and repeated order lines were retained. M5 and Favorita are separate retail populations.')
        st.write('Select Complete research record for every original result panel, methodological detail and source reference. Exact dated demand, forecasts, residuals and SHAP magnitudes remain restricted.')
        st.markdown('[Inspect the data foundation](?page=data-foundation)')
        st.caption(manifest['source_availability'])
