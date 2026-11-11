import json
import os

TRANS_DIR = "d:/Project_3/research/translation/translated_pages"
os.makedirs(TRANS_DIR, exist_ok=True)

# ==================== PAGE 1 ====================
with open("d:/Project_3/research/translation/raw_pages/page_01.json", "r", encoding="utf-8") as f:
    p1 = json.load(f)

p1_map = {
    0: {"skip": True},
    1: {"skip": True},
    2: {"skip": True},
    3: {
        "vi": "Battery testing ontology: Khung ngữ nghĩa dựa trên EMMO để biểu diễn tri thức trong thử nghiệm và kiểm soát chất lượng pin",
        "is_heading": True
    },
    4: {
        "vi": "Pierluigi Del Nostro a, Gerhard Goldbeck a, Ferry Kienberger b, Manuel Moertelmaier b, Andrea Pozzi c, Nawfal Al-Zubaidi-R-Smith b, Daniele Toti a,c,d,*",
        "is_heading": False
    },
    5: {
        "vi": "a Goldbeck Consulting Limited, St. John’s Innovation Centre, Cowley Road, Cambridge, CB4 0WS, United Kingdom\nb Keysight Technologies GmbH, Gruberstrasse 40, Linz, 4020, Austria\nc Faculty of Mathematical, Physical and Natural Sciences, Catholic University of the Sacred Heart, via della Garzetta 48, Brescia, 25133, Italy\nd Department of Sciences, Roma Tre University, viale Marconi 446, Roma, 00146, Italy",
        "is_heading": False
    },
    6: {
        "vi": "THÔNG TIN BÀI BÁO",
        "is_heading": True
    },
    7: {
        "vi": "Từ khóa:\nApplication ontology\nKiểm soát chất lượng pin\nThử nghiệm pin\nMô hình hóa vật liệu\nKhung ngữ nghĩa",
        "is_heading": False
    },
    8: {
        "vi": "T Ó M   T Ắ T",
        "is_heading": True
    },
    9: {
        "vi": "Nhu cầu về các hệ thống quản lý pin tiên tiến (BMS) và quy trình thử nghiệm pin đang gia tăng mạnh mẽ do vai trò ngày càng tăng của xe điện (EV) và các hệ thống lưu trữ năng lượng. Sự đa dạng về chủng loại pin, thành phần hóa học và các kịch bản ứng dụng đặt ra nhiều thách thức trong việc thiết kế, tối ưu hóa BMS và xác định chiến lược thử nghiệm pin tối ưu. Để giải quyết các thách thức này, các công nghệ web ngữ nghĩa và ontology cung cấp một bộ từ vựng chung, có cấu trúc phục vụ chia sẻ và tái sử dụng thông tin trong quản lý và thử nghiệm pin. Nghiên cứu này giới thiệu Battery Testing Ontology (BTO), một khung ngữ nghĩa chuẩn hóa, toàn diện và linh hoạt để biểu diễn tri thức trong thử nghiệm tế bào pin điện và kiểm soát chất lượng. BTO mô hình hóa nhiều phép thử tế bào pin điện, chỉ định phần cứng thử nghiệm cần thiết, quy trình hiệu chuẩn, gá kẹp cơ khí của pin và tham chiếu đến dữ liệu đo lường điện. Ví dụ, ontology hỗ trợ các phép thử phổ trở kháng điện hóa, tự xả và kiểm tra màng ngăn điện áp cao, trong đó phép thử sau minh họa cụ thể các yêu cầu màng ngăn, thông số kỹ thuật phần cứng và chi tiết đo lường. Được định vị trong hệ sinh thái ontology của khoa học vật liệu, BTO liên kết với Elementary Multiperspective Material Ontology (EMMO) và các ontology miền liên quan như Characterization Methodology Ontology (CHAMEO). Công trình này trình bày chi tiết quá trình phát triển, cấu trúc, các thành phần và ứng dụng của BTO, làm nổi bật những đóng góp quan trọng của nó cho lĩnh vực thử nghiệm pin.",
        "is_heading": False
    },
    10: {
        "vi": "1. Giới thiệu",
        "is_heading": True
    },
    11: {
        "vi": "Tầm quan trọng của việc phát triển các hệ thống quản lý pin tiên tiến và thông minh (BMS) cùng các quy trình thử nghiệm chất lượng pin hiệu quả đang gia tăng nhanh chóng đối với xe điện (EV) và các hệ thống lưu trữ năng lượng. Cụ thể, BMS đóng vai trò then chốt trong việc đảm bảo an toàn, độ tin cậy và tuổi thọ, qua đó ảnh hưởng trực tiếp đến hiệu năng và hiệu quả chi phí tổng thể của các hệ thống pin Lithium-ion. Tuy nhiên, sự đa dạng về chủng loại pin và các tình huống ứng dụng gây khó khăn cho việc thiết kế, thấu hiểu và tối ưu hóa BMS, cũng như tìm kiếm chiến lược thử nghiệm pin tốt nhất. Để giảm thiểu các vấn đề trong thử nghiệm pin và BMS, web ngữ nghĩa và ontology mang lại một bộ từ vựng chung có cấu trúc để chia sẻ và tái sử dụng thông tin trong lĩnh vực quản lý pin và kiểm thử chất lượng pin.",
        "is_heading": False
    },
    12: {
        "vi": "* Tác giả liên hệ tại: Khoa Khoa học Toán học, Vật lý và Tự nhiên, Đại học Công giáo Thánh Tâm, via della Garzetta 48, Brescia, 25133, Ý.",
        "is_heading": False
    },
    13: {
        "vi": "Địa chỉ E-mail: pierluigi@goldbeck-consulting.com (P. Del Nostro), gerhard@goldbeck-consulting.com (G. Goldbeck), ferry_kienberger@keysight.com (F. Kienberger), manuel_moertelmaier@keysight.com (M. Moertelmaier), andrea.pozzi@unicatt.it (A. Pozzi), nawfal.al-zubaidi-r-smith@keysight.com (N. Al-Zubaidi-R-Smith), daniele.toti@unicatt.it (D. Toti).",
        "is_heading": False
    },
    14: {
        "vi": "Trong bối cảnh này, bài báo giới thiệu một application ontology mới – Battery Testing Ontology (BTO) – nhằm mục đích cung cấp một cấu trúc thống nhất, bao quát và linh hoạt về mặt ngữ nghĩa để tổ chức tri thức và thông tin trong lĩnh vực thử nghiệm và kiểm soát chất lượng pin. Mục đích của BTO là mô hình hóa một loạt các phép thử tế bào pin điện, bao gồm phổ trở kháng (dòng điện và điện áp theo thời gian), tự xả (dòng điện theo thời gian) và các phép thử điện áp cao (điện áp theo thời gian). BTO có khả năng mô hình hóa các yêu cầu phần cứng thử nghiệm cho một tập hợp thuộc tính tế bào pin nhất định, ví dụ như chất lượng lớp màng ngăn trong phép thử điện áp cao (Hoffmann và cs., 2021; Leithoff và cs., 2022), v.v. BTO tham chiếu dữ liệu đo lường điện như điện áp, dòng điện và thời gian trôi qua trên phần cứng thử nghiệm. Ngoài ra, nó bao gồm cả việc gá kẹp cơ khí tế bào pin vào phần cứng thử nghiệm cũng như các quy trình hiệu chuẩn điện cần thiết. Trong phép thử màng ngăn điện áp cao",
        "is_heading": False
    },
    15: {"skip": True},
    16: {"skip": True},
    17: {"skip": True}
}

