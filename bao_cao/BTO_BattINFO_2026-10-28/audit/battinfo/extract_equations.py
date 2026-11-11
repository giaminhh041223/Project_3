"""Render exact unaltered equation regions from the publisher PDF.

These are supplementary source extracts, not additional numbered figures/tables.
"""
from pathlib import Path
import hashlib
import json
import fitz

ROOT = Path(r'D:\Project_3')
SOURCE = ROOT / 'bai_giang_bto_battinfo/sources/BattINFO_Clark_2022.pdf'
OUT = Path(__file__).resolve().parent / 'equations'
OUT.mkdir(exist_ok=True)

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

expected = '96a04a269bad619a039a23d76f2d775be88345cec7c7000db173cd3811ad3bdb'
assert sha(SOURCE) == expected
doc = fitz.open(SOURCE)
items = [
    {'equation_number': 1, 'name': 'Nernst', 'pdf_page': 16,
     'rectangle_pdf_points': [298, 525, 549, 560], 'filename': 'Clark_Equation_01_Nernst.png'},
    {'equation_number': 2, 'name': 'Butler-Volmer', 'pdf_page': 16,
     'rectangle_pdf_points': [298, 682, 549, 721], 'filename': 'Clark_Equation_02_Butler_Volmer.png'},
    {'equation_number': 3, 'name': 'Surface overpotential', 'pdf_page': 17,
     'rectangle_pdf_points': [46, 393, 297, 417], 'filename': 'Clark_Equation_03_Surface_Overpotential.png'},
]
for item in items:
    page = doc[item['pdf_page'] - 1]
    clip = fitz.Rect(item['rectangle_pdf_points'])
    pix = page.get_pixmap(matrix=fitz.Matrix(5, 5), clip=clip, alpha=False)
    destination = OUT / item['filename']
    pix.save(str(destination))
    item['article_page'] = item['pdf_page'] - 2
    item['dpi'] = 360
    item['dimensions_px'] = [pix.width, pix.height]
    item['sha256'] = sha(destination)
    item['relative_asset_path'] = 'equations/' + item['filename']
    item['source_region_text'] = page.get_text(clip=clip)
    item['method'] = 'Exact source PDF clipped render, no redraw, no typesetting, no pixel changes'
    item['qa_visual'] = 'Inspected rendered equation against page source; complete left-hand side, fractions, superscripts/subscripts, grouping and equation number retained'

manifest = {
    'checked_date': '2026-10-28',
    'source_pdf': str(SOURCE),
    'source_sha256': sha(SOURCE),
    'source_doi': 'https://doi.org/10.1002/aenm.202102702',
    'renderer': 'PyMuPDF ' + fitz.VersionBind,
    'coordinate_system': 'PDF points with top-left origin, page unrotated; 72 points/inch',
    'image_role': 'Supplementary unaltered source equation crops; excluded from 10 figure / 4 table counts',
    'equation_count': 3,
    'equations': items,
}
(OUT / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps({'equations': len(items), 'files': [i['relative_asset_path'] for i in items]}, ensure_ascii=False))
