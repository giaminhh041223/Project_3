import json
import os

TRANS_DIR = "d:/Project_3/research/translation/translated_pages"
os.makedirs(TRANS_DIR, exist_ok=True)

# ==================== PAGE 13 ====================
with open("d:/Project_3/research/translation/raw_pages/page_13.json", "r", encoding="utf-8") as f:
    p13 = json.load(f)

p13_map = {
    0: {"skip": True},
    1: {
        "vi": "Hình 12. Tóm tắt các lớp, thuộc tính đối tượng (object properties) và thuộc tính dữ liệu (datatype properties) của BTO. Trong các góc nhìn thuộc tính đối tượng và dữ liệu, các mũi tên màu xanh lam và màu vàng lần lượt chỉ ra miền xác định (domain) và miền giá trị (range) của mỗi thuộc tính.",
        "is_caption": True
    },
    2: {"skip": True},
    3: {"skip": True}
}

p13_out = {"page_num": 13, "blocks": []}
for b in p13["blocks"]:
    bno = b["block_no"]
    info = p13_map.get(bno, {})
    p13_out["blocks"].append({
        "block_no": bno,
        "bbox": b["bbox"],
        "orig_text": b["text"],
        "vi_text": info.get("vi", b["text"]),
        "is_heading": info.get("is_heading", False),
        "is_caption": info.get("is_caption", False),
        "skip": info.get("skip", False)
    })

with open(f"{TRANS_DIR}/page_13_trans.json", "w", encoding="utf-8") as f:
    json.dump(p13_out, f, ensure_ascii=False, indent=2)

# ==================== PAGE 14 ====================
with open("d:/Project_3/research/translation/raw_pages/page_14.json", "r", encoding="utf-8") as f:
    p14 = json.load(f)

p14_map = {
    0: {"skip": True},
    1: {
        "vi": "Hình 13. Khởi tạo cá thể (instantiation) của một số lớp và thuộc tính ontology cho kịch bản thử nghiệm điện áp cao. Các hộp màu xám đại diện cho các cá thể từ BTO. Các hình elip màu xanh lam đại diện cho các cá thể từ EMMO, CHAMEO, BDO và EDO. Các mũi tên màu đen nét liền thể hiện các thuộc tính đối tượng (object properties), và các mũi tên màu xanh lá thể hiện các thuộc tính dữ liệu (datatype properties).",
        "is_caption": True
    },
    2: {"skip": True},
    3: {"skip": True}
}

p14_out = {"page_num": 14, "blocks": []}
for b in p14["blocks"]:
    bno = b["block_no"]
    info = p14_map.get(bno, {})
    p14_out["blocks"].append({
        "block_no": bno,
        "bbox": b["bbox"],
        "orig_text": b["text"],
        "vi_text": info.get("vi", b["text"]),
        "is_heading": info.get("is_heading", False),
        "is_caption": info.get("is_caption", False),
        "skip": info.get("skip", False)
    })

with open(f"{TRANS_DIR}/page_14_trans.json", "w", encoding="utf-8") as f:
    json.dump(p14_out, f, ensure_ascii=False, indent=2)

# ==================== PAGE 15 ====================
with open("d:/Project_3/research/translation/raw_pages/page_15.json", "r", encoding="utf-8") as f:
    p15 = json.load(f)