p1_out = {"page_num": 1, "blocks": []}
for b in p1["blocks"]:
    bno = b["block_no"]
    info = p1_map.get(bno, {})
    p1_out["blocks"].append({
        "block_no": bno,
        "bbox": b["bbox"],
        "orig_text": b["text"],
        "vi_text": info.get("vi", b["text"]),
        "is_heading": info.get("is_heading", False),
        "is_caption": info.get("is_caption", False),
        "skip": info.get("skip", False)
    })

with open(f"{TRANS_DIR}/page_01_trans.json", "w", encoding="utf-8") as f:
    json.dump(p1_out, f, ensure_ascii=False, indent=2)

# ==================== PAGE 2 ====================
with open("d:/Project_3/research/translation/raw_pages/page_02.json", "r", encoding="utf-8") as f:
    p2 = json.load(f)

p2_map = {
    0: {"skip": True},
    1: {
        "vi": "ứng dụng thử nghiệm, BTO cho phép chỉ định phần cứng nào có thể được sử dụng cho một loại mẫu pin cụ thể, chẳng hạn như máy đo nguồn/đo điện trở cao chính xác có khả năng cung cấp điện áp thử nghiệm cần thiết và đo dòng rò cực nhỏ với độ phân giải femtoampere. Điều này được bổ sung bởi dữ liệu về mẫu tế bào pin, ví dụ như kích thước mẫu cũng như độ dày của lớp màng ngăn. Do đó, BTO biểu diễn cả dữ liệu chuỗi thời gian dòng điện và điện áp thu được từ thí nghiệm, lẫn các thông số phần cứng của thiết bị thử nghiệm.",
        "is_heading": False
    },
    2: {
        "vi": "BTO nằm ở cấp độ ứng dụng trong hệ sinh thái các ontology cho khoa học vật liệu, được xây dựng dựa trên Elementary Multiperspective Material Ontology (EMMO) (EMMC-Consortium, 2014-2022). Cụ thể, BTO mở rộng các khái niệm từ Characterization Methodology Ontology (CHAMEO) (Del Nostro và cs., 2022; Del Nostro và cs., 2022) và tương thích với Battery Domain Ontology (BDO) (Clark và cs., 2022a) cũng như Electrochemistry Domain Ontology (EDO). Với vị thế này, BTO tự định vị là một trong nhiều application ontology trong hệ sinh thái EMMO, bao gồm cả MAEO ontology (Del Nostro và cs., 2023; Goldbeck và Toti, 2021) cùng nhiều ontology khác.",
        "is_heading": False
    },
    3: {
        "vi": "Công trình này trình bày chi tiết về quá trình phát triển BTO, cấu trúc, các thành phần và các ứng dụng tiềm năng của nó, nhấn mạnh những đóng góp quan trọng cho lĩnh vực thử nghiệm pin, bao gồm các phần sau: Mục 2 thảo luận về các nghiên cứu liên quan. Mục 3 cung cấp minh chứng cho phạm vi của ontology thông qua danh sách các câu hỏi năng lực (competency questions). Mục 4 liệt kê các ontology mà BTO liên kết, trong đó có EMMO và các domain ontology liên quan. Mục 5 mô tả chi tiết ontology với các lớp và thuộc tính của nó, đồng thời nhấn mạnh sự tuân thủ của BTO với các nguyên tắc FAIR của ontology: Tìm kiếm được (Findable), Truy cập được (Accessible), Tương tác được (Interoperable) và Tái sử dụng được (Reusable). Mục 6 báo cáo một kịch bản ứng dụng thử nghiệm pin và việc triển khai tương ứng của ontology, với các cá thể được định nghĩa và lưu trữ trong triplestore, qua đó một số truy vấn được thực hiện và thảo luận. Cuối cùng, Mục 8 rút ra các kết luận.",
        "is_heading": False
    },
    4: {
        "vi": "2. Nghiên cứu liên quan",
        "is_heading": True
    },
    5: {
        "vi": "Việc tích hợp các khung ngữ nghĩa ontology vào nghiên cứu pin và các hệ thống quản lý ngày càng được công nhận là then chốt để thúc đẩy công nghệ pin và tối ưu hóa các quy trình sản xuất pin. Sự công nhận này được nhấn mạnh qua nhiều nghiên cứu, mang lại các góc nhìn đa dạng về việc triển khai và tiềm năng của ontology về pin. Trong các đoạn văn tiếp theo, các công trình liên quan chính gắn liền với sự phát triển và ứng dụng ontology trong thử nghiệm pin và hệ thống quản lý sẽ được thảo luận. Thảo luận kỹ lưỡng hơn về đóng góp và hiệu quả của nghiên cứu này trong bối cảnh khoa học và kỹ thuật vật liệu có thể tìm thấy ở Mục 7. Để biết thêm chi tiết và bối cảnh rộng hơn về ontology pin, bạn đọc có thể tham khảo bài tổng quan toàn diện của Clark và cs. (2022b).",
        "is_heading": False
    },
    6: {
        "vi": "Bài tổng quan nêu trên phác thảo những thách thức và cơ hội đáng kể trong lĩnh vực nghiên cứu pin và phát triển ontology. Theo phát hiện của các tác giả bài tổng quan, bức tranh hiện đại về phát triển pin được đánh dấu bởi sự giao thoa",
        "is_heading": False
    },
    7: {
        "vi": "giữa các lĩnh vực khoa học truyền thống với các lĩnh vực tiên tiến như trí tuệ nhân tạo. Tuy nhiên, rào cản lớn đối với sự tiến bộ này là việc thiếu dữ liệu và từ vựng chuẩn hóa, vốn đóng vai trò cốt tử cho khả năng tương tác và tích hợp hiệu quả các công nghệ trí tuệ nhân tạo trong phát triển pin. Các tác giả nhấn mạnh rằng một ontology pin toàn diện và có cấu trúc tốt không chỉ là nền tảng để hỗ trợ chuyển đổi số và các sáng kiến chuẩn hóa, chẳng hạn như hộ chiếu pin (battery passport) (Clark và cs., 2022b), mà còn có ý nghĩa sống còn để đẩy nhanh việc truyền giao tri thức dưới định dạng mà cả con người và máy móc đều có thể tiếp cận được. Bài tổng quan này tóm lược xác đáng hiện trạng phát triển ontology, nhấn mạnh nhu cầu cấp thiết về các khung ngữ nghĩa toàn diện trong ngành pin và nêu bật những nỗ lực hiện nay nhằm giải quyết các nhu cầu đó.",
        "is_heading": False
    },
    8: {
        "vi": "Wessel và cs. giới thiệu một hệ thống truy xuất nguồn gốc dựa trên ontology để thu thập dữ liệu trong toàn bộ quy trình sản xuất tế bào pin. Bằng cách thiết lập cơ chế thu thập dữ liệu tương tác được, phương pháp của họ hỗ trợ giảm chi phí và tác động môi trường thông qua việc cải thiện tính minh bạch và hiệu quả trong sản xuất (Wessel và cs., 2021).",
        "is_heading": False
    },
    9: {
        "vi": "Clark và cs. (2022a) giới thiệu Battery Interface Ontology (BattINFO), nhằm giải quyết sự phân mảnh của bức tranh dữ liệu pin bằng cách kích hoạt khả năng tương tác và biểu diễn tri thức ngữ nghĩa. Ontology mã nguồn mở này, được phát triển trong khuôn khổ dự án EU H2020 BIG-MAP, có mục đích cho phép trao đổi dữ liệu chuẩn hóa giữa hơn 30 viện nghiên cứu và doanh nghiệp châu Âu. Bằng cách cung cấp một bộ từ vựng chung và khả năng xây dựng các đồ thị dữ liệu có thể truy vấn được, BattINFO giúp tăng cường nghiên cứu cộng tác và đẩy nhanh sự phát triển của pin. BattINFO tích hợp một loạt các domain ontology và thuật ngữ liên quan, bao gồm Battery Domain Ontology với mô tả phân loại các kiểu pin khác nhau và các khái niệm miền dựa trên Thuật ngữ IEC,1 Electrochemistry và Chemical Substances Domain Ontologies.2 Nó hỗ trợ tạo lập dữ liệu liên kết và tuân thủ các hướng dẫn dữ liệu FAIR.3",
        "is_heading": False
    },
    10: {
        "vi": "Theo hướng tương tự, Wessel và cs. (2023) thảo luận về một hệ thống truy vết được thiết kế riêng cho sản xuất tế bào pin lithium-ion (LiB). Hệ thống này là một phần của chiến lược quản lý chất lượng nhằm tối ưu hóa sự phụ thuộc lẫn nhau của các quy trình sản xuất và cải thiện kiểm soát chất lượng trên dây chuyền. Bằng cách cho phép theo dõi và phân tích chi tiết ở cấp độ tấm điện cực, hệ thống cải thiện chất lượng và hiệu quả, giúp giảm chi phí và tác động môi trường trong sản xuất LiB. Trong một nghiên cứu gần đây của Moradpour và cs. (2023b), một định dạng dữ liệu phân cấp có khả năng tương tác cho thử nghiệm pin đã được giới thiệu, giúp nâng cao khả năng mở rộng quy mô và truy cập. Định dạng dữ liệu này bao gồm dữ liệu điện thô, dữ liệu hiệu chuẩn, siêu dữ liệu và dữ liệu đã xử lý, đảm bảo khả năng tái lập.",
        "is_heading": False
    },
    11: {
        "vi": "Phát triển dựa trên chủ đề thống nhất hóa, Mutz và cs. trình bày một ontology dành riêng cho sản xuất pin lithium-ion, nhấn mạnh sự liên kết có hệ thống giữa các thuộc tính vật liệu và các giai đoạn sản xuất. Ontology này không chỉ thúc đẩy việc lưu trữ và truy xuất dữ liệu có cấu trúc mà còn nâng cao năng lực phân tích dự đoán trong quy trình sản xuất pin (Mutz và cs., 2023a).",
        "is_heading": False
    },
    12: {
        "vi": "Trong bối cảnh hệ thống quản lý pin, Hamouni và cs. trình bày chi tiết một mô hình dựa trên ontology để ước tính Trạng thái nạp (SoC) trong các bộ pin lithium-ion sử dụng cho xe điện. Mô hình này tận dụng nhiều phương pháp tính toán và mô phỏng dữ liệu thực tế để nâng cao độ chính xác ước tính SoC, minh họa các ứng dụng thực tiễn của ontology trong việc nâng cao hoạt động quản lý pin (Hamouni và cs., 2023).",
        "is_heading": False
    },
    13: {
        "vi": "Yu và cs. khám phá ứng dụng của ontology trong việc tự động hóa các tác vụ tháo dỡ pin kéo xe điện hết vòng đời sử dụng. Bằng cách tích hợp ontology với các công nghệ trí tuệ nhân tạo, nghiên cứu đề xuất các phương pháp hiệu quả để lập kế hoạch tháo dỡ cho nhiều loại",
        "is_heading": False
    },
    14: {"skip": True},
    15: {"skip": True},
    16: {"skip": True}
}

