"""Public schema, provenance, metric and cache-boundary regressions."""
from copy import deepcopy
from dataclasses import replace
from hashlib import sha256
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

import reporting_assets as assets
from reporting_assets import PublicArtifactError
from research_registry import (experiments, require_comparable, relative_error_reduction,
                               derived_f1, alert_confusion, percent, reported_score)


class PublicArtifactTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.payloads={name:(assets.ASSETS/name).read_bytes() for name in assets.ASSET_NAMES}
        cls.data={name:json.loads(raw) for name,raw in cls.payloads.items()}

    def validate(self,name,data):
        raw=json.dumps(data,allow_nan=True).encode()
        schema=(assets.ROOT/'schemas'/name.replace('.json','.schema.json')).read_bytes()
        return assets._parse_verified(raw,name,sha256(raw).hexdigest(),schema)

    def test_all_approved_reports_and_cross_references(self):
        verified=assets.verify_public_reports()
        self.assertEqual(set(verified),set(assets.ASSET_NAMES))
        for name in assets.ASSET_NAMES:self.assertEqual(verified[name]['sha256'],sha256(self.payloads[name]).hexdigest())

    def test_duplicate_keys_and_nonfinite_json_are_rejected(self):
        for raw in (b'{"a":1,"a":2}',b'{"a":NaN}',b'{"a":Infinity}',b'\xff',b'{'):
            with self.subTest(raw=raw),self.assertRaises(PublicArtifactError):assets.strict_json(raw,'test')

    def test_missing_fields_invalid_types_and_unknown_fields_are_rejected(self):
        name=assets.ASSET_NAMES[0]
        for mutate in (lambda d:d.pop('experiments'),lambda d:d['dataset'].update(original_records=True),
                       lambda d:d.update(private_scores=[1]),lambda d:d['dataset'].update(modeling_rows=None)):
            d=deepcopy(self.data[name]);mutate(d)
            with self.subTest(mutate=mutate),self.assertRaises(PublicArtifactError):self.validate(name,d)

    def test_wape_can_exceed_one_hundred(self):
        name=assets.ASSET_NAMES[0];d=deepcopy(self.data[name]);d['experiments'][0]['wape'][0]=145.8
        self.assertEqual(self.validate(name,d)['experiments'][0]['wape'][0],145.8)

    def test_negative_error_or_unmatched_models_are_rejected(self):
        name=assets.ASSET_NAMES[0]
        for mutate in (lambda d:d['experiments'][0]['wape'].pop(),lambda d:d['experiments'][0]['wape'].__setitem__(0,-1),
                       lambda d:d['advanced']['warehouse']['XGBoost'].__setitem__(0,-1),
                       lambda d:d['advanced']['ablation']['wape'].__setitem__(0,-1)):
            d=deepcopy(self.data[name]);mutate(d)
            with self.subTest(mutate=mutate),self.assertRaises(PublicArtifactError):self.validate(name,d)

    def test_population_and_interval_and_alert_invariants(self):
        name=assets.ASSET_NAMES[0]
        mutations=(lambda d:d['dataset'].update(original_records=10),
            lambda d:d['advanced']['interval'].update(observed=101),
            lambda d:d['advanced']['interval'].update(covered=207),
            lambda d:d['advanced']['interval']['warehouse_observations'].__setitem__(0,0),
            lambda d:d['advanced']['alerts'].update(captured=25),
            lambda d:d['advanced']['alerts'].update(triggered=0))
        for mutate in mutations:
            d=deepcopy(self.data[name]);mutate(d)
            with self.subTest(mutate=mutate),self.assertRaises(PublicArtifactError):self.validate(name,d)

    def test_nonfinite_overflow_is_rejected_after_json_parsing(self):
        name=assets.ASSET_NAMES[0];d=deepcopy(self.data[name]);d['experiments'][0]['wape'][0]=float('inf')
        with self.assertRaises(PublicArtifactError):self.validate(name,d)

    def test_archive_dates_and_weekly_horizon_must_match(self):
        name=assets.ASSET_NAMES[1]
        for update in ({'start':'invalid'},{'end':'2017-03-18'},{'horizon_weeks':13},{'origin':'2017-01-02'}):
            d=deepcopy(self.data[name]);d['archive'].update(update)
            with self.subTest(update=update),self.assertRaises(PublicArtifactError):self.validate(name,d)

    def test_only_public_asset_names_can_be_loaded(self):
        for name in ('../private.json','data.csv','manifest.json'):
            with self.subTest(name=name),self.assertRaises(PublicArtifactError):assets.load_public_asset(name)

    def test_cached_values_are_copies_and_file_tampering_invalidates(self):
        name=assets.ASSET_NAMES[0]
        first,_=assets.load_public_asset(name);first['dataset']['original_records']=0
        self.assertNotEqual(assets.load_public_asset(name)[0]['dataset']['original_records'],0)
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);shutil.copytree(assets.ASSETS,root,dirs_exist_ok=True)
            assets.load_public_asset(name,root)
            (root/name).write_bytes(self.payloads[name]+b' ')
            with self.assertRaisesRegex(PublicArtifactError,'integrity_mismatch'):assets.load_public_asset(name,root)

    def test_manifest_inventory_and_malformed_paths_fail_safely(self):
        for update in ({'assets':[{'path':[]}]*3},{'schema_version':True},{'assets':[]},{'references':{}},{'exhibits':None},{'exhibits':[{'id':[]}]}):
            with tempfile.TemporaryDirectory() as folder:
                root=Path(folder);m=json.loads((assets.ASSETS/'manifest.json').read_bytes());m.update(update)
                (root/'manifest.json').write_text(json.dumps(m),encoding='utf-8')
                with self.assertRaises(PublicArtifactError):assets.read_manifest(root)

    def test_missing_oversized_and_linked_reports_fail_safely(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder)
            with self.assertRaises(PublicArtifactError):assets._read_file(root,'missing.json')
            (root/'large.json').write_bytes(b'x'*(assets.MAX_BYTES+1))
            with self.assertRaisesRegex(PublicArtifactError,'oversized_report'):assets._read_file(root,'large.json')
            with patch.object(Path,'is_symlink',return_value=True):
                with self.assertRaisesRegex(PublicArtifactError,'linked_report'):assets._read_file(root,'file.json')

    def test_safe_diagnostics_do_not_echo_payload_or_path(self):
        with self.assertRaises(PublicArtifactError) as caught:assets.strict_json(b'private-test-marker','public')
        self.assertNotIn('private-test-marker',str(caught.exception))
        self.assertEqual(caught.exception.code,'invalid_json')

    def test_comparisons_reject_protocol_dataset_and_cohort_changes(self):
        registry=experiments(self.data[assets.ASSET_NAMES[0]]);original=registry['rolling']
        require_comparable(original,original)
        for other in (registry['m5'],registry['annual'],replace(original,cohort='different cohort')):
            with self.subTest(other=other.id),self.assertRaises(ValueError):require_comparable(original,other)

    def test_reduction_deterioration_zero_and_invalid_denominators(self):
        self.assertEqual(relative_error_reduction(20,15),25)
        self.assertEqual(relative_error_reduction(20,25),-25)
        self.assertIsNone(relative_error_reduction(0,5))
        for value in (-1,float('nan'),True):
            with self.subTest(value=value),self.assertRaises(ValueError):relative_error_reduction(value,1)
        self.assertEqual(percent(float('inf')),'Unavailable')

    def test_f1_and_confusion_are_derived_from_counts_only(self):
        alerts=self.data[assets.ASSET_NAMES[0]]['advanced']['alerts']
        self.assertEqual(alert_confusion(alerts),{'captured':24,'false_alerts':178,'missed':0,'correct_non_alerts':5})
        self.assertAlmostEqual(derived_f1(alerts),21.2389380531)
        self.assertIsNone(derived_f1({'captured':0,'actual_high':0,'triggered':0,'observations':10}))
        with self.assertRaises(ValueError):alert_confusion(alerts|{'captured':25})
        self.assertEqual(reported_score(self.data[assets.ASSET_NAMES[0]],'rolling','XGBoost'),12.48)


