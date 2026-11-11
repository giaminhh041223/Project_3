import json
import os

TRANS_DIR = "d:/Project_3/research/translation/translated_pages"
os.makedirs(TRANS_DIR, exist_ok=True)

# ==================== PAGE 5 ====================
with open("d:/Project_3/research/translation/raw_pages/page_05.json", "r", encoding="utf-8") as f:
    p5 = json.load(f)

p5_map = {
    0: {"skip": True},
    1: {
        "vi": "tính linh hoạt đa góc nhìn để nắm bắt các quy trình đặc tính hóa vật liệu từ cả quan điểm thử nghiệm lẫn mô hình hóa (Del Nostro và cs., 2022). CHAMEO có thể truy cập được tại URL sau: https://w3id.org/emmo-chameo/.",
        "is_heading": False
    },
    2: {
        "vi": "4.3. Battery Domain Ontology (BDO)",
        "is_heading": True
    },
    3: {
        "vi": "Battery Domain Ontology (BDO) (Clark và cs., 2022a), một ontology cấp miền được phát triển trong dự án BIG-MAP dựa trên EMMO, nhằm mục đích chuẩn hóa và cấu trúc hóa dữ liệu liên quan đến pin. BDO có thể truy cập được tại URL sau: https://w3id.org/emmo/domain/battery/.",
        "is_heading": False
    },
    4: {
        "vi": "4.4. Electrochemistry Domain Ontology (EDO)",
        "is_heading": True
    },
    5: {
        "vi": "Electrochemistry Domain Ontology (EDO) (Clark và cs., 2022a), một ontology cấp miền dựa trên EMMO, được thiết kế để chuẩn hóa các khái niệm và dữ liệu điện hóa. EDO có thể truy cập được tại URL sau: https://w3id.org/emmo/domain/electrochemistry/.",
        "is_heading": False
    },
    6: {
        "vi": "Hình 1. Các lớp và thuộc tính cốt lõi của Battery Testing Ontology để mô tả quy trình thử nghiệm pin tổng thể. Các tiền tố ‘‘emmo:’’ và ‘‘chameo:’’ chỉ ra các khái niệm lần lượt từ EMMO và CHAMEO. Các hộp màu xám đại diện cho các lớp từ BTO. Các mũi tên màu đen nét liền thể hiện quan hệ lớp con (subClassOf), các mũi tên màu đen nét đứt thể hiện các ràng buộc (restrictions) thông qua các thuộc tính đối tượng (object properties), và các mũi tên màu xanh lá thể hiện các thuộc tính dữ liệu (datatype properties).",
        "is_caption": True
    },
    7: {
        "vi": "Hình 2. Tác vụ hiệu chuẩn của quy trình thử nghiệm pin tổng thể. Ý nghĩa quy ước của các hộp và mũi tên tương tự như trong Hình 1.",
        "is_caption": True
    },
    8: {"skip": True},
    9: {"skip": True},
    10: {"skip": True},
    11: {"skip": True},
    12: {"skip": True},
    13: {"skip": True},
    14: {"skip": True}
}

p5_out = {"page_num": 5, "blocks": []}
for b in p5["blocks"]:
    bno = b["block_no"]
    info = p5_map.get(bno, {})
    p5_out["blocks"].append({
        "block_no": bno,
        "bbox": b["bbox"],
        "orig_text": b["text"],
        "vi_text": info.get("vi", b["text"]),
        "is_heading": info.get("is_heading", False),
        "is_caption": info.get("is_caption", False),
        "skip": info.get("skip", False)
    })

with open(f"{TRANS_DIR}/page_05_trans.json", "w", encoding="utf-8") as f:
    json.dump(p5_out, f, ensure_ascii=False, indent=2)

# ==================== PAGE 6 ====================
with open("d:/Project_3/research/translation/raw_pages/page_06.json", "r", encoding="utf-8") as f:
    p6 = json.load(f)