p2_out = {"page_num": 2, "blocks": []}
for b in p2["blocks"]:
    bno = b["block_no"]
    info = p2_map.get(bno, {})
    p2_out["blocks"].append({
        "block_no": bno,
        "bbox": b["bbox"],
        "orig_text": b["text"],
        "vi_text": info.get("vi", b["text"]),
        "is_heading": info.get("is_heading", False),
        "is_caption": info.get("is_caption", False),
        "skip": info.get("skip", False)
    })

with open(f"{TRANS_DIR}/page_02_trans.json", "w", encoding="utf-8") as f:
    json.dump(p2_out, f, ensure_ascii=False, indent=2)

# ==================== PAGE 3 ====================
with open("d:/Project_3/research/translation/raw_pages/page_03.json", "r", encoding="utf-8") as f:
    p3 = json.load(f)

p3_map = {
    0: {"skip": True},
    1: {
        "vi": "loại pin xe điện khác nhau, góp phần vào tính bền vững và an toàn trong tái chế pin (Yu và cs., 2022).",
        "is_heading": False
    },
    2: {
        "vi": "Các nỗ lực gần đây trong việc phát triển ontology về pin cũng bao gồm việc tích hợp dữ liệu thu được từ các nghiên cứu khác nhau và các giao thức thử nghiệm. Ví dụ, Ismail và cs. (2024) giới thiệu Battalogy, một ontology tập trung vào việc quản lý dữ liệu pin bằng cách cung cấp một mô hình chung cho các thông số thử nghiệm và trạng thái pin.",
        "is_heading": False
    },
    3: {
        "vi": "Ontology quản lý năng lượng và tòa nhà cũng đã bắt đầu tích hợp các hệ thống lưu trữ pin. He và cs. (2023) thảo luận về việc tích hợp ontology cho các hệ thống tòa nhà và lưu trữ năng lượng, nhấn mạnh vai trò của dữ liệu ngữ nghĩa trong việc tối ưu hóa hiệu quả sử dụng năng lượng.",
        "is_heading": False
    },
    4: {
        "vi": "Trong khi các nghiên cứu hiện có đã tạo ra các ontology có giá trị cho các khía cạnh khác nhau của nghiên cứu pin, sản xuất và ứng dụng, vẫn còn một khoảng trống đáng kể trong việc mô hình hóa các quy trình thử nghiệm điện chi tiết, các thông số phần cứng thử nghiệm, và độ không đảm bảo đo lường tương ứng.",
        "is_heading": False
    },
    5: {
        "vi": "Ontology được đề xuất trong bài báo này, BTO, có đóng góp độc đáo cho việc thử nghiệm pin trên toàn bộ chuỗi giá trị, từ sản xuất tế bào đơn lẻ (tế bào lăng trụ, túi mềm, hình trụ) đến đánh giá Trạng thái sức khỏe (SoH) của mô-đun và pack, đồng thời bao gồm cả kiểm soát chất lượng cho các trường hợp sử dụng vòng đời thứ hai. Cụ thể, các phép thử pin tiên tiến được xem xét là những phép thử dựa trên các phép đo chuỗi thời gian dòng điện và điện áp, bao gồm phổ trở kháng điện hóa, tự xả và các phép thử điện áp cao. BTO có khả năng mô hình hóa các yêu cầu phần cứng thử nghiệm cho phép đo các thuộc tính tế bào pin nhất định, bao gồm hiệu chuẩn điện của hệ thống thử nghiệm (phần cứng thử nghiệm và đồ gá cơ khí) và độ không đảm bảo đo lường của quá trình đo. Dựa trên tính liên kết đo lường của các phép thử điện, BTO phù hợp tối ưu để được tích hợp vào hệ sinh thái ontology pin rộng lớn hơn, cung cấp nền tảng vững chắc cho các phép thử pin độ trung thực cao.",
        "is_heading": False
    },
    6: {
        "vi": "3. Câu hỏi năng lực làm bằng chứng cho các lựa chọn mô hình hóa và phạm vi",
        "is_heading": True
    },
    7: {
        "vi": "BTO, trong trạng thái hiện tại, được dự định là một application ontology, nghĩa là một ontology thuộc về một miền nhất định (miền Pin, trong trường hợp này), với mục tiêu giải quyết các kịch bản ứng dụng cụ thể cho việc thử nghiệm pin.",
        "is_heading": False
    },
    8: {
        "vi": "Phạm vi của ontology và các lựa chọn nền tảng dẫn đến việc mô hình hóa và phát triển của nó đã được thiết lập trong bối cảnh của dự án NanoMECommons (NanoMECommons, 2021-2025), nơi các yêu cầu đã được phân tích.",
        "is_heading": False
    },
    9: {
        "vi": "Về mặt này, một phương pháp chuẩn mực trong phát triển ontology để thảo luận và trình bày các yêu cầu là việc định nghĩa và sử dụng các câu hỏi năng lực (competency questions - CQs), như đã được thảo luận ban đầu trong công trình nền tảng của Gruninger (Grüninger và Fox, 1995). Ngày nay, một số lượng đáng kể các công trình thảo luận về ontology đã đi theo cách tiếp cận này (Monfardini và cs., 2023), bao gồm các tài liệu gần đây cả bên ngoài hoặc bên trong hệ sinh thái của EMMO (Nasrabadi và cs., 2023; Del Nostro và cs., 2022, 2023).",
        "is_heading": False
    },
    10: {
        "vi": "Một cách tiếp cận gần đây (Poveda-Villalón và cs., 2022) lập luận rằng các CQ cũng nên được bổ sung bởi các đặc tả yêu cầu khác dưới dạng các phát biểu ngôn ngữ tự nhiên và các bảng biểu, do đó mang lại một phương pháp toàn diện hơn để khơi gợi các yêu cầu trong phát triển ontology. Phương pháp này, được gọi là Linked Open Terms (LOT), đã phác thảo các hoạt động cần thiết cho quy trình phát triển ontology và cung cấp các khuyến nghị, đề xuất và công cụ",
        "is_heading": False
    },
    11: {
        "vi": "để hỗ trợ các hoạt động này. LOT được phát triển dựa trên hiểu biết sâu sắc từ nhiều dự án thực tế liên quan đến cả các chuyên gia miền và các kỹ sư phần mềm. Kết quả của các dự án này đã được hợp nhất vào LOT, tạo thành một khung tích hợp cả các khía cạnh phương pháp luận và công nghệ (Poveda-Villalón và cs., 2022).",
        "is_heading": False
    },
    12: {
        "vi": "Vì vậy, quá trình phát triển BTO đã tuân thủ các thực hành sau đây:",
        "is_heading": False
    },
    13: {
        "vi": "• Trong dự án NanoMECommons, các use case đã được mô tả và thảo luận bằng ngôn ngữ tự nhiên, tạo cơ sở cho quyết định xây dựng BTO như đã được thảo luận chung giữa các đối tác học thuật và công nghiệp của dự án, mỗi bên được đại diện bởi ít nhất một trong các tác giả của công trình này.\n• Các bảng metadata dưới dạng tệp Matlab và JSON mô tả một số kịch bản ứng dụng đã được cung cấp bởi một trong các đối tác công nghiệp (Keysight Technologies GmbH) như một điểm khởi đầu cho việc phát triển ontology (bộ dữ liệu (Al-Zubaidi R-Smith và cs., 2024) chứa chúng có thể được tìm thấy tại URL: https://doi.org/10.5281/zenodo.11384737, như cũng được đề cập dưới đây trong Mục 6.3).\n• Một tập hợp các CQ đã được định nghĩa và trả lời; mỗi câu hỏi bao gồm một ID bằng số, văn bản câu hỏi, cách thức ontology với các thành phần của nó giải quyết câu hỏi, và câu hỏi có nằm trong phạm vi ontology hay không. Bảng 1 trình bày danh sách đầy đủ các câu hỏi năng lực. Bộ CQ đã được lựa chọn dựa trên các yêu cầu kỹ thuật của thử nghiệm pin điện trong các phòng thí nghiệm nghiên cứu công nghiệp. CQ1 liên quan đến các thông số điện thường được rút ra trong thử nghiệm pin và các đại lượng điện tương ứng trong CQ2. Việc hiệu chuẩn (CQ3) là cần thiết cho các kết quả đo chính xác và đáng tin cậy, vốn cũng liên quan đến phần cứng đo lường (CQ4) và các tham số đo lường (CQ5). Định nghĩa về chính pin, thiết bị đang thử nghiệm (DUT), thường được thực hiện trong một domain ontology cấp cao hơn (CQ6). Tuy nhiên, đồ gá cơ khí chi tiết của pin kết nối với hệ thống đo (CQ7) và độ dày thực tế của DUT (CQ8) được bao phủ. Trong khi các thông số môi trường tổng thể được bao phủ trong CQ10, tác động cụ thể của áp suất lên kết quả đo (CQ9), chẳng hạn, không được bao phủ, vì điều đó đòi hỏi các mô hình nâng cao. Tương tự, phân tích hậu xử lý và các mô hình phân loại pin (CQ11) không được bao phủ trong BTO. Nhìn chung, tập hợp 11 CQ tạo cơ sở cho thử nghiệm pin thích hợp, cho phép các đánh giá nâng cao ở bước tiếp theo, ví dụ như mô hình hóa và hậu xử lý cùng với các ontology liên kết. Dựa trên cách tiếp cận này, các phép đo SoH được cải thiện và phân loại cho các use case vòng đời thứ hai của pin có thể đạt được, ví dụ trong lĩnh vực di chuyển điện và các ứng dụng lưu trữ năng lượng.",
        "is_heading": False
    },
    14: {
        "vi": "4. Liên kết với các ontology khác",
        "is_heading": True
    },
    15: {
        "vi": "Như đã đề cập ngắn gọn trong phần Giới thiệu, BTO là một application ontology nằm trong hệ sinh thái của Elementary Multiperspective Material Ontology (EMMO) (EMMC-Consortium, 2014-2022), và do đó cung cấp một sự liên kết cố hữu với EMMO mang tính cấu trúc đối với chính ontology này. Hơn nữa, BTO sử dụng rộng rãi Characterization Methodology Ontology (CHAMEO) (Del Nostro và cs., 2022; Del Nostro và cs., 2022), một domain ontology cũng thuộc EMMO, nhằm mô tả khu vực rộng lớn hơn về đặc tính hóa vật liệu.",
        "is_heading": False
    },
    16: {
        "vi": "Do đó, một số lớp và thuộc tính của BTO có liên quan đến các lớp và thuộc tính của EMMO và CHAMEO, chủ yếu thông qua các quan hệ bao hàm (subsumption), và một số owl:Restriction được chỉ định nhằm kết nối các cá thể của các lớp BTO thông qua các thuộc tính từ CHAMEO hoặc EMMO.",
        "is_heading": False
    },
    17: {
        "vi": "BTO cũng có sự liên kết nhất định với BDO thông qua định nghĩa các quan hệ lớp con giữa một số lớp của BTO và BDO (ví dụ: lớp battery:Battery, xem Hình 7). Tương tự, BTO",
        "is_heading": False
    },
    18: {"skip": True},
    19: {"skip": True}
}