p15_map = {
    0: {"skip": True},
    1: {
        "vi": "toàn diện cho việc biểu diễn tri thức trong thử nghiệm pin và kiểm soát chất lượng pin. Bằng cách mô hình hóa các yêu cầu phần cứng thử nghiệm, quy trình hiệu chuẩn và các đặc tính của mẫu pin, BTO cho phép các phòng thí nghiệm nghiên cứu công nghiệp tối ưu hóa chiến lược thử nghiệm và nâng cao hiệu quả tổng thể.",
        "is_heading": False
    },
    2: {
        "vi": "Đồng thời, sự ra đời của BTO đã mở đường cho một khung ontology có thể được mở rộng và tích hợp thêm vào các nỗ lực tiêu chuẩn hóa và chuyển đổi số rộng lớn hơn trong ngành công nghiệp pin, chẳng hạn như hộ chiếu pin châu Âu và các hệ thống quản lý dữ liệu pin theo nguyên tắc FAIR. Các công việc tương lai sẽ tập trung vào việc mở rộng BTO để bao gồm các quy trình thử nghiệm cơ học và nhiệt bổ sung, tích hợp các mô hình phân loại tế bào nâng cao và hỗ trợ các kỹ thuật học máy để dự đoán hiệu năng pin.",
        "is_heading": False
    },
    3: {
        "vi": "Tuyên bố đóng góp của tác giả theo CRediT",
        "is_heading": True
    },
    4: {
        "vi": "Pierluigi Del Nostro: Viết – rà soát & chỉnh sửa, Trực quan hóa, Xác thực, Phương pháp luận, Điều tra, Khái niệm hóa. Gerhard Goldbeck: Khái niệm hóa, Phương pháp luận, Quản lý dự án, Giám sát. Ferry Kienberger: Khái niệm hóa, Phương pháp luận, Quản lý dự án, Giám sát, Viết – rà soát & chỉnh sửa. Manuel Moertelmaier: Điều tra, Nguồn lực, Quản lý dữ liệu. Andrea Pozzi: Khái niệm hóa, Phần mềm, Xác thực. Nawfal Al-Zubaidi-R-Smith: Điều tra, Nguồn lực, Quản lý dữ liệu. Daniele Toti: Khái niệm hóa, Phương pháp luận, Phần mềm, Xác thực, Viết – bản thảo gốc, Viết – rà soát & chỉnh sửa, Giám sát.",
        "is_heading": False
    },
    5: {
        "vi": "Tuyên bố về quyền lợi cạnh tranh",
        "is_heading": True
    },
    6: {
        "vi": "Các tác giả tuyên bố rằng họ không có bất kỳ lợi ích tài chính cạnh tranh hoặc mối quan hệ cá nhân nào được biết đến có thể ảnh hưởng đến công trình nghiên cứu được báo cáo trong bài báo này.",
        "is_heading": False
    },
    7: {
        "vi": "Lời cảm ơn",
        "is_heading": True
    },
    8: {
        "vi": "Công trình này được hỗ trợ bởi Chương trình Nghiên cứu và Đổi mới Horizon 2020 của Liên minh Châu Âu theo thỏa thuận tài trợ số 952869 (NanoMECommons).",
        "is_heading": False
    },
    9: {
        "vi": "Tính khả dụng của dữ liệu",
        "is_heading": True
    },
    10: {
        "vi": "Ontology và các cá thể của nó cho các kịch bản mẫu có sẵn công khai tại kho lưu trữ GitHub và Zenodo (https://doi.org/10.5281/zenodo.11384737).",
        "is_heading": False
    },
    11: {
        "vi": "Tài liệu tham khảo (References)",
        "is_heading": True
    },
    39: {"skip": True},
    40: {"skip": True}
}

p15_out = {"page_num": 15, "blocks": []}
for b in p15["blocks"]:
    bno = b["block_no"]
    info = p15_map.get(bno, {})
    # For reference blocks (bno >= 12 and bno <= 38), keep English citation intact for bibliographic traceability
    if bno >= 12 and bno <= 38:
        p15_out["blocks"].append({
            "block_no": bno,
            "bbox": b["bbox"],
            "orig_text": b["text"],
            "vi_text": b["text"],
            "is_heading": False,
            "is_caption": False,
            "skip": False
        })
    else:
        p15_out["blocks"].append({
            "block_no": bno,
            "bbox": b["bbox"],
            "orig_text": b["text"],
            "vi_text": info.get("vi", b["text"]),
            "is_heading": info.get("is_heading", False),
            "is_caption": info.get("is_caption", False),
            "skip": info.get("skip", False)
        })

with open(f"{TRANS_DIR}/page_15_trans.json", "w", encoding="utf-8") as f:
    json.dump(p15_out, f, ensure_ascii=False, indent=2)

# ==================== PAGE 16 ====================
with open("d:/Project_3/research/translation/raw_pages/page_16.json", "r", encoding="utf-8") as f:
    p16 = json.load(f)

p16_map = {
    0: {"skip": True},
    14: {"skip": True},
    15: {"skip": True}
}

p16_out = {"page_num": 16, "blocks": []}
for b in p16["blocks"]:
    bno = b["block_no"]
    info = p16_map.get(bno, {})
    # For reference blocks (bno 1 to 13), keep English citation intact
    p16_out["blocks"].append({
        "block_no": bno,
        "bbox": b["bbox"],
        "orig_text": b["text"],
        "vi_text": b["text"],
        "is_heading": False,
        "is_caption": False,
        "skip": info.get("skip", False)
    })

with open(f"{TRANS_DIR}/page_16_trans.json", "w", encoding="utf-8") as f:
    json.dump(p16_out, f, ensure_ascii=False, indent=2)

print("Batch 4 (Pages 13, 14, 15, 16) generated successfully!")
