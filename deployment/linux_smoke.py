"""Smoke-test the data-free release in Linux without workstation data."""
import argparse
from http.cookies import SimpleCookie
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import urllib.error
import urllib.request

APP = Path(__file__).resolve().parents[1] / ".render-preview"
PORT = int(os.environ.get("PORT", "18721"))
PROTECTED = ("capstone_final_outputs", "foundation_summaries", "final_research_exports",
             "local_research_sources", "research_overview_sources.json")


def health_check(server):
    started = time.perf_counter()
    url = f"http://127.0.0.1:{PORT}"
    deadline = started + 60
    while time.perf_counter() < deadline:
        if server.poll() is not None:
            raise RuntimeError(f"Streamlit exited during startup ({server.returncode}).")
        try:
            with urllib.request.urlopen(url + "/_stcore/health", timeout=1) as response:
                if response.status == 200:
                    break
        except OSError:
            time.sleep(0.1)
    else:
        raise RuntimeError("The configured port did not become healthy.")
    elapsed = time.perf_counter() - started

    expected = f"00000000:{PORT:04X}"
    with open("/proc/net/tcp", encoding="ascii") as table:
        if not any(row.split()[1:4:2] == [expected, "0A"] for row in table):
            raise RuntimeError("Streamlit is not listening on the requested wildcard IPv4 socket.")
    try:
        with urllib.request.urlopen(url + "/media/nonexistent.csv", timeout=2):
            raise RuntimeError("Unexpected media response.")
    except urllib.error.HTTPError as exc:
        if exc.code != 404:
            raise
    return elapsed


def live_session_check():
    from streamlit.proto.BackMsg_pb2 import BackMsg
    from streamlit.proto.ForwardMsg_pb2 import ForwardMsg
    from websockets.sync.client import connect
    base=f"127.0.0.1:{PORT}";cookie=SimpleCookie()
    with urllib.request.urlopen(f"http://{base}/_stcore/health",timeout=3) as response:
        for value in response.headers.get_all("Set-Cookie",[]):cookie.load(value)
    token=cookie['_streamlit_xsrf'].value if '_streamlit_xsrf' in cookie else ''
    headers={"Cookie":"; ".join(f"{name}={item.coded_value}" for name,item in cookie.items())}
    request=BackMsg();request.rerun_script.SetInParent();counts={};headline=False
    with connect(f"ws://{base}/_stcore/stream",origin=f"http://{base}",subprotocols=["streamlit",token] if token else ["streamlit"],additional_headers=headers,open_timeout=15) as channel:
        channel.send(request.SerializeToString())
        for _ in range(500):
            frame=ForwardMsg.FromString(channel.recv(timeout=30));kind=frame.WhichOneof("type")
            if kind=='script_finished':break
            if kind=='delta' and frame.delta.HasField('new_element'):
                element=frame.delta.new_element;name=element.WhichOneof('type');counts[name]=counts.get(name,0)+1
                headline |= element.HasField('markdown') and '12.48%' in element.markdown.body
        else:raise RuntimeError('Live Streamlit session did not finish')
    assert counts.get('plotly_chart')==1 and headline
    assert not counts.get('exception') and not counts.get('download_button')
    return {'charts':counts['plotly_chart'],'headline_present':headline,'exceptions':0,'downloads':0}


def navigation_check():
    from unittest.mock import patch
    from streamlit.testing.v1 import AppTest
    from navigation import LABELS,ROUTES,RESEARCH_ROUTES
    rows=[];app=AppTest.from_file(str(APP/'app.py')).run(timeout=60)
    with patch('pandas.read_csv',side_effect=AssertionError('Private CSV must not load')) as reads:
        for route in ROUTES:
            started=time.perf_counter();app.sidebar.button(key='nav_'+route).click().run(timeout=60)
            assert not app.exception,route
            assert app.title[0].value==('AI Warehouse Shipment Forecasting' if route=='Executive Overview' else LABELS[route])
            assert not app.get('download_button')
            if route in RESEARCH_ROUTES:assert not app.get('plotly_chart') and not app.metric
            rows.append({'route':route,'charts':len(app.get('plotly_chart')),'tables':sum('<table' in x.value for x in app.markdown),'elapsed_ms':round((time.perf_counter()-started)*1000,2)})
        assert reads.call_count==0
    return rows


def main():
    global APP
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--runtime',type=Path,default=APP);parser.add_argument('--output',type=Path)
    args=parser.parse_args();APP=args.runtime.resolve(strict=True);sys.path.insert(0,str(APP))
    if sys.platform!='linux' or sys.version_info[:3]!=(3,12,10):raise RuntimeError('Use Linux Python3.12.10')
    for name in PROTECTED:
        if (APP/name).exists():raise RuntimeError('Private input present in runtime')
    from public_assets import NAMES,load_public,FROZEN
    for name in NAMES:load_public(name)
    env=os.environ.copy()
    for key in ('CAPSTONE_DATA_DIR','FINAL_RESEARCH_DATA_DIR','PYTHONPATH','PYTHONHOME'):
        env.pop(key,None);os.environ.pop(key,None)
    env.update(PORT=str(PORT),WIQ_RELEASE_MODE='public',PYTHONDONTWRITEBYTECODE='1')
    server=subprocess.Popen([sys.executable,'run_dashboard.py','render'],cwd=APP,env=env)
    try:
        startup=health_check(server);live=live_session_check();routes=navigation_check();probes=0
        for name in ('capstone_final_outputs/tables/common_model_comparison.csv','local_research_sources/analysis.ipynb','final_research_exports/metrics.csv','warehouse-iq-cfs-area.json'):
            for prefix in ('','media/','app/static/'):
                try:
                    with urllib.request.urlopen(f'http://127.0.0.1:{PORT}/{prefix}{name}',timeout=3) as response:
                        assert response.headers.get_content_type()=='text/html'
                except urllib.error.HTTPError as error:assert error.code==404
                probes+=1
        status=Path(f'/proc/{server.pid}/status').read_text();peak=int(next(x.split()[1] for x in status.splitlines() if x.startswith('VmHWM:')))
        result={'platform':sys.platform,'python':'.'.join(map(str,sys.version_info[:3])),'uid':os.getuid(),'assigned_port':PORT,'listen_ipv4':'0.0.0.0','health_http':200,'first_health_seconds':round(startup,3),'live_websocket':live,'routes':routes,'raw_csv_reads':0,'restricted_url_probes':probes,'peak_server_rss_mib':round(peak/1024,1),'frozen_public_hashes':FROZEN}
        if args.output:args.output.write_text(json.dumps(result,indent=2)+'\n')
        print(json.dumps(result,indent=2),flush=True)
    finally:
        server.terminate()
        try:server.wait(timeout=10)
        except subprocess.TimeoutExpired:server.kill();server.wait(timeout=5)

if __name__=='__main__':main()
