"""Verify the paper PDF, all 14 existing exact crops and page coverage.

Read-only with respect to upstream/research; outputs stay in this audit folder.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import fitz
from PIL import Image, ImageDraw, ImageChops

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[3]
LECTURE = ROOT / "bai_giang_bto_battinfo"
PDF = LECTURE / "sources/BTO_DelNostro_2025.pdf"
inventory = json.loads((LECTURE / "analysis/asset_inventory.json").read_text(encoding="utf-8"))
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
doc = fitz.open(PDF)
source_sha = sha(PDF)
assert source_sha == inventory["sources"]["BTO"]["sha256"]
assert sha(ROOT / "Battery testing ontology.pdf") == source_sha
assert len(doc) == 16

coverage = [
    (1, "Title, abstract; section 1 start", "Motivation, scope and dates read"),
    (2, "Section 1 continuation; section 2", "Related ontologies and paper structure read"),
    (3, "Sections 2, 3, 4", "CQ methodology and alignment read"),
    (4, "Table 1; sections 4.1-4.2", "All 11 CQ rows and limitations read"),
    (5, "Figures 1-2; sections 4.2-4.3", "Process and calibration diagrams inspected"),
    (6, "Sections 4.3-4.4, 5, 5.1.1-5.1.4", "All modeling subsections read"),
    (7, "Figures 3-4", "Preparation and measurement diagrams inspected"),
    (8, "Sections 5.1.4-5.1.7, 5.2, 6.1", "Remaining classes, FAIR and physical scenario read"),
    (9, "Figure 5; sections 6.1-6.3", "Physical values, implementation and availability read"),
    (10, "Figures 6-7; section 7 start", "Hardware/sample diagrams and discussion read"),
    (11, "Figures 8-9; section 7", "Tool claims and environment query inspected"),
    (12, "Figures 10-11; sections 7-8", "Query/result images and conclusion start read"),
    (13, "Figure 12 (rotated)", "Taxonomy/object/data property trees inspected visually"),
    (14, "Figure 13 (rotated)", "All instance-chain regions inspected visually"),
    (15, "Conclusion continuation, CRediT, declarations, availability, references", "Conclusions, attribution, data citation read"),
    (16, "References continuation", "Reference list checked; no extra empirical results"),
]

checks=[]
for a in inventory["assets"]:
    if a["source"] != "BTO":
        continue
    path = LECTURE/a["asset"]
    assert sha(path) == a["asset_sha256"], path
    page=doc[a["pdf_page"]-1]
    rot=page.rotation
    page.set_rotation(0)
    pix=page.get_pixmap(matrix=fitz.Matrix(a["dpi"]/72, a["dpi"]/72), clip=fitz.Rect(a["rectangle_unrotated_points"]), alpha=False)
    fresh=Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    if rot:
        fresh=fresh.rotate(-rot, expand=True)
    page.set_rotation(rot)
    existing=Image.open(path).convert("RGB")
    same_pixels=fresh.size==existing.size and ImageChops.difference(fresh,existing).getbbox() is None
    checks.append({
        "id": a["id"], "pdf_page": a["pdf_page"], "article_page":a["article_page"],
        "asset": str(path), "sha256":sha(path), "matches_inventory_hash":True,
        "fresh_render_pixel_identical":same_pixels,
        "dimensions":list(existing.size), "caption":a["caption"],
        "rectangle_unrotated_points":a["rectangle_unrotated_points"],
        "rotation_clockwise":rot,
    })

thumbs=[]
for i,p in enumerate(doc):
    pix=p.get_pixmap(matrix=fitz.Matrix(.5,.5),alpha=False)
    im=Image.frombytes("RGB",(pix.width,pix.height),pix.samples)
    im.thumbnail((310,430))
    tile=Image.new("RGB",(330,460),"white")
    tile.paste(im,((330-im.width)//2,24))
    ImageDraw.Draw(tile).text((10,6),f"BTO PDF p{i+1:02d}",fill="black")
    thumbs.append(tile)
sheet=Image.new("RGB",(4*330,4*460),"#d0d0d0")
for i,im in enumerate(thumbs):sheet.paste(im,((i%4)*330,(i//4)*460))
sheet.save(OUT/"source_pages_contact.png")

report={
    "checked_utc":datetime.now(timezone.utc).isoformat(),
    "pdf":str(PDF), "pdf_sha256":source_sha, "pdf_pages":len(doc),
    "original_and_packaged_pdf_identical":True,
    "pdf_metadata":doc.metadata,
    "coverage_note":"A human-language audit record of the agent's reading and visual inspection, not an automated proof of comprehension.",
    "page_coverage":[{"pdf_page":p,"content":c,"inspection":s,"reviewed":True} for p,c,s in coverage],
    "crops":checks,
    "figures_checked":13,"tables_checked":1,
    "pixel_identical_crops":sum(c["fresh_render_pixel_identical"] for c in checks),
    "runtime":{ "pymupdf":fitz.VersionBind },
    "limits":["Source/crop QA does not establish scientific reproduction or physical correctness.","DOI year 2024 differs from journal issue year 2025 by publication chronology."]
}
(OUT/"source_audit.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
selection = [
    ("BTO_Fig_01",40,"main","Method gồm calibration/preparation/measurement; hasTask cho cấu trúc, hasNext cho thứ tự, chưa phải execution proof."),
    ("BTO_Fig_04",60,"main","Measurement nối sample/hardware/environment/params/accuracy/outputs; test parameter khác hardware limit; hình equivalentClass khác subclass trong B pin."),
    ("BTO_Fig_09",40,"main","Query gốc trên Stardog SL lấy ba context values 15 C/65%/102 kPa; đây là retrieval, chưa là scheduling optimization."),
    ("BTO_Fig_10",50,"main","Ảnh paper8 rows, replay9 output/7 matched/8 expected; công khai fA và HardwareType1 discrepancy, không sửa ép khớp."),
    ("BTO_Fig_13",60,"backup","Zoom instance chain để giải thích truy nguyên; schema/hình và asserted B không hoàn toàn cùng mức đầy đủ."),
    ("BTO_Table_01",40,"backup","11 CQ:8 Yes/3 No; phạm vi không phải accuracy. Pressure effect và quality classification cần mô hình ngoài BTO."),
]
selected=[]
for ident,seconds,role,speech in selection:
    a=next(c for c in checks if c["id"]==ident)
    selected.append({**a,"source_pdf":str(PDF),"source_sha256":source_sha,"role":role,"suggested_seconds":seconds,"speaking_point_vi":speech,
        "source_citation":"Del Nostro et al., Computers in Industry 164 (2025) 104203, DOI:10.1016/j.compind.2024.104203",
        "attribution":"Original unaltered figure/table extract, CC BY-NC-ND 4.0. Rotation only for orientation."})
(OUT/"talk_image_selection.json").write_text(json.dumps(selected,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(json.dumps({"pages":len(doc),"crops":len(checks),"same_pixels":report["pixel_identical_crops"],"pdf_sha256":source_sha}))