p3_out = {"page_num": 3, "blocks": []}
for b in p3["blocks"]:
    bno = b["block_no"]
    info = p3_map.get(bno, {})
    p3_out["blocks"].append({
        "block_no": bno,
        "bbox": b["bbox"],
        "orig_text": b["text"],
        "vi_text": info.get("vi", b["text"]),
        "is_heading": info.get("is_heading", False),
        "is_caption": info.get("is_caption", False),
        "skip": info.get("skip", False)
    })

with open(f"{TRANS_DIR}/page_03_trans.json", "w", encoding="utf-8") as f:
    json.dump(p3_out, f, ensure_ascii=False, indent=2)

# ==================== PAGE 4 ====================
with open("d:/Project_3/research/translation/raw_pages/page_04.json", "r", encoding="utf-8") as f:
    p4 = json.load(f)

p4_map = {
    0: {"skip": True},
    1: {
        "vi": "Bảng 1\nCác câu hỏi năng lực (Competency Questions).",
        "is_caption": True
    },
    2: {"vi": "Các câu hỏi năng lực", "is_heading": True},
    3: {"vi": "ID\nCâu hỏi\nCách giải quyết / Nhận xét\nTrong phạm vi", "is_heading": True},
    4: {"vi": "CQ1\nNhững đại lượng nào được đo trong thử nghiệm pin (dòng điện, điện áp, nhiệt độ, công suất, thời gian, trở kháng, điện dung, áp suất)?", "is_heading": False},
    5: {"vi": "Điều này có thể được xác minh thông qua sự hiện diện của các cá thể thuộc các lớp con của TraceData, cụ thể là CurrentData, VoltageData, TimeData, cũng như thuộc tính AmbientPressure của BatteryCharacterizationEnvironment.", "is_heading": False},
    6: {"vi": "Có", "is_heading": False},
    7: {"vi": "CQ2\nĐại lượng đo nào được lựa chọn trong thử nghiệm pin (ví dụ: dòng điện, điện áp)?", "is_heading": False},
    8: {"vi": "Các cá thể thuộc các lớp con của TraceData, cụ thể là CurrentData hoặc VoltageData, được kết nối với quá trình thử nghiệm.", "is_heading": False},
    9: {"vi": "Có", "is_heading": False},
    10: {"vi": "CQ3\nThiết bị đo điện có được hiệu chuẩn không, ví dụ cho thử nghiệm màng ngăn điện áp cao, trở kháng hoặc tự xả?", "is_heading": False},
    11: {"vi": "Các cá thể của CalibrationForBatteryCharacterization và thuộc tính chameo:hasDateOfCalibration.", "is_heading": False},
    12: {"vi": "Có", "is_heading": False},
    13: {"vi": "CQ4\nCác đặc tính của thiết bị phần cứng là gì (thông số dòng điện và điện áp)?", "is_heading": False},
    14: {"vi": "Các cá thể của các lớp CurrentSpecification và VoltageSpecification.", "is_heading": False},
    15: {"vi": "Có", "is_heading": False},
    16: {"vi": "CQ5\nCác tham số đo lường (điện áp đặt tối đa, thời gian đặt điện áp, thời gian lấy mẫu) và độ chính xác đo lường là gì?", "is_heading": False},
    17: {"vi": "Các lớp con và cá thể của BatteryMeasurementParameter, cụ thể là MaxVoltage, EndTime và SamplingTime, cùng cá thể của lớp Accuracy.", "is_heading": False},
    18: {"vi": "Có", "is_heading": False},
    19: {"vi": "CQ6\nMẫu là tế bào (cell), mô-đun (module) hay pack? Đối với thử nghiệm điện áp cao, đó là tế bào màng ngăn đơn lớp hay đa lớp?", "is_heading": False},
    20: {"vi": "Thông tin này liên quan đến bản chất của chính pin, về nguyên tắc cần được giải quyết bởi ontology (miền) cấp cao hơn, ví dụ Battery Domain Ontology.", "is_heading": False},
    21: {"vi": "Không", "is_heading": False},
    22: {"vi": "CQ7\nPin (mẫu thử, ví dụ lớp màng ngăn) được đặt như thế nào và đồ gá cơ khí được kết nối ra sao?", "is_heading": False},
    23: {"vi": "Những chi tiết này được mô hình hóa thông qua các cá thể của lớp BatterySamplePreparation và các lớp kết nối của nó, cụ thể là BatteryHolder và BatteryHolderComponent, cùng các lớp con của chúng (Fixture, BatteryConnector, Cable).", "is_heading": False},
    24: {"vi": "Có", "is_heading": False},
    25: {"vi": "CQ8\nĐộ dày của mẫu thử (màng ngăn) là bao nhiêu?\nĐiều này có thể được đo lường thông qua thuộc tính emmo:Height gắn liền với một cá thể BatterySample thông qua phát biểu hasProperty.", "is_heading": False},
    26: {"vi": "Có", "is_heading": False},
    27: {"vi": "CQ9\nÁp lực tác dụng lên đồ gá của lớp màng ngăn có ảnh hưởng đến kết quả không?", "is_heading": False},
    28: {"vi": "Áp suất được xem xét là áp suất từ môi trường xung quanh, tức là một thuộc tính của BatteryCharacterizationEnvironment. Tuy nhiên, việc đánh giá tác động của nó lên kết quả đo nằm ngoài phạm vi của ontology và sẽ đòi hỏi các quá trình toán học phức tạp trên dữ liệu đo thực tế.", "is_heading": False},
    29: {"vi": "Không", "is_heading": False},
    30: {"vi": "CQ10\nMôi trường đặc tính hóa là gì (nhiệt độ, độ ẩm, ánh sáng, áp suất, không khí, tiếng ồn)?", "is_heading": False},
    31: {"vi": "Nhiệt độ, độ ẩm, ánh sáng và áp suất được nắm bắt thông qua các cá thể của các lớp con thuộc BatteryCharacterizationEnvironmentProperty, cụ thể là AmbientTemperature, AmbientHumidity, AmbientLight và AmbientPressure; không khí và tiếng ồn không được nắm bắt hoặc mô hình hóa trong BTO.", "is_heading": False},
    32: {"vi": "Có", "is_heading": False},
    33: {"vi": "CQ11\nPhân loại mẫu sau khi hậu xử lý là gì (tốt, trung bình, kém)?", "is_heading": False},
    34: {"vi": "Hậu xử lý có thể được mô hình hóa thông qua các khái niệm từ CHAMEO; hiện tại không có phân loại nào về mẫu được xem xét trong BTO.", "is_heading": False},
    35: {"vi": "Không", "is_heading": False},
    36: {
        "vi": "cũng liên kết với EDO, thông qua việc định nghĩa các quan hệ lớp con giữa một số lớp của EDO và BTO. Ngoài ra, các cá thể trong BTO có thể được kết nối với các lớp của BDO và EDO (xem ví dụ Hình 13, nơi các cá thể cho kịch bản ứng dụng được mô tả trong Mục 6 được thể hiện; cụ thể, có một cá thể của battery:BatteryTimeSeriesDataSet và một cá thể của elchem:FormFactor).",
        "is_heading": False
    },
    37: {
        "vi": "Thông tin thêm về EMMO, CHAMEO, BDO và EDO được báo cáo trong các tiểu mục tiếp theo, trong khi mô tả chi tiết hơn về các phần tử nào từ những ontology đó được kết nối và liên kết với BTO có thể tìm thấy trong Mục 5, nơi các lớp và thuộc tính của BTO được liệt kê và thảo luận.",
        "is_heading": False
    },
    38: {
        "vi": "4.1. Elementary Multiperspective Material Ontology (EMMO)",
        "is_heading": True
    },
    39: {
        "vi": "EMMO (EMMC-Consortium, 2014-2022) là một foundational, top-level ontology, được thiết kế để đáp ứng nhu cầu về một khung tri thức có thể phản ánh các nguyên lý cốt lõi và góc nhìn tổng quát cơ bản đối với các ngành khoa học ứng dụng. Do đó, các ứng dụng của nó đặc biệt nằm trong nghiên cứu và phát triển khoa học trong các lĩnh vực như hóa học, khoa học vật liệu và kỹ thuật. Về bản chất, EMMO xây dựng",
        "is_heading": False
    },
    40: {
        "vi": "dựa trên nguyên lý phần-toàn thể (parthood) và quan hệ nhân quả (causation) như những nền tảng căn bản, trên đó một ontology bốn chiều (không-thời gian) được xây dựng. Ngoài ra, nền tảng tập trung vào khoa học cho tất cả các đối tượng thiết lập các tiêu chí rõ ràng về nhận diện (identity), được làm phong phú bởi một loạt các 'góc nhìn' (perspectives) - đây là các khung khái niệm tương thích giúp nâng cao khả năng của ontology trong việc diễn đạt các hiện tượng phức tạp.",
        "is_heading": False
    },
    41: {
        "vi": "EMMO được lưu trữ trong kho lưu trữ GitHub: https://github.com/emmo-repo/EMMO, và có thể truy cập, phân giải qua URL sau: https://w3id.org/emmo/.",
        "is_heading": False
    },
    42: {
        "vi": "4.2. Characterization Methodology Ontology (CHAMEO)",
        "is_heading": True
    },
    43: {
        "vi": "Characterization Methodology Ontology (CHAMEO) (Del Nostro và cs., 2022; Del Nostro và cs., 2022), một ontology cấp miền dựa trên EMMO, được thiết kế để thống nhất các thuật ngữ và cách tiếp cận khác nhau trong quản lý dữ liệu đặc tính hóa vật liệu. Sáng kiến này bắt nguồn từ Thỏa thuận Hội thảo CEN số 17815, với CHAMEO xây dựng nền tảng dựa trên một tập hợp các thuật ngữ chuẩn hóa và chiến lược tài liệu hóa CHADA (Characterization Data). Mục tiêu chính của nó là cung cấp một khung gắn kết nhằm mang lại",
        "is_heading": False
    },
    44: {"skip": True},
    45: {"skip": True}
}

p4_out = {"page_num": 4, "blocks": []}
for b in p4["blocks"]:
    bno = b["block_no"]
    info = p4_map.get(bno, {})
    p4_out["blocks"].append({
        "block_no": bno,
        "bbox": b["bbox"],
        "orig_text": b["text"],
        "vi_text": info.get("vi", b["text"]),
        "is_heading": info.get("is_heading", False),
        "is_caption": info.get("is_caption", False),
        "skip": info.get("skip", False)
    })

with open(f"{TRANS_DIR}/page_04_trans.json", "w", encoding="utf-8") as f:
    json.dump(p4_out, f, ensure_ascii=False, indent=2)

print("Batch 1 (Pages 1, 2, 3, 4) generated successfully!")