class DeploymentContractTests(unittest.TestCase):
    def test_minimal_stage_copies_exact_public_bytes_and_excludes_private_modules(self):
        from verify_public_stage import prepare_stage,RUNTIME_FILES
        with tempfile.TemporaryDirectory() as folder:
            stage=Path(folder)/'runtime'
            self.assertEqual(prepare_stage(stage),25)
            actual={p.relative_to(stage).as_posix() for p in stage.rglob('*') if p.is_file()}
            self.assertEqual(actual,RUNTIME_FILES)
            for name in (*assets.ASSET_NAMES,'manifest.json'):
                self.assertEqual((stage/'public_reporting'/name).read_bytes(),(assets.ASSETS/name).read_bytes())
            self.assertFalse((stage/'data_loading.py').exists())
            self.assertFalse((stage/'forecast_horizons_data.py').exists())
            self.assertFalse(list(stage.rglob('*.csv')))
            self.assertFalse(list(stage.rglob('*.ipynb')))
            with self.assertRaises(FileExistsError):prepare_stage(stage)

    def test_launcher_addresses_ports_and_invalid_values(self):
        from run_dashboard import launch_settings
        self.assertEqual(launch_settings('local',{}),('127.0.0.1',8507))
        self.assertEqual(launch_settings('preview',{'PORT':'18721'}),('127.0.0.1',18721))
        self.assertEqual(launch_settings('render',{'PORT':'10000'}),('0.0.0.0',10000))
        for value in ('','0','65536','12.5','-1','１２３','10000;command'):
            with self.subTest(value=value),self.assertRaises(ValueError):launch_settings('render',{'PORT':value})

    def test_linked_source_and_secret_patterns_fail_without_echoing_values(self):
        from verify_public_stage import verify_source,redacted_findings
        with tempfile.TemporaryDirectory() as folder,patch.object(Path,'is_symlink',return_value=True):
            (Path(folder)/'linked.py').write_text('pass',encoding='utf-8')
            with self.assertRaisesRegex(ValueError,'Linked source entry'):verify_source(Path(folder))
        findings=redacted_findings('password = "fixture-only-value"')
        self.assertEqual(findings,[('credential assignment',1)])


