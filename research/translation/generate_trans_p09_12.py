# -*- coding: utf-8 -*-
"""
Script to generate translated JSONs for pages 9, 10, 11, 12 of BTO paper.
"""
import json
import os

translated_data = {}

# ==============================================================================
# PAGE 9
# ==============================================================================
translated_data[9] = {
    0: {
        "text": "P. Del Nostro và cs.\n",
        "skip": True
    },
    1: {
        "text": "Hình 5. Các class và property được sử dụng để biểu diễn môi trường đặc tính hóa cho thử nghiệm pin.\n",
        "is_caption": True,
        "skip": False
    },
    2: {
        "text": "trong một tế bào LiB đơn lẻ và để xác định các khuyết tật khác nhau trong các cụm tế bào pin khô (dry cell stacks) dưới ứng suất điện áp (Hoffmann và cs., 2021). Để tiến hành thử nghiệm, hiện tượng phóng điện cục bộ (partial discharge) đã được đo bằng ampe kế Keysight B2985A tích hợp nguồn điện áp bên trong 1000 V và độ phân giải dòng điện tối thiểu theo thông số là 0,01 fA. Các cụm tế bào pin khô được tạo thành với màng ngăn kích thước 70 mm × 50 mm có chiều cao/độ dày 23 μm; các điện cực và màng ngăn không có vỏ bọc dạng túi (pouch foil housings). Phóng điện cục bộ được đo trong điều kiện môi trường xung quanh (nhiệt độ 15 độ C và độ ẩm 65%).\n",
        "skip": False
    },
    3: {
        "text": "6.2. Triển khai\n",
        "is_heading": True,
        "skip": False
    },
    4: {
        "text": "Kịch bản ứng dụng nêu trên đã được mô hình hóa thông qua BTO bằng cách khởi tạo thể hiện cho các named individual tương ứng (các instance được biểu diễn trong Hình 13) bên trong cơ sở dữ liệu đồ thị triplestore StarDog 7+. Một loạt các truy vấn đã được thực thi trong StarDog Studio đối với triplestore nhằm minh chứng các năng lực của BTO trong việc giải quyết những yêu cầu của kịch bản ứng dụng. Hình 9, 10 và 11 minh họa các truy vấn ví dụ, trong đó các thuộc tính định lượng và định tính của mẫu thử, môi trường thử nghiệm và phần cứng được truy xuất.\n",
        "skip": False
    },
    5: {
        "text": "Hình 9 minh họa một truy vấn nhằm truy xuất các thuộc tính của môi trường đặc tính hóa pin cho một thí nghiệm thử nghiệm pin, chẳng hạn như nhiệt độ môi trường xung quanh – yếu tố quan trọng đối với việc hiệu chuẩn chính xác điện áp và dòng điện.\n",
        "skip": False
    },
    6: {
        "text": "Hình 10 trình bày một truy vấn nhằm truy xuất các thuộc tính của mẫu pin (chỉ có duy nhất một individual như vậy xuất hiện trong triplestore, theo dữ liệu instance hiện có). Ví dụ, độ dày của màng ngăn (‘chiều cao mẫu’; ở đây là 23 μm) đặc biệt cần thiết cho việc lựa chọn các mức điện áp phù hợp của thiết bị thử nghiệm phần cứng cho phép thử điện áp cao\n",
        "skip": False
    },
    7: {
        "text": ", trong khi chiều dài và chiều rộng của mẫu lại có vai trò then chốt trong việc sử dụng các gá kẹp cơ khí và điện thích hợp để kết nối màng ngăn với thiết bị thử nghiệm phần cứng.\n",
        "skip": False
    },
    8: {
        "text": "Hình 11 trình bày một truy vấn nhằm truy xuất các thuộc tính của phần cứng đặc tính hóa được dùng để thử nghiệm màng ngăn pin. Đặc biệt quan trọng là các thông số kỹ thuật về dòng điện và điện áp của thiết bị thử; ví dụ, điện áp cực đại 1000 V được yêu cầu để đo lường các màng ngăn khác nhau có độ dày khác nhau.\n",
        "skip": False
    },
    9: {
        "text": "6.3. Tính khả dụng của ontology và các thông số kỹ thuật\n",
        "is_heading": True,
        "skip": False
    },
    10: {
        "text": "BTO được xây dựng dựa trên các hình thức luận chuẩn của RDF (W3C, 2014a), RDFS (W3C, 2014b) và OWL (W3C, 2012), đồng thời đã được triển khai và thử nghiệm trên triplestore StarDog phiên bản 7 (StarDog, 2019–2022). Ngôn ngữ Java (phiên bản 1.8+) đã được sử dụng để phát triển các công cụ phần mềm hỗ trợ. Phiên bản khẳng định (asserted version) của ontology được công khai trên GitHub tại: https://github.com/emmo-repo/battery-testing-ontology, và cũng có thể truy cập qua URL sau: http://w3id.org/emmo-bto/bto, URL này chuyển hướng đến tệp TTL của ontology (https://raw.githubusercontent.com/emmo-repo/battery-testing-ontology/main/battery-testing-ontology.ttl). Bản thể học đã được kiểm tra các bẫy lỗi (pitfalls) và vấn đề tiềm ẩn thông qua công cụ OOPS (Poveda-Villalón và cs., 2014), và không có cạm bẫy lỗi nào được phát hiện; lưu ý rằng công cụ OOPS yêu cầu nhập URL trực tiếp của tệp TTL. Hình 8 hiển thị ảnh chụp màn hình kết quả từ các công cụ OOPS! và FOOPS!. Tập dữ liệu (Al-Zubaidi R-Smith và cs., 2024) chứa siêu dữ liệu và dữ liệu thu được từ kịch bản ứng dụng được trình bày trong Mục 6, dùng để khởi tạo các individual của ontology, có thể được tìm thấy tại URL sau: https://doi.org/10.5281/zenodo.11384737.\n",
        "skip": False
    },
    11: {
        "text": "Computers in Industry 164 (2025) 104203 \n",
        "skip": True
    },
    12: {
        "text": "9 \n",
        "skip": True
    }
}

