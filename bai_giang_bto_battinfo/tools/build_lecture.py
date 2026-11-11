from pathlib import Path
import csv
import hashlib
import html
import json
import re
import shutil
import textwrap
import zipfile

import fitz
import markdown
from bs4 import BeautifulSoup, NavigableString
from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import BaseDocTemplate, Frame, Image, PageBreak, PageTemplate, Paragraph, Spacer, Table, TableStyle, XPreformatted
from reportlab.platypus.tableofcontents import TableOfContents

ROOT = Path(__file__).resolve().parents[1]
ANALYSIS = ROOT / 'analysis'
OUT = ROOT / 'output'
OUT.mkdir(exist_ok=True)
MANIFEST = json.loads((ANALYSIS / 'asset_inventory.json').read_text(encoding='utf-8'))


def normalize_chapter(s, number):
    lines = s.splitlines()
    first = True
    result = []
    for line in lines:
        if line.startswith('# '):
            label = 'BTO: ontology cho thử nghiệm pin' if number == 1 else 'BattINFO: ngôn ngữ chung cho dữ liệu pin'
            line = f'## {number}. {label}' if first else '#' + line
            first = False
        elif re.match(r'^#{2,5} ', line):
            line = '#' + line
        result.append(line)
    return '\n'.join(result)


intro_parts = (ANALYSIS / 'Introduction_and_synthesis.md').read_text(encoding='utf-8').split('<!-- SYNTHESIS_START -->')
bto = normalize_chapter((ANALYSIS / 'BTO_chapter.md').read_text(encoding='utf-8'), 1)
batt = normalize_chapter((ANALYSIS / 'BattINFO_chapter.md').read_text(encoding='utf-8'), 2)
linked = (ANALYSIS / 'LinkedData_chapter.md').read_text(encoding='utf-8')
linked = re.sub(r'^(#{2,5}) ', r'#\1 ', linked, flags=re.M)
full_md = '\n\n'.join([intro_parts[0].strip(), bto, batt, linked, intro_parts[1].strip()])
full_md = full_md.replace('../assets/', 'assets/')
equation_assets = {}
def render_equation(match):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    idx = len(equation_assets) + 1
    equation = re.sub(r'\\tag\{\d+\}', '', match.group(1)).strip()
    fig = plt.figure(figsize=(11, 1.15), dpi=220)
    fig.text(.5, .5, '$' + equation + '$', ha='center', va='center', fontsize=19, color='#173a5b')
    path = ROOT / f'assets/equation_{idx:02d}.png'
    fig.savefig(path, dpi=220, bbox_inches='tight', pad_inches=.20, facecolor='white')
    plt.close(fig)
    with PILImage.open(path) as im:
        dimensions = list(im.size)
    relative = 'assets/' + path.name
    equation_assets[relative] = {'id':f'Equation_{idx:02d}','source':'Clark [C], công thức typeset lại để học','kind':'equation','label':str(idx),'pdf_page':16 if idx < 3 else 17,'dimensions_px':dimensions,'asset':relative,'caption':'Phương trình ('+str(idx)+') theo phần điện hóa của bài Clark. Đây là bản typeset lại; không nằm trong 32 hình gốc.'}
    return f'![Phương trình ({idx}) theo Clark: bản typeset phục vụ bài giảng]({relative})'
full_md = re.sub(r'\$\$(.*?)\$\$', render_equation, full_md, flags=re.S)
(ROOT / 'BAI_GIANG_BTO_BATTINFO.md').write_text(full_md, encoding='utf-8')

