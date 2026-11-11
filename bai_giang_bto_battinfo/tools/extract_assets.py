"""Reproduce exact PDF crops and coordinate-based table transcriptions.

No diagrams are redrawn. Rectangle coordinates are PDF points in unrotated pages.
Read the extraction QA note before using CSV values as experimental evidence.
"""
from pathlib import Path
import csv
import hashlib
import json
import re
import fitz
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT.parent
ASSETS = ROOT / 'assets'
QA = ASSETS / 'qa'
DPI = 360
SOURCES = {
    'BTO': PROJECT / 'Battery testing ontology.pdf',
    'BattINFO': ROOT / 'sources/BattINFO_Clark_2022.pdf',
    'LinkedData': PROJECT / 'tmp/week2_student_figures/linked_battery_data_2410.23303.pdf',
}
LICENCES = {
    'BTO': 'CC BY-NC-ND 4.0, stated on PDF page 1. Exact unaltered figure extracts with attribution; rotation only for orientation.',
    'BattINFO': 'Creative Commons Attribution, stated on article page 1 (PDF page 3); licence version is not explicit in the PDF. Publisher version via DTU Orbit; PDF includes 2 front pages.',
    'LinkedData': 'CC BY 4.0, verified via the arXiv v1 record https://arxiv.org/abs/2410.23303v1 and its View license link https://creativecommons.org/licenses/by/4.0/. The supplied PDF does not display the licence text.',
}

# source, label, page (one-based), figure box, caption page (one-based)
FIGURES = [
    ('BTO','01',5,(79,53,516,289),5),
    ('BTO','02',5,(79,352,516,625),5),
    ('BTO','03',7,(79,57,516,377),7),
    ('BTO','04',7,(79,411,516,720),7),
    ('BTO','05',9,(112,53,483,415),9),
    ('BTO','06',10,(79,53,516,366),10),
    ('BTO','07',10,(101,394,494,639),10),
    ('BTO','08',11,(79,53,516,222),11),
    ('BTO','09',11,(90,253,505,474),11),
    ('BTO','10',12,(90,53,505,354),12),
    ('BTO','11',12,(90,399,505,618),12),
    ('BTO','12',13,(150,176,418,615),13),
    ('BTO','13',14,(134,176,443,615),14),
    ('BattINFO','01',5,(116,68,482,331),5),
    ('BattINFO','02',7,(115,454,482,667),7),
    ('BattINFO','03',9,(116,67,482,322),9),
    ('BattINFO','04',12,(113,68,480,318),12),
    ('BattINFO','05',13,(116,68,483,323),13),
    ('BattINFO','06',14,(113,68,480,323),14),
    ('BattINFO','07',15,(116,447,483,704),15),
    ('BattINFO','08',17,(116,68,483,323),17),
    ('BattINFO','09',18,(113,68,480,324),18),
    ('BattINFO','10',18,(113,448,480,705),18),
    ('LinkedData','01',3,(193,112,409,235),3),
    ('LinkedData','02',5,(121,600,476,781),6),
    ('LinkedData','03',6,(144,403,442,619),6),
    ('LinkedData','04',7,(108,157,489,349),7),
    ('LinkedData','05',9,(134,179,463,397),9),
    ('LinkedData','06',10,(72,71,506,211),10),
    ('LinkedData','07',11,(74,70,523,440),11),
    ('LinkedData','S1',15,(83,70,522,349),15),
    ('LinkedData','S2',15,(83,417,522,735),15),
]
# row bands exclude titles, include header. Cell text retains superscript symbols.
TABLES = [
    ('BTO','01',4,(35,50,560,510),[38,72,310,528,557],
     [83,95,158,187,225,245,274,304,350,379,425,480,509]),
    ('BattINFO','01',7,(48,67,550,225),[50,113,548],
     [91,105,118,141,164,188,211,224]),
    ('BattINFO','02',10,(45,67,548,403),[48,205,546],
     [91,105,118,131,144,157,170,184,207,220,243,256,269,282,306,329,342,365,389,402]),
    ('BattINFO','03',12,(45,460,548,718),[48,98,460,546],
     [486,499,512,545,558,571,585,598,611,624,648,671,694,716]),
    ('BattINFO','04',16,(45,67,548,460),[48,139,245,435,518,546],
     [100,114,157,190,214,227,290,313,337,370,393,436,458]),
]

