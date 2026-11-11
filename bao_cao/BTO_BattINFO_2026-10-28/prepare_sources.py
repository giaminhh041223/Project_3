from pathlib import Path
import hashlib
import json
import shutil
import fitz
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parent
OLD = ROOT.parents[1] / 'bai_giang_bto_battinfo'
manifest = json.loads((OLD / 'analysis/asset_inventory.json').read_text(encoding='utf-8'))
(ROOT / 'assets').mkdir(exist_ok=True)
(ROOT / 'sources').mkdir(exist_ok=True)
sources = {
    'BTO': OLD / 'sources/BTO_DelNostro_2025.pdf',
    'BattINFO': OLD / 'sources/BattINFO_Clark_2022.pdf',
}
docs = {}
records = []
for key, path in sources.items():
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    assert digest == manifest['sources'][key]['sha256'], (key, digest)
    shutil.copy2(path, ROOT / 'sources' / path.name)
    docs[key] = fitz.open(path)

for a in manifest['assets']:
    if a['source'] not in sources:
        continue
    src = OLD / a['asset']
    assert hashlib.sha256(src.read_bytes()).hexdigest() == a['asset_sha256']
    page = docs[a['source']][a['pdf_page'] - 1]
    rotation = page.rotation
    page.set_rotation(0)
    pix = page.get_pixmap(matrix=fitz.Matrix(5, 5), clip=fitz.Rect(a['rectangle_unrotated_points']), alpha=False)
    regenerated = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
    if rotation:
        regenerated = regenerated.rotate(-rotation, expand=True)
    page.set_rotation(rotation)
    original = Image.open(src).convert('RGB')
    assert original.size == regenerated.size, a['id']
    # Direct comparison with a fresh rendering of the cited original PDF crop.
    difference = ImageChops.difference(original, regenerated)
    assert difference.getbbox() is None, a['id']
    for field in ('asset', 'caption_asset', 'structured_asset'):
        if a.get(field):
            item = OLD / a[field]
            if item.exists():
                shutil.copy2(item, ROOT / 'assets' / item.name)
    records.append({**a, 'fresh_pdf_crop_pixel_match': True})

out = {
    'date': '2026-10-28',
    'method': 'Original PDF exact crops, freshly rerendered at 360 dpi and compared pixel by pixel. No redrawing, translation, recoloring, or new figure content.',
    'sources': {k: {**manifest['sources'][k], 'local_path': 'sources/' + sources[k].name} for k in sources},
    'counts': {'BTO': {'figures': 13, 'tables': 1}, 'BattINFO': {'figures': 10, 'tables': 4}},
    'assets': records,
}
(ROOT / 'SOURCE_MANIFEST.json').write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps({'verified_original_crops': len(records), 'sources': {k: len(v) for k, v in docs.items()}}, ensure_ascii=False))