body = markdown.markdown(full_md, extensions=['tables', 'fenced_code', 'toc', 'sane_lists'], extension_configs={'toc': {'toc_depth': '2-4'}})
soup = BeautifulSoup(body, 'html.parser')
assets_by_path = {a['asset']: a for a in MANIFEST['assets']}
assets_by_path.update(equation_assets)
for pic in soup.find_all('img'):
    a = assets_by_path.get(pic.get('src'))
    if not a:
        raise RuntimeError(f'Unregistered image: {pic}')
    fig = soup.new_tag('figure', attrs={'id': 'asset-' + a['id']})
    pic.wrap(fig)
    pic['loading'] = 'lazy'
    pic['tabindex'] = '0'
    cap = soup.new_tag('figcaption')
    cap.string = f"Nguồn {a['source']}, {a['kind']} {a['label']} · PDF trang {a['pdf_page']} · Bấm hình để phóng to"
    fig.append(cap)
    if a.get('caption'):
        detail = soup.new_tag('details')
        summ = soup.new_tag('summary')
        summ.string = 'Xem caption gốc và thông tin nguồn'
        detail.append(summ)
        txt = soup.new_tag('p')
        txt.string = a['caption']
        detail.append(txt)
        if a.get('caption_asset'):
            link = soup.new_tag('a', href=a['caption_asset'])
            link.string = 'Ảnh caption nguyên bản'
            detail.append(link)
        fig.append(detail)

toc_links = []
for h in soup.find_all(['h2', 'h3', 'h4']):
    if not h.get('id'):
        h['id'] = 'sec-' + str(len(toc_links) + 1)
    toc_links.append(f'<a class="level-{h.name}" href="#{h["id"]}">{html.escape(h.get_text())}</a>')

