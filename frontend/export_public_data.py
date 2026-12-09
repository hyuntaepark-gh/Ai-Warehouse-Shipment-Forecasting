"""Deterministic, field-allowlisted public presentation export. No private readers."""
import argparse
from decimal import Decimal, ROUND_HALF_EVEN
import hashlib
import json
import math
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = Path(__file__).parent / 'public' / 'data' / 'pilot.json'
FROZEN = {
 'capstone_summary.json':'2aa25925c09a72ddb7f6797c9487d03fd29c63438ed29cad187a5cc29345aa04',
 'warehouse_operations.json':'02c6711997082bb4ef2e0213f69ea66c519e9a4d12b332ec5e7df3d2ff599302',
 'final_research_methods.json':'c22b52714eeeb9c61f32047ef53f2874915189997a630c69784aada32ebdadde',
 'manifest.json':'cfc07a3f785c3fe84db7e908267736bf39932925160b9032558dd7a56786d2d5',
}
METRICS = {'wape':'WAPE (%)','mae':'MAE','rmse':'RMSE'}
LABELS = {'rolling':'Rolling one week','annual':'Fixed-origin annual','m5':'M5 retail replication','recursive':'Recursive 12 weeks'}

def strict_json(raw):
    def pairs(items):
        out={}
        for key,value in items:
            if key in out:raise ValueError('Duplicate JSON key')
            out[key]=value
        return out
    def invalid(_):raise ValueError('Non-finite JSON')
    data=json.loads(raw,object_pairs_hook=pairs,parse_constant=invalid)
    def visit(x):
        if isinstance(x,float) and not math.isfinite(x):raise ValueError('Non-finite number')
        if isinstance(x,dict):
            for v in x.values():visit(v)
        elif isinstance(x,list):
            for v in x:visit(v)
    visit(data)
    return data

def load_sources(root=ROOT):
    folder=Path(root)/'public_reporting'
    if folder.is_symlink() or folder.resolve()!=folder.absolute():raise ValueError('Linked public source')
    result={}
    for name,pin in FROZEN.items():
        path=folder/name
        if path.is_symlink() or getattr(path,'is_junction',lambda:False)():raise ValueError('Linked public asset')
        raw=path.read_bytes()
        if len(raw)>1000000 or hashlib.sha256(raw).hexdigest()!=pin:raise ValueError('Frozen public asset verification failed: '+name)
        result[name]=strict_json(raw)
    return result

def model_id(experiment,label):return experiment+'-'+re.sub(r'[^a-z0-9]+','-',label.lower()).strip('-')

