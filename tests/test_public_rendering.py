"""Real Streamlit render contracts and supported-control behavior."""
from hashlib import sha256
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from streamlit.testing.v1 import AppTest
from navigation import ROUTES,RESEARCH_ROUTES,LABELS
from reporting_assets import ROOT,PublicArtifactError
from platform_theme import MODEL_COLORS,apply_chart_theme
import plotly.graph_objects as go

CONTRACT=json.loads((ROOT/'tests/fixtures/public_render_contract.json').read_bytes())
MIN_TABLES={'Research Overview':4,'Forecast Horizons':3,'Numerical Stability':3,'Model Strategies':4,
            'Research Validation':3,'Executive Overview':10,'Historical Demand':2,'Warehouse Analytics':2,
            'Model Comparison':7,'Future Forecasting':4,'Operational Insights':4,'Model Validation':6,'Data Foundation':6}


def fingerprint(spec):
    traces=[{key:trace[key] for key in CONTRACT['trace_fields'] if key in trace} for trace in spec['data']]
    return sha256(json.dumps(traces,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode()).hexdigest()


def new_app(route='Executive Overview'):
    app=AppTest.from_file(str(ROOT/'app.py'))
    app.session_state['navigation']=route
    return app.run(timeout=60)


class PublicRenderingTests(unittest.TestCase):
    def assert_clean(self,app):
        self.assertFalse(app.exception,[x.message for x in app.exception])
        self.assertFalse(app.get('download_button'))
        self.assertFalse(app.get('dataframe'))

    def test_all_thirteen_routes_preserve_public_chart_data_and_metrics(self):
        with patch('pandas.read_csv',side_effect=AssertionError('No private CSV inputs')):
            for route in ROUTES:
                with self.subTest(route=route):
                    app=new_app(route);self.assert_clean(app)
                    actual=[fingerprint(json.loads(x.proto.spec)) for x in app.get('plotly_chart')]
                    self.assertEqual(actual,CONTRACT['routes'][route]['chart_data_sha256'])
                    self.assertEqual([[x.label,x.value] for x in app.metric],CONTRACT['routes'][route]['metrics'])
                    self.assertGreaterEqual(sum('<table' in x.value for x in app.markdown),MIN_TABLES[route])
                    self.assertTrue(any(x.value.startswith('Source:') for x in app.caption))
                    if route in RESEARCH_ROUTES:
                        self.assertFalse(app.metric);self.assertFalse(app.get('plotly_chart'))
                        self.assertTrue(any('numerical results restricted' in item.value for item in app.markdown))

    def test_every_selectbox_option_renders_without_exposing_restricted_results(self):
        with patch('pandas.read_csv',side_effect=AssertionError('No private CSV inputs')):
            for route in ROUTES:
                app=new_app(route)
                controls=[(x.key,len(x.options)) for x in app.selectbox]
                for key,count in controls:
                    for index in range(count):
                        with self.subTest(route=route,key=key,index=index):
                            app.selectbox(key=key).select_index(index).run(timeout=60)
                            self.assert_clean(app)
                            if route in RESEARCH_ROUTES:
                                self.assertFalse(app.get('plotly_chart'));self.assertFalse(app.metric)

    def test_warehouse_empty_subset_and_naive_controls(self):
        for route,key,naive in (('Executive Overview','cap_advanced_warehouses','cap_advanced_naive'),
                    ('Warehouse Analytics','ops_explorer_warehouses','ops_explorer_naive'),
                    ('Historical Demand','ops_trend_warehouses',None)):
            with self.subTest(route=route):
                app=new_app(route);default=len(app.get('plotly_chart'))
                app.multiselect(key=key).set_value([]).run(timeout=60);self.assert_clean(app)
                self.assertLess(len(app.get('plotly_chart')),default)
                app.multiselect(key=key).set_value(['C']).run(timeout=60);self.assert_clean(app)
                if naive:
                    app.checkbox(key=naive).uncheck().run(timeout=60);self.assert_clean(app)
                    traces=[trace for c in app.get('plotly_chart') for trace in json.loads(c.proto.spec)['data']]
                    warehouse=[t for t in traces if t.get('name')=='XGBoost' and any('Warehouse' in str(x) for x in t.get('y',[]))]
                    self.assertTrue(warehouse)
                    self.assertEqual(warehouse[0]['y'],['Warehouse C'])

    def test_advanced_protocol_controls_change_methodology_without_scores(self):
        app=new_app('Model Strategies')
        app.radio(key='fr_protocol').set_value('R16').run(timeout=60);self.assert_clean(app)
        self.assertTrue(any('R16 adapted meta-models' in x.value for x in app.markdown))
        app=new_app('Research Validation')
        app.radio(key='fr_family').set_value('R19').run(timeout=60)
        app.radio(key='fr_block').set_value(4).run(timeout=60);self.assert_clean(app)
        self.assertTrue(any('Sensitivity block' in x.value for x in app.markdown))
        self.assertTrue(any('R19' in x.value and 'sensitivity analysis' in x.value for x in app.caption))
        self.assertFalse(app.get('plotly_chart'));self.assertFalse(app.metric)

    def test_missing_report_is_explained_and_independent_track_still_works(self):
        with tempfile.TemporaryDirectory() as folder,patch('capstone_summary.ASSETS',Path(folder)):
            app=new_app();self.assert_clean(app)
            self.assertTrue(any('temporarily unavailable' in x.value for x in app.warning))
            self.assertFalse(app.get('plotly_chart'))
            app.sidebar.button(key='nav_Research Overview').click().run(timeout=60)
            self.assert_clean(app);self.assertEqual(app.title[0].value,'Research Overview')
            self.assertFalse(app.warning)

    def test_corrupt_methods_fail_safely_without_breaking_capstone(self):
        with patch('final_research_reporting.load_final_methods',side_effect=PublicArtifactError('integrity_mismatch','final_research_methods.json')):
            app=new_app('Research Overview');self.assert_clean(app)
            self.assertTrue(app.warning);self.assertFalse(app.get('plotly_chart'))
            self.assertFalse(any('Traceback' in x.value for x in app.markdown))
            app.sidebar.button(key='nav_Executive Overview').click().run(timeout=60)
            self.assert_clean(app);self.assertEqual(len(app.get('plotly_chart')),9)

    def test_track_memory_reading_mode_and_back_navigation(self):
        app=new_app('Historical Demand')
        app.sidebar.button(key='nav_Numerical Stability').click().run(timeout=60)
        app.sidebar.button(key='nav_warehouse_track').click().run(timeout=60)
        self.assertEqual(app.title[0].value,LABELS['Historical Demand'])
        app.sidebar.button(key='nav_research_track').click().run(timeout=60)
        self.assertEqual(app.title[0].value,'Numerical Stability')
        app.toggle(key='portfolio_reading_view').set_value(False).run(timeout=60);self.assert_clean(app)
        app.button(key='fr_back_Numerical Stability').click().run(timeout=60)
        self.assertEqual(app.session_state['navigation'],'Executive Overview')

    def test_chart_theme_is_consistent_and_does_not_mutate_values(self):
        figure=go.Figure(go.Bar(name='XGBoost',x=[12.48],y=['2016']))
        themed=apply_chart_theme(figure)
        self.assertEqual(list(themed.data[0].x),[12.48]);self.assertEqual(list(themed.data[0].y),['2016'])
        self.assertEqual(themed.data[0].marker.color,MODEL_COLORS['XGBoost'])


class IndependentAuditRenderingTests(unittest.TestCase):
    def test_demand_variability_finding_tracks_the_selected_warehouses(self):
        app=new_app('Historical Demand')
        app.multiselect(key='ops_trend_warehouses').set_value(['A','S']).run(timeout=60)
        findings=[x.value for x in app.markdown if 'ops-findings' in x.value]
        self.assertTrue(any('S has the highest saved CV and A the lowest' in x for x in findings))
        app.multiselect(key='ops_trend_warehouses').set_value([]).run(timeout=60)
        self.assertFalse(any('highest saved CV' in x.value for x in app.markdown))
        self.assertFalse(app.exception)

    def test_summary_warehouse_evidence_rows_follow_selection(self):
        app=new_app()
        app.multiselect(key='cap_advanced_warehouses').set_value(['C']).run(timeout=60)
        tables=[x.value for x in app.markdown if '<table' in x.value and '>RF</th>' in x.value]
        self.assertEqual(len(tables),1)
        self.assertIn('<td>C</td>',tables[0]);self.assertNotIn('<td>A</td>',tables[0])
        self.assertIn('Across the full reported comparison', '\n'.join(x.value for x in app.markdown))

    def test_baseline_difference_is_labeled_as_error_reduction(self):
        app=new_app('Model Comparison')
        text='\n'.join(x.value for x in app.markdown)
        self.assertIn('Error reduction (pp)',text)
        self.assertNotIn('Change from baseline (pp)',text)
        self.assertIn('+6.52',text)

    def test_one_study_context_and_no_unconditional_cfs_inactive_claim(self):
        app=new_app('Data Foundation')
        self.assertFalse(any('Study boundary.' in x.value for x in app.markdown))
        self.assertFalse(any('inactive for this build' in x.value for x in app.info))
        self.assertTrue(any('exact service, commit and files' in x.value for x in app.info))


class IndependentAuditVisualTests(unittest.TestCase):
    def test_interval_target_annotation_sits_above_the_data_region(self):
        from capstone_summary import advanced_figures,load_reporting
        data,_=load_reporting();figure=advanced_figures(data['advanced'])['interval']
        annotation=next(x for x in figure.layout.annotations if 'target' in x.text)
        self.assertEqual(annotation.yref,'paper');self.assertGreater(annotation.y,1)
        self.assertEqual(annotation.x,data['advanced']['interval']['target'])

    def test_advanced_disclosure_remains_visible_without_repeated_top_banner(self):
        for route in RESEARCH_ROUTES:
            with self.subTest(route=route):
                app=new_app(route)
                self.assertTrue(any('numerical results restricted' in x.value for x in app.markdown))
                self.assertFalse(app.info)
                self.assertFalse(app.get('plotly_chart'));self.assertFalse(app.metric)


class IndependentAuditGrammarTests(unittest.TestCase):
    def test_one_week_configuration_uses_singular_labels(self):
        for route in ('Forecast Horizons','Numerical Stability'):
            app=new_app(route)
            app.selectbox(key='fr_horizon_'+route).set_value(1).run(timeout=60)
            text=' '.join(x.value for x in app.markdown)+ ' '.join(x.value for x in app.caption)
            self.assertNotIn('1 weeks',text);self.assertNotIn('1 steps',text)
            self.assertIn('1 week',text);self.assertFalse(app.exception)


if __name__=='__main__':unittest.main()