css = '''
:root{--ink:#172c43;--blue:#165b93;--paper:#fff;--soft:#f2f6fa;--line:#dce5ef}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--soft);color:var(--ink);font:17px/1.75 "Segoe UI",Arial,sans-serif}
header{padding:22px 28px;background:#102c48;color:#fff;position:sticky;top:0;z-index:4;border-bottom:4px solid #3cafaa;display:flex;align-items:center;gap:22px}
header strong{font-size:19px;color:#fff}header a{color:#c8e6ff}header input{margin-left:auto;width:270px;padding:10px 14px;border-radius:6px;border:0}
.layout{display:grid;grid-template-columns:320px minmax(0,1060px);gap:24px;max-width:1440px;margin:auto;padding:24px}
nav{position:sticky;top:108px;height:calc(100vh - 135px);overflow:auto;background:white;border:1px solid var(--line);border-radius:10px;padding:14px;font-size:13px;line-height:1.45}
nav a{display:block;padding:7px 8px;text-decoration:none;color:#355370;border-radius:4px}nav a:hover{background:#e5f1fc}nav .level-h2{font-weight:700;font-size:15px;border-top:1px solid var(--line);margin-top:9px}nav .level-h4{padding-left:21px;font-size:12px}
main{background:var(--paper);padding:48px 58px;border:1px solid var(--line);border-radius:10px;min-width:0}
h1,h2,h3,h4,h5{line-height:1.35;scroll-margin-top:110px}h1{font-size:36px;color:#123e67;border-bottom:4px solid #3cafaa;padding-bottom:22px}h2{font-size:29px;border-top:2px solid var(--line);padding-top:32px;margin-top:60px;color:#123e67}h3{font-size:23px;margin-top:40px}h4{font-size:19px;margin-top:30px}
a{color:var(--blue);overflow-wrap:anywhere}p{margin:16px 0;text-align:left}strong{color:#173a5b}
table{border-collapse:collapse;width:100%;font-size:14px;line-height:1.6;margin:24px 0;display:block;overflow:auto}th{background:#173e60;color:#fff;text-align:left}th,td{padding:11px 13px;border:1px solid var(--line);vertical-align:top}tr:nth-child(even){background:#f4f8fc}
figure{margin:30px 0;border:1px solid #cfdeeb;padding:14px;border-radius:7px;background:#fcfdff}figure img{display:block;max-width:100%;height:auto;margin:auto;cursor:zoom-in}figcaption{font-size:13px;color:#526b81;margin-top:10px}details{font-size:13px;margin-top:10px}details p{line-height:1.5}
pre{background:#10283d;color:#e4edf6;padding:20px;overflow:auto;border-radius:6px;font:13px/1.6 Consolas,monospace}code{font:0.86em Consolas,monospace;overflow-wrap:anywhere}blockquote{border-left:4px solid #3cafaa;margin:20px 0;padding:4px 20px;background:#eef8f7}
dialog{max-width:96vw;width:96vw;max-height:96vh;padding:15px;border:0;background:#fff;border-radius:8px}dialog::backdrop{background:#071623dd}.zoombar{position:sticky;top:0;display:flex;gap:16px;align-items:center;background:#fff;padding:8px;border-bottom:1px solid #ddd}.zoomview{overflow:auto;max-height:83vh}.zoomview img{display:block;max-width:none;width:100%;height:auto}.zoombar button{padding:8px 12px;cursor:pointer}
.note{font-size:13px;opacity:.85}mark{background:#ffdd65;color:#162b40}.download{white-space:nowrap}
@media(max-width:950px){.layout{display:block;padding:10px}nav{position:static;height:auto;max-height:260px;margin-bottom:14px}main{padding:24px}header{flex-wrap:wrap;padding:14px}header input{width:100%;margin:0}h1{font-size:29px}}
@media print{header,nav,dialog{display:none}.layout{display:block;padding:0}main{border:0;padding:0}body{background:white;font-size:12px}h2{page-break-before:always}figure,table{break-inside:avoid}}
'''
js = '''
const dlg=document.querySelector('dialog'),zoomImg=document.querySelector('#zoomImage');let pct=100;
function openImage(img){zoomImg.src=img.src;zoomImg.alt=img.alt;document.querySelector('#zoomTitle').textContent=img.alt;pct=100;zoomImg.style.width=pct+'%';dlg.showModal()}
document.querySelectorAll('main figure img').forEach(img=>{img.addEventListener('click',()=>openImage(img));img.addEventListener('keydown',e=>{if(e.key==='Enter')openImage(img)})});
document.querySelector('#closeZoom').onclick=()=>dlg.close();document.querySelector('#larger').onclick=()=>{pct+=25;zoomImg.style.width=pct+'%'};document.querySelector('#smaller').onclick=()=>{pct=Math.max(25,pct-25);zoomImg.style.width=pct+'%'};
dlg.addEventListener('click',e=>{if(e.target===dlg)dlg.close()});
document.querySelector('#search').addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target.value.trim())window.find(e.target.value.trim(),false,false,true)});
'''
main_html = f'''<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Bài giảng chuyên sâu BTO và BattINFO</title><style>{css}</style></head><body><header><strong>BTO · BattINFO · Linked Battery Data</strong><a class="download" href="output/BAI_GIANG_BTO_BATTINFO.pdf">PDF bài giảng</a><a href="GALLERY_HINH_BANG.html">Gallery 37 hình/bảng</a><input id="search" type="search" aria-label="Tìm trong bài giảng" placeholder="Tìm từ khóa, bấm Enter"></header><div class="layout"><nav aria-label="Mục lục">{''.join(toc_links)}</nav><main>{soup}</main></div><dialog><div class="zoombar"><strong id="zoomTitle"></strong><button id="smaller">−</button><button id="larger">+</button><button id="closeZoom">Đóng</button></div><div class="zoomview"><img id="zoomImage" alt=""></div></dialog><script>{js}</script></body></html>'''
(ROOT / 'BAI_GIANG_BTO_BATTINFO.html').write_text(main_html, encoding='utf-8')

gallery_cards = []
for a in MANIFEST['assets']:
    csv_link = f'<p><a href="{a["structured_asset"]}">CSV trích văn bản</a></p>' if a.get('structured_asset') else ''
    gallery_cards.append(f'<section><h3 id="{a["id"]}">{a["source"]} · {a["kind"]} {a["label"]}</h3><figure><img src="{a["asset"]}" alt="{a["id"]}" tabindex="0" loading="lazy"><figcaption>PDF trang {a["pdf_page"]} · {a["dimensions_px"][0]} × {a["dimensions_px"][1]} px</figcaption><details><summary>Caption gốc</summary><p>{html.escape(a.get("caption", ""))}</p></details></figure><p><a href="{a["asset"]}">Mở ảnh đầy đủ</a></p>{csv_link}</section>')