def batch1_payload(d,op):
    m=d['methodology'];f=d['dataset'];v=op['volatility'];season=op['seasonality']
    population=[{'id':'original','label':'Original records','count':f['original_records'],'definition':'Original signed order-demand records.'}, {'id':'dated','label':'Usable dates','count':m['population']['dated_observations'],'definition':'Records with usable dates; not a deduplicated or clipped population.'},{'id':'modeling','label':'Complete modeling years','count':f['modeling_rows'],'definition':f['period']+' complete modeling years; distinct from lag-model training rows.'}]
    stages=[('original','Original order records','Original data','Historical Product Demand; signed quantities describe order demand, not verified shipments.',m['references']['population']),('dated','Date and quality review','Prepared data','Exclude records without usable dates. Repeated rows, zeros and signed quantities remain retained.',m['references']['population']),('modeling','Complete modeling years','Prepared data',f['period']+' complete years define the core modeling population.',m['references']['population']),('weekly','Weekly signed-demand series','Aggregated data',next(q['decision'] for q in m['preparation'] if q['check']=='Weekly aggregation'),m['references']['population']),('features','Origin-available features','Model inputs','Shift demand before rolling statistics. Earlier observations form lag, calendar and group inputs under each experiment information rule.',m['references']['features']),('reporting','Reviewed public summaries','Public reporting','Frozen authored reporting summaries; source records, dated predictions and private research outputs are not distributed.',m['references']['evaluation'])]
    definitions=[('Product_Code','Source product identifier; not a physical shipment identifier.'),('Warehouse','Warehouse group used in the original demand study.'),('Product_Category','Product category for grouped forecasting.'),('Date','Recorded order date; unusable dates excluded from time-series preparation.'),('Order_Demand','Recorded order quantity, including signed values; shipment proxy, not verified outbound volume.')]
    return {'foundation':{'population':population,'populationSource':m['references']['population'],'stages':[{'id':i,'title':t,'category':c,'body':b,'source':s} for i,t,c,b,s in stages],'quality':[{'id':'quality-'+str(i),'check':q['check'],'counts':[{'value':c['value'],'population':c['population']} for c in q['counts']],'decision':q['decision'],'source':q['reference']} for i,q in enumerate(m['preparation'])],'definitions':[{'field':k,'definition':v,'preparedRole':dict(zip(m['fields'],['Categorical product ID','A/C/J/S group','Category group','Parsed weekly chronology','Signed numeric target; shipment proxy']))[k]} for k,v in definitions],'datasets':[{'name':a,'role':b,'scope':c} for a,b,c in m['dataset_roles']],'datasetSource':m['references']['dataset_roles'],'features':[{'name':a,'role':b} for a,b in m['features']],'featureSource':m['references']['features'],'cfs':{'status':op['cfs']['status'],'metric':op['cfs']['metric'],'restriction':op['cfs']['restriction']}},'trends':{'warehouses':[{'id':w,'cv':cv} for w,cv in zip(v['warehouses'],v['cv'])],'population':v['population'],'source':v['reference'],'seasonality':{'stlStrength':season['stl_strength'],'lag52Correlation':season['lag52_autocorrelation'],'trainingWeeks':season['training_observations'],'testWeeks':season['test_observations'],'population':season['population'],'source':season['reference']}}}

def batch2_payload(d):
    w=d['advanced']['warehouse'];ci=d['advanced']['interval'];a=d['advanced']['alerts'];ab=d['advanced']['ablation'];cat=d['category'];models=['Naive','Random Forest','XGBoost']
    warehouse_rows=[{'id':name,'observations':n,'scores':{m:w[m][i] for m in models},'bestModel':min(models,key=lambda m:w[m][i])} for i,(name,n) in enumerate(zip(w['warehouses'],w['observations']))]
    outcomes=[('captured','Captured high demand',a['captured']),('false-alerts','False alerts',a['triggered']-a['captured']),('missed','Missed high demand',a['actual_high']-a['captured']),('correct-non-alerts','Correct non-alerts',a['observations']-a['triggered']-(a['actual_high']-a['captured']))]
    return {'explorer':{'scope':w['scope'],'source':w['reference'],'models':models,'warehouses':warehouse_rows},'reliability':{
      'interval':{'target':ci['target'],'observed':ci['observed'],'covered':ci['covered'],'observations':ci['observations'],'scope':ci['scope'],'source':ci['reference'],'warehouses':[{'id':name,'coverage':value,'observations':n} for name,value,n in zip(ci['warehouses'],ci['coverage'],ci['warehouse_observations'])],'quantileObserved':ci['quantile_separate_observed']},
      'category':{'scope':cat['scope'],'protocol':cat['protocol'],'source':cat['reference'],'years':[{'id':year,'scores':{m:cat[m][i] for m in ['Seasonal Naive','XGBoost']}} for i,year in enumerate(cat['years'])],'means':{m:cat['mean'][m] for m in ['Seasonal Naive','XGBoost']}},
      'ablation':{'scope':ab['scope'],'source':ab['reference'],'variants':[{'id':'ablation-'+str(i),'label':name,'wape':value} for i,(name,value) in enumerate(zip(ab['variants'],ab['wape']))]},
      'alerts':{'scope':a['scope'],'source':a['reference'],'observations':a['observations'],'actualHigh':a['actual_high'],'triggered':a['triggered'],'captured':a['captured'],'recall':a['recall'],'precision':a['precision'],'outcomes':[{'id':i,'label':label,'count':count} for i,label,count in outcomes]},
      'validation':[{'evidence':e,'interpretation':i} for e,i in [('Historical backtests','Earlier folds informed development.'),('Reused 2016 evaluation','Retrospective, not an untouched final confirmation.'),('M5 replication','Separate retail sales, not physical warehouse shipments.'),('Recursive horizon','Feedback errors and a different cohort.'),('Prospective validation','Not performed; observed decision impacts are unavailable.')]]}}

