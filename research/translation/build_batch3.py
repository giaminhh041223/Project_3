import json
import os

TRANS_DIR = "d:/Project_3/research/translation/translated_pages"
os.makedirs(TRANS_DIR, exist_ok=True)

# ==================== PAGE 9 ====================
with open("d:/Project_3/research/translation/raw_pages/page_09.json", "r", encoding="utf-8") as f:
    p9 = json.load(f)

p9_map = {
    0: {"skip": True},
    1: {
        "vi": "Hình 5. Các lớp và thuộc tính được sử dụng để biểu diễn môi trường đặc tính hóa cho thử nghiệm pin.",
        "is_caption": True
    },
    2: {
        "vi": "trong tế bào túi khô (dry pouch cell). Thử nghiệm điện áp cao được áp dụng giữa cực dương và cực âm của tế bào pin khô, sử dụng thiết bị đo điện trở cao / nguồn đo chính xác (Keysight B2985A). Một điện áp thử nghiệm được đặt vào trong một khoảng thời gian xác định, và dòng rò chạy qua lớp màng ngăn được đo lường chính xác. Dòng rò này phản ánh trực tiếp chất lượng cách điện của màng ngăn; bất kỳ sự gia tăng dòng điện nào đều chỉ ra sự hiện diện của các khuyết tật, lỗ kim hoặc sự suy giảm chất lượng cách điện.",
        "is_heading": False
    },
    3: {
        "vi": "6.2. Đánh giá thông qua các câu hỏi năng lực",
        "is_heading": True
    },
    4: {
        "vi": "Để đánh giá tính hữu dụng và tính biểu đạt của BTO, một kịch bản thử nghiệm đã được mô hình hóa và đưa vào ontology dưới dạng các cá thể (individuals). Sau đó, một loạt các truy vấn SPARQL đã được xây dựng và thực thi đối với triplestore lưu trữ BTO (sử dụng StarDog với mức suy luận 'SL') để trả lời các câu hỏi năng lực đã xác định.",
        "is_heading": False
    },
    5: {
        "vi": "Hình 9 hiển thị một truy vấn để truy xuất các thuộc tính của môi trường đặc tính hóa pin cho phép thử này, trả lời cho CQ10.",
        "is_heading": False
    },
    6: {
        "vi": "Hình 10 hiển thị một truy vấn để truy xuất các thuộc tính của mẫu pin, cụ thể là kích thước và độ dày màng ngăn, trả lời cho CQ8.",
        "is_heading": False
    },
    7: {
        "vi": "thử nghiệm, trong khi chiều dài và chiều rộng của mẫu là phù hợp để sử dụng đồ gá cơ khí thích hợp.",
        "is_heading": False
    },
    8: {
        "vi": "Hình 11 hiển thị một truy vấn để truy xuất các thuộc tính của phần cứng đặc tính hóa (máy đo B2985A), bao gồm các thông số điện áp và dòng điện, cũng như ngày hiệu chuẩn, trả lời cho CQ4 và một phần CQ3.",
        "is_heading": False
    },
    9: {
        "vi": "6.3. Tính khả dụng của ontology và các thông số kỹ thuật",
        "is_heading": True
    },
    10: {
        "vi": "BTO đã được tạo ra bằng cách sử dụng các hình thức luận của RDF (W3C, 2014a), RDFS (W3C, 2014b) và OWL (W3C, 2012). Phiên bản chính thức của BTO được cung cấp tại kho lưu trữ GitHub của EMMO: https://github.com/emmo-repo/battery-testing-ontology. Các cá thể mô tả kịch bản thử nghiệm được lưu trữ trong tệp riêng và có sẵn công khai tại Zenodo (Al-Zubaidi R-Smith và cs., 2024, https://doi.org/10.5281/zenodo.11384737). Để hỗ trợ trực quan hóa, tài liệu WebVOWL tương tác cũng được cung cấp cùng với ontology.",
        "is_heading": False
    },
    11: {"skip": True},
    12: {"skip": True}
}

p9_out = {"page_num": 9, "blocks": []}
for b in p9["blocks"]:
    bno = b["block_no"]
    info = p9_map.get(bno, {})
    p9_out["blocks"].append({
        "block_no": bno,
        "bbox": b["bbox"],
        "orig_text": b["text"],
        "vi_text": info.get("vi", b["text"]),
        "is_heading": info.get("is_heading", False),
        "is_caption": info.get("is_caption", False),
        "skip": info.get("skip", False)
    })

