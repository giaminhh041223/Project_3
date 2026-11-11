from pathlib import Path
import hashlib
import json
import shutil
import fitz
from PIL import Image, ImageChops

ROOT = Path(r'D:\Project_3')
OUT = ROOT / 'bao_cao/BTO_BattINFO_2026-10-28/audit/battinfo'
OLD = ROOT / 'bai_giang_bto_battinfo'
PDF = OLD / 'sources/BattINFO_Clark_2022.pdf'

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def dump(name, obj):
    (OUT / name).write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding='utf-8')

inv = json.loads((OLD / 'analysis/asset_inventory.json').read_text(encoding='utf-8'))
assert sha(PDF) == inv['sources']['BattINFO']['sha256']
doc = fitz.open(PDF)
assert len(doc) == 28
selected = {'BattINFO_Fig_03', 'BattINFO_Fig_05', 'BattINFO_Fig_07', 'BattINFO_Fig_08', 'BattINFO_Fig_10', 'BattINFO_Table_04'}
all_assets = []
pixel_failures = []
for rec in inv['assets']:
    if rec['source'] != 'BattINFO':
        continue
    item = dict(rec)
    path = OLD / rec['asset']
    item['absolute_asset_path'] = str(path)
    item['absolute_caption_path'] = str(OLD / rec.get('caption_asset', rec['asset']))
    item['actual_sha256'] = sha(path)
    item['hash_matches_recorded'] = item['actual_sha256'] == rec['asset_sha256']
    assert item['hash_matches_recorded'], rec['id']
    item['recommended_for_talk'] = rec['id'] in selected
    if item['recommended_for_talk']:
        (OUT / 'talk_assets').mkdir(exist_ok=True)
        shutil.copy2(path, OUT / 'talk_assets' / path.name)
        for ext in ('_caption.png', '_caption.txt'):
            caption_path = OLD / 'assets' / (rec['id'] + ext)
            if caption_path.is_file():
                shutil.copy2(caption_path, OUT / 'talk_assets' / caption_path.name)
        item['portable_talk_asset'] = 'talk_assets/' + path.name
    pix = doc[rec['pdf_page'] - 1].get_pixmap(matrix=fitz.Matrix(5, 5), clip=fitz.Rect(rec['rectangle_unrotated_points']), alpha=False)
    source_image = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
    if rec.get('orientation_rotation_degrees_clockwise', 0):
        source_image = source_image.rotate(-rec['orientation_rotation_degrees_clockwise'], expand=True)
    stored = Image.open(path).convert('RGB')
    same = source_image.size == stored.size and ImageChops.difference(source_image, stored).getbbox() is None
    item['fresh_render_pixel_matches'] = same
    item['fresh_render_size'] = list(source_image.size)
    if not same:
        pixel_failures.append(rec['id'])
    all_assets.append(item)

dump('source_assets.json', {
    'checked_date': '2026-10-28',
    'paper_doi': 'https://doi.org/10.1002/aenm.202102702',
    'source_pdf': str(PDF),
    'source_sha256': sha(PDF),
    'pdf_pages': len(doc),
    'article_page_offset': 2,
    'figure_count': 10,
    'table_count': 4,
    'fresh_render_method': 'PyMuPDF 1.27.2.3 at 360 dpi, same recorded clip, unmodified pixels compared with existing source assets',
    'pixel_match_count': len(all_assets) - len(pixel_failures),
    'pixel_mismatches': pixel_failures,
    'assets': all_assets,
})