def batch3_payload(d,op):
    settings={'rolling':(1,51,'network-weeks','51 matched network weeks','2016-01-10 to 2016-12-25'), 'annual':(52,52,'network-weeks','52 network weeks','2016-01-03 to 2016-12-25'), 'recursive':(12,36,'warehouse-weeks','36 warehouse-weeks; Warehouse J excluded','End-2015 origin; 2016-01-03 to 2016-03-20')}
    protocols=[]
    for pid in ('rolling','annual','recursive'):
        e=next(e for e in d['experiments'] if e['id']==pid);horizon,count,unit,label,period=settings[pid]
        protocols.append({'id':pid,'title':e['title'],'scope':e['scope'],'informationRule':e['protocol'],'source':e['reference'],'horizonWeeks':horizon,'observations':count,'observationUnit':unit,'cohortLabel':label,'period':period,'models':[{'id':pid+'-'+str(i),'label':name,'wape':score} for i,(name,score) in enumerate(zip(e['models'],e['wape']))]})
    a=op['archive'];scenario_ids=['baseline','demand-10','demand-20']
    return {'outlook':{'protocols':protocols,'archive':{'origin':a['origin'],'start':a['start'],'end':a['end'],'horizonWeeks':a['horizon_weeks'],'status':a['status'],'source':op['sources']['archive']}},'planning':{'scenarios':[{'id':sid,'label':row['Scenario'],'demandMultiplier':row['Demand multiplier'],'underforecastWeight':row['Underforecast weight'],'overforecastWeight':row['Overforecast weight']} for sid,row in zip(scenario_ids,op['scenario_assumptions'])],'scenarioSource':op['sources']['scenario'],'monitoring':[{'review':name,'evidence':body} for name,body in [('Local accuracy','Warehouse errors can differ from network errors.'),('Uncertainty','Track coverage and width together; future coverage is not guaranteed.'),('Alert quality','Match false alarms and missed peaks to observed incidents before escalation.'),('Horizon','Evaluate the actual decision horizon before operational use.')]],'monitoringSource':'Main report §§5–7'}}

def batch4_payload(methods):
    page=methods['pages']['Forecast Horizons'];metrics=next(t for t in page['tables'] if t['id']=='FR-HZ-METRICS');selection=next(t for t in page['tables'] if t['id']=='FR-HZ-SELECTION');horizons=[1,4,12,26,52]
    configurations=[]
    for dataset in ('M5','Favorita'):
        for horizon in horizons:
            rows=[('Dataset',dataset),('Forecast distance',str(horizon)+' '+('week' if horizon==1 else 'weeks')+'; supported saved horizon'),('DirectRidge','Predict horizon target from origin-available information'),('RecursiveRidge','Advance one step at a time using earlier predictions'),('Matched population','complete_all_origins within this dataset/horizon; exact counts withheld'),('Measured relative performance','Pending source-specific publication clearance')]
            configurations.append({'dataset':dataset,'horizonWeeks':horizon,'rows':[{'setting':a,'selectedDesign':b} for a,b in rows]})
    return {'horizons':{'protocol':next(v for k,v in page['cards'] if k=='Protocol'),'objective':page['objective'],'context':page['context'],'interpretation':page['interpretation'],'limitations':page['limitations'],'datasets':[{'id':name,'description':methods['datasets'][name]} for name in ('M5','Favorita')],'supportedHorizons':horizons,'flow':[{'title':a,'body':b} for a,b in page['flow']],'metricsTable':{'id':metrics['id'],'title':metrics['title'],'source':metrics['source'],'rows':[{'field':row['Field'],'meaning':row['Meaning'],'comparisonRule':row['Comparison rule']} for row in metrics['rows']]},'selectionTable':{'id':selection['id'],'title':selection['title'],'source':selection['source']},'configurations':configurations,'sources':[str(source) for source in page['sources']]}}

