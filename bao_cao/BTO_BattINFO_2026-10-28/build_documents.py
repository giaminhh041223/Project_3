from pathlib import Path
from urllib.parse import urlparse
import hashlib
import html
import json
import re
import textwrap

import fitz
import markdown
from bs4 import BeautifulSoup, NavigableString
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, Frame, Image, PageBreak, PageTemplate, Paragraph,
    Spacer, Table, TableStyle, XPreformatted, KeepTogether,
)

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'output'
OUT.mkdir(exist_ok=True)
MANIFEST = json.loads((ROOT / 'SOURCE_MANIFEST.json').read_text(encoding='utf-8'))
SLIDES = json.loads((ROOT / 'slides.json').read_text(encoding='utf-8'))
BLUE = colors.HexColor('#123a5a')
TEAL = colors.HexColor('#246f75')
INK = colors.HexColor('#233b50')

for name, filename in [('VN', 'segoeui.ttf'), ('VN-Bold', 'segoeuib.ttf'), ('VN-Italic', 'segoeuii.ttf'), ('VN-BoldItalic', 'segoeuiz.ttf')]:
    pdfmetrics.registerFont(TTFont(name, str(Path('C:/Windows/Fonts') / filename)))
pdfmetrics.registerFontFamily('VN', normal='VN', bold='VN-Bold', italic='VN-Italic', boldItalic='VN-BoldItalic')
S = {
    'body': ParagraphStyle('body', fontName='VN', fontSize=10, leading=15, textColor=INK, spaceAfter=7, splitLongWords=True),
    'h1': ParagraphStyle('h1', fontName='VN-Bold', fontSize=22, leading=28, textColor=BLUE, spaceBefore=10, spaceAfter=14, keepWithNext=True),
    'h2': ParagraphStyle('h2', fontName='VN-Bold', fontSize=16, leading=22, textColor=BLUE, spaceBefore=16, spaceAfter=10, keepWithNext=True),
    'h3': ParagraphStyle('h3', fontName='VN-Bold', fontSize=12.5, leading=18, textColor=TEAL, spaceBefore=12, spaceAfter=8, keepWithNext=True),
    'small': ParagraphStyle('small', fontName='VN', fontSize=8.5, leading=12, textColor=INK, spaceAfter=6, splitLongWords=True),
    'cell': ParagraphStyle('cell', fontName='VN', fontSize=8.1, leading=11.3, textColor=INK, splitLongWords=True),
    'th': ParagraphStyle('th', fontName='VN-Bold', fontSize=8.1, leading=11.3, textColor=colors.white, splitLongWords=True),
    'code': ParagraphStyle('code', fontName='VN', fontSize=7.7, leading=11, textColor=INK, spaceAfter=9),
}

def clean(s):
    # Typographic source glyphs remain inside unchanged images.
    return str(s).replace('\u2011', '-').replace('\u2013', '-').replace('\u2014', ' - ').replace('\u00a0', ' ')

def para(text, style='body'):
    return Paragraph(clean(text), S[style])

def inline(node):
    if isinstance(node, NavigableString):
        return html.escape(clean(node))
    name = node.name
    children = ''.join(inline(c) for c in node.children)
    if name in ('strong', 'b'): return '<b>' + children + '</b>'
    if name in ('em', 'i'): return '<i>' + children + '</i>'
    if name == 'br': return '<br/>'
    if name == 'code': return '<font color="#246f75">' + children + '</font>'
    if name == 'a':
        target = node.get('href', '')
        if target.startswith(('https://', 'http://')):
            return '<a color="#176da0" href="' + html.escape(target, quote=True) + '">' + children + '</a>'
        return children
    if name == 'img': return ''
    return children

def localize(markdown_text, origin):
    # Resolve chapter-local links while preserving the source-derived images.
    def replace(m):
        opening, label, target = m.group(1), m.group(2), m.group(3)
        if target.startswith(('http:', 'https:', '#', 'mailto:')):
            return m.group(0)
        target = target.strip('<>')
        filename = Path(target.replace('\\', '/')).name
        if (ROOT / 'assets' / filename).is_file():
            destination = 'assets/' + filename
        elif (ROOT / 'sources' / filename).is_file():
            destination = 'sources/' + filename
        else:
            resolved = (origin.parent / target).resolve()
            try:
                destination = resolved.relative_to(ROOT).as_posix()
            except ValueError:
                destination = resolved.as_uri() if resolved.exists() else target
        return opening + '[' + label + '](' + destination + ')'
    return re.sub(r'(!?)\[([^\]]*)\]\(([^)]+)\)', replace, markdown_text)