topics = [
    'DTU cover, citation/year/DOI and general rights',
    'Image-only Wiley Analytical Science advertisement; no article page',
    'Abstract, Section 1 beginning, author affiliations, CC attribution notice',
    'Section 1 data heterogeneity, FAIR and battery ambiguity',
    'Figure 1, Section 1 ending, Section 2 Semantic Web beginning',
    'Section 2 RDF/IRI, Section 3 ontology/OWL/reasoners, Section 3.1 beginning',
    'Table 1 primitives, Figure 2 ontology hierarchy, Section 3.1',
    'Sections 3.1 ending, 3.2 EMMO perspectives, 3.3 beginning',
    'Figure 3 physical/measurement/model worlds, Section 3.3 MODA/OSMO',
    'Table 2 EMMO ecosystem, CHADA, Section 4 beginning',
    'Section 4 initiatives, Section 4.1 BattINFO, historical release plans',
    'Figure 4 annotations, Section 4.1.1 electrode, Table 3 definitions',
    'Figure 5 components, electrode roles/wording error, Section 4.1.2 electrolyte',
    'Figure 6 electrolyte, Section 4.1.3 ion bridge and separator',
    'Sections 4.1.4 battery and 4.1.5 measurement, Figure 7',
    'Table 4 eleven quantities, Nernst and Butler-Volmer equations',
    'Figure 8 equation dependencies, Sections 4.1.6 outlook and 4.2 BVCO',
    'Figures 9 value chain and 10 BVCO-BattINFO alignment',
    'Manufactured vs functional parts, Section 5 applications and 5.1 beginning',
    'Sections 5.1 neutral authoring, 5.2 concept search, 5.3 common access',
    'Section 5.3 shared services/AI, Section 6 challenges beginning',
    'Section 6 challenges/tools, Section 7 summary beginning',
    'Summary ending, SI declaration, acknowledgements, COI and refs [1]-[14]',
    'References [15]-[70]',
    'References [71]-[112]',
    'Biographies: Clark, Bleken, Stier, Flores',
    'Biographies: Andersen, Marcinek, Szczesna-Chrzan, Gaberscek',
    'Biographies: Palacin, Uhrin, Friis',
]
coverage = []
for i, page in enumerate(doc):
    text = page.get_text()
    coverage.append({
        'pdf_page': i + 1,
        'article_page': i - 1 if i >= 2 else None,
        'topic': topics[i],
        'text_characters_fresh_extraction': len(text),
        'text_sha256': hashlib.sha256(text.encode()).hexdigest(),
        'text_read': True,
        'visual_review': 'existing 360-dpi full-page contact sheet checked; individual source figures/tables additionally checked',
        'special_note': 'Advertisement is an image; text extraction is empty, visually reviewed' if i == 1 else None,
    })
dump('page_coverage.json', {
    'source_sha256': sha(PDF),
    'manual_read_complete': True,
    'pages_read': 28,
    'denominator': 28,
    'main_article_pages': 26,
    'supporting_information_read': False,
    'supporting_information_status': 'not_obtained; official Wiley route inaccessible in web tool on 2026-10-28',
    'coverage': coverage,
})