p6_map = {
    0: {"skip": True},
    6: {
        "vi": "5. BTO: cấu trúc ontology, các hình thức luận và các phần tử",
        "is_heading": True
    },
    7: {
        "vi": "Phần này thảo luận về cấu trúc của BTO ontology, tập trung vào các thành phần, tổ chức phân cấp và mối quan hệ giữa chúng. BTO ontology được xây dựng dựa trên các tiêu chuẩn RDF/RDFS và OWL (W3C, 2014a,b, 2012). Trong cấu trúc này:",
        "is_heading": False
    },
    8: {
        "vi": "• Mọi thực thể ontology được mô hình hóa dưới dạng một owl:Class.\n• Mọi mối quan hệ liên thực thể được mô hình hóa dưới dạng một owl:ObjectProperty.\n• Mối quan hệ giữa một thực thể và một giá trị là owl:DataTypeProperty.",
        "is_heading": False
    },
    9: {
        "vi": "Tiểu mục tiếp theo áp dụng các quy ước sau:",
        "is_heading": False
    },
    10: {
        "vi": "• Các thực thể thuộc kiểu owl:Class được in đậm.\n• Mô tả của mỗi lớp bao gồm các lớp con tiềm năng của nó, các ObjectProperty và DataTypeProperty của nó. Các ObjectProperty được trình bày bằng chữ in đậm và nghiêng, theo sau là nhãn lớp từ rdfs:range của chúng trong dấu ngoặc đơn, trong khi các DataTypeProperty, nếu có, được in nghiêng.\n• Các thực thể không có tiền tố tường minh là những thực thể được định nghĩa hợp thức trong và thuộc về BTO; khi có tiền tố, các thực thể rõ ràng tham chiếu đến các thực thể được định nghĩa trong các ontology khác (ví dụ: chameo:, emmo:, v.v.).",
        "is_heading": False
    },
    11: {
        "vi": "Trong văn bản, thuật ngữ 'thuộc tính' (property) được sử dụng theo cách phân biệt:",
        "is_heading": False
    },
    12: {
        "vi": "• Trong ngữ cảnh của các phần tử OWL (ObjectProperty, DataTypeProperty), nó được viết theo kiểu lạc đà (camel-case).\n• Khi đề cập đến một thuộc tính RDF nói chung, nó ở dạng phông chữ bình thường.",
        "is_heading": False
    },
    13: {
        "vi": "• Khi 'thuộc tính' biểu thị một đặc trưng hoặc đặc điểm bên trong ontology, có thể đủ điều kiện là một thực thể hoặc lớp (như một thuộc tính của phần cứng), nó được đặt trong dấu ngoặc kép khi không đề cập đến một tên lớp hoặc nhãn cụ thể. Nếu nó gắn liền với một tên hoặc nhãn cụ thể của một lớp, tham chiếu cụ thể sẽ được sử dụng thay thế vì mục đích rõ ràng.",
        "is_heading": False
    },
    14: {
        "vi": "5.1. Các lớp và thuộc tính",
        "is_heading": True
    },
    15: {
        "vi": "Mô tả chi tiết về ontology được cung cấp như sau. Để xem tóm tắt về các lớp và thuộc tính của BTO, xem Hình 12, nơi các góc nhìn phân loại tương ứng được hiển thị.",
        "is_heading": False
    },
    16: {
        "vi": "5.1.1. BatteryCharacterizationMethod",
        "is_heading": True
    },
    17: {
        "vi": "Đây là một trong những khái niệm quan trọng nhất trong BTO. Nó mô tả quy trình tổng thể của thử nghiệm pin, được biểu diễn như một phương pháp đặc tính hóa, và do đó nó có thể bao gồm các bước hoặc tác vụ khác nhau (hiệu chuẩn, chuẩn bị mẫu, quy trình đo). Nó được định nghĩa là một lớp con của chameo:CharacterizationMethod. Các cá thể của lớp này có thể được kết nối với các cá thể của BatteryMeasurementProcess, BatterySamplePreparation và CalibrationForBatteryMeasurement, thông qua thuộc tính emmo:hasTask; thuộc tính emmo:hasNext được sử dụng để thiết lập thứ tự thời gian giữa các tác vụ: việc hiệu chuẩn và chuẩn bị mẫu, nếu có, phải diễn ra trước phép đo thực tế. Hình 1 thể hiện các lớp và thuộc tính cốt lõi của Battery Testing Ontology để mô tả quy trình thử nghiệm pin tổng thể. Hình 2, 3 và 4 lần lượt mô tả các tác vụ hiệu chuẩn, chuẩn bị mẫu và quy trình đo; mô tả tương ứng của chúng được báo cáo dưới đây.",
        "is_heading": False
    },
    18: {
        "vi": "5.1.2. CalibrationForBatteryCharacterization",
        "is_heading": True
    },
    19: {
        "vi": "Lớp này đại diện cho quá trình hiệu chuẩn phần cứng đặc tính hóa pin liên quan đến nguồn điện áp, mang lại dữ liệu điện áp tham chiếu làm đầu ra. Các cá thể của lớp này, được định nghĩa là một lớp con của chameo:CalibrationMeasurementProcess, do đó có thể được kết nối thông qua emmo:hasTemporaryParticipant với các cá thể của BatteryCharacterizationHardware (lớp con của chameo:CharacterisationInstrument) và của VoltageSource (lớp con của chameo:ReferenceSample). Đầu ra của quá trình này là các cá thể của VoltageData, được kết nối qua emmo:hasOutput; VoltageData là một lớp con của TraceData, bản thân TraceData là một lớp con của chameo:RawData, và lớp này lại là lớp con của chameo:CharacterisationData. Hình 2 thể hiện các lớp và thuộc tính liên quan từ BTO, CHAMEO và EMMO.",
        "is_heading": False
    },
    20: {
        "vi": "5.1.3. BatterySamplePreparation",
        "is_heading": True
    },
    21: {
        "vi": "Đây là tác vụ chuẩn bị một mẫu pin để thử nghiệm, như đã nêu trước đây là một bước trong phương pháp đặc tính hóa pin tổng thể. Trong bước này, mẫu pin chưa chuẩn bị hoặc 'thô' (raw) là đầu vào, và mẫu pin đã chuẩn bị là đầu ra. Thiết bị giữ mẫu tham gia tạm thời vào quá trình này. Tác vụ này cũng liên quan đến một bộ giữ pin (thường được tạo thành từ đầu nối pin và cáp). Khái niệm chính được định nghĩa là một lớp con của chameo:SamplePreparation, các cá thể của nó có thể được kết nối với các cá thể của một BatteryHolder (hoặc ví dụ lớp con Fixture của nó), vốn là lớp con của chameo:Holder, thông qua emmo:hasTemporaryParticipant; các thành phần của một BatteryHolder là BatteryConnector và Cable, mỗi thành phần là một lớp con của emmo:Component. Mẫu được thử nghiệm được mô hình hóa dưới dạng một BatterySample, lớp con của chameo:Sample với hai lớp con là RawBatterySample (lớp con của chameo:RawSample) và PreparedBatterySample (lớp con của chameo:PreparedSample), đại diện cho hai trạng thái của nó lần lượt là đầu vào và đầu ra của quá trình. Thông qua emmo:hasInput và emmo:hasOutput, các cá thể của BatterySamplePreparation được kết nối với các trạng thái tương ứng của mẫu pin, các trạng thái này cần diễn ra theo một chuỗi thời gian mà phiên bản đã chuẩn bị của mẫu xuất hiện sau phiên bản thô của nó: điều này được chỉ định thông qua thuộc tính emmo:hasNext giữa các cá thể mẫu pin thô và đã chuẩn bị. Hình 3 thể hiện các lớp và thuộc tính liên quan.",
        "is_heading": False
    },
    22: {
        "vi": "5.1.4. BatteryMeasurementProcess",
        "is_heading": True
    },
    23: {
        "vi": "Bước đo lường trong phương pháp đặc tính hóa pin. Bước này bao gồm một số thành phần chính: phần cứng đặc tính hóa, môi trường, mẫu pin, một số tham số cấu hình, mức độ chính xác, vị trí đo và người vận hành. Đầu ra của bước này là dữ liệu vết đo (trace data). Nó được định nghĩa là một lớp con của chameo:CharacterizationMeasurementProcess và là một lớp tương đương của BatteryMeasurement từ Battery Domain Ontology. Do đó, một cá thể của BatteryMeasurementProcess có thể được kết nối với một cá thể của",
        "is_heading": False
    },
    24: {"skip": True},
    25: {"skip": True}
}