def convert_blocks(soup, max_width=487, max_image_height=430):
    story = []
    for node in soup.children:
        if isinstance(node, NavigableString):
            if node.strip(): story.append(para(html.escape(str(node))))
            continue
        name = node.name
        if name in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'):
            style = 'h1' if name == 'h1' else ('h2' if name == 'h2' else 'h3')
            story.append(para(inline(node), style))
        elif name == 'p':
            pictures = node.find_all('img')
            if pictures:
                for pic in pictures:
                    path = ROOT / pic['src']
                    if not path.exists(): raise FileNotFoundError(path)
                    image = Image(str(path))
                    factor = min(max_width / image.imageWidth, max_image_height / image.imageHeight)
                    image.drawWidth = image.imageWidth * factor
                    image.drawHeight = image.imageHeight * factor
                    image.hAlign = 'CENTER'
                    story.extend([Spacer(1, 9), KeepTogether([image, Spacer(1, 5), para(html.escape(pic.get('alt', 'Ảnh gốc từ paper')), 'small')])])
            content = inline(node).strip()
            if content: story.append(para(content))
        elif name in ('ul', 'ol'):
            for idx, li in enumerate(node.find_all('li', recursive=False)):
                prefix = f'{idx + 1}. ' if name == 'ol' else '- '
                story.append(para(prefix + inline(li)))
        elif name == 'table':
            rows = []
            for row in node.find_all('tr'):
                cells = row.find_all(['th', 'td'], recursive=False)
                rows.append([para(inline(c), 'th' if c.name == 'th' else 'cell') for c in cells])
            cols = max(len(r) for r in rows)
            for row in rows:
                row.extend([para('', 'cell')] * (cols - len(row)))
            lengths = [max(len(r.find_all(['th', 'td'])[j].get_text()) if j < len(r.find_all(['th', 'td'])) else 0 for r in node.find_all('tr')) for j in range(cols)]
            weights = [min(2.6, max(.7, length ** .45 / 4.2)) for length in lengths]
            widths = [max_width * w / sum(weights) for w in weights]
            table = Table(rows, colWidths=widths, repeatRows=1, hAlign='LEFT', splitByRow=1)
            table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), BLUE),
                ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f2f6f9')]),
                ('LINEBELOW', (0, 0), (-1, 0), .5, BLUE),
                ('LINEBELOW', (0, 1), (-1, -1), .25, colors.HexColor('#d4dee5')),
                ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                ('LEFTPADDING', (0, 0), (-1, -1), 6), ('RIGHTPADDING', (0, 0), (-1, -1), 6),
                ('TOPPADDING', (0, 0), (-1, -1), 6), ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
            ]))
            story.extend([Spacer(1, 6), table, Spacer(1, 10)])
        elif name == 'pre':
            lines = []
            for line in node.get_text().splitlines():
                lines.extend(textwrap.wrap(clean(line), 94, replace_whitespace=False, drop_whitespace=False) or [''])
            story.append(XPreformatted(html.escape('\n'.join(lines)), S['code']))
        elif name == 'blockquote':
            story.append(para('<i>' + inline(node) + '</i>'))
        elif name == 'hr':
            story.append(Spacer(1, 12))
        else:
            story.extend(convert_blocks(node, max_width, max_image_height))
    return story

def footer(canvas, doc):
    w, h = doc.pagesize
    canvas.saveState()
    canvas.setFillColor(TEAL)
    canvas.setFont('VN', 8)
    canvas.drawString(46, 25, 'BTO và BattINFO - 28/10/2026')
    canvas.drawRightString(w - 46, 25, str(doc.page))
    canvas.restoreState()

class Book(BaseDocTemplate):
    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph) and flowable.style.name in ('h1', 'h2'):
            self.heading_count = getattr(self, 'heading_count', 0) + 1
            key = 'heading-' + str(self.heading_count)
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(flowable.getPlainText(), key, 0 if flowable.style.name == 'h1' else 1, closed=False)