claims = [
    ('C01', 'paper', [3,4,5], 'Bài là review về common battery language và interoperability; không có benchmark tối ưu EMS.', 'Không suy ra tỷ lệ tiết kiệm chi phí/tuổi thọ.'),
    ('C02', 'paper', [4], 'Cùng từ battery có thể chỉ cell hoặc pack; ngữ cảnh và scope cần rõ.', 'Tên cột không xác lập cấp vật lý.'),
    ('C03', 'paper', [4], 'FAIR là nguyên tắc hướng dẫn, không tự quy định một triển khai kỹ thuật đầy đủ.', 'RDF không tự chứng nhận FAIR.'),
    ('C04', 'paper', [5,6], 'RDF và IRI giúp biểu diễn/định danh các quan hệ có hướng.', 'Label hoặc URI không tự chứng minh equivalence.'),
    ('C05', 'paper', [6,7], 'Classes, individuals, relations, restrictions, annotations và axioms có vai trò khác nhau.', 'Annotation không là logical axiom.'),
    ('C06', 'technical_analysis', [6], 'Ví dụ suy luận bộ phận cần kiểm tra property semantics và simple-property cardinality trong OWL 2 DL.', 'Không phải kết quả reasoner trên BattINFO; căn cứ W3C Section 11.'),
    ('C07', 'paper', [7,8], 'Figure 2 phân tầng top/middle/domain/application ontology.', 'Tổ chức module không phải một taxonomy class duy nhất.'),
    ('C08', 'paper', [8,9], 'EMMO có perspectives và nối vật thật, characterization và modelling.', 'Quan hệ validation khái niệm không chứng minh model đã validated.'),
    ('C09', 'paper', [9,10], 'MODA/OSMO và CHADA cho thấy nhu cầu metadata workflow có nghĩa máy xử lý.', 'Không bảo đảm version imports tương thích với BTO.'),
    ('C10', 'paper', [11], 'BattINFO là chemistry-neutral ở cấp cell, thành phần, vật liệu và interfaces.', 'Không lấy cấu trúc Li-ion làm bắt buộc cho mọi electrode.'),
    ('C11', 'paper', [12], 'Figure 4 cho thấy preferred/alternative labels và nguồn định nghĩa Battery.', 'Nhãn và link web không thay constraints/evidence.'),
    ('C12', 'paper', [12,13], 'Table 3 lựa chọn định nghĩa electrode dựa bản chất và interface.', 'Không gom mọi nguồn thành equivalentClass.'),
    ('C13', 'paper_wording_error_checked', [13], 'Câu oxidation/cathode và reduction/anode bị đảo; IUPAC định nghĩa anode-oxidation, cathode-reduction.', 'Lỗi câu chữ không chứng minh toàn ontology bất nhất.'),
    ('C14', 'paper', [13], 'Positive electrode mang vai trò cathode khi discharge, anode khi charge.', 'Không gắn role tĩnh cho mọi quá trình.'),
    ('C15', 'paper', [13,14], 'Electrolyte mô tả chức năng vận chuyển ion và cản electron, nhiều dạng vật liệu.', 'Chưa có solver tính transport properties.'),
    ('C16', 'paper', [14], 'Ion bridge phân biệt vùng nối ion với separator vật liệu.', 'Cần giữ object scope khi mapping BTO separator test.'),
    ('C17', 'paper', [15], 'BatteryCell và BatteryPack là subclass Battery; pack có cell.', 'Không áp cell limit cho pack chỉ vì cùng chữ battery.'),
    ('C18', 'paper', [15], 'Figure 7 tách measurement, result, system và instrument.', 'Metadata thiếu source không tự là verified measurement.'),
    ('C19', 'paper', [16], 'Table 4 liệt kê 11 đại lượng với quan hệ/definition/dimensions/source.', 'Cùng dimension/unit không xác lập cùng quantity meaning.'),
    ('C20', 'paper', [16,17], 'Nernst và Butler-Volmer được liên kết bằng các đại lượng và surface overpotential.', 'Dependency graph không tự là numerical solver.'),
    ('C21', 'technical_analysis', [16,17], 'T nhiệt động trong phương trình là Kelvin; Q reaction quotient không là q mAh Oxford.', 'Không map theo chữ cái.'),
    ('C22', 'historical_paper_claim', [17], 'Paper báo 271 terms, 205 trong electrochemistry, khoảng 30 generic vào tháng 8/2021.', 'Không là số class hiện tại hoặc số đếm snapshot dự án.'),
    ('C23', 'historical_paper_plan', [11,17], 'Stable release tháng 2/2022 là kế hoạch thời điểm viết.', 'Không xác nhận đã phát hành từ câu kế hoạch.'),
    ('C24', 'paper', [17,18,19], 'BVCO biểu diễn chuỗi process và phân biệt fabricated parts/functional parts với BattINFO.', 'Alignment có context/thời điểm, không equivalence toàn cục.'),
    ('C25', 'paper_potential_application', [19,20,21], 'Neutral authoring, concept search và common access là ba nhóm ứng dụng.', 'Không chuyển triển vọng thành measured performance.'),
    ('C26', 'paper_potential_application', [19], 'Digital twin cần component properties, performance models và sensor state.', '3D scene một mình không là validated digital twin.'),
    ('C27', 'paper', [21,22], 'Challenges gồm ecosystem, community adoption và tích hợp công cụ.', 'Trạng thái tool năm 2021 không là hiện trạng 2026.'),
    ('C28', 'local_verified_source_reference', [], 'Pilot có term sources pin battery0.9.0-beta, electrochemicalquantities0.12.1-beta và EMMO beta7.', 'Chỉ definition lookup, không Clark historical exact reproduction hoặc import closure.'),
    ('C29', 'proposed_research', [14,15,19,20,21], 'Kiểm tương thích bằng chứng theo scope/context/provenance trước quyết định BESS.', 'Đề xuất dự án, chưa là kết quả paper.'),
    ('C30', 'proposed_evaluation', [], 'So rule raw, rule chuẩn hóa và ontology với cùng data/rules/optimizer.', 'Ontology không được gán sẵn chiến thắng; cần oracle độc lập.'),
]
dump('claim_ledger.json', {
    'checked_date': '2026-10-28',
    'primary_paper_doi': 'https://doi.org/10.1002/aenm.202102702',
    'primary_pdf_sha256': sha(PDF),
    'claim_count': len(claims),
    'claims': [{'id': a, 'evidence_type': b, 'pdf_pages': c, 'article_pages': [p-2 for p in c], 'claim_vi': d, 'acceptance_boundary_vi': e} for a,b,c,d,e in claims],
    'external_primary_sources': [
        {'url': 'https://www.w3.org/TR/owl2-syntax/#Global_Restrictions_on_Axioms_in_OWL_2_DL', 'used_for': 'C06 simple property restriction', 'accessed': '2026-10-28'},
        {'url': 'https://goldbook.iupac.org/terms/view/A00370', 'used_for': 'C13 anode', 'accessed': '2026-10-28'},
        {'url': 'https://goldbook.iupac.org/terms/view/C00905', 'used_for': 'C13 cathode', 'accessed': '2026-10-28'},
    ],
    'local_source_reference_for_C28': str(ROOT / 'research/bto_reproduction/pilot/term_sources.json'),
})

doc[12].get_pixmap(matrix=fitz.Matrix(2,2), alpha=False).save(str(OUT / 'source_pdf13_wording_check.png'))
print(json.dumps({'pages': len(doc), 'assets_verified_by_hash': len(all_assets), 'fresh_pixels_match': len(all_assets)-len(pixel_failures), 'pixel_failures': pixel_failures, 'claims': len(claims)}, ensure_ascii=False))
