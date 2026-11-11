from pathlib import Path
from urllib.parse import unquote, urlparse
import json
import argparse
import fitz
from bs4 import BeautifulSoup
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
QA = ROOT / 'qa'
args = argparse.ArgumentParser()
args.add_argument('--pdf', default='*.pdf')
opt = args.parse_args()
report = json.loads((QA/'document_checks.json').read_text(encoding='utf-8')) if (QA/'document_checks.json').exists() else {'pdfs': {}, 'html': {}}
for pdf in (ROOT / 'output').glob(opt.pdf):
    doc = fitz.open(pdf)
    stem = pdf.stem
    folder = QA / stem
    folder.mkdir(exist_ok=True)
    badboxes, empty, missing_glyph = [], [], []
    for i, p in enumerate(doc):
        text = p.get_text()
        if not text.strip(): empty.append(i+1)
        if '\ufffd' in text or '\u25a0' in text: missing_glyph.append(i+1)
        for b in p.get_text('blocks'):
            if b[0] < 0 or b[1] < 0 or b[2] > p.rect.width+.5 or b[3] > p.rect.height+.5:
                badboxes.append({'page': i+1, 'bbox': list(b[:4])})
        pix = p.get_pixmap(matrix=fitz.Matrix(1.5,1.5), alpha=False)
        pix.save(folder / f'page-{i+1:02d}.png')
    sheets = []
    for start in range(0, len(doc), 6):
        sheet = Image.new('RGB', (1500, 1500), '#dce4eb')
        draw = ImageDraw.Draw(sheet)
        for offset in range(min(6, len(doc)-start)):
            im = Image.open(folder / f'page-{start+offset+1:02d}.png').convert('RGB')
            im.thumbnail((485, 710))
            x, y = (offset % 3)*500+(500-im.width)//2, (offset//3)*750+30
            sheet.paste(im,(x,y))
            draw.text(((offset%3)*500+10,(offset//3)*750+8), f'Page {start+offset+1}', fill='#123a5a')
        dest = folder / f'contact-{start+1:02d}.png'
        sheet.save(dest)
        sheets.append(str(dest.relative_to(ROOT)))
    report['pdfs'][pdf.name] = {'pages':len(doc),'off_page_text':badboxes,'empty_pages':empty,'missing_glyph_pages':missing_glyph,'contact_sheets':sheets}

for name in ['index.html','BAO_CAO_CHI_TIET.html','GALLERY_HINH_GOC.html','demo/index.html']:
    p = ROOT / name
    soup = BeautifulSoup(p.read_text(encoding='utf-8'),'html.parser')
    ids = {n.get('id') for n in soup.select('[id]')}
    count, missing, outside, missinganchors = 0, [], [], []
    for tag in soup.select('[href],[src]'):
        target = tag.get('href', tag.get('src',''))
        if not target: continue
        count += 1
        url = urlparse(target)
        if url.scheme in ['https','http','data','javascript','mailto']: continue
        if target.startswith('#'):
            if target[1:] and target[1:] not in ids: missinganchors.append(target)
            continue
        if url.scheme == 'file':
            outside.append(target)
            continue
        resolved = (p.parent / unquote(target.split('#')[0])).resolve()
        if not resolved.exists(): missing.append(target)
    report['html'][name] = {'references':count,'missing_local_files':missing,'external_workspace_files':outside,'missing_local_anchors':missinganchors}
(QA/'document_checks.json').write_text(json.dumps(report, ensure_ascii=False, indent=2),encoding='utf-8')
print(json.dumps(report, ensure_ascii=False, indent=2))