p6_out = {"page_num": 6, "blocks": []}
for b in p6["blocks"]:
    bno = b["block_no"]
    info = p6_map.get(bno, {})
    p6_out["blocks"].append({
        "block_no": bno,
        "bbox": b["bbox"],
        "orig_text": b["text"],
        "vi_text": info.get("vi", b["text"]),
        "is_heading": info.get("is_heading", False),
        "is_caption": info.get("is_caption", False),
        "skip": info.get("skip", False)
    })

with open(f"{TRANS_DIR}/page_06_trans.json", "w", encoding="utf-8") as f:
    json.dump(p6_out, f, ensure_ascii=False, indent=2)

# ==================== PAGE 7 ====================
with open("d:/Project_3/research/translation/raw_pages/page_07.json", "r", encoding="utf-8") as f:
    p7 = json.load(f)

p7_map = {
    0: {"skip": True},
    1: {
        "vi": "Hình 3. Các lớp và thuộc tính liên quan đến quá trình chuẩn bị mẫu pin. Ý nghĩa quy ước của các hộp và mũi tên tương tự như trong Hình 1.",
        "is_caption": True
    },
    2: {
        "vi": "Hình 4. Quá trình đo pin. Tiền tố ‘‘battery:’’ chỉ ra các khái niệm từ BDO. Ý nghĩa quy ước của các hộp và mũi tên tương tự như trong Hình 1.",
        "is_caption": True
    },
    3: {"skip": True},
    4: {"skip": True}
}