def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def render(page, rect, dest):
    rotation = page.rotation
    page.set_rotation(0)
    pix = page.get_pixmap(matrix=fitz.Matrix(DPI/72,DPI/72),clip=fitz.Rect(rect),alpha=False)
    im = Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
    if rotation:
        im = im.rotate(-rotation,expand=True)
    im.save(dest)
    page.set_rotation(rotation)
    return list(im.size),rotation

def caption(doc, page_number, kind, label):
    number = str(int(label)) if label.isdigit() else label
    pattern = r'^\s*(?:Fig\.|Figure|Table)\s*' + re.escape(number) + r'(?:[.:]|\s*\n)'
    found=[]
    for block in doc[page_number-1].get_text('blocks'):
        if re.match(pattern,block[4]):
            found.append(block)
    if len(found)!=1:
        raise ValueError(f'Caption match {kind} {label}: {len(found)}')
    selected=found[0]
    dictionary=doc[page_number-1].get_text('dict')
    block=next(b for b in dictionary['blocks'] if 'lines' in b and re.match(
        pattern,'\n'.join(''.join(s['text'] for s in line['spans']) for line in b['lines'])))
    lines=[line for line in block['lines'] if ''.join(s['text'] for s in line['spans']).strip()]
    rectangle=[min(line['bbox'][0] for line in lines),min(line['bbox'][1] for line in lines),
               max(line['bbox'][2] for line in lines),max(line['bbox'][3] for line in lines)]
    return [*rectangle,selected[4]]

