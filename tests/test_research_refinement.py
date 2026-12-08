"""Public UX, frozen research and production-boundary regressions."""
from pathlib import Path
import hashlib,json,tempfile,shutil,unittest
from unittest.mock import patch
from streamlit.testing.v1 import AppTest
from public_assets import load_public,PublicReportUnavailable,_json,FROZEN
from navigation import ROUTES,RESEARCH_ROUTES,SLUGS,resolve_page,LABELS
from research_ui import release_identity
from verify_public_stage import ROOT,SOURCE_FILES,RUNTIME_FILES,prepare_stage,verify_source

def app(route='Executive Overview'):
    test=AppTest.from_file(str(ROOT/'app.py'));test.session_state['navigation']=route
    return test.run(timeout=45)
def text(test):return ' '.join(x.value for x in test.markdown)+ ' '.join(x.value for x in test.caption)
def charts(test):
    out=[]
    for item in test.get('plotly_chart'):
        spec=json.loads(item.proto.spec);data=[{k:t[k] for k in ('type','name','x','y','text','customdata') if k in t} for t in spec['data']]
        out.append(hashlib.sha256(json.dumps(data,sort_keys=True).encode()).hexdigest())
    return out

class PublicAssetTests(unittest.TestCase):
    def test_four_frozen_assets_match(self):
        for name,pin in FROZEN.items():self.assertEqual(hashlib.sha256((ROOT/'public_reporting'/name).read_bytes()).hexdigest(),pin)
    def test_only_public_reports_can_be_loaded(self):
        with self.assertRaises(PublicReportUnavailable):load_public('../private.csv')
        for name in ('capstone_summary.json','warehouse_operations.json','final_research_methods.json'):self.assertTrue(load_public(name)[0])
    def test_missing_and_tampered_reports_fail_safely(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(PublicReportUnavailable) as error:load_public('capstone_summary.json',d)
            self.assertNotIn(d,str(error.exception))
            for file in (ROOT/'public_reporting').iterdir():shutil.copyfile(file,Path(d)/file.name)
            (Path(d)/'capstone_summary.json').write_text('{}')
            with self.assertRaises(PublicReportUnavailable):load_public('capstone_summary.json',d)
    def test_duplicate_and_nonfinite_json_rejected(self):
        for raw in (b'{"x":1,"x":2}',b'{"x":NaN}',b'{"x":1e999}'):
            with self.assertRaises(ValueError):_json(raw)
    def test_public_cache_returns_independent_copies(self):
        d,_=load_public('capstone_summary.json');d['dataset']['warehouses']=999
        self.assertEqual(load_public('capstone_summary.json')[0]['dataset']['warehouses'],4)
    def test_missing_source_renders_availability_and_other_track_survives(self):
        with tempfile.TemporaryDirectory() as d,patch('capstone_summary.ASSETS',Path(d)):
            test=app();self.assertFalse(test.exception);self.assertTrue(test.warning)
            self.assertFalse(test.get('plotly_chart'));self.assertNotIn(d,text(test))
            test.sidebar.button(key='nav_Research Overview').click().run(timeout=30)
            self.assertFalse(test.exception);self.assertFalse(test.warning)

class NavigationAndDisclosureTests(unittest.TestCase):
    def test_readable_direct_identifiers_and_invalid_inputs(self):
        for route in ROUTES:self.assertEqual(resolve_page([SLUGS[route]]),route)
        self.assertIsNone(resolve_page([]))
        for values in (['bad'],['overview','demand-trends'],['../private']):self.assertEqual(resolve_page(values),'Executive Overview')
    def test_query_parameter_load_and_navigation(self):
        test=AppTest.from_file(str(ROOT/'app.py'));test.query_params['page']='warehouse-explorer';test.run(timeout=30)
        self.assertEqual(test.title[0].value,'Warehouse Explorer')
        test.sidebar.button(key='nav_Historical Demand').click().run(timeout=30)
        self.assertEqual(test.query_params['page'],'demand-trends');self.assertEqual(test.title[0].value,'Demand Trends')
    def test_bad_page_has_a_safe_home(self):
        test=AppTest.from_file(str(ROOT/'app.py'));test.query_params['page']='private-file';test.run(timeout=30)
        self.assertFalse(test.exception);self.assertEqual(test.title[0].value,'AI Warehouse Shipment Forecasting')
    def test_advanced_pages_publish_only_methods(self):
        for route in RESEARCH_ROUTES:
            test=app(route);self.assertFalse(test.exception);self.assertFalse(test.get('plotly_chart'));self.assertFalse(test.get('download_button'));self.assertFalse(test.metric)
            self.assertIn('quantitative results restricted',text(test));self.assertNotIn('/ FINAL RESEARCH /',text(test))
    def test_release_identity_never_echoes_arbitrary_environment(self):
        self.assertIsNone(release_identity({'RENDER_GIT_COMMIT':'private-path-or-secret'})['revision'])
        self.assertEqual(release_identity({'RENDER_GIT_COMMIT':'a'*40,'RENDER':'true'})['revision'],'a'*40)
        self.assertIn('Local preview',release_identity({})['context'])

class InteractiveResearchTests(unittest.TestCase):
    def test_overview_defers_the_full_record(self):
        test=app();self.assertEqual(len(test.get('plotly_chart')),1)
        test.selectbox(key='cap_depth').set_value('Complete research record').run(timeout=45)
        self.assertFalse(test.exception);self.assertEqual(len(test.get('plotly_chart')),9)
    def test_full_record_warehouse_rows_follow_selection(self):
        test=app();test.selectbox(key='cap_depth').set_value('Complete research record').run(timeout=45)
        test.multiselect(key='cap_advanced_warehouses').set_value(['C']).run(timeout=30)
        rows=[x.value for x in test.markdown if '>RF</th>' in x.value]
        self.assertEqual(len(rows),1);self.assertIn('<td>C</td>',rows[0]);self.assertNotIn('<td>A</td>',rows[0])
        self.assertIn('Across the full reported comparison',text(test))

    def test_empty_filters_are_not_zero_demand(self):
        for route,key in [('Historical Demand','ops_trend_warehouses'),('Warehouse Analytics','ops_explorer_warehouses')]:
            test=app(route);test.multiselect(key=key).set_value([]).run(timeout=30)
            self.assertFalse(test.exception);self.assertFalse(test.get('plotly_chart'));self.assertTrue(test.info)
    def test_selected_variability_interpretation(self):
        test=app('Historical Demand');test.multiselect(key='ops_trend_warehouses').set_value(['A','S']).run(timeout=30)
        self.assertIn('S has the highest saved CV and A the lowest',text(test))
    def test_every_model_setting_and_metric_is_synchronized(self):
        test=app('Model Comparison')
        for setting in ('rolling','annual','m5','recursive'):
            test.selectbox(key='ops_experiment').set_value(setting).run(timeout=30)
            for metric in test.selectbox(key='ops_performance_metric_'+setting).options:
                test.selectbox(key='ops_performance_metric_'+setting).set_value(metric).run(timeout=30)
                self.assertFalse(test.exception);self.assertEqual(len(test.get('plotly_chart')),1)
    def test_all_secondary_views_render(self):
        for route,key in [('Warehouse Analytics','ops_warehouse_view'),('Model Comparison','ops_model_view'),('Operational Insights','ops_planning_view'),('Model Validation','ops_reliability_view'),('Data Foundation','ops_foundation_view')]:
            test=app(route)
            for value in test.selectbox(key=key).options:
                test.selectbox(key=key).set_value(value).run(timeout=45);self.assertFalse(test.exception,(route,value))
    def test_archived_protocols_remain_historical(self):
        test=app('Future Forecasting')
        for value in ('rolling','annual','recursive'):
            test.selectbox(key='ops_outlook_protocol').set_value(value).run(timeout=30);self.assertFalse(test.exception)
            self.assertIn('2017-01-01',text(test));self.assertIn('no current predictions',' '.join(x.value for x in test.header))
    def test_advanced_controls_change_diagrams_without_scores(self):
        for route in ('Forecast Horizons','Numerical Stability'):
            test=app(route)
            for n in (1,4,12,26,52):
                test.selectbox(key='fr_horizon_'+route).set_value(n).run(timeout=30);self.assertFalse(test.exception);self.assertNotIn('1 weeks',text(test));self.assertFalse(test.get('plotly_chart'))
        test=app('Model Strategies');test.radio(key='fr_protocol').set_value('R16').run(timeout=30);self.assertIn('eligible development windows',text(test))
        test=app('Research Validation');test.radio(key='fr_family').set_value('R19').run(timeout=30);test.radio(key='fr_block').set_value(4).run(timeout=30);self.assertIn('No primary Holm',text(test))
    def test_datasets_configurations_scenarios_and_naive_toggle(self):
        for route in RESEARCH_ROUTES:
            test=app(route)
            for dataset in test.selectbox(key='fr_dataset_'+route).options:
                test.selectbox(key='fr_dataset_'+route).set_value(dataset).run(timeout=30)
                self.assertFalse(test.exception);self.assertFalse(test.get('plotly_chart'))
            if route=='Numerical Stability':
                for value in test.selectbox(key='fr_configuration').options:
                    test.selectbox(key='fr_configuration').set_value(value).run(timeout=30);self.assertIn(value,text(test))
        test=app('Operational Insights');test.selectbox(key='ops_planning_view').set_value('Scenario assumptions').run(timeout=30)
        for scenario in test.selectbox(key='ops_planning_scenario').options:
            test.selectbox(key='ops_planning_scenario').set_value(scenario).run(timeout=30);self.assertFalse(test.exception)
        test=app('Warehouse Analytics');test.checkbox(key='ops_explorer_naive').set_value(False).run(timeout=30)
        self.assertFalse(any(t.get('name')=='Naive' for t in json.loads(test.get('plotly_chart')[0].proto.spec)['data']))

    def test_baseline_chart_datasets_remain_reachable(self):
        expected=json.loads((ROOT/'tests/fixtures/research_chart_baseline.json').read_bytes())['charts'];found=set()
        test=app();test.selectbox(key='cap_depth').set_value('Complete research record').run(timeout=45);found.update(charts(test))
        for route,key in [('Historical Demand',None),('Warehouse Analytics','ops_warehouse_view'),('Model Comparison','ops_model_view'),('Future Forecasting','ops_outlook_protocol'),('Operational Insights','ops_planning_view'),('Model Validation','ops_reliability_view'),('Data Foundation','ops_foundation_view')]:
            test=app(route);found.update(charts(test))
            if key:
                for choice in test.selectbox(key=key).options:
                    test.selectbox(key=key).set_value(choice).run(timeout=45);found.update(charts(test))
            if route=='Model Comparison':
                test.selectbox(key='ops_model_view').set_value('Selected experiment').run(timeout=30)
                test.selectbox(key='ops_experiment').set_value('annual').run(timeout=30);found.update(charts(test))
        missing=[x for x in expected if x['sha256'] not in found]
        self.assertEqual(missing,[])

class StagingTests(unittest.TestCase):
    def test_runtime_is_public_and_minimal(self):
        self.assertEqual(len(RUNTIME_FILES),15)
        for name in RUNTIME_FILES:self.assertFalse(name.endswith(('.csv','.ipynb')))
        self.assertNotIn('deployment/analytics_access.py',RUNTIME_FILES)
        with tempfile.TemporaryDirectory() as d:
            stage=Path(d)/'app';self.assertEqual(prepare_stage(stage),15)
            for name,pin in FROZEN.items():self.assertEqual(hashlib.sha256((stage/'public_reporting'/name).read_bytes()).hexdigest(),pin)
    def test_source_inventory_is_complete(self):self.assertEqual(verify_source(),SOURCE_FILES)

class ProfessionalWorkspaceTests(unittest.TestCase):
    def test_current_pages_use_official_identity_without_old_brand(self):
        for route in ROUTES:
            test=app(route)
            self.assertFalse(test.exception)
            self.assertNotIn('Warehouse IQ',text(test))
            self.assertIn('AI Warehouse',text(test))
            self.assertIn('Shipment Forecasting',text(test))
            if route=='Executive Overview':
                self.assertEqual(test.title[0].value,'AI Warehouse Shipment Forecasting')
                self.assertIn('6.52 pp',text(test))
                self.assertIn('separate task',text(test))

    def test_public_evidence_sort_changes_order_without_changing_values(self):
        test=app()
        select=next(x for x in test.selectbox if x.label=='Order rows by')
        select.set_value('WAPE (%)').run(timeout=30)
        tables=[x.value for x in test.markdown if '<table' in x.value]
        self.assertEqual(len(tables),1)
        table=tables[0]
        self.assertLess(table.index('XGBoost'),table.index('Random Forest'))
        self.assertLess(table.index('Random Forest'),table.index('SARIMA'))
        self.assertLess(table.index('SARIMA'),table.index('Naive'))
        for number in ('12.48','12.82','13.05','19.00'):self.assertIn(number,table)
        self.assertFalse(test.get('download_button'))

    def test_evidence_sort_handles_mixed_and_missing_values_without_invention(self):
        from research_ui import ordered_rows
        rows=[{'Value':'Not available'},{'Value':12.48},{'Value':None},{'Value':4.57}]
        self.assertEqual([r['Value'] for r in ordered_rows(rows,'Value')],[4.57,12.48,'Not available',None])
        self.assertEqual(rows[0]['Value'],'Not available')

    def test_vector_identity_is_self_contained_in_runtime(self):
        from xml.etree import ElementTree
        raw=(ROOT/'assets/brand-mark.svg').read_text(encoding='utf-8')
        vector=ElementTree.fromstring(raw)
        self.assertEqual(vector.attrib['viewBox'],'0 0 48 48')
        self.assertNotIn('<script',raw)
        self.assertNotIn('href=',raw)
        with tempfile.TemporaryDirectory() as d:
            stage=Path(d)/'app';prepare_stage(stage)
            self.assertEqual((stage/'assets/brand-mark.svg').read_bytes(),(ROOT/'assets/brand-mark.svg').read_bytes())

class ReleaseReadinessTests(unittest.TestCase):
    def test_long_axis_labels_wrap_without_changing_chart_data(self):
        import plotly.graph_objects as go
        from research_ui import figure
        names=['Warehouse XGBoost - Aggregated','Overall SARIMA Refined - Rolling','Overall Naive']
        scores=[12.48,13.05,19.0]
        chart=figure(go.Figure(go.Bar(x=scores,y=names,orientation='h')))
        self.assertEqual(list(chart.data[0].y),names)
        self.assertEqual(list(chart.data[0].x),scores)
        self.assertEqual(list(chart.layout.yaxis.tickvals),names)
        self.assertIn('<br>',chart.layout.yaxis.ticktext[0])
        self.assertEqual(chart.layout.yaxis.ticktext[-1],'Overall Naive')

    def test_finding_note_and_evidence_region_have_explicit_labels(self):
        test=app('Historical Demand')
        rendered=' '.join(x.value for x in test.markdown)
        self.assertIn('role="note" aria-label="Key finding"',rendered)
        self.assertIn('aria-label="Evidence table; scroll for all columns"',rendered)

if __name__=='__main__':unittest.main()