gallery = f'<!doctype html><html lang="vi"><head><meta charset="utf-8"><title>Gallery hình và bảng nguồn</title><style>{css}</style></head><body><header><strong>32 hình · 5 bảng gốc</strong><a href="BAI_GIANG_BTO_BATTINFO.html">Trở lại bài giảng</a><a href="output/ATLAS_HINH_BANG.pdf">Atlas PDF</a></header><div class="layout"><nav>'+''.join(f'<a href="#{a["id"]}">{a["id"]}</a>' for a in MANIFEST['assets'])+'</nav><main><h1>Gallery hình và bảng</h1><p>Ảnh trích trực tiếp từ PDF gốc; bấm hình để phóng to. Caption và nguồn nằm dưới từng hình. Tables S1–S5 của Clark không nằm trong gallery vì chưa tiếp cận được Supporting Information.</p>'+''.join(gallery_cards)+'</main></div><dialog><div class="zoombar"><strong id="zoomTitle"></strong><button id="smaller">−</button><button id="larger">+</button><button id="closeZoom">Đóng</button></div><div class="zoomview"><img id="zoomImage" alt=""></div></dialog><script>'+js.replace("document.querySelector('#search').addEventListener", "document.querySelector('#search')?.addEventListener")+'</script></body></html>'
(ROOT / 'GALLERY_HINH_BANG.html').write_text(gallery, encoding='utf-8')

# The PDF authoring marker is run externally immediately before this script.
for name, filename in [('Arial', 'segoeui.ttf'), ('Arial-Bold', 'segoeuib.ttf'), ('Arial-Italic', 'segoeuii.ttf'), ('Arial-BoldItalic', 'segoeuiz.ttf')]:
    pdfmetrics.registerFont(TTFont(name, str(Path('C:/Windows/Fonts') / filename)))
pdfmetrics.registerFontFamily('Arial', normal='Arial', bold='Arial-Bold', italic='Arial-Italic', boldItalic='Arial-BoldItalic')
styles = getSampleStyleSheet()
body_style = ParagraphStyle('VietnameseBody', fontName='Arial', fontSize=10.1, leading=15.1, textColor=colors.HexColor('#20344a'), spaceAfter=8, splitLongWords=True)
table_style = ParagraphStyle('VietnameseTable', parent=body_style, fontSize=8.1, leading=11.2, spaceAfter=0)
caption_style = ParagraphStyle('VietnameseCaption', parent=body_style, fontSize=8.2, leading=11.3, textColor=colors.HexColor('#597087'), spaceAfter=9)
head_styles = {}
for lev, size in [(1, 26), (2, 21), (3, 15), (4, 12), (5, 11)]:
    head_styles[lev] = ParagraphStyle('HeadingV' + str(lev), parent=body_style, fontName='Arial-Bold', fontSize=size, leading=size * 1.28, spaceBefore=14 if lev > 1 else 0, spaceAfter=10, keepWithNext=True, textColor=colors.HexColor('#15466f'))


def inline(tag):
    parts = []
    for child in tag.children:
        if isinstance(child, NavigableString):
            parts.append(html.escape(str(child)))
        elif child.name in ['strong', 'b']:
            parts.append('<b>' + inline(child) + '</b>')
        elif child.name in ['em', 'i']:
            parts.append('<i>' + inline(child) + '</i>')
        elif child.name == 'code':
            parts.append('<font color="#165b93">' + html.escape(child.get_text()) + '</font>')
        elif child.name == 'a':
            target = child.get('href', '')
            if target.startswith(('https://', 'http://')):
                parts.append('<a href="' + html.escape(target, quote=True) + '" color="#165b93">' + inline(child) + '</a>')
            else:
                parts.append(inline(child))
        elif child.name == 'br':
            parts.append('<br/>')
        else:
            parts.append(inline(child))
    return ''.join(parts)