def batch5_payload(methods):
    p=methods['pages']['Numerical Stability'];components=next(t for t in p['tables'] if t['id']=='FR-NS-COMPONENTS');checks=next(t for t in p['tables'] if t['id']=='FR-NS-CHECKS')
    return {'stability':{'objective':p['objective'],'context':p['context'],'interpretation':p['interpretation'],'limitations':p['limitations'],'datasets':[{'id':name,'description':methods['datasets'][name]} for name in ('M5','Favorita')],'supportedHorizons':[1,4,12,26,52],'flow':[{'title':a,'body':b} for a,b in p['flow']],'componentsTable':{'id':components['id'],'title':components['title'],'source':components['source'],'rows':[{'configuration':r['Configuration'],'meaning':r['Meaning']} for r in components['rows']]},'checksTable':{'id':checks['id'],'title':checks['title'],'source':checks['source'],'rows':[{'check':r['Check'],'requiredEvidence':r['Required evidence']} for r in checks['rows']]},'sources':[str(v) for v in p['sources']]}}

def batch6_payload(methods):
    m=methods['pages']['Model Strategies'];v=methods['pages']['Research Validation']
    def metadata(p):return {**{k:p[k] for k in ('objective','context','interpretation','limitations')},'datasets':[{'id':n,'description':methods['datasets'][n]} for n in ('M5','Favorita')],'sources':[str(x) for x in p['sources']]}
    def table(p,id):return next(t for t in p['tables'] if t['id']==id)
    def identity(t):return {k:t[k] for k in ('id','title','source')}
    f=table(m,'FR-MS-FAMILIES');p=table(m,'FR-MS-PROTOCOL');e=table(v,'FR-RV-EVIDENCE');r=table(v,'FR-RV-PROTOCOL')
    protocols=[]
    for protocol in ('V3','R16'):
        names=('HorizonOnly, HorizonRegime, EqualWeight, SeasonalBlend, DevConvexBlend, DirectPooledHGB, DirectRidge, RecursiveRidge' if protocol=='V3' else 'MetaHardClassifier, MetaLossBlend, HorizonOnly, HorizonRegime, EqualWeight, SeasonalBlend, DevConvexBlend')
        contexts=[]
        for dataset in ('M5','Favorita'):
            rows=[('Dataset / protocol',dataset+' / '+protocol),('Candidates',names),('Eligibility','Frozen complete-case reference; R16 meta-models additionally require eligible development windows'),('Reporting metric','Pooled WAPE on the protocol-specific complete store-week cohort'),('Comparison boundary','No V3/R16 pooled ranking; no substitution for a missing score')]
            contexts.append({'dataset':dataset,'rows':[{'setting':a,'selectedDesign':b} for a,b in rows]})
        protocols.append({'id':protocol,'candidates':names.split(', '),'contexts':contexts})
    return {'strategies':{**metadata(m),'familiesTable':{**identity(f),'rows':[{'strategy':x['Strategy'],'rule':x['Rule']} for x in f['rows']]},'protocolTable':identity(p),'protocols':protocols},'validation':{**metadata(v),'families':['V3','R19'],'blockLengths':[2,4],'evidenceTable':{**identity(e),'rows':[{'evidence':x['Evidence'],'establishes':x['Establishes'],**({'doesNotEstablish':x['Does not establish']} if 'Does not establish' in x else {'currentClaim':x['Current claim']})} for x in e['rows']]},'protocolTable':{**identity(r),'rows':[{'item':x['Item'],'protocol':x['Protocol']} for x in r['rows']]}}}


