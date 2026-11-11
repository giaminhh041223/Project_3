from pathlib import Path
import hashlib
import json
import zipfile

root = Path(__file__).resolve().parents[1]
report_path=root/'analysis/final_qa/verification.json'
report=json.loads(report_path.read_text(encoding='utf-8'))
report['visual_inspection']='Reviewed all 78 final pages in contact sheets, selected full-resolution pages, desktop/mobile HTML, zoomed graph, and largest atlas pages. No visible clipping, overlaps, missing panels or broken glyphs found in inspected views. This is layout QA, not full reproduction or physical validation.'
report_path.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')

files=[]
for rel in ['README.md','BAI_GIANG_BTO_BATTINFO.html','BAI_GIANG_BTO_BATTINFO.md','GALLERY_HINH_BANG.html']:
    files.append(root/rel)
for folder in ['output','assets','sources','tools']:
    files.extend(p for p in (root/folder).rglob('*') if p.is_file() and '__pycache__' not in p.parts)
for rel in ['analysis/BTO_chapter.md','analysis/BattINFO_chapter.md','analysis/LinkedData_chapter.md','analysis/Introduction_and_synthesis.md','analysis/asset_inventory.json','analysis/ASSET_EXTRACTION_QA.md','analysis/BUILD_VERIFICATION.json','analysis/FINAL_QA.md','analysis/final_qa/verification.json','analysis/final_qa/independent_asset_layout_review.md']:
    files.append(root/rel)
files=sorted(set(files))
manifest={'created_date':'2026-10-09','lecture_pdf_pages':78,'atlas_pdf_pages':37,'source_figures':32,'source_tables':5,'supplementary_limit':'Clark Supporting Information Tables S1-S5 not acquired; HTTP403. Dechent S1-S2 included.','files':[{'path':p.relative_to(root).as_posix(),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in files]}
manifest_path=root/'PACKAGE_MANIFEST.json'
manifest_path.write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
files.append(manifest_path)
archive=root.parent/'bai_giang_bto_battinfo_2026-10-09.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for p in files:
        z.write(p,'bai_giang_bto_battinfo/'+p.relative_to(root).as_posix())
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    assert len(z.namelist())==len(files)
    for record in manifest['files']:
        content=z.read('bai_giang_bto_battinfo/'+record['path'])
        assert hashlib.sha256(content).hexdigest()==record['sha256']
print(json.dumps({'archive':str(archive),'files':len(files),'size_mb':round(archive.stat().st_size/1048576,2),'zip_crc':'PASS','all_file_hashes':'PASS'},ensure_ascii=False))