class LectureDoc(BaseDocTemplate):
    def __init__(self, path):
        super().__init__(str(path), pagesize=A4, leftMargin=44, rightMargin=44, topMargin=48, bottomMargin=46, title='Bài giảng chuyên sâu BTO và BattINFO', author='Biên soạn phục vụ học tập từ Del Nostro, Clark và Dechent')
        frame = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id='lecture', leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        self.addPageTemplates(PageTemplate(id='main', frames=frame, onPage=self.decorate))
        self.outline_depth = 0

    def decorate(self, canvas, doc):
        canvas.saveState()
        canvas.setStrokeColor(colors.HexColor('#c5d7e5'))
        canvas.line(44, A4[1]-31, A4[0]-44, A4[1]-31)
        canvas.setFont('Arial', 8)
        canvas.setFillColor(colors.HexColor('#526d84'))
        canvas.drawString(44, A4[1]-23, 'BTO / BattINFO / Linked Battery Data · Bài giảng và phân tích nguồn')
        canvas.drawString(44, 24, '09/10/2026 · Hình/bảng gốc có nguồn; ví dụ bổ sung được phân biệt trong lời giảng')
        canvas.drawRightString(A4[0]-44, 24, str(doc.page))
        canvas.restoreState()

    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph) and hasattr(flowable, '_bookmark_id'):
            key = flowable._bookmark_id
            self.canv.bookmarkPage(key)
            requested = flowable._outline_level
            lev = min(requested, self.outline_depth + 1)
            self.canv.addOutlineEntry(flowable.getPlainText(), key, lev, closed=lev > 0)
            self.outline_depth = lev
            if flowable._outline_level <= 1:
                self.notify('TOCEntry', (flowable._outline_level, flowable.getPlainText(), self.page, key))


flow = []
doc = LectureDoc(OUT / 'BAI_GIANG_BTO_BATTINFO.pdf')
plain = BeautifulSoup(markdown.markdown(full_md, extensions=['tables', 'fenced_code']), 'html.parser')
head_idx = 0
toc_added = False
for elem in plain.children:
    if not getattr(elem, 'name', None):
        continue
    tag = elem.name
    if re.fullmatch(r'h[1-6]', tag):
        lev = int(tag[1])
        if lev == 2:
            flow.append(PageBreak())
            if not toc_added:
                flow.append(Paragraph('Mục lục', head_styles[2]))
                toc = TableOfContents()
                toc.levelStyles = [ParagraphStyle('TOC0V',parent=body_style,fontName='Arial-Bold',fontSize=10,leading=14,spaceBefore=8), ParagraphStyle('TOC1V',parent=body_style,fontSize=9,leading=12,leftIndent=12,firstLineIndent=0,spaceBefore=3)]
                flow.extend([toc, PageBreak()])
                toc_added = True
        p = Paragraph(inline(elem), head_styles[min(lev, 5)])
        p._bookmark_id = 'heading-' + str(head_idx)
        p._outline_level = 0 if lev <= 2 else lev - 2
        head_idx += 1
        flow.append(p)
    elif tag == 'p':
        pics = elem.find_all('img')
        if pics:
            for pic in pics:
                src = ROOT / pic['src']
                with PILImage.open(src) as im:
                    w, h = im.size
                scale = min(doc.width / w, (doc.height - 110) / h)
                if pic['src'] in equation_assets:
                    scale = min(scale, 44 / h)
                gap = Spacer(1, 8)
                gap.keepWithNext = True
                flow.append(gap)
                picture = Image(str(src), width=w*scale, height=h*scale)
                picture.keepWithNext = True
                flow.append(picture)
                a = assets_by_path[pic['src']]
                note = 'Công thức typeset lại; đối chiếu phương trình gốc trong nguồn.' if pic['src'] in equation_assets else 'Hình/bảng trích nguyên nội dung; xem gallery/atlas để phóng to.'
                flow.append(Paragraph(html.escape(f"{pic.get('alt', a['id'])} · Nguồn {a['source']}, PDF trang {a['pdf_page']}. {note}"), caption_style))
        else:
            flow.append(Paragraph(inline(elem), body_style))
    elif tag in ['ul', 'ol']:
        for i, li in enumerate(elem.find_all('li', recursive=False), 1):
            prefix = f'{i}. ' if tag == 'ol' else '• '
            flow.append(Paragraph(prefix + inline(li), body_style))
    elif tag == 'table':
        data = []
        for tr in elem.find_all('tr'):
            data.append([Paragraph(inline(td), table_style) for td in tr.find_all(['td', 'th'], recursive=False)])
        cols = max(len(r) for r in data)
        widths = [doc.width / cols] * cols
        if cols >= 3:
            widths[0] = doc.width * .19
            widths[1:] = [(doc.width-widths[0])/(cols-1)] * (cols-1)
        t = Table(data, colWidths=widths, repeatRows=1, hAlign='LEFT')
        t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#dceaf5')),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#f3f7fa')]),('GRID',(0,0),(-1,-1),.4,colors.HexColor('#cbd9e5')),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]))
        flow.extend([Spacer(1,6),t,Spacer(1,12)])
    elif tag == 'blockquote':
        flow.append(Paragraph(inline(elem), ParagraphStyle('QuoteV', parent=body_style, leftIndent=12, borderPadding=8, backColor=colors.HexColor('#eef6fa'))))
    elif tag == 'pre':
        lines=[]
        for line in elem.get_text().splitlines():
            lines.extend(textwrap.wrap(line, width=91, replace_whitespace=False, drop_whitespace=False) or [''])
        flow.append(XPreformatted(html.escape('\n'.join(lines)), ParagraphStyle('CodeV',fontName='Arial',fontSize=8,leading=11,backColor=colors.HexColor('#f2f6fa'),borderPadding=8)))

