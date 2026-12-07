"""Exercise the real public-report runtime on Linux without study inputs."""
import argparse
from http.cookies import SimpleCookie
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import time
import urllib.error
import urllib.request
from unittest.mock import patch

PROTECTED=('capstone_final_outputs','foundation_summaries','final_research_exports','local_research_sources',
           'data_loading.py','forecast_horizons_data.py','model_strategies_data.py')


def wait_health(port,server):
    start=time.perf_counter();deadline=start+120
    while time.perf_counter()<deadline:
        if server is not None and server.poll() is not None:raise RuntimeError('Public server exited during startup.')
        try:
            with urllib.request.urlopen(f'http://127.0.0.1:{port}/_stcore/health',timeout=2) as response:
                if response.status==200:return round(time.perf_counter()-start,3)
        except OSError:time.sleep(.2)
    raise RuntimeError('Health endpoint did not become ready.')


def live_session(port):
    from streamlit.proto.BackMsg_pb2 import BackMsg
    from streamlit.proto.ForwardMsg_pb2 import ForwardMsg
    from websockets.sync.client import connect
    base=f'127.0.0.1:{port}';cookie=SimpleCookie()
    with urllib.request.urlopen(f'http://{base}/_stcore/health',timeout=5) as response:
        for value in response.headers.get_all('Set-Cookie',[]):cookie.load(value)
    token=cookie['_streamlit_xsrf'].value
    headers={'Cookie':'; '.join(f'{name}={item.coded_value}' for name,item in cookie.items())}
    request=BackMsg();request.rerun_script.SetInParent()
    charts=0;tables=0;markdown=[];types=set()
    with connect(f'ws://{base}/_stcore/stream',origin=f'http://{base}',subprotocols=['streamlit',token],
                 additional_headers=headers,open_timeout=30,max_size=20_000_000) as channel:
        channel.send(request.SerializeToString())
        for _ in range(1500):
            frame=ForwardMsg.FromString(channel.recv(timeout=120));kind=frame.WhichOneof('type')
            if kind=='script_finished':break
            if kind!='delta' or not frame.delta.HasField('new_element'):continue
            element=frame.delta.new_element;types.add(element.WhichOneof('type'))
            if element.HasField('plotly_chart'):charts+=1
            if element.HasField('markdown'):
                markdown.append(element.markdown.body);tables+=element.markdown.body.count('<table')
        else:raise RuntimeError('Live report did not finish.')
    assert charts==9 and tables==10,(charts,tables)
    assert not types.intersection({'download_button','exception','arrow_data_frame'})
    text='\n'.join(markdown)
    assert 'AI Warehouse Shipment Forecasting' in text
    for value in ('12.48%','12.35%','4.57%','90.82%'):assert value in text,value
    return {'charts':charts,'tables':tables,'four_headline_values':True,'exceptions':0,'downloads':0}


def navigation_check(root):
    from streamlit.testing.v1 import AppTest
    from navigation import ROUTES,RESEARCH_ROUTES,LABELS
    expected={'Executive Overview':9,'Historical Demand':1,'Warehouse Analytics':2,'Model Comparison':5,
              'Future Forecasting':3,'Operational Insights':2,'Model Validation':4,'Data Foundation':2}
    results=[]
    with patch('pandas.read_csv',side_effect=AssertionError('Raw CSV access is forbidden in the public runtime')):
        app=AppTest.from_file(str(root/'app.py')).run(timeout=180)
        assert not app.exception
        for route in ROUTES:
            started=time.perf_counter();app.sidebar.button(key='nav_'+route).click().run(timeout=180)
            assert not app.exception,[x.message for x in app.exception]
            assert len(app.get('plotly_chart'))==expected.get(route,0),route
            assert not app.get('download_button') and not app.get('dataframe')
            if route in RESEARCH_ROUTES:
                assert not app.metric
                assert any('numerical results restricted' in item.value for item in app.markdown)
            elif route!='Executive Overview':assert app.title[0].value==LABELS[route]
            results.append({'route':route,'charts':len(app.get('plotly_chart')),'metrics':len(app.metric),
                            'tables':sum('<table' in x.value for x in app.markdown),
                            'elapsed_ms':round((time.perf_counter()-started)*1000,2)})
    return results


def inaccessible_files(port,root):
    from deployment.page_publication import cfs_area_plan
    files=list(cfs_area_plan().files)+['capstone_final_outputs/private.csv','local_research_sources/private.ipynb',
                                    'public_reporting/capstone_summary.json','app.py']
    checked=0
    for filename in files:
        for prefix in ('','media/','app/static/'):
            try:
                with urllib.request.urlopen(f'http://127.0.0.1:{port}/{prefix}{filename}',timeout=10) as response:
                    # Streamlit SPA fallback is not a file download.
                    assert response.headers.get_content_type()=='text/html'
            except urllib.error.HTTPError as error:assert error.code==404,error.code
            checked+=1
    return checked


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--runtime',type=Path,default=Path.cwd())
    parser.add_argument('--port',type=int,default=int(os.environ.get('PORT','18721')))
    parser.add_argument('--existing-server',action='store_true')
    parser.add_argument('--output',type=Path)
    args=parser.parse_args();root=args.runtime.resolve(strict=True)
    if sys.platform!='linux' or sys.version_info[:3]!=(3,12,10):raise RuntimeError('Use the planned Linux Python 3.12.10 runtime.')
    if not 1<=args.port<=65535:raise ValueError('Invalid port.')
    os.chdir(root);sys.path.insert(0,str(root));os.environ.update(PORT=str(args.port),WIQ_RELEASE_MODE='public')
    for key in ('CAPSTONE_DATA_DIR','FINAL_RESEARCH_DATA_DIR'):os.environ.pop(key,None)
    for name in PROTECTED:assert not (root/name).exists(),name
    assert not list(root.rglob('*.csv')) and not list(root.rglob('*.ipynb'))
    from reporting_assets import verify_public_reports
    verified=verify_public_reports()
    server=None
    try:
        if not args.existing_server:
            server=subprocess.Popen([sys.executable,'run_dashboard.py','render'],cwd=root,env=os.environ.copy())
        health=wait_health(args.port,server)
        listen=f'00000000:{args.port:04X}'
        assert any(row.split()[1:4:2]==[listen,'0A'] for row in Path('/proc/net/tcp').read_text().splitlines()[1:])
        live=live_session(args.port)
        pages=navigation_check(root)
        blocked=inaccessible_files(args.port,root)
        subprocess.run([sys.executable,'-m','pip','check'],check=True,capture_output=True,text=True)
        result={'platform':sys.platform,'python':platform.python_version(),'uid':os.getuid(),'assigned_port':args.port,
                'listen_ipv4':'0.0.0.0','health_http':200,'health_wait_seconds':health,'live_websocket':live,
                'routes':pages,'verified_reports':verified,'static_url_probes':blocked,'raw_csv_reads':0,'pip_check':'passed'}
        if args.output:args.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
        print(json.dumps(result,indent=2),flush=True)
    finally:
        if server is not None:
            server.terminate()
            try:server.wait(timeout=15)
            except subprocess.TimeoutExpired:server.kill();server.wait(timeout=5)


if __name__=='__main__':main()
