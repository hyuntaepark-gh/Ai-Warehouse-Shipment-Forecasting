"""Public boundary regressions for the frontend presentation export."""
import hashlib
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

FRONTEND=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(FRONTEND));sys.path.insert(0,str(FRONTEND.parent))
from export_public_data import ROOT,FROZEN,METRICS,OUTPUT,build_payload,load_sources,payload_bytes,strict_json,batch4_payload,batch5_payload,batch6_payload
from scripts.audit_artifact import audit
from verify_public_stage import SOURCE_FILES,RUNTIME_FILES,prepare_stage,verify_source

class PublicExportTests(unittest.TestCase):
    def test_deterministic_export_matches_reviewed_bytes(self):
        self.assertEqual(payload_bytes(),payload_bytes());self.assertEqual(OUTPUT.read_bytes(),payload_bytes())
    def test_four_frozen_inputs_remain_exact(self):
        for name,pin in FROZEN.items():self.assertEqual(hashlib.sha256((ROOT/'public_reporting'/name).read_bytes()).hexdigest(),pin)
    def test_overview_values_and_cohort(self):
        d=build_payload()['overview'];self.assertEqual((d['bestWape'],d['baselineWape'],d['improvementPP'],d['weeks']),(12.48,19.0,6.52,51));self.assertEqual([m['wape'] for m in d['models']],[19.0,13.05,12.82,12.48]);self.assertEqual(d['interval']['observations'],207);self.assertIn('warehouse',d['interval']['cohort'])
    def test_every_model_score_matches_its_cleared_source(self):
        source=load_sources();original=source['capstone_summary.json']['experiments'];op=source['warehouse_operations.json']
        for e in build_payload()['experiments']:
            raw=next(x for x in original if x['id']==e['id']);rows=op['metric_tables'][e['id']] if e['id'] in ('rolling','annual') else [{'Model':m,'WAPE (%)':v} for m,v in zip(raw['models'],raw['wape'])]
            self.assertEqual([m['label'] for m in e['models']],[r['Model'] for r in rows]);self.assertEqual(e['cohort'],raw['scope'])
            for model,row in zip(e['models'],rows):self.assertEqual(model['scores'],{key:row[name] for key,name in METRICS.items() if name in row})
    def test_unsupported_metrics_are_not_created(self):
        for e in build_payload()['experiments']:
            if e['id'] in ('m5','recursive'):
                self.assertEqual(e['metrics'],['wape']);self.assertTrue(all(set(m['scores'])=={'wape'} for m in e['models']))
    def test_research_is_metadata_not_quantitative_results(self):
        r=build_payload()['research']
        def visit(x):
            self.assertNotIsInstance(x,(int,float))
            if isinstance(x,dict):
                for k,v in x.items():self.assertNotIn(k,('scores','withheld','predictions','residuals','p_values'));visit(v)
            elif isinstance(x,list):
                for v in x:visit(v)
        visit(r);self.assertEqual(len(r['workstreams']),4)
    def test_changed_and_missing_sources_fail_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder=Path(tmp)/'public_reporting';folder.mkdir()
            for name in FROZEN:shutil.copyfile(ROOT/'public_reporting'/name,folder/name)
            target=folder/'capstone_summary.json';target.write_bytes(target.read_bytes()+b' ')
            with self.assertRaises(ValueError):build_payload(Path(tmp))
            target.unlink()
            with self.assertRaises(FileNotFoundError):build_payload(Path(tmp))
    def test_duplicate_nonfinite_values_rejected(self):
        for raw in (b'{"x":1,"x":2}',b'{"x":NaN}',b'{"x":1e999}'):
            with self.assertRaises(ValueError):strict_json(raw)
    def test_python_runtime_excludes_frontend(self):
        self.assertEqual(len(RUNTIME_FILES),15);self.assertFalse(any(n.startswith('frontend/') for n in RUNTIME_FILES))
        with tempfile.TemporaryDirectory() as tmp:
            dest=Path(tmp)/'runtime';self.assertEqual(prepare_stage(dest),15);self.assertFalse((dest/'frontend').exists())
    def test_build_scan_vendor_exception_is_narrow(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);(root/'data').mkdir();(root/'data/pilot.json').write_bytes(payload_bytes());shutil.copyfile(ROOT/'assets/brand-mark.svg',root/'brand-mark.svg')
            chunk=root/'_next/static/chunks/turbopack-test.js';chunk.parent.mkdir(parents=True)
            literal=chr(34)+'x'+':/'+chr(34)
            chunk.write_text('const base='+literal,encoding='utf-8');self.assertEqual(audit(root)['files'],3)
            for text in ('const base='+literal+'; const p='+chr(34)+'C:'+chr(92)*2+'Users'+chr(92)*2+'fixture-private'+chr(34), 'const token='+chr(34)+'ghp_'+'A'*36+chr(34)):
                chunk.write_text(text,encoding='utf-8')
                with self.assertRaises(ValueError):audit(root)
            chunk.unlink();(root/'app.js').write_text('const base='+literal,encoding='utf-8')
            with self.assertRaises(ValueError):audit(root)
    def test_build_scan_rejects_unexpected_data_and_maps(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);(root/'data').mkdir();(root/'data/pilot.json').write_bytes(payload_bytes());shutil.copyfile(ROOT/'assets/brand-mark.svg',root/'brand-mark.svg')
            for name in ('data/private.json','private.csv','app.js.map'):
                p=root/name;p.write_text('{}',encoding='utf-8')
                with self.assertRaises(ValueError):audit(root)
                p.unlink()
    def test_existing_pilot_sections_are_byte_equivalent(self):
        d=build_payload();keys=['overview','experiments','research','provenance'];raw=json.dumps({k:d[k] for k in keys},sort_keys=True,ensure_ascii=False).encode()
        self.assertEqual(hashlib.sha256(raw).hexdigest(),'168936b006f0a217cb8aaa614e2cb75cf2809b101305ccd185e376d00520f31c')
    def test_foundation_populations_preserve_distinct_source_counts(self):
        src=load_sources()['capstone_summary.json'];f=build_payload()['batch1']['foundation']
        self.assertEqual([p['count'] for p in f['population']],[src['dataset']['original_records'],src['methodology']['population']['dated_observations'],src['dataset']['modeling_rows']])
        self.assertEqual([p['id'] for p in f['population']],['original','dated','modeling']);self.assertEqual(len(f['stages']),6)
        self.assertFalse(any('count' in x for x in f['stages'][3:]));self.assertEqual(f['populationSource'],src['methodology']['references']['population']);self.assertEqual([x['field'] for x in f['definitions']],src['methodology']['fields']);self.assertEqual([x['preparedRole'] for x in f['definitions']],['Categorical product ID','A/C/J/S group','Category group','Parsed weekly chronology','Signed numeric target; shipment proxy'])
    def test_every_quality_count_population_and_decision_is_exact(self):
        src=load_sources()['capstone_summary.json']['methodology'];f=build_payload()['batch1']['foundation']
        for q,original in zip(f['quality'],src['preparation']):
            self.assertEqual({k:q[k] for k in ['check','counts','decision']},{k:original[k] for k in ['check','counts','decision']});self.assertEqual(q['source'],original['reference'])
        self.assertEqual(f['quality'][3]['counts'],[{'value':10469,'population':'raw records'},{'value':5899,'population':'dated records'}])
        self.assertEqual([(x['name'],x['role'],x['scope']) for x in f['datasets']],[tuple(x) for x in src['dataset_roles']]);self.assertEqual([(x['name'],x['role']) for x in f['features']],[tuple(x) for x in src['features']])
    def test_variability_and_training_diagnostics_match_all_source_values(self):
        src=load_sources()['warehouse_operations.json'];t=build_payload()['batch1']['trends'];v=src['volatility'];season=src['seasonality']
        self.assertEqual([(x['id'],x['cv']) for x in t['warehouses']],list(zip(v['warehouses'],v['cv'])));self.assertEqual(t['population'],v['population']);self.assertEqual(t['source'],v['reference'])
        for key,original in [('stlStrength','stl_strength'),('lag52Correlation','lag52_autocorrelation'),('trainingWeeks','training_observations'),('testWeeks','test_observations'),('population','population'),('source','reference')]:self.assertEqual(t['seasonality'][key],season[original])
    def test_batch1_does_not_export_raw_or_restricted_arrays(self):
        batch=build_payload()['batch1'];self.assertEqual(set(batch),{'foundation','trends'});self.assertEqual(set(batch['trends']),{'warehouses','population','source','seasonality'});self.assertEqual(set(batch['foundation']['cfs']),{'status','metric','restriction'})
        def visit(x):
            if isinstance(x,dict):
                for k,v in x.items():self.assertNotIn(k,('predictions','residuals','dates','raw_records','heatmap','withheld','p_values','csv','records'));visit(v)
            elif isinstance(x,list):
                for v in x:visit(v)
        visit(batch)
    def test_accepted_five_page_payload_is_preserved(self):
        d=build_payload();prior={k:d[k] for k in ('overview','experiments','research','provenance','batch1','evidencePolicy')};self.assertEqual(hashlib.sha256(json.dumps(prior,sort_keys=True,ensure_ascii=False).encode()).hexdigest(),'a8f7136b77c033492556ffc4bd1c6428d9e8c9d2efa7f615c80c074ebbc5a750')
    def test_every_local_warehouse_score_and_count_matches_source(self):
        src=load_sources()['capstone_summary.json']['advanced']['warehouse'];e=build_payload()['batch2']['explorer'];self.assertEqual(e['scope'],src['scope']);self.assertEqual(e['source'],src['reference']);self.assertEqual(e['models'],['Naive','Random Forest','XGBoost'])
        for i,w in enumerate(e['warehouses']):
            self.assertEqual((w['id'],w['observations']),(src['warehouses'][i],src['observations'][i]));self.assertEqual(w['scores'],{m:src[m][i] for m in e['models']});self.assertEqual(w['bestModel'],min(e['models'],key=lambda m:src[m][i]))
        self.assertEqual([w['observations'] for w in e['warehouses']],[52,52,51,52]);self.assertNotIn('networkWape',e)
    def test_interval_methods_preserve_original_populations(self):
        src=load_sources()['capstone_summary.json']['advanced']['interval'];ci=build_payload()['batch2']['reliability']['interval']
        for k in ['target','observed','covered','observations']:self.assertEqual(ci[k],src[k])
        self.assertEqual([(w['id'],w['coverage'],w['observations']) for w in ci['warehouses']],list(zip(src['warehouses'],src['coverage'],src['warehouse_observations'])));self.assertEqual(ci['quantileObserved'],src['quantile_separate_observed']);self.assertNotIn('quantileObservations',ci);self.assertEqual(ci['scope'],src['scope']);self.assertEqual(ci['source'],src['reference'])
    def test_all_category_years_and_annual_means_are_exact(self):
        src=load_sources()['capstone_summary.json']['category'];cat=build_payload()['batch2']['reliability']['category']
        for i,y in enumerate(cat['years']):self.assertEqual(y,{'id':src['years'][i],'scores':{m:src[m][i] for m in ['Seasonal Naive','XGBoost']}})
        self.assertEqual(cat['means'],src['mean']);self.assertEqual((cat['scope'],cat['protocol'],cat['source']),(src['scope'],src['protocol'],src['reference']))
    def test_every_feature_removal_variant_retains_mean_aggregation(self):
        src=load_sources()['capstone_summary.json']['advanced']['ablation'];a=build_payload()['batch2']['reliability']['ablation'];self.assertEqual([(v['label'],v['wape']) for v in a['variants']],list(zip(src['variants'],src['wape'])));self.assertEqual(a['scope'],src['scope']);self.assertIn('not pooled WAPE',a['scope']);self.assertEqual(a['source'],src['reference'])
    def test_alert_outcomes_match_existing_python_research_function(self):
        from capstone_summary import alert_outcomes
        src=load_sources()['capstone_summary.json']['advanced']['alerts'];a=build_payload()['batch2']['reliability']['alerts'];original=alert_outcomes(src);counts={r['id'].replace('-','_'):r['count'] for r in a['outcomes']};self.assertEqual(counts,original);self.assertEqual(sum(counts.values()),207);self.assertEqual(counts,{'captured':24,'false_alerts':178,'missed':0,'correct_non_alerts':5})
        for key,old in [('observations','observations'),('actualHigh','actual_high'),('triggered','triggered'),('captured','captured'),('recall','recall'),('precision','precision'),('scope','scope'),('source','reference')]:self.assertEqual(a[key],src[old])
    def test_batch2_excludes_private_traces_and_invented_quantile_details(self):
        b=build_payload()['batch2'];self.assertEqual(set(b),{'explorer','reliability'});self.assertEqual(len(b['reliability']['validation']),5)
        def visit(x):
            if isinstance(x,dict):
                for k,v in x.items():self.assertNotIn(k,('dates','predictions','residuals','bounds','lower','upper','p_values','shap','withheld','quantileWarehouses','quantileTarget','quantileObservations'));visit(v)
            elif isinstance(x,list):
                for v in x:visit(v)
        visit(b)
    def test_accepted_seven_page_data_remains_exact(self):
        d=build_payload();old={k:d[k] for k in ('overview','experiments','research','provenance','evidencePolicy','batch1','batch2')};self.assertEqual(hashlib.sha256(json.dumps(old,sort_keys=True,ensure_ascii=False).encode()).hexdigest(),'413a6ba92c0ed5b6514cd76954cc9ceba5b825922a695b5f39245667cf2bdfa1');self.assertEqual(d['batch2']['reliability']['category']['means']['Seasonal Naive'],20.68)
    def test_outlook_exhibits_preserve_every_source_model_order_and_score(self):
        src=load_sources()['capstone_summary.json']['experiments'];p=build_payload();self.assertEqual([x['id'] for x in p['batch3']['outlook']['protocols']],['rolling','annual','recursive'])
        for e in p['batch3']['outlook']['protocols']:
            raw=next(x for x in src if x['id']==e['id']);self.assertEqual([(m['label'],m['wape']) for m in e['models']],list(zip(raw['models'],raw['wape'])));self.assertEqual((e['title'],e['scope'],e['informationRule'],e['source']),(raw['title'],raw['scope'],raw['protocol'],raw['reference']))
        self.assertEqual([len(x['models']) for x in p['batch3']['outlook']['protocols']],[4,3,2]);self.assertEqual([len(x['models']) for x in p['experiments'] if x['id'] in ('rolling','annual')],[9,8])
    def test_outlook_protocol_horizons_and_populations_are_not_interchanged(self):
        protocols=build_payload()['batch3']['outlook']['protocols'];self.assertEqual([(p['id'],p['horizonWeeks'],p['observations'],p['observationUnit']) for p in protocols],[('rolling',1,51,'network-weeks'),('annual',52,52,'network-weeks'),('recursive',12,36,'warehouse-weeks')]);self.assertIn('Warehouse J is excluded',protocols[2]['informationRule']);self.assertIn('Warehouse J excluded',protocols[2]['cohortLabel'])
    def test_archive_metadata_is_exact_without_forecast_quantities(self):
        o=load_sources()['warehouse_operations.json'];a=build_payload()['batch3']['outlook']['archive'];self.assertEqual({k:a[k] for k in ['origin','start','end','status']},{k:o['archive'][k] for k in ['origin','start','end','status']});self.assertEqual(a['horizonWeeks'],o['archive']['horizon_weeks']);self.assertEqual(a['source'],o['sources']['archive']);self.assertEqual(set(a),{'origin','start','end','status','horizonWeeks','source'});self.assertEqual((a['origin'],a['start'],a['end']),('2016-12-25','2017-01-01','2017-03-19'))
    def test_all_saved_scenario_labels_multipliers_and_weights_match_source(self):
        src=load_sources()['warehouse_operations.json'];p=build_payload()['batch3']['planning'];self.assertEqual([(s['label'],s['demandMultiplier'],s['underforecastWeight'],s['overforecastWeight']) for s in p['scenarios']],[(s['Scenario'],s['Demand multiplier'],s['Underforecast weight'],s['Overforecast weight']) for s in src['scenario_assumptions']]);self.assertEqual(p['scenarioSource'],src['sources']['scenario']);self.assertEqual([s['id'] for s in p['scenarios']],['baseline','demand-10','demand-20'])
    def test_scenarios_contain_assumptions_only_and_do_not_mutate_evidence(self):
        d=build_payload();before=json.dumps(d['batch2'],sort_keys=True);p=d['batch3']['planning'];self.assertEqual(set(p),{'scenarios','scenarioSource','monitoring','monitoringSource'});self.assertEqual(len(p['monitoring']),4)
        for s in p['scenarios']:self.assertEqual(set(s),{'id','label','demandMultiplier','underforecastWeight','overforecastWeight'})
        p['scenarios'][0]['demandMultiplier']=99;self.assertEqual(json.dumps(d['batch2'],sort_keys=True),before);self.assertEqual(build_payload()['batch3']['planning']['scenarios'][0]['demandMultiplier'],1)
        def visit(x):
            if isinstance(x,dict):
                for k,v in x.items():self.assertNotIn(k,('predictions','quantities','lower','upper','residuals','simulation','savings','loss_outputs','withheld'));visit(v)
            elif isinstance(x,list):
                for v in x:visit(v)
        visit(d['batch3'])
    def test_accepted_nine_page_data_remains_identical(self):
        d=build_payload();old={k:d[k] for k in ('overview','experiments','research','provenance','evidencePolicy','batch1','batch2','batch3')};self.assertEqual(hashlib.sha256(json.dumps(old,sort_keys=True,ensure_ascii=False).encode()).hexdigest(),'ced5c44a98a90fdfb9200f726afbcfb99cab216d7a85cd4051b4d344b13c2430');self.assertEqual(d['batch2']['reliability']['category']['means']['Seasonal Naive'],20.68)
    def test_horizon_public_metadata_and_sources_match_original(self):
        src=load_sources()['final_research_methods.json'];page=src['pages']['Forecast Horizons'];h=build_payload()['batch4']['horizons']
        for key in ('objective','context','interpretation','limitations'):self.assertEqual(h[key],page[key])
        self.assertEqual([(d['id'],d['description']) for d in h['datasets']],[(k,src['datasets'][k]) for k in ('M5','Favorita')]);self.assertEqual([(x['title'],x['body']) for x in h['flow']],[tuple(x) for x in page['flow']]);self.assertEqual(h['sources'],page['sources']);self.assertEqual(h['protocol'],'V2')
        table=next(t for t in page['tables'] if t['id']=='FR-HZ-METRICS');self.assertEqual(h['metricsTable']['source'],table['source']);self.assertEqual(h['metricsTable']['title'],table['title']);self.assertEqual(h['metricsTable']['rows'],[{'field':r['Field'],'meaning':r['Meaning'],'comparisonRule':r['Comparison rule']} for r in table['rows']]);self.assertEqual(h['selectionTable']['source'],next(t for t in page['tables'] if t['id']=='FR-HZ-SELECTION')['source'])
    def test_all_ten_horizon_contexts_match_original_selected_rows(self):
        from final_research_reporting import selected_rows
        h=build_payload()['batch4']['horizons'];self.assertEqual(h['supportedHorizons'],[1,4,12,26,52]);self.assertEqual({(c['dataset'],c['horizonWeeks']) for c in h['configurations']},{(d,w) for d in ('M5','Favorita') for w in (1,4,12,26,52)})
        for c in h['configurations']:
            original=selected_rows('Forecast Horizons',[],c['dataset'],c['horizonWeeks'],'V3');self.assertEqual(c['rows'],[{'setting':r['Setting'],'selectedDesign':r['Selected design']} for r in original])
    def test_horizon_export_allows_numeric_design_parameters_only(self):
        h=build_payload()['batch4']['horizons']
        def visit(x,path=''):
            if isinstance(x,(int,float)):
                self.assertTrue(path.startswith('supportedHorizons.') or path.endswith('.horizonWeeks'),path)
            elif isinstance(x,dict):
                for k,v in x.items():self.assertNotIn(k,('scores','values','counts','predictions','intervals','confidence_intervals','sample_counts','withheld','exhibits','p_values'));visit(v,path+'.'+k if path else k)
            elif isinstance(x,list):
                for i,v in enumerate(x):visit(v,path+'.'+str(i))
        visit(h);self.assertTrue(all(isinstance(v,str) for row in h['metricsTable']['rows'] for v in row.values()))
    def test_horizon_allowlist_drops_private_canaries_before_serialization(self):
        import copy
        src=load_sources()['final_research_methods.json'];expected=batch4_payload(src);tampered=copy.deepcopy(src);p=tampered['pages']['Forecast Horizons'];p['withheld']=['PRIVATE_CANARY_DO_NOT_SERIALIZE'];p['scores']={'M5':999};p['tables'][0]['rows'][0]['sample_count']=987654321;tampered['exhibits']={'private':'PRIVATE_CANARY_DO_NOT_SERIALIZE'};result=batch4_payload(tampered);self.assertEqual(result,expected);raw=json.dumps(result);self.assertNotIn('PRIVATE_CANARY',raw);self.assertNotIn('987654321',raw)
    def test_horizon_mask_and_wape_definitions_remain_distinct(self):
        h=build_payload()['batch4']['horizons'];rows=h['metricsTable']['rows'];self.assertEqual([r['field'] for r in rows],['wape','mean_origin_wape','origins, stores, store_weeks','overlapping / nonoverlapping origins']);self.assertIn('Pooled absolute error',rows[0]['meaning']);self.assertIn('Arithmetic mean of origin-level',rows[1]['meaning']);self.assertIn('do not substitute',rows[1]['comparisonRule']);self.assertIn('complete_all_origins',rows[0]['comparisonRule']);self.assertIn('no interpolation',rows[2]['comparisonRule']);self.assertIn('independent samples',rows[3]['comparisonRule']);self.assertIn('changed cohorts',h['limitations'])
    def test_accepted_ten_page_data_remains_identical(self):
        d=build_payload();old={k:d[k] for k in ('overview','experiments','research','provenance','evidencePolicy','batch1','batch2','batch3','batch4')};self.assertEqual(hashlib.sha256(json.dumps(old,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest(),'fb7b736c322a4c310e983d36f16be23db63fe25147df2e9ecbdc6c964b154696');self.assertEqual(d['batch2']['reliability']['category']['means']['Seasonal Naive'],20.68)
    def test_stability_metadata_and_flow_match_public_source(self):
        src=load_sources()['final_research_methods.json'];p=src['pages']['Numerical Stability'];s=build_payload()['batch5']['stability']
        for key in ('objective','context','interpretation','limitations','sources'):self.assertEqual(s[key],p[key])
        self.assertEqual(s['datasets'],[{'id':k,'description':src['datasets'][k]} for k in ('M5','Favorita')]);self.assertEqual([(x['title'],x['body']) for x in s['flow']],[tuple(x) for x in p['flow']])
    def test_stability_five_configurations_and_four_conditions_match_exactly(self):
        p=load_sources()['final_research_methods.json']['pages']['Numerical Stability'];s=build_payload()['batch5']['stability']
        for key,id,mapping in [('componentsTable','FR-NS-COMPONENTS',{'configuration':'Configuration','meaning':'Meaning'}),('checksTable','FR-NS-CHECKS',{'check':'Check','requiredEvidence':'Required evidence'})]:
            table=next(t for t in p['tables'] if t['id']==id);self.assertEqual({k:s[key][k] for k in ('id','title','source')},{k:table[k] for k in ('id','title','source')});self.assertEqual(s[key]['rows'],[{new:row[old] for new,old in mapping.items()} for row in table['rows']])
        self.assertEqual([r['configuration'] for r in s['componentsTable']['rows']],['FullControl','NoLog','NoStoreScale','NoStandardization','NoUpperCap']);self.assertEqual(len(s['checksTable']['rows']),4)
    def test_stability_context_registry_supports_exactly_fifty_designs(self):
        import itertools
        s=build_payload()['batch5']['stability'];self.assertEqual(s['supportedHorizons'],[1,4,12,26,52]);contexts=list(itertools.product([d['id'] for d in s['datasets']],s['supportedHorizons'],[r['configuration'] for r in s['componentsTable']['rows']]));self.assertEqual(len(set(contexts)),50);self.assertEqual(set(contexts),set(itertools.product(('M5','Favorita'),(1,4,12,26,52),('FullControl','NoLog','NoStoreScale','NoStandardization','NoUpperCap'))))
    def test_stability_numeric_design_parameters_only(self):
        s=build_payload()['batch5']['stability']
        def visit(x,path=''):
            if isinstance(x,(int,float)):self.assertTrue(path.startswith('supportedHorizons.'),path)
            elif isinstance(x,dict):
                for k,v in x.items():self.assertNotIn(k,('scores','deltas','counts','failure_counts','success_percentages','rankings','interactions','withheld','exhibits'));visit(v,path+'.'+k if path else k)
            elif isinstance(x,list):
                for i,v in enumerate(x):visit(v,path+'.'+str(i))
        visit(s)
    def test_stability_allowlist_removes_private_canaries_before_serialization(self):
        import copy
        src=load_sources()['final_research_methods.json'];expected=batch5_payload(src);tampered=copy.deepcopy(src);p=tampered['pages']['Numerical Stability'];p['withheld']=['PRIVATE_CANARY_DO_NOT_EXPORT'];p['scores']={'private':987654321};p['failure_counts']=987654321;p['success_percentages']=987654321
        for table in p['tables']:
            table['private_result']='PRIVATE_CANARY_DO_NOT_EXPORT'
            for row in table['rows']:row['numerical_delta']=987654321
        result=batch5_payload(tampered);self.assertEqual(result,expected);raw=json.dumps(result);self.assertNotIn('PRIVATE_CANARY',raw);self.assertNotIn('987654321',raw)
    def test_stability_correction_ablation_and_failed_row_claims_remain_distinct(self):
        s=build_payload()['batch5']['stability'];checks=s['checksTable']['rows'];self.assertIn('V1 → V2',s['context']);self.assertIn('V3 removes one component',s['context']);self.assertIn('pinned prior run',s['context']);self.assertIn('target keys, actuals and masks',s['context']);self.assertIn('Same saved complete-case reference as V2',checks[1]['requiredEvidence']);self.assertIn('zero failed eligible rows',checks[2]['requiredEvidence']);self.assertIn('complete successful fraction',checks[2]['requiredEvidence']);self.assertIn('null',checks[3]['requiredEvidence']);self.assertIn('not a factorial design',s['limitations']);self.assertIn('failed-row subset cannot be ranked',s['limitations']);self.assertIn('Single removals do not estimate component interactions',s['interpretation'])
    def test_accepted_eleven_page_data_remains_identical(self):
        d=build_payload();old={k:v for k,v in d.items() if k not in ('schemaVersion','batch6','phase8')};self.assertEqual(hashlib.sha256(json.dumps(old,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest(),'68ef2c4f9ee015357ea07cf5daf08c50ea348de9ce3f257085d218b6ad76eb57');self.assertEqual(d['batch2']['reliability']['category']['means']['Seasonal Naive'],20.68)
    def test_batch6_metadata_and_references_match_original(self):
        src=load_sources()['final_research_methods.json'];b=build_payload()['batch6']
        for key,name in [('strategies','Model Strategies'),('validation','Research Validation')]:
            for field in ('objective','context','interpretation','limitations','sources'):self.assertEqual(b[key][field],src['pages'][name][field])
            self.assertEqual(b[key]['datasets'],[{'id':k,'description':src['datasets'][k]} for k in ('M5','Favorita')])
    def test_strategy_family_table_preserves_all_six_definitions(self):
        src=load_sources()['final_research_methods.json']['pages']['Model Strategies'];raw=next(t for t in src['tables'] if t['id']=='FR-MS-FAMILIES');t=build_payload()['batch6']['strategies']['familiesTable'];self.assertEqual({k:t[k] for k in ('id','title','source')},{k:raw[k] for k in ('id','title','source')});self.assertEqual(t['rows'],[{'strategy':r['Strategy'],'rule':r['Rule']} for r in raw['rows']])
    def test_all_four_strategy_contexts_match_original_selected_rows(self):
        from final_research_reporting import selected_rows
        s=build_payload()['batch6']['strategies'];self.assertEqual([p['id'] for p in s['protocols']],['V3','R16']);seen=set()
        for p in s['protocols']:
            for c in p['contexts']:
                raw=selected_rows('Model Strategies',[],c['dataset'],52,p['id']);self.assertEqual(c['rows'],[{'setting':r['Setting'],'selectedDesign':r['Selected design']} for r in raw]);self.assertEqual(p['candidates'],raw[1]['Selected design'].split(', '));seen.add((c['dataset'],p['id']))
        self.assertEqual(seen,{(d,p) for d in ('M5','Favorita') for p in ('V3','R16')})
    def test_strategy_candidate_rosters_and_eligibility_never_pool(self):
        s=build_payload()['batch6']['strategies'];v,r=s['protocols'];self.assertEqual(v['candidates'],['HorizonOnly','HorizonRegime','EqualWeight','SeasonalBlend','DevConvexBlend','DirectPooledHGB','DirectRidge','RecursiveRidge']);self.assertEqual(r['candidates'],['MetaHardClassifier','MetaLossBlend','HorizonOnly','HorizonRegime','EqualWeight','SeasonalBlend','DevConvexBlend']);self.assertFalse(set(v['candidates'])&{'MetaHardClassifier','MetaLossBlend'});self.assertFalse(set(r['candidates'])&{'DirectPooledHGB','DirectRidge','RecursiveRidge'});self.assertIn('eligible development windows',r['contexts'][0]['rows'][2]['selectedDesign']);self.assertIn('non-estimable meta-model has no score',s['limitations'])
    def test_validation_evidence_and_protocol_rows_preserve_exact_field_meanings(self):
        page=load_sources()['final_research_methods.json']['pages']['Research Validation'];v=build_payload()['batch6']['validation']
        for field,id in [('evidenceTable','FR-RV-EVIDENCE'),('protocolTable','FR-RV-PROTOCOL')]:
            raw=next(t for t in page['tables'] if t['id']==id);self.assertEqual({k:v[field][k] for k in ('id','title','source')},{k:raw[k] for k in ('id','title','source')})
            if field=='evidenceTable':expected=[{'evidence':r['Evidence'],'establishes':r['Establishes'],**({'doesNotEstablish':r['Does not establish']} if 'Does not establish' in r else {'currentClaim':r['Current claim']})} for r in raw['rows']]
            else:expected=[{'item':r['Item'],'protocol':r['Protocol']} for r in raw['rows']]
            self.assertEqual(v[field]['rows'],expected)
        self.assertEqual([('doesNotEstablish' in r,'currentClaim' in r) for r in v['evidenceTable']['rows']],[(True,False),(True,False),(False,True),(False,True)])
    def test_all_eight_inference_contexts_keep_family_block_and_leakage_rules(self):
        import itertools
        v=build_payload()['batch6']['validation'];self.assertEqual(v['families'],['V3','R19']);self.assertEqual(v['blockLengths'],[2,4]);self.assertEqual(len(list(itertools.product(v['datasets'],v['families'],v['blockLengths']))),8);rules={r['item']:r['protocol'] for r in v['protocolTable']['rows']};self.assertIn('5,000 draws',rules['Bootstrap']);self.assertIn('2 primary and 4 sensitivity',rules['Bootstrap']);self.assertIn('full estimable primary block-2 family',rules['Multiplicity']);self.assertIn('V3 and R19 separate',rules['Multiplicity']);self.assertIn('95%',rules['Interval interpretation']);self.assertIn('12 disjoint origins',rules['Replication threshold']);self.assertIn('6 blocks',rules['Replication threshold']);self.assertIn('selection rules frozen before outer scoring',rules['Leakage prevention']);self.assertIn('actuals observed since earlier origins',rules['Rolling evaluation']);self.assertIn('method-minus-comparator',v['interpretation']);self.assertIn('Negative paired WAPE difference',v['interpretation'])
    def test_batch6_numeric_design_parameters_only_without_empirical_results(self):
        def visit(x,path=''):
            if isinstance(x,(int,float)):self.assertTrue(path.startswith('validation.blockLengths.'),path)
            elif isinstance(x,dict):
                for k,v in x.items():self.assertNotIn(k,('scores','effects','p_values','confidence_intervals','rankings','winners','counts','private','withheld','exhibits'));visit(v,path+'.'+k if path else k)
            elif isinstance(x,list):
                for i,v in enumerate(x):visit(v,path+'.'+str(i))
        visit(build_payload()['batch6'])
    def test_batch6_allowlist_drops_private_canaries_before_serialization(self):
        import copy
        src=load_sources()['final_research_methods.json'];expected=batch6_payload(src);tampered=copy.deepcopy(src)
        for name in ('Model Strategies','Research Validation'):
            p=tampered['pages'][name];p['withheld']=['PRIVATE_CANARY'];p['scores']={'private':987654321};p['effects']=987654321;p['p_values']=[987654321]
            for t in p['tables']:
                t['private']='PRIVATE_CANARY'
                for r in t['rows']:r['confidence_intervals']='PRIVATE_CANARY'
        result=batch6_payload(tampered);self.assertEqual(result,expected);raw=json.dumps(result);self.assertNotIn('PRIVATE_CANARY',raw);self.assertNotIn('987654321',raw)
    def test_unreviewed_frontend_source_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            for name in SOURCE_FILES:
                target=root/name;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/name,target)
            (root/'frontend/unreviewed.csv').write_text('unapproved',encoding='utf-8')
            with self.assertRaisesRegex(ValueError,'Unexpected source entry'):verify_source(root)

if __name__=='__main__':unittest.main()