class IndependentAuditArtifactTests(unittest.TestCase):
    def test_invalid_schema_returns_sanitized_artifact_error(self):
        name=assets.ASSET_NAMES[0];raw=(assets.ASSETS/name).read_bytes()
        for schema in (b'{"type":"invalid-type"}',b'{"required":5}'):
            with self.subTest(schema=schema),self.assertRaisesRegex(PublicArtifactError,'invalid_schema'):
                assets._parse_verified(raw,name,sha256(raw).hexdigest(),schema)

    def test_stage_validates_the_schemas_it_will_copy(self):
        from verify_public_stage import SOURCE_FILES,prepare_stage
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder)/'source';root.mkdir()
            for name in SOURCE_FILES:
                target=root/name;target.parent.mkdir(parents=True,exist_ok=True)
                shutil.copyfile(assets.ROOT/name,target)
            (root/'schemas/capstone_summary.schema.json').write_text('{"type":"invalid-type"}',encoding='utf-8')
            with self.assertRaisesRegex(PublicArtifactError,'invalid_schema'):
                prepare_stage(Path(folder)/'stage',root)
            self.assertFalse((Path(folder)/'stage').exists())

    def test_documented_local_virtual_environment_is_not_staged(self):
        from verify_public_stage import SOURCE_FILES,prepare_stage,verify_source
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder)/'source';root.mkdir()
            for name in SOURCE_FILES:
                target=root/name;target.parent.mkdir(parents=True,exist_ok=True)
                shutil.copyfile(assets.ROOT/name,target)
            env=root/'.venv';env.mkdir();(env/'pyvenv.cfg').write_text('test environment',encoding='utf-8')
            self.assertEqual(verify_source(root),SOURCE_FILES)
            stage=Path(folder)/'stage';self.assertEqual(prepare_stage(stage,root),25)
            self.assertFalse((stage/'.venv').exists())

    def test_coverage_target_and_local_counts_cannot_contradict_headline(self):
        name=assets.ASSET_NAMES[0]
        for mutate in (lambda d:d['coverage'].update(target=95),
                       lambda d:d['advanced']['interval']['coverage'].__setitem__(0,80.0)):
            data=json.loads((assets.ASSETS/name).read_bytes());mutate(data);raw=json.dumps(data).encode()
            schema=(assets.ROOT/'schemas/capstone_summary.schema.json').read_bytes()
            with self.subTest(mutate=mutate),self.assertRaises(PublicArtifactError):
                assets._parse_verified(raw,name,sha256(raw).hexdigest(),schema)


if __name__=='__main__':unittest.main()