def pdf_document(path, story, pagesize=A4):
    doc = Book(str(path), pagesize=pagesize, leftMargin=48, rightMargin=48, topMargin=45, bottomMargin=45, title=path.stem, author='Project 3')
    doc.addPageTemplates(PageTemplate(id='normal', frames=[Frame(48, 45, pagesize[0]-96, pagesize[1]-90, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)], onPage=footer))
    doc.build(story)

chapters = [
    ROOT / 'TONG_HOP_VA_HUONG_PHAT_TRIEN.md',
    ROOT / 'audit/bto/PHAN_TICH_BTO.md',
    ROOT / 'audit/battinfo/PHAN_TICH_BATTINFO.md',
]
parts = []
report_story = [
    para('BTO và BattINFO', 'h1'),
    para('Phân tích toàn văn, bằng chứng tái lập và hướng phát triển', 'h2'),
    para('Báo cáo ngày 28/10/2026. Tuyến nói 20 phút đi kèm lời thuyết trình riêng. Phần đọc sâu dưới đây phân tích hai bài chính theo section, hình và bảng.'),
    para('Nguồn hình: 23 hình và 5 bảng trích nguyên từ PDF. Cả 28 crop được kiểm với một lần render mới. BTO: PDF 16 trang. Clark: 26 trang bài chính trong PDF 28 trang. Supporting Information riêng của Clark chưa được thu nhận.'),
    para('Cách đọc', 'h2'),
    para('Phần I tổng hợp luận điểm, tái lập, demo và hướng nghiên cứu. Phần II đọc toàn văn BTO. Phần III đọc toàn văn BattINFO. Atlas hình gốc riêng giữ đủ 28 hình/bảng cùng locator. Báo cáo phân biệt kết quả tác giả, kết quả chạy lại, giả định mô phỏng và đề xuất.'),
    PageBreak(),
]
for i, chapter in enumerate(chapters):
    md = localize(chapter.read_text(encoding='utf-8'), chapter)
    body = markdown.markdown(md, extensions=['tables', 'fenced_code', 'sane_lists', 'toc'])
    soup = BeautifulSoup(body, 'html.parser')
    # Prefix IDs so chapter numbering never creates duplicate anchors.
    for heading in soup.find_all(re.compile('^h[1-6]$')):
        heading['id'] = f'part{i+1}-' + heading.get('id', re.sub(r'\W+', '-', heading.get_text()))
    parts.append(str(soup))
    report_story.extend(convert_blocks(soup))
    if i < len(chapters) - 1: report_story.append(PageBreak())

# Add the actual executed experiment, distinct from proposed benchmark claims.
results_path = ROOT / 'demo/results.json'
if results_path.exists():
    results = json.loads(results_path.read_text(encoding='utf-8'))
    md = '# Phụ lục: kết quả mô phỏng đã chạy\n\n'
    md += 'Dữ liệu tổng hợp, 4 rack, 96 bước. Cùng bộ quy hoạch động hữu hạn 41 trạng thái SoC. Tối ưu chỉ trên lưới trạng thái và mô hình đã khai báo. Các giới hạn là giả định demo.\n\n'
    md += '| Kịch bản | Nhánh | USD tiền điện | kWh chưa cấp | Yêu cầu bị giới hạn | Vi phạm vật lý sau interlock | Rack dừng |\n|---|---|---:|---:|---:|---:|---:|\n'
    for scenario in results['scenarios']:
        for mode, run in scenario['modes'].items():
            m = run['metrics']
            md += f"| {scenario['id']} | {mode} | {m['energy_bill_usd']:.3f} | {m['unserved_kwh']:.3f} | {m['attempted_constraint_violations']} | {m['physical_constraint_violations']} | {m['abstained_racks']} |\n"
    md += '\nRule-base chuẩn hóa và ontology có lịch giống nhau ở cả bốn kịch bản. Interlock vật lý chung chặn các lệnh không khả thi của mọi nhánh; 68 yêu cầu trong scope không phải 68 vi phạm đã xảy ra. Ở missing, raw còn lệch SoC cuối ngày tối đa 24 điểm phần trăm. Không so tiền điện độc lập với mức phục vụ/ràng buộc và terminal SoC.\n\n'
    md += 'Hàm mục tiêu của planner gồm tiền điện, chi phí throughput 0,025 USD/kWh và phạt năng lượng chưa cấp 5 USD/kWh. Hiệu suất mỗi chiều 95%, giới hạn lưới 28 kW, SoC 10-90%, đầu/cuối 50%. Oracle plant độc lập với adapter. Không suy hiệu quả ngoài các fixture này. Kết quả và code nằm trong demo/results.json, simulator.py và metrics.csv.\n'
    parts.append(markdown.markdown(md, extensions=['tables']))
    report_story.extend([PageBreak()] + convert_blocks(BeautifulSoup(parts[-1], 'html.parser')))

