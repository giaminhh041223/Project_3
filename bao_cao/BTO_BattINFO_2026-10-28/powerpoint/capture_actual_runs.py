from pathlib import Path
from datetime import datetime, timezone, timedelta
import hashlib
import json
import shutil
import subprocess
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
RUN = HERE/'evidence/demo_live_run'
RUN.mkdir(parents=True, exist_ok=False)
for name in ['simulator.py','test_simulator.py','run_checks.py','index.html','app.js','style.css','README.md','metrics_legend.json']:
    shutil.copy2(ROOT/'demo'/name, RUN/name)
shutil.copytree(ROOT/'demo/reference_terms', RUN/'reference_terms')
python = ROOT.parents[1]/'.venv-bto/Scripts/python.exe'
logs = {}
for script in ['simulator.py','run_checks.py']:
    result = subprocess.run([str(python),'-X','utf8',str(RUN/script)],cwd=RUN,capture_output=True,text=True,encoding='utf-8',check=True)
    (RUN/(script+'.stdout.txt')).write_text(result.stdout,encoding='utf-8')
    (RUN/(script+'.stderr.txt')).write_text(result.stderr,encoding='utf-8')
    logs[script]={'returncode':result.returncode,'stdout':script+'.stdout.txt'}

captures=[]
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True)
    page=browser.new_page(viewport={'width':1600,'height':1000},device_scale_factor=1.5)
    for figure in ['9','10','11']:
        page.goto('http://127.0.0.1:8874/?figure='+figure)
        page.get_by_role('button',name='Chạy truy vấn',exact=True).click()
        page.wait_for_load_state('networkidle')
        assert page.locator('.summary').count()==1
        image=HERE/'assets'/('BTO_live_query_'+figure+'.png')
        page.locator('main').screenshot(path=str(image))
        (HERE/'evidence'/('BTO_live_query_'+figure+'.html')).write_text(page.content(),encoding='utf-8')
        captures.append({'type':'actual_local_query_execution','figure':figure,'image':image.relative_to(HERE).as_posix(),'result':page.locator('.summary').inner_text(),'sha256':hashlib.sha256(image.read_bytes()).hexdigest()})
    page.goto((RUN/'index.html').as_uri())
    for scenario,mode,rack in [('nominal','ontology',0),('units','raw',0),('units','ontology',0),('scope','raw',2),('scope','ontology',2),('missing','ontology',3)]:
        page.select_option('#scenario',scenario)
        page.locator(f'[data-mode="{mode}"]').click()
        page.locator(f'[data-rack="{rack}"]').click()
        page.locator('#timeline').fill('76')
        page.locator('#timeline').dispatch_event('input')
        image=HERE/'assets'/f'demo_live_{scenario}_{mode}.png'
        page.locator('.experiment-layout').screenshot(path=str(image))
        captures.append({'type':'actual_local_simulator_display','synthetic':True,'scenario':scenario,'mode':mode,'step':76,'image':image.relative_to(HERE).as_posix(),'sha256':hashlib.sha256(image.read_bytes()).hexdigest()})
    page.select_option('#scenario','nominal')
    page.locator('[data-mode="ontology"]').click()
    page.locator('#timeline').fill('48')
    page.locator('#timeline').dispatch_event('input')
    page.locator('.visual-panel').screenshot(path=str(HERE/'assets/demo_live_3d_panel.png'))
    browser.close()
report={'captured_at':datetime.now(timezone(timedelta(hours=7))).isoformat(timespec='seconds'),'logs':logs,'captures':captures,'boundary':'Screenshots of actual local executions. 3D plant data are synthetic, not photographs or measurements of physical BESS.'}
(HERE/'evidence/CAPTURE_MANIFEST.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(report,ensure_ascii=False,indent=2))
