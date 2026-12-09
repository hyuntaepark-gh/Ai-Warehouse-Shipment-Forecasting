"""Focused preservation and scientific-boundary regressions for Phase 8."""
import copy
from decimal import Decimal
import hashlib,json,sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from export_public_data import build_payload,load_sources,phase8_payload,FROZEN,ROOT

class Phase8Tests(unittest.TestCase):
 def test_annual_rows_and_all_columns_match_original(self):
  s=load_sources();op=s['warehouse_operations.json'];a=build_payload()['phase8']['annual']
  expected=[{'model':r['Model'],'wape':r['WAPE (%)'],'mae':r['MAE'],'rmse':r['RMSE'],'year':r['Year'],'trainWeeks':r['Train_Weeks'],'forecastWeeks':r['Forecast_Weeks']} for r in op['metric_tables']['yearly']]
  self.assertEqual(a['yearly'],expected)
  self.assertEqual(a['pooled'],[{'model':r['Model'],'wape':r['WAPE (%)'],'mae':r['MAE'],'rmse':r['RMSE']} for r in op['metric_tables']['pooled']])
  self.assertEqual((a['yearlySource'],a['pooledSource']),(op['sources']['yearly'],op['sources']['pooled']))
 def test_pooled_is_source_value_not_mean_of_annual(self):
  a=build_payload()['phase8']['annual']
  self.assertEqual([(r['model'],r['wape']) for r in a['pooled']],[('ETS',12.79),('TimesFM 3.0',13.43),('Seasonal Naive',13.61)])
  means={m:sum(Decimal(str(r['wape'])) for r in a['yearly'] if r['model']==m)/2 for m in ('ETS','TimesFM 3.0','Seasonal Naive')}
  self.assertNotEqual(Decimal('13.43'),means['TimesFM 3.0'])
  self.assertTrue(all(r['forecastWeeks']==52 and r['trainWeeks']=={2014:104,2015:156}[r['year']] for r in a['yearly']))
  self.assertEqual({(r['year'],r['model']) for r in a['yearly']},{(y,m) for y in (2014,2015) for m in ('TimesFM 3.0','ETS','Seasonal Naive')})
 def test_original_research_tables_are_exact(self):
  src=load_sources()['final_research_methods.json']['pages']['Research Overview']['tables'];d=build_payload()['phase8']
  q=next(t for t in src if t['id']=='FR-OV-QUESTIONS');f=next(t for t in src if t['id']=='FR-OV-MODELS')
  for key,s in [('questions',q),('families',f)]:
   self.assertEqual({k:d[key][k] for k in ('id','title','source')},{k:s[k] for k in ('id','title','source')})
  self.assertEqual(d['questions']['rows'],[{'question':r['Question'],'design':r['Design'],'boundary':r['Boundary']} for r in q['rows']])
  self.assertEqual(d['families']['rows'],[{'family':r['Family'],'role':r['Role']} for r in f['rows']])
 def test_ablation_delta_matches_original_decimal_display(self):
  s=load_sources()['capstone_summary.json']['advanced']['ablation'];base=Decimal(str(s['wape'][0]))
  self.assertEqual(build_payload()['phase8']['ablationChanges'],[{'label':v,'changePP':float(Decimal(str(w))-base)} for v,w in zip(s['variants'],s['wape'])])
 def test_new_export_drops_unapproved_fields_before_serialization(self):
  s=load_sources();d,o,m=(s[n] for n in ('capstone_summary.json','warehouse_operations.json','final_research_methods.json'))
  expected=phase8_payload(d,o,m);d,o,m=copy.deepcopy((d,o,m))
  def inject(v):
   if isinstance(v,dict):
    for child in list(v.values()):inject(child)
    v['private_canary']={'private_score':987654321,'secret':'PRIVATE_CANARY'}
   elif isinstance(v,list):
    for child in v:inject(child)
  for v in (d,o,m):inject(v)
  self.assertEqual(phase8_payload(d,o,m),expected)
  self.assertNotIn('PRIVATE_CANARY',json.dumps(expected))
 def test_frozen_inputs_and_unresolved_mean_preserved(self):
  for n,h in FROZEN.items():self.assertEqual(hashlib.sha256((ROOT/'public_reporting'/n).read_bytes()).hexdigest(),h)
  self.assertEqual(build_payload()['batch2']['reliability']['category']['means']['Seasonal Naive'],20.68)
 def test_new_section_has_only_reviewed_keys(self):
  d=build_payload();self.assertEqual(d['schemaVersion'],8)
  self.assertEqual(set(d['phase8']),{'annual','questions','families','ablationChanges'})
  self.assertEqual(set(d['phase8']['annual']),{'yearly','pooled','yearlySource','pooledSource'})

 def test_package_validator_works_without_new_path_api(self):
  import tempfile
  from deployment.validate_public_data_package import validate_package,digest
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp)/'package';root.mkdir();raw=b'approved-public-fixture';(root/'public.txt').write_bytes(raw)
   plan={'files':{'public.txt':{'bytes':len(raw),'sha256':digest(raw)}}}
   self.assertEqual(validate_package(root,plan),{'public.txt':raw})
   (root/'public.txt').write_bytes(b'changed')
   with self.assertRaises(ValueError):validate_package(root,plan)
 def test_package_validator_rejects_linked_root(self):
  import tempfile
  from deployment.validate_public_data_package import validate_package
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp)/'package';root.mkdir();link=Path(tmp)/'link'
   try:link.symlink_to(root,target_is_directory=True)
   except OSError as e:self.skipTest('Symlink creation unavailable: '+type(e).__name__)
   with self.assertRaises(ValueError):validate_package(link,{'files':{}})

 def test_all_schema7_sections_retain_complete_golden_hash(self):
  prior={k:v for k,v in build_payload().items() if k not in ('schemaVersion','phase8')}
  raw=json.dumps(prior,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
  self.assertEqual(hashlib.sha256(raw).hexdigest(),'65ca7a6bbd851f211627921389be842a9acd93414c9d0e0fde5e672c0eac6a07')

if __name__=='__main__':unittest.main()