# ==============================================================================
# PAGE 10
# ==============================================================================
translated_data[10] = {
    0: {
        "text": "P. Del Nostro và cs.\n",
        "skip": True
    },
    1: {
        "text": "Hình 6. Các class và property được sử dụng để biểu diễn phần cứng đặc tính hóa cho thử nghiệm pin.\n",
        "is_caption": True,
        "skip": False
    },
    2: {
        "text": "Hình 7. Biểu diễn của một mẫu pin.\n",
        "is_caption": True,
        "skip": False
    },
    3: {
        "text": "7. Thảo luận\n",
        "is_heading": True,
        "skip": False
    },
    4: {
        "text": "Công trình này nằm trong bối cảnh chung của các cách tiếp cận số hóa nhằm hỗ trợ hiện thực hóa các nguyên tắc dữ liệu FAIR trong lĩnh vực khoa học và kỹ thuật vật liệu (MSE) (chẳng hạn xem Bayerlein và cs. (2022)).\n",
        "skip": False
    },
    5: {
        "text": "Như đã được thảo luận bởi Nasrabadi và cs. (2023), một lượng lớn dữ liệu\n",
        "skip": False
    },
    6: {
        "text": "được tạo ra, chẳng hạn trong các phòng thí nghiệm thử nghiệm vật liệu, không đáp ứng các\n",
        "skip": False
    },
    7: {
        "text": "nguyên tắc FAIR, và do đó các cơ hội phát triển sản phẩm dựa trên dữ liệu\n",
        "skip": False
    },
    8: {
        "text": "không thể được hiện thực hóa. Tương tự, Pelkie và Pozzo (2023) lập luận rằng\n",
        "skip": False
    },
    9: {
        "text": "“nếu các thực hành quản lý dữ liệu của chúng ta không theo kịp tiến bộ trong\n",
        "skip": False
    },
    10: {
        "text": "tự động hóa, cuộc cách mạng này có nguy cơ nhấn chìm chúng ta trong dữ liệu không thể sử dụng được”.\n",
        "skip": False
    },
    11: {
        "text": "Computers in Industry 164 (2025) 104203 \n",
        "skip": True
    },
    12: {
        "text": "10 \n",
        "skip": True
    }
}