p7_out = {"page_num": 7, "blocks": []}
for b in p7["blocks"]:
    bno = b["block_no"]
    info = p7_map.get(bno, {})
    p7_out["blocks"].append({
        "block_no": bno,
        "bbox": b["bbox"],
        "orig_text": b["text"],
        "vi_text": info.get("vi", b["text"]),
        "is_heading": info.get("is_heading", False),
        "is_caption": info.get("is_caption", False),
        "skip": info.get("skip", False)
    })

with open(f"{TRANS_DIR}/page_07_trans.json", "w", encoding="utf-8") as f:
    json.dump(p7_out, f, ensure_ascii=False, indent=2)

# ==================== PAGE 8 ====================
with open("d:/Project_3/research/translation/raw_pages/page_08.json", "r", encoding="utf-8") as f:
    p8 = json.load(f)

p8_map = {
    0: {"skip": True},
    1: {
        "vi": "BatteryCharacterizationHardware (thông qua emmo:hasTemporaryParticipant), BatteryCharacterizationEnvironment (thông qua chameo:hasCharacterisationEnvironment), BatterySample (thông qua chameo:hasMeasurementSample), BatteryMeasurementParameter (thông qua chameo:hasMeasurementParameter), chameo:Accuracy (thông qua chameo:hasAccuracy), chameo:Lab (thông qua chameo:hasLab), và chameo:Operator (thông qua chameo:hasOperator). Các lớp con của BatteryMeasurementParameter bao gồm SamplingTime, MaxVoltage, và EndTime, tất cả đều kết nối với các giá trị số và đơn vị đo tương ứng. Đầu ra của quá trình đo được biểu diễn thông qua các cá thể của TraceData (và các lớp con của nó: CurrentData, VoltageData, TimeData), được kết nối qua emmo:hasOutput. Hình 4 thể hiện các lớp và thuộc tính liên quan.",
        "is_heading": False
    },
    2: {
        "vi": "5.1.5. BatteryCharacterizationEnvironment",
        "is_heading": True
    },
    3: {
        "vi": "Môi trường nơi quá trình đặc tính hóa pin được thực hiện. Nó được định nghĩa là một lớp con của chameo:CharacterisationEnvironment. Một cá thể của lớp này có thể có các thuộc tính khác nhau, bao gồm áp suất, nhiệt độ, độ ẩm và ánh sáng. Các thuộc tính này lần lượt được biểu diễn qua AmbientPressure, AmbientTemperature, AmbientHumidity và AmbientLight, mỗi lớp là một lớp con của BatteryCharacterizationEnvironmentProperty, bản thân lớp này là lớp con của chameo:CharacterisationEnvironmentProperty. Mỗi thuộc tính được kết nối với một lớp đại diện cho đơn vị đo tương ứng, tức là AmbientPressureUnit, AmbientTemperatureUnit, AmbientHumidityUnit và AmbientLightUnit, tất cả đều là lớp con của BatteryCharacterizationEnvironmentMeasurementUnit, lớp này lại là lớp con của emmo:MeasurementUnit. Hình 5 thể hiện các lớp và thuộc tính liên quan.",
        "is_heading": False
    },
    4: {
        "vi": "5.1.6. BatteryCharacterizationHardware",
        "is_heading": True
    },
    5: {
        "vi": "Phần cứng được sử dụng để thử nghiệm (các) mẫu pin. Nó được mô hình hóa dưới dạng một lớp con của chameo:CharacterisationInstrument, và sở hữu một số thông số kỹ thuật và chi tiết, được mô hình hóa dưới dạng các lớp con của BatteryCharacterizationHardwareSpecification (được định nghĩa là lớp con của chameo:HardwareSpecification), bao gồm CurrentSpecification, VoltageSpecification, HardwareManufacturer (lớp con của emmo:Manufacturer), HardwareModel và HardwareType, mà nó được kết nối thông qua các thuộc tính hasCurrentSpecification, hasVoltageSpecification, hasHardwareManufacturer, hasHardwareModel và hasHardwareType tương ứng; tất cả các thuộc tính này được định nghĩa là thuộc tính con của hasBatteryCharacterizationHardwareSpecification, bản thân nó là thuộc tính con của chameo:hasHardwareSpecification. Hình 6 thể hiện các lớp và thuộc tính liên quan.",
        "is_heading": False
    },
    6: {
        "vi": "5.1.7. BatterySample",
        "is_heading": True
    },
    7: {
        "vi": "Mẫu pin được sử dụng trong quy trình thử nghiệm. Nó được định nghĩa là một lớp con của chameo:Sample và của battery:Battery từ BDO, và có thể sở hữu các thuộc tính khác nhau, trong đó có ngày sản xuất (biểu diễn qua BatteryProductionDate), số part number (biểu diễn qua BatteryPartNumber), và nhà sản xuất (biểu diễn qua bto:BatteryManufacturer, một lớp con của emmo:Manufacturer); các cá thể của các thuộc tính này được kết nối với một cá thể của BatterySample thông qua các thuộc tính hasProductionDate, hasPartNumber, hasManufacturer tương ứng. Hơn nữa, một mẫu pin có thể có các phép đo liên quan về chiều rộng, chiều dài và chiều cao, được biểu diễn lần lượt qua emmo:Width, emmo:Length và emmo:Height, mỗi thuộc tính đều có đơn vị đo riêng, tất cả đều được mô hình hóa qua emmo:LengthUnit. Hình 7 thể hiện các lớp và thuộc tính liên quan.",
        "is_heading": False
    },
    8: {
        "vi": "5.2. Sự tuân thủ của BTO đối với các nguyên tắc FAIR",
        "is_heading": True
    },
    9: {
        "vi": "BTO ontology hoàn toàn tuân thủ các nguyên tắc FAIR, vốn là những khuyến nghị yêu cầu một ontology phải có các đặc tính sau: Tìm kiếm được (Findable), Truy cập được (Accessible), Tương tác được (Interoperable) và Tái sử dụng được (Reusable) (Wilkinson và cs., 2016). Cụ thể:",
        "is_heading": False
    },
    10: {
        "vi": "• Findable (Tìm kiếm được): URI của BTO có thể được phân giải (http://emmo.info/emmo/application/bto); ontology cũng có thể được truy cập thông qua các URL cố định (http://purl.org/bto, http://purl.org/battery-testing-ontology). Tiền tố, namespace và version IRI của nó được chỉ định trong ontology và được liệt kê trong kho tiền tố prefix.cc (Galway, 2022). Ontology và kho lưu trữ công khai của nó đã được chú giải với siêu dữ liệu chuẩn, tạo điều kiện thuận lợi cho việc khám phá ontology. Các quy ước tuân thủ EMMO cho siêu dữ liệu liên quan đến tác giả của BTO, người đóng góp, giấy phép, tiêu đề, mô tả và các ontology liên kết đã được tuân thủ.\n• Accessible (Truy cập được): Giao thức HTTP chuẩn, mở có thể được sử dụng để truy xuất siêu dữ liệu của BTO qua URI hoặc các URL cố định của nó. Như được trình bày chi tiết trong Mục 6.3, nó cũng có thể truy cập công khai trên GitHub tại: https://github.com/emmo-repo/battery-testing-ontology.\n• Interoperable (Tương tác được): BTO được phát triển bằng cách sử dụng các hình thức luận của Web Ngữ nghĩa gồm RDF (W3C, 2014a), RDFS (W3C, 2014b), và OWL (W3C, 2012), như chi tiết trong Mục 6.3. Nó sử dụng các từ vựng khác tuân thủ nguyên tắc FAIR (ví dụ: Dublin Core Metadata Initiative Terms (DCMI, 2020), VANN (Davis, 2005), v.v.). BTO được liên kết với nhiều ontology, bao gồm cả EMMO cấp cao, nhập khẩu và tái sử dụng các khái niệm và từ vựng của chúng như được mô tả trong Mục 4.\n• Reusable (Tái sử dụng được): Tài liệu của ontology có sẵn trên GitHub ở định dạng HTML. Nó bao gồm tất cả các siêu dữ liệu được khuyến nghị (tiền tố namespace, ngày tạo, người đóng góp, thông tin phiên bản, v.v.), một số siêu dữ liệu tùy chọn và một số siêu dữ liệu nguồn gốc (provenance). Tất cả các lớp đều có nhãn (skos:prefLabel) và các diễn giải tương ứng (rdfs:comment). Giấy phép của BTO cũng được chỉ định và có thể phân giải được. Là một application ontology thuộc EMMO, BTO liên kết với các ontology được chú giải tương tự, như được trình bày chi tiết trong Mục 4. Do hoàn toàn tuân thủ các nguyên tắc này, BTO sẵn sàng để tái sử dụng cho nhiều mục đích khác nhau.",
        "is_heading": False
    },
    11: {
        "vi": "Sự tuân thủ nêu trên của BTO đối với các nguyên tắc FAIR đã được xác minh thông qua công cụ trực tuyến FOOPS! (Garijo và cs., 2021), đạt điểm số hoàn hảo 100%, như cũng được thể hiện trong Hình 8.",
        "is_heading": False
    },
    12: {
        "vi": "6. Triển khai và các kịch bản ứng dụng",
        "is_heading": True
    },
    13: {
        "vi": "6.1. Kịch bản ứng dụng: thử nghiệm điện áp cao",
        "is_heading": True
    },
    14: {
        "vi": "Phép thử điện áp cao của màng ngăn được sử dụng trong sản xuất tế bào như một bước kiểm soát chất lượng của tế bào pin khô, trước khi các tế bào được châm chất điện phân. Các quy trình châm chất điện phân và kích hoạt điện (forming) sau đó của tế bào tiêu tốn chi phí đặc biệt cao do giá thành vật liệu đắt đỏ và thời gian xử lý kéo dài. Do đó, việc thực hiện các phép thử chất lượng trên chồng tế bào khô theo cách nhanh chóng, chính xác và không phá hủy là rất quan trọng để phát hiện sớm lỗi, dẫn đến việc tiết kiệm chi phí đáng kể. Màng ngăn (separator), một màng polyme đôi khi được phủ các chất gốm, tạo điều kiện thuận lợi cho việc vận chuyển ion lithium đồng thời ngăn ngừa đoản mạch giữa cực dương và cực âm. Vì vậy, màng ngăn có ý nghĩa sống còn đối với sự hoạt động chính xác của tế bào pin, và bất kỳ khuyết tật nào cũng có thể gây ra các điểm nóng cục bộ, có khả năng dẫn đến thoát nhiệt (thermal runaway). Do đó, việc kiểm soát chất lượng nghiêm ngặt để phát hiện khuyết tật và đảm bảo hiệu suất cách điện thích hợp của màng ngăn là điều cần thiết, ảnh hưởng lớn đến chi phí, tuổi thọ sử dụng và độ an toàn của tế bào (Moradpour và cs., 2023a).",
        "is_heading": False
    },
    15: {
        "vi": "Như một kịch bản ứng dụng, một phép thử điện áp cao đã được tiến hành để đánh giá hiệu suất cách điện của lớp màng ngăn",
        "is_heading": False
    },
    16: {"skip": True},
    17: {"skip": True}
}

p8_out = {"page_num": 8, "blocks": []}
for b in p8["blocks"]:
    bno = b["block_no"]
    info = p8_map.get(bno, {})
    p8_out["blocks"].append({
        "block_no": bno,
        "bbox": b["bbox"],
        "orig_text": b["text"],
        "vi_text": info.get("vi", b["text"]),
        "is_heading": info.get("is_heading", False),
        "is_caption": info.get("is_caption", False),
        "skip": info.get("skip", False)
    })

with open(f"{TRANS_DIR}/page_08_trans.json", "w", encoding="utf-8") as f:
    json.dump(p8_out, f, ensure_ascii=False, indent=2)

print("Batch 2 (Pages 5, 6, 7, 8) generated successfully!")