pdf_document(OUT / 'BAO_CAO_PHAN_TICH_TOAN_VAN.pdf', report_story)

notes_story = [para('Lời thuyết trình 20 phút', 'h1'), para('19 slide, tổng thời lượng dự kiến 1.200 giây. Có thể điều chỉnh nhịp giải thích hình theo phản hồi của hội đồng.'), Spacer(1, 10)]
elapsed = 0
notes_md = '# Lời thuyết trình 20 phút\n\n'
for i, slide in enumerate(SLIDES):
    start = f'{elapsed//60:02d}:{elapsed%60:02d}'
    elapsed += slide['seconds']
    end = f'{elapsed//60:02d}:{elapsed%60:02d}'
    heading = f"{i+1:02d}. {slide['title']} ({start}-{end})"
    notes_story.extend([para(heading, 'h2'), para(html.escape(slide['notes']).replace('\n', '<br/>'))])
    notes_md += '\n## ' + heading + '\n\n' + slide['notes'] + '\n'
notes_story.extend([PageBreak(), para('Tuyến demo hai phút', 'h1'), para('Mở demo/index.html trước giờ báo cáo. Chọn metadata đầy đủ, chuyển giữa rule-base chuẩn hóa và ontology. Chọn khác đơn vị để giải thích nguồn chênh lệch với raw. Chọn sai đối tượng/quá hạn, chọn rack 3, xem trace và yêu cầu bị interlock chặn. Nếu hết thời gian, giữ bảng so sánh 3 chế độ và đọc cùng chỉ số chưa cấp tải, SoC cuối ngày và vi phạm sau interlock.')])
(ROOT / 'LOI_THUYET_TRINH_20_PHUT.md').write_text(notes_md, encoding='utf-8')
pdf_document(OUT / 'LOI_THUYET_TRINH_20_PHUT.pdf', notes_story)

# One unmodified source asset per landscape page, with full-size source links.
atlas_story = []
for i, a in enumerate(MANIFEST['assets']):
    title = f"{a['source']} - {'Hình' if a['kind']=='figure' else 'Bảng'} {int(a['label'])}"
    atlas_story.extend([para(title, 'h1'), para(f"PDF trang {a['pdf_page']}, trang bài {a['article_page']}. Ảnh trích nguyên từ PDF, giữ tỷ lệ. Caption đầy đủ và vùng crop trong SOURCE_MANIFEST.json.", 'small')])
    im = Image(str(ROOT / a['asset']))
    factor = min(742 / im.imageWidth, 406 / im.imageHeight)
    im.drawWidth, im.drawHeight = im.imageWidth * factor, im.imageHeight * factor
    im.hAlign = 'CENTER'
    atlas_story.extend([im, Spacer(1, 7), para(('Del Nostro et al., DOI 10.1016/j.compind.2024.104203, CC BY-NC-ND 4.0.' if a['source']=='BTO' else 'Clark et al., DOI 10.1002/aenm.202102702, Creative Commons Attribution.'), 'small')])
    if i < len(MANIFEST['assets']) - 1: atlas_story.append(PageBreak())
pdf_document(OUT / 'ATLAS_HINH_GOC_HAI_BAI.pdf', atlas_story, landscape(A4))