# ==============================================================================
# PAGE 11
# ==============================================================================
translated_data[11] = {
    0: {
        "text": "P. Del Nostro và cs.\n",
        "skip": True
    },
    1: {
        "text": "Hình 8. Kết quả từ các công cụ OOPS! (https://oops.linkeddata.es/index.jsp) và FOOPS! https://foops.linkeddata.es/FAIR_validator.html.\n",
        "is_caption": True,
        "skip": False
    },
    2: {
        "text": "Hình 9. Truy vấn bằng ngôn ngữ SPARQL, được thực thi khi kích hoạt suy luận (reasoning), nhằm truy xuất các thuộc tính của môi trường đặc tính hóa pin cho một thí nghiệm thử nghiệm pin. Truy vấn được thực hiện trong môi trường StarDog Studio đối với triplestore StarDog 7+ nơi lưu trữ schema và các individual của BTO, thiết lập mức suy luận là “SL”. Truy vấn được hiển thị ở phần trên cùng của hình, trong khi kết quả truy vấn được hiển thị ở phần dưới cùng.\n",
        "is_caption": True,
        "skip": False
    },
    3: {
        "text": "Mặt khác, trong khi các công cụ và phương pháp dựa trên công nghệ web ngữ nghĩa mang lại một hướng tiếp cận đầy hứa hẹn để vượt qua các vấn đề quản lý dữ liệu và số hóa, thì lĩnh vực khoa học và kỹ thuật vật liệu cho đến gần đây vẫn thiếu các khung ontology phù hợp.\n",
        "skip": False
    },
    4: {
        "text": "Nasrabadi và cs. (2023) cũng như Bayerlein và cs. (2024) thảo luận rằng tính đa dạng của lĩnh vực này cùng nhiều góc nhìn chuyên ngành khác nhau là một thách thức đáng kể. Mặc dù lĩnh vực MSE đã bắt đầu áp dụng các hệ thống Top-Level Ontology (TLO) và Middle-Level Ontology (MSO) (De Baas và cs., 2023), chẳng hạn như EMMO, để cải thiện việc tích hợp nhiều phân ngành đa dạng, song các vấn đề về thuật ngữ và sự thiếu vắng các bộ từ vựng được đồng thuận rộng rãi hoặc chuẩn hóa vẫn còn tồn tại. Nghiên cứu được trình bày ở đây rất tương đồng với Mutz và cs. (2023b), ở chỗ nó đặt các siêu dữ liệu hiện có vào một khung ontology như một phương tiện nhằm mang lại sự khái niệm hóa tốt hơn và ‘ý nghĩa’ cho các thuật ngữ vượt ra ngoài việc chỉ sử dụng một số ‘tên gọi’ hay nhãn đơn thuần. Do đó, phù hợp với nhận định của Nasrabadi và cs. (2023), BTO có khả năng cung cấp “các kết quả thử nghiệm được biểu diễn dưới dạng số hóa và giàu tính biểu đạt”, tức là dựa trên các ontology chung và diễn đạt các giao thức cũng như tiêu chuẩn thử nghiệm nhất định. BTO vì vậy sẽ đóng góp vào việc giúp các kỹ sư vật liệu truy cập dữ liệu liên quan dễ dàng hơn, từ đó hỗ trợ thiết kế sản phẩm kỹ thuật số.\n",
        "skip": False
    },
    5: {
        "text": "Về phương diện này, như được khám phá trong công trình hiện tại, BTO mang lại đóng góp khác biệt cho việc thử nghiệm pin trong toàn bộ chuỗi giá trị. Nó trải rộng từ khâu sản xuất từng tế bào pin riêng lẻ, bao gồm các loại lăng trụ (prismatic), túi (pouch) và hình trụ (cylindrical), đến việc đánh giá trạng thái sức khỏe (State of Health - SoH) của các module và bộ pin (pack), cũng như tích hợp kiểm soát chất lượng cho các ứng dụng vòng đời thứ hai (second-life). BTO tập trung vào các phương pháp thử nghiệm pin tiên tiến sử dụng dữ liệu chuỗi thời gian của dòng điện và điện áp, chẳng hạn như phổ trở kháng điện hóa (electrochemical impedance spectroscopy - EIS), các phép thử tự xả và phép thử điện áp cao. Nó mô hình hóa hiệu quả các yêu cầu về phần cứng thử nghiệm cần thiết để đo các đặc tính tế bào pin cụ thể, giải quyết các khía cạnh như hiệu chuẩn điện của các hệ thống thử nghiệm (bao gồm phần cứng và gá kẹp cơ khí) cùng độ không đảm bảo đo do các yếu tố đo lường học. Với việc nhấn mạnh vào khả năng truy xuất nguồn gốc đo lường (metrological traceability) cho các phép thử điện, BTO rất phù hợp để tích hợp vào hệ sinh thái ontology pin rộng lớn hơn, mang lại một khung làm việc đáng tin cậy cho việc tiến hành thử nghiệm pin độ chính xác cao.\n",
        "skip": False
    },
    6: {
        "text": "Đối với ứng dụng cụ thể của thí nghiệm điện áp cao, BTO đã được sử dụng để truy xuất môi trường đặc tính hóa pin, đặc biệt là nhiệt độ và độ ẩm cho phép thử độ cách điện của lớp màng ngăn trong một tế bào LiB đơn lẻ (Hình 9). Ngoài ra, các thuộc tính mẫu pin cũng được truy xuất, cụ thể là kích thước mẫu vốn\n",
        "skip": False
    },
    7: {
        "text": "Computers in Industry 164 (2025) 104203 \n",
        "skip": True
    },
    8: {
        "text": "11 \n",
        "skip": True
    }
}

