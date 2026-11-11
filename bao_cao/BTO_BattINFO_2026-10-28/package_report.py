from pathlib import Path
import hashlib
import json
import zipfile

ROOT = Path(__file__).resolve().parent
path = ROOT.parent / 'BTO_BattINFO_BAO_CAO_20PH_2026-10-28.zip'
doc = json.loads((ROOT/'qa/document_structure.json').read_text(encoding='utf-8'))
checks = json.loads((ROOT/'qa/document_checks.json').read_text(encoding='utf-8'))
browser = json.loads((ROOT/'qa/browser_checks.json').read_text(encoding='utf-8'))
model = json.loads((ROOT/'demo/test_results.json').read_text(encoding='utf-8'))
ui = json.loads((ROOT/'demo/qa/ui_results.json').read_text(encoding='utf-8'))
assert model['success'] and model['tests_run'] == 10
assert ui['passed'] == ui['total'] == 21
assert not browser['javascript_errors']
assert all(c.get('pass',c.get('images_loaded',True)) for c in browser['checks'])
for item in checks['pdfs'].values():
    assert not item['off_page_text'] and not item['empty_pages'] and not item['missing_glyph_pages']
for item in checks['html'].values():
    assert not item['missing_local_files'] and not item['missing_local_anchors']

final = {
    'date':'2026-10-28',
    'presentation':{'artifactRef':'artifact_VzjKs8gGjUakTm0qgmLHmzQFf8NjSaEc','slides':19,'seconds':1200,'visual_review':'All 19 rendered slides inspected, including final demo screenshot and native results table. No claim of PowerPoint runtime inspection.'},
    'pdfs':doc['pdfs'],
    'source_assets':{'numbered_figures':23,'numbered_tables':5,'original_equation_crops':3,'fresh_pixel_comparison_numbered_assets':'28/28'},
    'paper_coverage':{'BTO_pdf_pages':16,'Clark_pdf_pages':28,'Clark_main_article_pages':26,'Clark_separate_SI':'not acquired'},
    'experiment':{'scenarios':4,'modes':3,'steps_per_run':96,'model_tests':10,'ui_checks':21,'strong_baseline_equal_ontology':True},
    'limits':['BTO functional replay, not full Stardog SL reproduction.','Current ontology references are version-pinned subsets, not full Clark historical implementation.','3D operational outputs are synthetic and do not establish physical BESS safety or a universal optimization advantage.'],
}
(ROOT/'FINAL_VALIDATION.json').write_text(json.dumps(final,ensure_ascii=False,indent=2),encoding='utf-8')
files = []
for p in sorted(ROOT.rglob('*')):
    if not p.is_file(): continue
    rel = p.relative_to(ROOT)
    if '__pycache__' in rel.parts or p.suffix in ('.pyc','.log'): continue
    if rel.parts[0]=='qa' and str(rel).replace('\\','/') not in ['qa/demo_panel.png','qa/browser_checks.json','qa/document_checks.json','qa/document_structure.json']: continue
    if rel.parts[:2]==('demo','qa') and p.suffix=='.png': continue
    if p.name=='PACKAGE_MANIFEST.json': continue
    files.append((p, rel.as_posix()))
manifest = {'files':[{'path':r,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p,r in files]}
(ROOT/'PACKAGE_MANIFEST.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for p,r in files: z.write(p, ROOT.name+'/'+r)
    z.write(ROOT/'PACKAGE_MANIFEST.json', ROOT.name+'/PACKAGE_MANIFEST.json')
with zipfile.ZipFile(path) as z:
    assert z.testzip() is None
    for entry in manifest['files']:
        assert hashlib.sha256(z.read(ROOT.name+'/'+entry['path'])).hexdigest()==entry['sha256']
print(json.dumps({'zip':str(path),'files':len(files)+1,'bytes':path.stat().st_size,'zip_crc_and_hashes':'PASS','pdf_pages':{k:v['pages'] for k,v in doc['pdfs'].items()}},ensure_ascii=False,indent=2))