with open(f"{TRANS_DIR}/page_09_trans.json", "w", encoding="utf-8") as f:
    json.dump(p9_out, f, ensure_ascii=False, indent=2)

# ==================== PAGE 10 ====================
with open("d:/Project_3/research/translation/raw_pages/page_10.json", "r", encoding="utf-8") as f:
    p10 = json.load(f)

p10_map = {
    0: {"skip": True},
    1: {
        "vi": "Hình 6. Các lớp và thuộc tính được sử dụng để biểu diễn phần cứng đặc tính hóa cho thử nghiệm pin.",
        "is_caption": True
    },
    2: {
        "vi": "Hình 7. Biểu diễn của một mẫu pin.",
        "is_caption": True
    },
    3: {
        "vi": "7. Thảo luận",
        "is_heading": True
    },
    4: {
        "vi": "Nghiên cứu này nằm trong bối cảnh chung của các cách tiếp cận số hóa hỗ trợ việc hiện thực hóa các nguyên tắc dữ liệu FAIR trong lĩnh vực khoa học và kỹ thuật vật liệu (MSE) (xem ví dụ Bayerlein và cs. (2022)).",
        "is_heading": False
    },
    5: {
        "vi": "Như đã được thảo luận bởi Nasrabadi và cs. (2023), một lượng lớn dữ liệu",
        "is_heading": False
    },
    6: {
        "vi": "được tạo ra ví dụ như trong các phòng thí nghiệm thử nghiệm vật liệu không đáp ứng các nguyên tắc FAIR,",
        "is_heading": False
    },
    7: {
        "vi": "và do đó các cơ hội phát triển sản phẩm dựa trên dữ liệu không thể được phát huy đầy đủ.",
        "is_heading": False
    },
    8: {
        "vi": "Tương tự, Pelkie và Pozzo (2023) lập luận rằng",
        "is_heading": False
    },
    9: {
        "vi": "‘‘nếu các thực hành quản lý dữ liệu của chúng ta không theo kịp tiến bộ trong tự động hóa,",
        "is_heading": False
    },
    10: {
        "vi": "cuộc cách mạng này đe dọa sẽ nhấn chìm chúng ta trong dữ liệu không thể sử dụng được’’.",
        "is_heading": False
    },
    11: {"skip": True},
    12: {"skip": True}
}

p10_out = {"page_num": 10, "blocks": []}
for b in p10["blocks"]:
    bno = b["block_no"]
    info = p10_map.get(bno, {})
    p10_out["blocks"].append({
        "block_no": bno,
        "bbox": b["bbox"],
        "orig_text": b["text"],
        "vi_text": info.get("vi", b["text"]),
        "is_heading": info.get("is_heading", False),
        "is_caption": info.get("is_caption", False),
        "skip": info.get("skip", False)
    })

with open(f"{TRANS_DIR}/page_10_trans.json", "w", encoding="utf-8") as f:
    json.dump(p10_out, f, ensure_ascii=False, indent=2)

# ==================== PAGE 11 ====================
with open("d:/Project_3/research/translation/raw_pages/page_11.json", "r", encoding="utf-8") as f:
    p11 = json.load(f)