doc.multiBuild(flow)

# One source asset per generously sized page, suitable for PDF zoom.
from reportlab.pdfgen import canvas
c = canvas.Canvas(str(OUT / 'ATLAS_HINH_BANG.pdf'))
c.setTitle('Atlas hình và bảng gốc: BTO, BattINFO, Linked Battery Data')
for a in MANIFEST['assets']:
    w, h = a['dimensions_px']
    scale = min(1080/w, 1080/h)
    draw_w, draw_h = w*scale, h*scale
    pw, ph = max(640, draw_w+72), draw_h+112
    c.setPageSize((pw, ph))
    c.setFont('Arial-Bold', 16)
    c.setFillColor(colors.HexColor('#123e67'))
    c.drawString(36, ph-31, a['id'] + f" · PDF trang {a['pdf_page']}")
    c.setFont('Arial', 9)
    c.drawString(36, ph-48, f"Nguồn {a['source']} · Nội dung hình/bảng gốc · Caption và phân tích trong bài giảng/gallery")
    c.drawImage(str(ROOT/a['asset']), (pw-draw_w)/2, 36, width=draw_w, height=draw_h)
    c.bookmarkPage(a['id'])
    c.addOutlineEntry(a['id'],a['id'],0)
    c.showPage()
c.save()

# Preserve three source PDFs under the portable package.
shutil.copy2(Path('D:/Project_3/Battery testing ontology.pdf'), ROOT/'sources/BTO_DelNostro_2025.pdf')
shutil.copy2(Path('D:/Project_3/tmp/week2_student_figures/linked_battery_data_2410.23303.pdf'), ROOT/'sources/LinkedData_Dechent_2024_v1.pdf')
verification = {'main_pdf_pages':len(fitz.open(OUT/'BAI_GIANG_BTO_BATTINFO.pdf')),'atlas_pdf_pages':len(fitz.open(OUT/'ATLAS_HINH_BANG.pdf')),'assets':len(MANIFEST['assets']),'markdown_whitespace_words':len(full_md.split()),'markdown_characters':len(full_md),'missing_assets':[],'scope_limit':'Clark Supporting Information Tables S1-S5 not acquired; main texts complete.'}
for a in MANIFEST['assets']:
    path=ROOT/a['asset']
    if hashlib.sha256(path.read_bytes()).hexdigest()!=a['asset_sha256']:
        raise AssertionError('Asset hash changed '+a['id'])
pdftext='\n'.join(p.get_text() for p in fitz.open(OUT/'BAI_GIANG_BTO_BATTINFO.pdf'))
verification['replacement_glyphs_in_pdf_text']=pdftext.count('\ufffd')
verification['required_content_in_pdf']={needle:needle in pdftext for needle in ['Battery','314','RatedCapacity','BTO','BattINFO','3. Phân tích']}
(ANALYSIS/'BUILD_VERIFICATION.json').write_text(json.dumps(verification,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(verification,ensure_ascii=False))