CSS = '''*{box-sizing:border-box}body{margin:0;font:17px/1.7 "Segoe UI",Arial,sans-serif;color:#20394c;background:#eef3f6}a{color:#176b99;overflow-wrap:anywhere}header{background:#123a5a;color:white;padding:20px 30px}header a{color:#d5eefc;margin-right:24px}main{max-width:1080px;margin:24px auto;background:white;padding:45px 58px}h1,h2,h3{line-height:1.35;color:#123a5a}h1{font-size:32px;border-bottom:3px solid #2e7f83;padding-bottom:16px}h2{font-size:26px;margin-top:44px}h3{font-size:21px;margin-top:30px}p{margin:14px 0}table{border-collapse:collapse;width:100%;font-size:14px;margin:22px 0;display:block;overflow:auto}td,th{padding:10px 12px;border-bottom:1px solid #d4dfe6;vertical-align:top}th{background:#123a5a;color:white}tr:nth-child(even){background:#f3f7fa}img{max-width:100%;height:auto;display:block;margin:20px auto;cursor:zoom-in}figure{margin:30px 0;padding:15px;border-bottom:1px solid #d0dfe6}figcaption{font-size:14px}summary{cursor:pointer;font-size:14px;color:#3b6079}details p{font-size:14px}pre{white-space:pre-wrap;background:#f0f5f8;padding:15px;font-size:13px;overflow-wrap:anywhere}code{font-size:.88em;overflow-wrap:anywhere}dialog{width:96vw;max-width:1500px;height:94vh;border:0;padding:16px;background:white}dialog::backdrop{background:#0c2439dd}.zoom-tools{display:flex;gap:12px;align-items:center}.zoom-tools button{padding:8px 18px}.zoom-wrap{overflow:auto;height:83vh}.zoom-wrap img{max-width:none;cursor:default}nav{padding:12px 0}nav a{display:inline-block;margin-right:15px}input{padding:8px 12px;min-width:250px}section{scroll-margin-top:15px}.muted{color:#527087}@media(max-width:750px){main{margin:10px;padding:24px}header{padding:16px}h1{font-size:27px}table{font-size:12px}}@media print{header,dialog{display:none}body{background:white}main{padding:0}h1{page-break-before:always}img,figure{break-inside:avoid}}'''
JS = '''const d=document.querySelector('dialog'),zi=document.querySelector('#zoom-img');let pct=100;document.querySelectorAll('main img').forEach(im=>{im.tabIndex=0;im.onclick=()=>{zi.src=im.src;zi.alt=im.alt;pct=100;zi.style.width='100%';document.querySelector('#zoom-label').textContent=im.alt;d.showModal()};im.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();im.click()}}});document.querySelector('#zoom-close').onclick=()=>d.close();document.querySelector('#zoom-in').onclick=()=>{pct+=25;zi.style.width=pct+'%'};document.querySelector('#zoom-out').onclick=()=>{pct=Math.max(25,pct-25);zi.style.width=pct+'%'};document.querySelector('#find')?.addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target.value.trim())window.find(e.target.value.trim(),false,false,true)});'''
DIALOG = '<dialog><div class="zoom-tools"><strong id="zoom-label"></strong><button id="zoom-in">Phóng to</button><button id="zoom-out">Thu nhỏ</button><button id="zoom-close">Đóng</button></div><div class="zoom-wrap"><img id="zoom-img" alt=""></div></dialog>'
def web(title, content, filename):
    markup = f'<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><style>{CSS}</style></head><body><header><b>BTO và BattINFO - Báo cáo 28/10/2026</b><nav><a href="index.html">Bắt đầu</a><a href="BAO_CAO_CHI_TIET.html">Đọc sâu</a><a href="GALLERY_HINH_GOC.html">28 hình/bảng gốc</a><a href="demo/index.html">Demo 3D</a></nav><input id="find" type="search" aria-label="Tìm trong trang" placeholder="Từ khóa, bấm Enter"></header><main>{content}</main>{DIALOG}<script>{JS}</script></body></html>'
    (ROOT / filename).write_text(markup, encoding='utf-8')