p11_map = {
    0: {"skip": True},
    1: {
        "vi": "Hình 8. Kết quả từ các công cụ OOPS! (https://oops.linkeddata.es/index.jsp) và FOOPS! (https://foops.linkeddata.es/FAIR_validator.html).",
        "is_caption": True
    },
    2: {
        "vi": "Hình 9. Truy vấn bằng ngôn ngữ SPARQL, được thực thi với chế độ suy luận đang bật, nhằm truy xuất các thuộc tính của môi trường đặc tính hóa pin cho một thí nghiệm thử nghiệm pin. Truy vấn được thực hiện trong môi trường StarDog Studio đối với triplestore StarDog 7+ nơi lưu trữ schema và các cá thể của BTO, thiết lập mức suy luận ‘‘SL’’. Truy vấn được hiển thị ở phần trên cùng của hình, trong khi kết quả của nó được hiển thị ở phần dưới cùng.",
        "is_caption": True
    },
    3: {
        "vi": "Mặt khác, trong khi các công cụ và phương pháp dựa trên công nghệ web ngữ nghĩa mang lại một cách tiếp cận đầy hứa hẹn để vượt qua các vấn đề quản lý dữ liệu và số hóa, lĩnh vực khoa học và kỹ thuật vật liệu cho đến gần đây vẫn thiếu các khung ontology phù hợp.",
        "is_heading": False
    },
    4: {
        "vi": "Nasrabadi và cs. (2023) cũng như Bayerlein và cs. (2024) thảo luận về sự đa dạng của lĩnh vực này và phạm vi rộng lớn các quan điểm chuyên ngành như một thách thức đáng kể. Mặc dù lĩnh vực MSE đã bắt đầu áp dụng các hệ thống Top-Level Ontologies (TLO) và Middle-Level Ontologies (MSO) (De Baas và cs., 2023), chẳng hạn như EMMO, để cải thiện việc tích hợp nhiều chuyên ngành, các vấn đề về thuật ngữ và việc thiếu các từ vựng được thống nhất rộng rãi hoặc được chuẩn hóa vẫn tồn tại. Công trình được trình bày ở đây rất phù hợp với Mutz và cs. (2023b), ở chỗ nó đặt các siêu dữ liệu hiện có vào một khung ontology như một phương tiện để cung cấp khả năng khái niệm hóa và 'ý nghĩa' tốt hơn cho các thuật ngữ, vượt ra ngoài việc chỉ sử dụng một số 'tên gọi' hoặc nhãn nhất định. Do đó, phù hợp với Nasrabadi và cs. (2023), BTO có khả năng cung cấp ‘‘kết quả thử nghiệm được biểu diễn dưới dạng kỹ thuật số và mang tính biểu đạt cao’’, tức là dựa trên các ontology chung và thể hiện các giao thức cũng như tiêu chuẩn thử nghiệm nhất định. BTO do đó sẽ đóng góp vào việc giúp các kỹ sư vật liệu tiếp cận dễ dàng hơn với dữ liệu liên quan, và từ đó hướng tới thiết kế sản phẩm kỹ thuật số.",
        "is_heading": False
    },
    5: {
        "vi": "Về phương diện này, như được khám phá trong công trình hiện tại, BTO tạo ra một đóng góp khác biệt cho thử nghiệm pin trong toàn bộ chuỗi giá trị. Nó bao trùm từ sản xuất các tế bào đơn lẻ, bao gồm các loại lăng trụ, túi mềm và hình trụ, đến đánh giá Trạng thái Sức khỏe (SoH) của các mô-đun và pack pin, cũng như kết hợp kiểm soát chất lượng cho các ứng dụng vòng đời thứ hai. BTO tập trung vào các phương pháp thử nghiệm pin tiên tiến sử dụng dữ liệu chuỗi thời gian dòng điện và điện áp, chẳng hạn như phổ trở kháng điện hóa, các phép thử tự xả và các phép thử điện áp cao. Nó mô hình hóa hiệu quả các yêu cầu đối với phần cứng thử nghiệm cần thiết để đo các thuộc tính cụ thể của tế bào pin, giải quyết các khía cạnh như hiệu chuẩn điện của các hệ thống thử nghiệm (bao gồm phần cứng và đồ gá cơ khí) và độ không đảm bảo trong các phép đo do các yếu tố đo lường học. Với sự nhấn mạnh vào tính liên kết đo lường cho các phép thử điện, BTO rất phù hợp để tích hợp vào hệ sinh thái ontology pin rộng lớn hơn, cung cấp một khung đáng tin cậy để tiến hành thử nghiệm pin có độ chính xác cao.",
        "is_heading": False
    },
    6: {
        "vi": "Đối với ứng dụng cụ thể của thí nghiệm điện áp cao, BTO đã được sử dụng để truy xuất môi trường đặc tính hóa pin, đặc biệt là nhiệt độ và độ ẩm để thử nghiệm độ cách điện của lớp màng ngăn trong một tế bào LiB đơn lẻ (Hình 9). Ngoài ra, các thuộc tính mẫu pin cũng được truy xuất, đặc biệt là kích thước mẫu vốn",
        "is_heading": False
    },
    7: {"skip": True},
    8: {"skip": True}
}

