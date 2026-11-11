from pathlib import Path
import hashlib
import json
import re

import fitz
from PIL import Image, ImageDraw, ImageFont
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
from fontTools.ttLib import TTFont

root = Path(__file__).resolve().parents[1]
qa = root/'analysis'/'final_qa'
qa.mkdir(exist_ok=True)
manifest=json.loads((root/'analysis'/'asset_inventory.json').read_text(encoding='utf-8'))
md=(root/'BAI_GIANG_BTO_BATTINFO.md').read_text(encoding='utf-8')
referenced=set(re.findall(r'!\[[^\]]*\]\(([^)]+)\)',md))
missing=[a['id'] for a in manifest['assets'] if a['asset'] not in referenced]
assert not missing,missing
assert not re.search(r'\bTODO\b|\bTBD\b|\ufffd',md)
missing_glyphs={}
for filename in ['segoeui.ttf','segoeuib.ttf','segoeuii.ttf','segoeuiz.ttf']:
    cmap=TTFont('C:/Windows/Fonts/'+filename).getBestCmap()
    missing_glyphs[filename]=[c for c in set(md) if ord(c)>31 and ord(c) not in cmap]
assert not any(missing_glyphs.values()),missing_glyphs
for source in manifest['sources'].values():
    assert hashlib.sha256((root/source['packaged_path']).read_bytes()).hexdigest()==source['sha256']
pdf=fitz.open(root/'output'/'BAI_GIANG_BTO_BATTINFO.pdf')
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',16)
for start in range(0,len(pdf),12):
    sheet=Image.new('RGB',(1000,1500),'#dce5ef')
    draw=ImageDraw.Draw(sheet)
    for j in range(start,min(start+12,len(pdf))):
        pix=pdf[j].get_pixmap(matrix=fitz.Matrix(.42,.42),alpha=False)
        im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
        im.thumbnail((233,338))
        col,row=(j-start)%4,(j-start)//4
        x,y=col*250+8,row*500+40
        sheet.paste(im,(x,y))
        draw.text((x,y-26),f'PDF trang {j+1}',font=font,fill='#172c43')
    sheet.save(qa/f'contact_{start+1:03d}_{min(start+12,len(pdf)):03d}.jpg',quality=90)

special=[]
for i,page in enumerate(pdf):
    txt=page.get_text()
    if any(s in txt for s in ['Competency','Mười một quantity','Butler–Volmer','Accuracy A','Đếm theo cột','Mục lục']):
        special.append(i+1)
for pno in sorted(set([1,2,3,4,len(pdf)]+special)):
    pdf[pno-1].get_pixmap(matrix=fitz.Matrix(1.3,1.3),alpha=False).save(qa/f'page_{pno:03d}.png')

overflow=[]
for i,page in enumerate(pdf):
    for b in page.get_text('blocks'):
        if b[6]==0 and (b[0] < -1 or b[1] < -1 or b[2] > page.rect.width+1 or b[3] > page.rect.height+1):
            overflow.append({'page':i+1,'bbox':b[:4],'text':b[4][:80]})
assert not overflow,overflow

with sync_playwright() as p:
    browser=p.chromium.launch(headless=True)
    page=browser.new_page(viewport={'width':1440,'height':1000},device_scale_factor=1)
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto((root/'BAI_GIANG_BTO_BATTINFO.html').as_uri())
    page.locator('main img').evaluate_all('(imgs)=>imgs.forEach(img=>img.loading="eager")')
    page.wait_for_function('Array.from(document.querySelectorAll("main img")).every(i=>i.complete && i.naturalWidth>0)')
    broken=page.locator('main img').evaluate_all('(imgs)=>imgs.filter(i=>!i.naturalWidth).map(i=>i.src)')
    assert not broken,broken
    page.screenshot(path=str(qa/'html_desktop.png'))
    page.locator('img[src="assets/LinkedData_Fig_06.png"]').scroll_into_view_if_needed()
    page.screenshot(path=str(qa/'html_benchmark.png'))
    page.locator('img[src="assets/BTO_Fig_13.png"]').click()
    assert page.locator('dialog').evaluate('(d)=>d.open')
    page.locator('#larger').click()
    assert page.locator('#zoomImage').evaluate('(i)=>i.style.width')=='125%'
    page.screenshot(path=str(qa/'html_zoom_graph.png'))
    page.locator('#closeZoom').click()
    page.set_viewport_size({'width':390,'height':844})
    page.goto((root/'BAI_GIANG_BTO_BATTINFO.html').as_uri())
    page.wait_for_timeout(300)
    page.evaluate('window.scrollTo(0,0)')
    page.screenshot(path=str(qa/'html_mobile.png'))
    page.goto((root/'GALLERY_HINH_BANG.html').as_uri())
    assert page.locator('main figure').count()==37
    assert page.locator('main a[href$=".csv"]').count()==5
    assert not errors,errors
    browser.close()

report={'missing_source_asset_coverage':missing,'source_assets':len(manifest['assets']),'equations_typeset':len(re.findall('assets/equation_',md)),'main_pdf_pages':len(pdf),'atlas_pdf_pages':len(fitz.open(root/'output'/'ATLAS_HINH_BANG.pdf')),'pdf_font_missing_glyphs':missing_glyphs,'packaged_source_hashes':'PASS','pdf_text_bbox_overflow':overflow,'html_broken_images':broken,'html_console_errors':errors,'html_gallery_assets':37,'html_csv_links':5,'modal_open_zoom_close':'PASS','visual_inspection':'Pending model inspection of generated contacts and full page samples; structural checks do not certify scholarship or reproduction.'}
(qa/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(report,ensure_ascii=False))