toc = '<h1>Đọc sâu hai bài và hướng phát triển</h1><nav><a href="#synthesis">Tổng hợp</a><a href="#bto">BTO</a><a href="#battinfo">BattINFO</a></nav><p><a href="output/BAO_CAO_PHAN_TICH_TOAN_VAN.pdf">Mở PDF để đọc/in</a></p>'
content = toc + ''.join(f'<section id="{key}">{body}</section>' for key, body in zip(['synthesis','bto','battinfo','executed'], parts))
web('Phân tích toàn văn BTO và BattINFO', content, 'BAO_CAO_CHI_TIET.html')
gallery = '<h1>23 hình và 5 bảng từ hai PDF gốc</h1><p>Ảnh giữ nguyên nội dung và tỷ lệ. Bấm ảnh để phóng to. Mỗi ảnh có trang, caption và link PDF nguồn; chưa bao gồm Supporting Information của Clark.</p><p><a href="output/ATLAS_HINH_GOC_HAI_BAI.pdf">Atlas PDF 28 trang</a></p><nav>' + ''.join(f'<a href="#{a["id"]}">{a["id"]}</a>' for a in MANIFEST['assets']) + '</nav>'
for a in MANIFEST['assets']:
    pdf = MANIFEST['sources'][a['source']]['local_path']
    gallery += f'<section id="{a["id"]}"><h2>{a["id"]}</h2><figure><img src="{a["asset"]}" alt="{a["id"]}, PDF trang {a["pdf_page"]}"><figcaption>PDF trang {a["pdf_page"]}, trang bài {a["article_page"]}. <a href="{pdf}#page={a["pdf_page"]}">Trang nguồn</a> · <a href="{a["asset"]}">Ảnh đủ độ phân giải</a></figcaption><details><summary>Caption gốc và attribution</summary><p>{html.escape(a["caption"])}</p><p>{html.escape(a["licence_note"])}</p><p>{"Del Nostro et al., DOI 10.1016/j.compind.2024.104203" if a["source"]=="BTO" else "Clark et al., DOI 10.1002/aenm.202102702"}</p></details></figure></section>'
web('Hình và bảng nguyên gốc', gallery, 'GALLERY_HINH_GOC.html')
hub = '''<h1>Bộ báo cáo 20 phút</h1><p>Hai bài chính: Battery Testing Ontology và Toward a Unified Description of Battery Data. Đọc toàn văn, đối chiếu truy vấn BTO và mở rộng bằng mô phỏng tổng hợp.</p><h2>Chuẩn bị trình bày</h2><ol><li>Mở bản trình bày 19 slide trong chat Codex. Lời nói dưới đây chia đúng 20 phút.</li><li><a href="output/LOI_THUYET_TRINH_20_PHUT.pdf">Lời thuyết trình theo slide và thời gian</a></li><li><a href="demo/index.html">Demo 3D so sánh ba chế độ</a>. Mở trước buổi báo cáo, không cần mạng.</li><li><a href="GALLERY_HINH_GOC.html">Gallery 28 hình/bảng gốc có phóng to</a> để dùng khi hỏi đáp.</li></ol><h2>Tài liệu đọc và nguồn</h2><ul><li><a href="BAO_CAO_CHI_TIET.html">Bản đọc chi tiết có tìm kiếm và hình</a></li><li><a href="output/BAO_CAO_PHAN_TICH_TOAN_VAN.pdf">PDF phân tích toàn văn và hướng phát triển</a></li><li><a href="output/ATLAS_HINH_GOC_HAI_BAI.pdf">Atlas 28 hình/bảng gốc</a></li><li><a href="sources/BTO_DelNostro_2025.pdf">PDF nguồn BTO</a> và <a href="sources/BattINFO_Clark_2022.pdf">PDF nguồn BattINFO</a></li><li><a href="SOURCE_MANIFEST.json">Trang, vùng crop, hash và attribution</a></li></ul><h2>Điểm cần giữ khi trình bày</h2><p>BTO replay mới: Hình 9 có 3 dòng khớp 3/3; Hình 10 có 9 dòng khớp 7/8; Hình 11 có 6 dòng khớp 6/6. Chưa tái lập đầy đủ Stardog SL. Demo là dữ liệu tổng hợp với cùng bộ điều độ. Rule-base chuẩn hóa và RDF/ontology cho cùng kết quả ở cả bốn kịch bản.</p><p>Đã đọc đầy đủ hai main paper. SI riêng của Clark chưa thu nhận. Các hình nguồn giữ nguyên nội dung, nhận xét và 3D là phần riêng của dự án.</p>'''
web('Bộ báo cáo BTO và BattINFO', hub, 'index.html')

qa = {'pdfs': {}, 'source_assets': len(MANIFEST['assets']), 'slides': len(SLIDES), 'talk_seconds': sum(s['seconds'] for s in SLIDES)}
for path in OUT.glob('*.pdf'):
    doc = fitz.open(path)
    text = ''.join(p.get_text() for p in doc)
    qa['pdfs'][path.name] = {'pages': len(doc), 'text_characters': len(text), 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}
(ROOT / 'qa/document_structure.json').write_text(json.dumps(qa, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps(qa, ensure_ascii=False, indent=2))