p11_out = {"page_num": 11, "blocks": []}
for b in p11["blocks"]:
    bno = b["block_no"]
    info = p11_map.get(bno, {})
    p11_out["blocks"].append({
        "block_no": bno,
        "bbox": b["bbox"],
        "orig_text": b["text"],
        "vi_text": info.get("vi", b["text"]),
        "is_heading": info.get("is_heading", False),
        "is_caption": info.get("is_caption", False),
        "skip": info.get("skip", False)
    })

with open(f"{TRANS_DIR}/page_11_trans.json", "w", encoding="utf-8") as f:
    json.dump(p11_out, f, ensure_ascii=False, indent=2)

# ==================== PAGE 12 ====================
with open("d:/Project_3/research/translation/raw_pages/page_12.json", "r", encoding="utf-8") as f:
    p12 = json.load(f)

p12_map = {
    0: {"skip": True},
    1: {
        "vi": "Hình 10. Truy vấn bằng ngôn ngữ SPARQL, được thực thi với chế độ suy luận đang bật, nhằm truy xuất các thuộc tính của mẫu pin cho một thí nghiệm thử nghiệm pin. Truy vấn được thực hiện trong môi trường StarDog Studio đối với triplestore StarDog 7+ nơi lưu trữ schema và các cá thể của BTO, thiết lập mức suy luận ‘‘SL’’. Truy vấn được hiển thị ở phần trên cùng của hình, trong khi kết quả của nó được hiển thị ở phần dưới cùng.",
        "is_caption": True
    },
    2: {
        "vi": "Hình 11. Truy vấn bằng ngôn ngữ SPARQL, được thực thi với chế độ suy luận đang bật, nhằm truy xuất các thuộc tính của phần cứng đặc tính hóa cho một thí nghiệm thử nghiệm pin. Truy vấn được thực hiện trong môi trường StarDog Studio đối với triplestore StarDog 7+ nơi lưu trữ schema và các cá thể của BTO, thiết lập mức suy luận ‘‘SL’’. Truy vấn được hiển thị ở phần trên cùng của hình, trong khi kết quả của nó được hiển thị ở phần dưới cùng.",
        "is_caption": True
    },
    3: {
        "vi": "rất thích hợp để xác định các khuyết tật trong các chồng tế bào khô dưới ứng suất điện áp",
        "is_heading": False
    },
    4: {
        "vi": "(Hình 10). Các thông số kỹ thuật phần cứng, ví dụ như số model của máy đo",
        "is_heading": False
    },
    5: {
        "vi": "và các thông số điện áp tương ứng là rất quan trọng để",
        "is_heading": False
    },
    6: {
        "vi": "tiến hành phép thử, đặc biệt là dải điện áp tối đa",
        "is_heading": False
    },
    7: {
        "vi": "và thông số dòng điện tối thiểu (Hình 11). Tập hợp thông tin này",
        "is_heading": False
    },
    8: {
        "vi": "hỗ trợ các phòng thí nghiệm nghiên cứu công nghiệp trong việc lập kế hoạch và thực hiện các phép thử",
        "is_heading": False
    },
    9: {
        "vi": "nghiệm pin điện, nhờ đó nâng cao hiệu quả thử nghiệm và giảm thiểu các hỏng hóc thực nghiệm tiềm ẩn cũng như thời gian ngừng hoạt động của thiết bị phòng lab.",
        "is_heading": False
    },
    10: {
        "vi": "8. Kết luận",
        "is_heading": True
    },
    11: {
        "vi": "Công trình này đã trình bày chi tiết về Battery Testing Ontology (BTO), việc ra đời của nó mang lại một giải pháp đầy hứa hẹn bằng cách cung cấp một khung ngữ nghĩa chuẩn hóa,",
        "is_heading": False
    },
    12: {"skip": True},
    13: {"skip": True}
}

p12_out = {"page_num": 12, "blocks": []}
for b in p12["blocks"]:
    bno = b["block_no"]
    info = p12_map.get(bno, {})
    p12_out["blocks"].append({
        "block_no": bno,
        "bbox": b["bbox"],
        "orig_text": b["text"],
        "vi_text": info.get("vi", b["text"]),
        "is_heading": info.get("is_heading", False),
        "is_caption": info.get("is_caption", False),
        "skip": info.get("skip", False)
    })

with open(f"{TRANS_DIR}/page_12_trans.json", "w", encoding="utf-8") as f:
    json.dump(p12_out, f, ensure_ascii=False, indent=2)

print("Batch 3 (Pages 9, 10, 11, 12) generated successfully!")