# ==============================================================================
# PAGE 12
# ==============================================================================
translated_data[12] = {
    0: {
        "text": "P. Del Nostro và cs.\n",
        "skip": True
    },
    1: {
        "text": "Hình 10. Truy vấn bằng ngôn ngữ SPARQL, được thực thi khi kích hoạt suy luận (reasoning), nhằm truy xuất các thuộc tính của mẫu pin cho một thí nghiệm thử nghiệm pin. Truy vấn được thực hiện trong môi trường StarDog Studio đối với triplestore StarDog 7+ nơi lưu trữ schema và các individual của BTO, thiết lập mức suy luận là “SL”. Truy vấn được hiển thị ở phần trên cùng của hình, trong khi kết quả truy vấn được hiển thị ở phần dưới cùng.\n",
        "is_caption": True,
        "skip": False
    },
    2: {
        "text": "Hình 11. Truy vấn bằng ngôn ngữ SPARQL, được thực thi khi kích hoạt suy luận (reasoning), nhằm truy xuất các thuộc tính của phần cứng đặc tính hóa cho một thí nghiệm thử nghiệm pin. Truy vấn được thực hiện trong môi trường StarDog Studio đối với triplestore StarDog 7+ nơi lưu trữ schema và các individual của BTO, thiết lập mức suy luận là “SL”. Truy vấn được hiển thị ở phần trên cùng của hình, trong khi kết quả truy vấn được hiển thị ở phần dưới cùng.\n",
        "is_caption": True,
        "skip": False
    },
    3: {
        "text": "rất quan trọng để xác định các khuyết tật trong cụm tế bào pin khô dưới ứng suất điện áp\n",
        "skip": False
    },
    4: {
        "text": "điện (Hình 10). Các thông số kỹ thuật phần cứng, chẳng hạn như số hiệu model\n",
        "skip": False
    },
    5: {
        "text": "của thiết bị thử và các thông số điện áp tương ứng, là rất cần thiết nhằm\n",
        "skip": False
    },
    6: {
        "text": "tiến hành phép thử, đặc biệt là dải điện áp cực đại\n",
        "skip": False
    },
    7: {
        "text": "và thông số dòng điện tối thiểu (Hình 11). Tập hợp thông tin này\n",
        "skip": False
    },
    8: {
        "text": "hỗ trợ các phòng thí nghiệm công nghiệp lập kế hoạch và thực thi các phép thử\n",
        "skip": False
    },
    9: {
        "text": "nghiệm điện cho pin, từ đó nâng cao hiệu quả thử nghiệm và giảm thiểu nguy cơ thất bại trong thí nghiệm cũng như thời gian ngừng hoạt động của thiết bị phòng lab.\n",
        "skip": False
    },
    10: {
        "text": "8. Kết luận\n",
        "is_heading": True,
        "skip": False
    },
    11: {
        "text": "Công trình này đã trình bày chi tiết về Battery Testing Ontology (BTO), sự ra đời của ontology này mang lại một giải pháp đầy hứa hẹn bằng việc cung cấp một khuôn khổ chuẩn hóa,\n",
        "skip": False
    },
    12: {
        "text": "Computers in Industry 164 (2025) 104203 \n",
        "skip": True
    },
    13: {
        "text": "12 \n",
        "skip": True
    }
}

raw_dir = r"d:/Project_3/research/translation/raw_pages"
out_dir = r"d:/Project_3/research/translation/translated_pages"
os.makedirs(out_dir, exist_ok=True)

for page_num in [9, 10, 11, 12]:
    raw_path = os.path.join(raw_dir, f"page_{page_num:02d}.json")
    out_path = os.path.join(out_dir, f"page_{page_num:02d}_trans.json")
    
    with open(raw_path, 'r', encoding='utf-8') as f:
        page_raw = json.load(f)
        
    blocks_out = []
    page_trans = translated_data[page_num]
    
    for block in page_raw['blocks']:
        bno = block['block_no']
        if bno not in page_trans:
            raise ValueError(f"Missing translation for page {page_num}, block {bno}")
            
        trans_info = page_trans[bno]
        block_copy = {
            "block_no": bno,
            "bbox": block['bbox'],
            "type": block.get('type', 0),
            "original_text": block['text'],
            "translated_text": trans_info['text'],
            "text": trans_info['text']
        }
        
        if trans_info.get("is_heading"):
            block_copy["is_heading"] = True
        if trans_info.get("is_caption"):
            block_copy["is_caption"] = True
        if trans_info.get("skip"):
            block_copy["skip"] = True
        else:
            block_copy["skip"] = False
            
        blocks_out.append(block_copy)
        
    out_obj = {
        "page_num": page_num,
        "rect": page_raw["rect"],
        "blocks": blocks_out
    }
    
    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump(out_obj, f, ensure_ascii=False, indent=2)
        
    print(f"Generated {out_path} with {len(blocks_out)} blocks.")