def phase8_payload(d,op,methods):
    # Explicit field mapping: never serialize arbitrary source rows or private registers.
    public=methods['pages']['Research Overview']['tables']
    q=next(t for t in public if t['id']=='FR-OV-QUESTIONS')
    f=next(t for t in public if t['id']=='FR-OV-MODELS')
    identity=lambda t:{k:t[k] for k in ('id','title','source')}
    ab=d['advanced']['ablation'];base=Decimal(str(ab['wape'][0]))
    return {'annual':{
        'yearly':[{'model':r['Model'],'wape':r['WAPE (%)'],'mae':r['MAE'],'rmse':r['RMSE'],'year':r['Year'],'trainWeeks':r['Train_Weeks'],'forecastWeeks':r['Forecast_Weeks']} for r in op['metric_tables']['yearly']],
        'pooled':[{'model':r['Model'],'wape':r['WAPE (%)'],'mae':r['MAE'],'rmse':r['RMSE']} for r in op['metric_tables']['pooled']],
        'yearlySource':op['sources']['yearly'],'pooledSource':op['sources']['pooled']},
        'questions':{**identity(q),'rows':[{'question':r['Question'],'design':r['Design'],'boundary':r['Boundary']} for r in q['rows']]},
        'families':{**identity(f),'rows':[{'family':r['Family'],'role':r['Role']} for r in f['rows']]},
        'ablationChanges':[{'label':label,'changePP':float(Decimal(str(score))-base)} for label,score in zip(ab['variants'],ab['wape'])]}

