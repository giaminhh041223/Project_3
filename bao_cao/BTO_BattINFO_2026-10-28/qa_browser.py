from pathlib import Path
import json
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
checks = []
errors = []
requests = []
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={'width':1440,'height':1000}, device_scale_factor=1)
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.on('request', lambda r: requests.append(r.url) if r.url.startswith(('https://','http://')) else None)
    for name in ['index.html','BAO_CAO_CHI_TIET.html','GALLERY_HINH_GOC.html','demo/index.html']:
        page.goto((ROOT/name).as_uri())
        page.wait_for_load_state('load')
        missing = page.locator('main img[src]').evaluate_all('(nodes)=>nodes.filter(n=>!n.complete||n.naturalWidth===0).map(n=>n.src)')
        checks.append({'name':name,'images_loaded':not missing,'missing_images':missing})
        if name == 'GALLERY_HINH_GOC.html':
            page.locator('main img').first.click()
            checks.append({'name':'gallery_zoom_opens','pass':page.locator('dialog').evaluate('(d)=>d.open')})
            page.locator('#zoom-in').click()
            checks.append({'name':'gallery_zoom_125_percent','pass':page.locator('#zoom-img').evaluate('(i)=>i.style.width')=='125%'})
            page.locator('#zoom-close').click()
        if name == 'demo/index.html':
            page.select_option('#scenario','scope')
            page.locator('[data-mode="raw"]').click()
            page.locator('[data-rack="2"]').click()
            checks.append({'name':'scope_raw_68_attempts_0_physical','pass':'68' in page.locator('#comparison').inner_text() and page.locator('#comparison tr').count()==3})
            page.locator('[data-mode="ontology"]').click()
            checks.append({'name':'ontology_scope_rejected','pass':'Tạm dừng' in page.locator('#trace').inner_text()})
        page.screenshot(path=str(ROOT/'qa'/('browser-'+name.replace('/','-')+'.png')),full_page=False)
    browser.close()
result={'checks':checks,'javascript_errors':errors,'http_requests':requests,'scope':'Local rendered-artifact checks; no deployment or physical-system acceptance.'}
(ROOT/'qa/browser_checks.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(result,ensure_ascii=False,indent=2))
assert not errors and not requests
assert all(c.get('pass',c.get('images_loaded',True)) for c in checks)