def contact_sheets(items):
    for source in SOURCES:
        selected=[a for a in items if a['source']==source]
        for start in range(0,len(selected),6):
            sheet=Image.new('RGB',(1500,1120),'#dddddd')
            for j,a in enumerate(selected[start:start+6]):
                im=Image.open(ROOT/a['asset']);im.thumbnail((480,505))
                tile=Image.new('RGB',(500,560),'white')
                tile.paste(im,((500-im.width)//2,35+(505-im.height)//2))
                ImageDraw.Draw(tile).text((10,10),f"{a['id']} | PDF p{a['pdf_page']}",fill='black')
                sheet.paste(tile,((j%3)*500,(j//3)*560))
            sheet.save(QA/f'{source}_assets_{start+1:02d}_{min(start+6,len(selected)):02d}.png')

def main():
    ASSETS.mkdir(exist_ok=True);QA.mkdir(exist_ok=True)
    docs={k:fitz.open(p) for k,p in SOURCES.items()}
    source_metadata={k:{'path':str(p),'sha256':sha256(p),'pages':len(docs[k]),'licence_note':LICENCES[k]} for k,p in SOURCES.items()}
    packaged_sources={'BTO':'sources/BTO_DelNostro_2025.pdf','BattINFO':'sources/BattINFO_Clark_2022.pdf','LinkedData':'sources/LinkedData_Dechent_2024_v1.pdf'}
    for source, metadata in source_metadata.items():
        metadata['packaged_path']=packaged_sources[source]
    items=[]
    for source,label,pageno,rect,capno in FIGURES:
        identifier=f'{source}_Fig_{label}'
        path=ASSETS/f'{identifier}.png'
        dimensions,rotation=render(docs[source][pageno-1],rect,path)
        b=caption(docs[source],capno,'figure',label)
        caption_path=ASSETS/f'{identifier}_caption.png'
        caprect=[b[0]-2,b[1]-2,b[2]+2,b[3]+2]
        render(docs[source][capno-1],caprect,caption_path)
        caption_text=re.sub(r'\s+',' ',b[4]).strip()
        (ASSETS/f'{identifier}_caption.txt').write_text(caption_text,encoding='utf-8')
        items.append({'id':identifier,'source':source,'kind':'figure','label':label,
                      'pdf_page':pageno,'article_page':pageno-2 if source=='BattINFO' else pageno,
                      'rectangle_unrotated_points':rect,'orientation_rotation_degrees_clockwise':rotation,
                      'dpi':DPI,'dimensions_px':dimensions,'asset':str(path.relative_to(ROOT)).replace('\\','/'),
                      'asset_sha256':sha256(path),'caption':caption_text,'caption_pdf_page':capno,
                      'caption_rectangle_unrotated_points':caprect,
                      'caption_asset':str(caption_path.relative_to(ROOT)).replace('\\','/'),
                      'licence_note':LICENCES[source],
                      'notes':'Exact PDF render; native raster detail is limited by embedded source resolution.' if source!='LinkedData' else 'Exact PDF vector/text render; no redrawing.'})
    for source,label,pageno,rect,colbounds,rowbounds in TABLES:
        identifier=f'{source}_Table_{label}'
        path=ASSETS/f'{identifier}.png'
        dimensions,rotation=render(docs[source][pageno-1],rect,path)
        b=caption(docs[source],pageno,'table',label)
        rows=[]
        selectable_lines=[line for block in docs[source][pageno-1].get_text('dict')['blocks']
                          if 'lines' in block for line in block['lines']]
        for y0,y1 in zip(rowbounds,rowbounds[1:]):
            row=[]
            for x0,x1 in zip(colbounds,colbounds[1:]):
                cell_lines=[line for line in selectable_lines
                            if x0<=line['bbox'][0]<x1 and y0<=(line['bbox'][1]+line['bbox'][3])/2<y1]
                cell_lines.sort(key=lambda line:(line['bbox'][1],line['bbox'][0]))
                value=' '.join(''.join(span['text'] for span in line['spans']) for line in cell_lines)
                row.append(re.sub(r'\s+',' ',value).strip())
            rows.append(row)
        csvpath=ASSETS/f'{identifier}.csv'
        with csvpath.open('w',encoding='utf-8-sig',newline='') as f:
            csv.writer(f).writerows(rows)
        txt=docs[source][pageno-1].get_textbox(fitz.Rect(rect))
        (ASSETS/f'{identifier}_selectable.txt').write_text(txt,encoding='utf-8')
        items.append({'id':identifier,'source':source,'kind':'table','label':label,
                      'pdf_page':pageno,'article_page':pageno-2 if source=='BattINFO' else pageno,
                      'rectangle_unrotated_points':rect,'orientation_rotation_degrees_clockwise':rotation,
                      'dpi':DPI,'dimensions_px':dimensions,'asset':str(path.relative_to(ROOT)).replace('\\','/'),
                      'asset_sha256':sha256(path),'caption':re.sub(r'\s+',' ',b[4]).strip(),
                      'structured_asset':str(csvpath.relative_to(ROOT)).replace('\\','/'),
                      'structured_rows_including_header':len(rows),'structured_columns':len(rows[0]),
                      'row_boundaries_points':rowbounds,'column_boundaries_points':colbounds,
                      'licence_note':LICENCES[source],
                      'notes':'Coordinate-based selectable-text transcription. Merged cells are blank after first occurrence. Source render is authoritative; dimension exponents are textual, not validated symbolic units.'})
    contact_sheets(items)
    inventory={'version':1,'method':'PyMuPDF exact clipped PDF rendering at 360 dpi, with page rotation retained; separate exact caption crops and selectable text.',
               'sources':source_metadata,'counts':{s:{k:sum(a['source']==s and a['kind']==k for a in items) for k in ['figure','table']} for s in SOURCES},
               'assets':items,'supporting_information':{
                   'BattINFO':{'status':'unavailable','referenced_tables':['S1','S2','S3','S4','S5'],
                              'attempted_url':'https://advanced.onlinelibrary.wiley.com/doi/suppl/10.1002/aenm.202102702/supinfo/aenm202102702-sup-0001-suppmat.pdf',
                              'result':'HTTP 403 Forbidden; web.open inaccessible. No claims of extracting or inspecting SI tables.'},
                   'LinkedData':{'status':'embedded in source PDF','figures':['S1','S2'],'pages':[14,15]},
                   'BTO':{'status':'No numbered appendix tables or SI supplied in the 16-page article.'}},
               'qa_status':'Crops require and receive visual review; structured CSV must be compared to exact render.'}
    (ROOT/'analysis/asset_inventory.json').write_text(json.dumps(inventory,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(inventory['counts']))

if __name__=='__main__':
    main()