def build_payload(root=ROOT):
    sources=load_sources(root);d=sources['capstone_summary.json'];op=sources['warehouse_operations.json'];methods=sources['final_research_methods.json']
    experiments=[]
    for e in d['experiments']:
        eid=e['id'];rows=op['metric_tables'][eid] if eid in ('rolling','annual') else [{'Model':m,'WAPE (%)':v} for m,v in zip(e['models'],e['wape'])]
        models=[{'id':model_id(eid,row['Model']),'label':row['Model'],'scores':{key:row[source] for key,source in METRICS.items() if source in row}} for row in rows]
        assert len({m['id'] for m in models})==len(models)
        baseline=next(m for m in models if m['label'] in ('Overall Naive','Naive','Seasonal Naive'))
        available=list(models[0]['scores']);summaries={}
        for metric in available:
            best=min(models,key=lambda m:m['scores'][metric]);b=Decimal(str(baseline['scores'][metric]));v=Decimal(str(best['scores'][metric]))
            summaries[metric]={'bestModelId':best['id'],'best':float(v),'baseline':float(b),'relativeReduction':float(((b-v)/b*100).quantize(Decimal('.01'),rounding=ROUND_HALF_EVEN)) if b else None,'absoluteReductionPP':float(b-v) if metric=='wape' else None}
        experiments.append({'id':eid,'label':LABELS[eid],'cohort':e['scope'],'informationRule':e['protocol'],'source':op['sources'][eid] if eid in ('rolling','annual') else e['reference'],'metrics':available,'baselineId':baseline['id'],'models':models,'summaries':summaries})
    rolling=next(e for e in d['experiments'] if e['id']=='rolling')
    mapping={'Naive':'Overall Naive','SARIMA':'Overall SARIMA Refined - Rolling','Random Forest':'Warehouse RF - Aggregated','XGBoost':'Warehouse XGBoost - Aggregated'}
    models=[{'id':model_id('rolling',mapping[n]),'label':n,'wape':v} for n,v in zip(rolling['models'],rolling['wape'])]
    detail=next(e for e in experiments if e['id']=='rolling')
    for m in models:assert next(x for x in detail['models'] if x['id']==m['id'])['scores']['wape']==m['wape']
    wapes=dict(zip(rolling['models'],rolling['wape']));improvement=float(Decimal(str(wapes['Naive']))-Decimal(str(wapes['XGBoost'])))
    assert (wapes['XGBoost'],wapes['Naive'],improvement)==(12.48,19.0,6.52) and '51 matched weeks' in rolling['scope']
    ci=d['advanced']['interval'];alerts=d['advanced']['alerts'];facts=d['dataset']
    workstreams=[]
    route_ids={'Forecast Horizons':'forecast-horizons','Numerical Stability':'numerical-stability','Model Strategies':'model-strategies','Research Validation':'research-validation'}
    for name,slug in route_ids.items():
        p=methods['pages'][name]
        workstreams.append({'id':slug,'title':name,'question':p['objective'],'interpretation':p['interpretation'],'limitations':p['limitations'].removeprefix('Research limitations:').strip(),'design':[{'title':x,'body':y} for x,y in p['flow']],'references':p['sources'],'evidence':'methodology-only'})
    return {'schemaVersion':8,'phase8':phase8_payload(d,op,methods),'batch6':batch6_payload(methods),'batch5':batch5_payload(methods),'batch4':batch4_payload(methods),'batch3':batch3_payload(d,op),'batch2':batch2_payload(d),'batch1':batch1_payload(d,op),'evidencePolicy':'public-only','provenance':{'sourceVersion':'Frozen authored reporting v1','sources':[{'name':n,'sha256':h} for n,h in sorted(FROZEN.items())]},
      'overview':{'cohort':rolling['scope'],'informationRule':rolling['protocol'],'source':rolling['reference'],'weeks':51,'bestWape':wapes['XGBoost'],'baselineWape':wapes['Naive'],'improvementPP':improvement,'models':models,
        'dataset':{'name':'Historical Product Demand','records':facts['original_records'],'products':facts['products'],'warehouses':facts['warehouses'],'categories':facts['categories'],'period':'2012–2016 complete modeling years'},
        'interval':{'target':ci['target'],'observed':ci['observed'],'covered':ci['covered'],'observations':ci['observations'],'cohort':ci['scope'],'source':ci['reference'],'warehouses':[{'name':n,'coverage':v,'observations':count} for n,v,count in zip(ci['warehouses'],ci['coverage'],ci['warehouse_observations'])]},
        'alerts':{'precision':alerts['precision'],'recall':alerts['recall'],'falseAlerts':alerts['triggered']-alerts['captured'],'captured':alerts['captured'],'triggered':alerts['triggered'],'observations':alerts['observations'],'cohort':alerts['scope'],'source':alerts['reference']}},
      'experiments':experiments,'research':{'question':methods['pages']['Research Overview']['objective'],'context':methods['pages']['Research Overview']['context'],'limitations':methods['pages']['Research Overview']['limitations'],'datasets':[{'id':k,'description':v} for k,v in methods['datasets'].items()],'workstreams':workstreams}}

def payload_bytes(root=ROOT):return (json.dumps(build_payload(root),ensure_ascii=False,sort_keys=True,indent=2,allow_nan=False)+'\n').encode('utf-8')

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--check',action='store_true');args=parser.parse_args();raw=payload_bytes()
    if args.check:
        if not OUTPUT.is_file() or OUTPUT.read_bytes()!=raw:raise SystemExit('Public presentation export is stale or modified. Run export_public_data.py.')
        print('Public presentation contract verified: four frozen sources; deterministic allowlisted bytes.')
    else:
        OUTPUT.parent.mkdir(parents=True,exist_ok=True);OUTPUT.write_bytes(raw);print('Exported approved public presentation model:',len(raw),'bytes; SHA-256',hashlib.sha256(raw).hexdigest())

if __name__=='__main__':main()
