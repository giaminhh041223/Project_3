# Bài giảng chuyên sâu: BTO và BattINFO

**Người học:** nghiên cứu ontology và dữ liệu thử nghiệm pin. **Ngày biên soạn:** 09/10/2026. Bài giảng phân tích nguồn, không phải bản dịch toàn văn. Mỗi hình/bảng gốc được trích cùng phân tích riêng; các ví dụ, phép tính, bảng so sánh và bài tập bổ sung được đánh dấu để không nhầm với kết quả công bố.

## Hướng dẫn học và hệ thống nguồn

Bài giảng có ba mục chính theo yêu cầu: **1. BTO**, **2. BattINFO** với bài Clark 2022 làm nền và bài Dechent 2024 làm ứng dụng, **3. Phân tích và nhận xét chung**. Trong mỗi mục, đi từ vấn đề → khái niệm → phương pháp → đọc hình/bảng → kết quả → giới hạn → câu hỏi tự kiểm tra. Bạn có thể đọc theo thứ tự trình bày; nếu chưa quen RDF/OWL, nên đọc phần Semantic Web và ontological concepts ở mục BattINFO trước rồi trở lại BTO.

| Mã | Nguồn được phân tích | Bản và phân trang | Vai trò |
|---|---|---|---|
| [B] | Del Nostro và cộng sự, *Battery testing ontology: An EMMO-based semantic framework for representing knowledge in battery testing and battery quality control* | Computers in Industry 164 (2025), 104203; 16 trang PDF; online 08/11/2024 | Bài ontology ứng dụng cho thử nghiệm |
| [C] | Clark và cộng sự, *Toward a Unified Description of Battery Data* | Advanced Energy Materials 12(17), 2102702 (2022); online 07/12/2021; PDF 28 trang, có 2 trang bìa trước 26 trang bài | Bài review và thiết kế ngữ nghĩa BattINFO |
| [L] | Dechent và cộng sự, *Demonstrating Linked Battery Data To Accelerate Knowledge Flow in Battery Science* | arXiv:2410.23303v1, 16/10/2024; 15 trang | Ứng dụng linked data, RAG và BCL |

Liên kết nhận diện: [BTO DOI](https://doi.org/10.1016/j.compind.2024.104203), [Clark DOI](https://doi.org/10.1002/aenm.202102702), [toàn văn Clark tại DTU](https://backend.orbit.dtu.dk/ws/files/265250203/aenm.202102702.pdf), [Dechent arXiv v1](https://arxiv.org/abs/2410.23303v1). Trong mục Clark, trang journal j tương ứng trang PDF j+2. Khi có nghi vấn, ưu tiên nguyên trang nguồn, không chỉ văn bản trích tự động.

**Phạm vi đã tiếp cận:** đọc toàn bộ ba PDF; trích 13 hình + 1 bảng BTO, 10 hình + 4 bảng Clark, 7 hình + 2 hình bổ sung Dechent. Cả năm bảng đánh số trong các bản chính đều nằm trên một trang; ảnh giữ đầy đủ hàng và ghi chú. **Giới hạn:** Supporting Information riêng của Clark có các tham chiếu Tables S1–S5 nhưng chưa tải được từ Wiley do HTTP 403; không dựng nội dung giả thay cho bảng chưa thấy. Phần này được ghi riêng trong inventory và phần nhận xét. Hai hình S1–S2 của Dechent đã có trong PDF và đã được phân tích.

**Quy ước bằng chứng:** “bài nêu” là phát biểu của tác giả; “hình hiển thị” là quan sát trực tiếp; “nhận xét” là lập luận phân tích; “ví dụ bổ sung” là dữ liệu giả định phục vụ học. Khi nói về kho, release, model hoặc tiêu chuẩn, nội dung chính mô tả **thời điểm bài được viết**, không mặc định là trạng thái đang hoạt động năm 2026. Các hướng phát triển tác giả đề xuất không được coi là đã hoàn thành.

Hình và bảng BTO giữ nội dung gốc từ bài mang giấy phép [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/); bài giảng phục vụ học tập, không sửa nội dung hoặc dịch chữ trong hình. Giấy phép của bài không đồng nhất với CC BY 4.0 của ontology/code được nêu trong README. Bài Clark ghi Creative Commons Attribution tại trang đầu bài; Dechent v1 liên kết [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Hình/bảng được cắt khỏi trang, tăng kích thước hiển thị hoặc xoay để đọc; lời diễn giải là phần viết thêm, không được tác giả các bài phê chuẩn.

### Mục tiêu sau khi học

Bạn cần giải thích được vì sao vocabulary đơn thuần chưa đủ; phân biệt cell, pack, electrochemical cell, electrode và electrolyte; đọc quan hệ subclass, equivalentClass, object property và datatype property; đi từ test sample đến instrument, environment, calibration, measurement và data processing; đọc đúng từng mẫu số đánh giá; và nêu được kết luận nào có bằng chứng, kết luận nào cần thực nghiệm bổ sung.

**Gợi ý tổ chức 6 buổi tự học:** buổi 1 nền RDF/OWL/EMMO; buổi 2 toàn bộ mô hình BTO; buổi 3 CQs, case study và truy vấn BTO; buổi 4 electrochemistry/BattINFO/BVCO; buổi 5 LinkedData, BCL, RAG và biểu đồ; buổi 6 bài tập tích hợp, phản biện và teach-back. Đây là lịch học đề xuất, không phải thời lượng thí nghiệm của tác giả.

## 1. BTO: ontology cho thử nghiệm pin

**Bài gốc:** Pierluigi Del Nostro, Gerhard Goldbeck, Ferry Kienberger, Manuel Moertelmaier, Andrea Pozzi, Nawfal Al-Zubaidi-R-Smith và Daniele Toti, *Battery testing ontology: An EMMO-based semantic framework for representing knowledge in battery testing and battery quality control*, *Computers in Industry* 164 (2025), 104203. DOI: [10.1016/j.compind.2024.104203](https://doi.org/10.1016/j.compind.2024.104203). Bài được nhận ngày 01/07/2024, sửa ngày 12/09/2024, chấp nhận ngày 26/10/2024 và công bố trực tuyến ngày 08/11/2024; năm của số tạp chí là 2025. Các số trang dưới đây là trang PDF tính từ 1. Bản PDF có **16 trang, 13 hình và 1 bảng đánh số**; không có phụ lục được ghi nhãn Appendix. Hai hình tổng hợp 12 và 13 vẫn được phân tích đầy đủ vì chúng chứa thông tin thiết kế và dữ liệu mà phần thân không trình bày hết.

Trong chương này, “bài báo cho thấy” chỉ những gì hiện trong văn bản, hình hoặc bảng. “Diễn giải” là cách đọc và đánh giá. “Ví dụ giảng dạy” là tình huống thêm vào để học, không phải thí nghiệm của tác giả. Mục tiêu là hiểu cách một phép thử được biểu diễn, cách truy vấn đọc được ngữ cảnh của nó, và ranh giới giữa biểu diễn thông tin với chứng minh chất lượng phép đo.

### I.1. Câu hỏi trung tâm và cách đọc abstract

Abstract ở trang 1 nêu ba tầng vấn đề. Tầng ứng dụng là nhu cầu kiểm tra pin cho xe điện và lưu trữ năng lượng. Tầng khó khăn là sự đa dạng của loại pin, hóa học pin và điều kiện sử dụng, khiến việc chọn chiến lược thử và phát triển hệ thống quản lý pin không đơn giản. Tầng giải pháp là một từ vựng và cấu trúc chung để chia sẻ, kết nối và tái sử dụng thông tin thử nghiệm. BTO được giới thiệu ở tầng thứ ba: một ontology cho thử điện và kiểm soát chất lượng pin.

Hãy tưởng tượng hai phòng thí nghiệm gửi cho nhau cùng một cột “current”. Phòng A đo dòng rò của chồng điện cực khô bằng electrometer; phòng B đo dòng nạp một cell hoàn chỉnh. Cùng tên cột không có nghĩa cùng đại lượng thực nghiệm, cùng phạm vi giá trị, cùng thiết bị hay cùng cách diễn giải. Nếu thiếu mẫu thử, cách nối cáp, điều kiện môi trường, thông số thiết bị và hiệu chuẩn, việc ghép hai bảng có thể đúng cú pháp mà sai ý nghĩa. BTO tìm cách cung cấp những liên kết đó.

Abstract đề cập phổ trở kháng điện hóa, tự phóng điện và phép thử điện áp cao. Tuy nhiên, tình huống triển khai được trình bày trực tiếp ở Mục 6 là **kiểm tra separator bằng điện áp cao**. Vì vậy phải phân biệt ba điều: các loại phép thử được nêu trong phạm vi định hướng; các lớp chung có thể dùng để mô tả chúng; và trường hợp đã được minh họa bằng cá thể cùng truy vấn. Bài không cung cấp ba bộ benchmark độc lập để xác nhận hiệu quả trên cả ba loại thử.

Cụm “comprehensive” trong abstract cũng cần được đọc cùng Bảng 1. BTO không bao phủ mọi vật lý pin, mọi đại lượng đo, mọi kiểu phân tích hay mọi quyết định chất lượng. Các loại trừ được công bố khá rõ. Giá trị của BTO nằm ở tổ chức ngữ cảnh của phép thử điện, đặc biệt liên kết mẫu, thiết bị, hiệu chuẩn, fixturing và dữ liệu điện, chứ không phải một mô hình tự đủ để tính mọi thuộc tính của pin.

**Câu hỏi tự kiểm tra:** Nếu chỉ có BTO và một file điện áp theo thời gian, ta đã biết separator đạt chất lượng chưa? **Đáp án:** Chưa. Cần biết phép thử cụ thể, ngưỡng đánh giá, nguồn gốc dữ liệu, hiệu chuẩn thích hợp và phương pháp phân tích. BTO có thể mô tả và liên kết một phần thông tin này; việc phân loại good/medium/bad được chính bài loại khỏi phạm vi hiện tại.

### I.2. Mục 1 của bài: động cơ, mục đích và vị trí của BTO

Mục 1, trang 1-2, bắt đầu từ vai trò của BMS đối với an toàn, độ tin cậy, tuổi thọ và chi phí hệ thống pin lithium-ion. Đây là động cơ kinh tế và kỹ thuật, nhưng không nên diễn giải thành “bài đã cải thiện BMS”. Trong nội dung thực nghiệm, không có một thuật toán BMS mới, không có thí nghiệm vòng kín và không có so sánh tuổi thọ trước/sau khi dùng BTO.

Bài mô tả dòng và điện áp theo thời gian như thành phần nền của nhiều phép thử điện. Với thử separator điện áp cao, cần ghép đặc tính mẫu, khả năng thiết bị và yêu cầu độ chính xác. Ví dụ được tác giả đưa ra là separator dày hơn có thể cần điện áp thử lớn hơn; người dùng phải biết thiết bị có điện áp tối đa phù hợp hay không. Đây là lý do cần một đồ thị nối thông tin vốn thường nằm ở nhiều nơi: datasheet của thiết bị, metadata của mẫu, nhật ký hiệu chuẩn và file phép đo.

Lưu ý mức bằng chứng: bài nói BTO “có thể giúp” thiết kế thử nghiệm, và các truy vấn lấy ra thông số có ích cho lựa chọn. Bài không trình bày một bộ luật tự động biến thickness thành điện áp yêu cầu, không xác định miền vật liệu mà quan hệ đó đúng, cũng không đánh giá độ đúng của một thuật toán chọn thiết bị. Một ontology ghi chiều dày 23 μm và điện áp tối đa 1000 V chưa tự tạo ra hàm quyết định “đủ hay không đủ”. Hàm đó phải có nguồn khoa học hoặc quy trình được xác nhận riêng.

BTO được đặt ở **application ontology**: ontology hướng một tập tình huống ứng dụng trong thử pin. Phía trên là EMMO ở mức nền tảng, và CHAMEO, BDO, EDO ở mức miền. Cách phân tầng này giúp tác giả tránh định nghĩa lại khái niệm phổ quát như đại lượng, đơn vị, thiết bị, quy trình hay pin. Lớp BTO bổ sung những khái niệm và quan hệ dành cho thực hiện phép thử.

Một cách nhớ thích hợp là: EMMO cung cấp ngôn ngữ nền để nói về thế giới và quá trình; CHAMEO cung cấp cấu trúc của công việc characterization; BDO và EDO cung cấp thuật ngữ pin và điện hóa; BTO đưa chúng vào một quy trình thử cụ thể. Đây là diễn giải giảng dạy, không phải một phép chia tuyệt đối, vì các ontology có thể cùng chứa khái niệm liên quan và cần kiểm tra phiên bản khi tích hợp.

### I.3. Mục 2: đọc related work như bản đồ các vấn đề được giải quyết

Mục 2, trang 2-3, không chỉ liệt kê “cũng có ontology pin”. Các công trình được dẫn thuộc những phần khác nhau của chuỗi giá trị. Cần phân biệt đối tượng chúng chuẩn hóa và loại kết quả chúng hướng đến.

| Nhóm công trình được BTO thảo luận | Nội dung tác giả BTO dùng để định vị | Điều cần giữ khi so sánh |
|---|---|---|
| Clark và cộng sự, 2022: mô tả thống nhất dữ liệu pin, BattINFO | Phân mảnh từ vựng, dữ liệu liên kết, trao đổi dữ liệu, FAIR và hợp tác nghiên cứu | BTO thu hẹp vào ngữ cảnh thử nghiệm; BattINFO cung cấp bối cảnh pin/điện hóa rộng hơn |
| Wessel và cộng sự, 2021; 2023 | Truy vết thu thập dữ liệu và sản xuất cell, đến mức electrode-sheet | Truy vết sản xuất và truy vết phép đo liên quan nhưng không đồng nhất |
| Moradpour và cộng sự, 2023b | Cấu trúc dữ liệu phân cấp gồm dữ liệu điện thô, hiệu chuẩn, metadata và dữ liệu xử lý | Format dữ liệu và ontology ngữ nghĩa bổ sung cho nhau; một file phân cấp chưa tự có suy luận OWL |
| Mutz và cộng sự, 2023a/b | Ontology sản xuất Li-ion, thuộc tính vật liệu và các bước sản xuất | Liên kết sản xuất/vật liệu rộng hơn tình huống thử điện trong BTO |
| Hamouni và cộng sự, 2023 | OntoSoC, hỗ trợ ước lượng trạng thái nạp | SoC là bài toán suy tính; BTO không chứng minh mô hình SoC mới |
| Yu và cộng sự, 2022 | Lập kế hoạch tháo dỡ pin traction cuối vòng đời | Quy tắc thao tác và end-of-life khác với cấu trúc thử nghiệm điện |
| He và cộng sự, 2023 | Tích hợp hệ thống tòa nhà và lưu trữ năng lượng | Liên thông nhiều miền có thể cần mapping bổ sung ngoài BTO |
| Ismail và cộng sự, 2024: Battalogy | Knowledge graph quản lý và chia sẻ dữ liệu pin | Có cùng động cơ quản trị dữ liệu, nhưng không thay thế đánh giá chi tiết phạm vi |
| Ayerbe và cộng sự, 2022 | Tổng quan chuyển đổi số sản xuất pin | Cung cấp bối cảnh công nghiệp, không phải benchmark trực tiếp của BTO |

Điểm BTO tự nhận là đóng góp riêng nằm ở thử pin trên chuỗi giá trị: từ sản xuất cell đến hỗ trợ đánh giá SoH của module/pack và chất lượng cho second life. Mục 2 đặc biệt nhấn mạnh yêu cầu thiết bị, hiệu chuẩn hệ thử gồm hardware và fixture, cùng khía cạnh metrological uncertainty. Nhưng liên hệ toàn chuỗi giá trị là **phạm vi tiềm năng và định vị**, trong khi chứng minh trực tiếp chỉ là một tình huống separator và ba truy vấn metadata.

Khi giảng, nên yêu cầu người học tìm “đầu ra có thể quan sát” của từng hướng. Truy vết sản xuất có thể trả lời electrode nào đến từ công đoạn nào; một mô hình SoC trả lời ước lượng phần trăm nạp; BTO trong bài trả lời môi trường, kích thước mẫu và thông số thiết bị. Nếu gom tất cả thành “ontology giúp pin tốt hơn”, ta sẽ mất tiêu chí đánh giá và không biết một kết quả truy vấn đã chứng minh điều gì.

### I.4. Mục 3 và Bảng 1: phạm vi được quyết định bằng competency questions

Mục 3, trang 3-4, giải thích rằng BTO phát triển trong NanoMECommons, dựa trên trao đổi giữa đối tác học thuật và công nghiệp. Keysight cung cấp metadata dạng Matlab và JSON cho các tình huống ứng dụng. Dataset được dẫn ở [Zenodo 11384737](https://doi.org/10.5281/zenodo.11384737). Đây là một nguồn yêu cầu nghiệp vụ cụ thể, giúp ontology bám vào dữ liệu thực thay vì chỉ xây taxonomy từ tên thuật ngữ.

Tác giả sử dụng competency questions (CQs), đồng thời tham khảo LOT để kết hợp câu hỏi với yêu cầu bằng ngôn ngữ tự nhiên và bảng. Mỗi CQ có ID, nội dung, cách ontology đáp ứng và quyết định trong/ngoài phạm vi. Tuy nhiên, bảng “addressed by” chủ yếu là giải thích bằng lớp và quan hệ; bài không trình bày bộ test SPARQL có expected output cho cả 11 câu. Việc nói một CQ được mô hình đáp ứng và việc có phép kiểm thử chạy được cho CQ đó là hai mức bằng chứng khác nhau.

![BTO Bảng 1: 11 competency questions](assets/BTO_Table_01.png)

**Bảng 1, trang 4, được đọc lại đầy đủ như sau:**

| CQ | Câu hỏi và nhu cầu thông tin | Cách đáp ứng/phạm vi chính xác theo bài | Bình luận khi học |
|---|---|---|---|
| CQ1 | Đo gì: current, voltage, temperature, power, time, impedance, capacitance, pressure? | Trong phạm vi, nhưng minh họa bằng CurrentData, VoltageData, TimeData; giá trị thực nằm trong dataset liên kết. Pressure là thuộc tính môi trường. Power, impedance, capacitance chưa được xét | “Yes” không có nghĩa toàn bộ các ví dụ trong câu hỏi đều có lớp dữ liệu đo tương ứng |
| CQ2 | Đại lượng đo nào được chọn, ví dụ current/voltage? | Trong phạm vi: các lớp con của TraceData, nhất là CurrentData và VoltageData, tham chiếu dataset | Kiểu dữ liệu và vị trí file cần gắn đúng phép đo cụ thể |
| CQ3 | Thiết bị đo điện có được hiệu chuẩn cho thử separator, impedance hoặc self-discharge không? | Trong phạm vi: cá thể CalibrationForBatteryCharacterization cùng các cá thể/quan hệ của quá trình hiệu chuẩn; mô hình không phụ thuộc riêng loại thử | Có record hiệu chuẩn chưa đủ chứng minh hiệu chuẩn phù hợp và còn hiệu lực |
| CQ4 | Đặc tính thiết bị về dòng và áp? | Trong phạm vi: CurrentSpecification, VoltageSpecification | Phải phân biệt giới hạn, độ phân giải, accuracy và actual setpoint |
| CQ5 | Thông số đo: áp tối đa đặt, thời gian áp, sampling time; độ chính xác? | Trong phạm vi: MaxVoltage, EndTime, SamplingTime và Accuracy | Lớp Accuracy cung cấp chỗ mô tả; chưa có kết quả uncertainty budget định lượng trong bài |
| CQ6 | Mẫu là cell/module/pack; separator một lớp hay nhiều lớp? | Ngoài phạm vi riêng BTO; nên do ontology miền cấp cao hơn như BDO xử lý | Tích hợp ontology khác là chiến lược hợp lệ nhưng phải có mapping/dữ liệu thực |
| CQ7 | Mẫu được đặt như thế nào; fixture được nối ra sao? | Trong phạm vi: BatterySamplePreparation, BatteryHolder, BatteryHolderComponent và Fixture, BatteryConnector, Cable | Cấu hình vật lý là thành phần của provenance phép đo |
| CQ8 | Chiều dày separator là bao nhiêu? | Trong phạm vi: cá thể BatterySample có thuộc tính EMMO Height qua hasProperty | Đại lượng, giá trị và đơn vị cần tách rõ; “height” trong trường hợp này được diễn giải là thickness |
| CQ9 | Áp suất tác dụng lên fixture separator có ảnh hưởng kết quả không? | Ngoài phạm vi. BTO ghi ambient pressure của môi trường; đánh giá tác động đòi hỏi mô hình toán trên dữ liệu đo | Ambient pressure khác áp lực ép fixture; không được đổi nghĩa hai loại áp suất |
| CQ10 | Môi trường characterization: temperature, humidity, light, pressure, air, noise? | Trong phạm vi một phần: AmbientTemperature, AmbientHumidity, AmbientLight, AmbientPressure; không mô hình air và noise | Một dấu “Yes” vẫn đi cùng loại trừ cụ thể |
| CQ11 | Sau post-processing mẫu tốt/trung bình/xấu? | Ngoài phạm vi. CHAMEO có thể mô tả post-processing, nhưng BTO chưa phân loại mẫu | Có dòng điện thấp chưa tự suy ra “good” nếu thiếu quy tắc và xác nhận |

Đếm theo cột của bảng: **8/11 CQs được đánh dấu Yes, 3/11 No**. Đây là số câu được xác định trong phạm vi, không phải precision 72,7%, coverage đầy đủ mọi thuộc tính, hay tỷ lệ trả lời chính xác của hệ thống. CQ1 và CQ10 rõ ràng có những ví dụ bị loại trừ ngay trong các câu Yes. Không được lấy một tỷ lệ đếm CQ để thay thế đánh giá chất lượng mô hình.

Ví dụ giảng dạy: một người yêu cầu “hãy cho biết separator này chịu lực ép 10 kPa có làm dòng rò tăng không”. BTO có thể lưu ambient pressure, nhưng câu hỏi có quan hệ nhân quả giữa lực ép fixture và dòng đo. Thiếu cảm biến/record lực ép và mô hình phân tích thì câu trả lời đúng là “chưa đủ dữ liệu và ngoài phạm vi mô hình hiện tại”. Nếu trả “không ảnh hưởng” chỉ vì đồ thị không có quan hệ, ta đã nhầm thiếu thông tin với bằng chứng phủ định.

### I.5. Mục 4, 4.1-4.4: alignment là tái sử dụng có cam kết ngữ nghĩa

Mục 4, trang 3-6, trình bày liên kết với EMMO, CHAMEO, BDO và EDO. Alignment không chỉ là dùng prefix trông giống nhau. Các lớp con, lớp tương đương, property và OWL restriction mang những cam kết khác nhau về tập cá thể và quan hệ của chúng.

**Mục 4.1, EMMO:** Bài mô tả nền tảng dựa trên parthood và causation, một cách nhìn không-thời gian bốn chiều và nhiều perspectives tương thích để biểu diễn hiện tượng phức tạp. Ứng dụng trong BTO là sử dụng quan hệ quá trình, thành phần, người tham gia và đại lượng/đơn vị. BTO kế thừa được hệ khái niệm vật liệu thay vì sáng tạo riêng một ontology lượng đo. Nhưng người học không cần giả định “một triple có thời gian” đồng nghĩa đã xây mô hình 4D đầy đủ; phải kiểm tra cấu trúc thực được sử dụng.

**Mục 4.2, CHAMEO:** CHAMEO tổ chức methodology characterization, được bài liên hệ CEN Workshop Agreement 17815 và cách tài liệu hóa CHADA. Nó cung cấp các khái niệm như CharacterisationMethod, SamplePreparation, CharacterisationMeasurementProcess, instrument, environment, raw data và accuracy. BTO có thể trở thành specialization của mẫu quy trình này, qua đó cùng một công cụ truy vấn CHAMEO đọc được cả thử pin và characterization vật liệu khác nếu dữ liệu và suy luận được cấu hình phù hợp.

**Mục 4.3, BDO:** BDO bao gồm thuật ngữ và thuộc tính pin, vật liệu, phương pháp và dữ liệu. Trong bài, BatterySample được liên kết với battery:Battery, BatteryMeasurementProcess với battery:BatteryMeasurement, và ví dụ dữ liệu có battery:BatteryTimeSeriesDataSet. BTO cần BDO vì phân biệt loại pin là kiến thức miền, không cần lặp lại toàn bộ trong ontology thử nghiệm.

**Mục 4.4, EDO:** EDO cung cấp thuật ngữ điện hóa, vật liệu, phương pháp và dữ liệu. Bài minh họa reuse bằng elchem:FormFactor và, trong Hình 3, elchem:OutputCable. Đây là điểm phải đọc kỹ vì dùng lại một tên không đảm bảo mapping đúng nghĩa trong mọi bối cảnh.

Ví dụ giảng dạy về ba cam kết: `BTOProcess subClassOf CHAMEOProcess` nghĩa mỗi cá thể BTOProcess cũng là CHAMEOProcess; chiều ngược lại không được đảm bảo. `BTOProcess equivalentClass BatteryMeasurement` mạnh hơn, cho phép nhìn cùng tập cá thể từ cả hai phía theo ngữ nghĩa OWL. `hasVoltageSpecification subPropertyOf hasHardwareSpecification` cho phép từ một quan hệ cụ thể suy ra quan hệ khái quát. Những suy luận này giải thích vì sao truy vấn dùng predicate chung có thể nhìn thấy dữ liệu được khai báo bằng predicate chuyên biệt.

Một rủi ro quan trọng là version drift. Lớp, namespace, import và label có thể thay đổi giữa các bản EMMO/CHAMEO/BDO/EDO. Các phát biểu về cấu trúc trong chương này mô tả **bản được trình bày trong bài**, không xác nhận rằng nhánh main hiện nay có từng triple giống hệt. Tái lập cần chốt commit/version/import closure và engine, không chỉ tải một URL rồi nói “đã chạy BTO”.

### I.6. Mục 5 và 5.1: RDF, OWL và cách đọc các hình thiết kế

Mục 5, trang 6-10, giải thích RDF/RDFS/OWL. Để học, hãy tách lớp, cá thể và giá trị. `BatteryMeasurementProcess` là lớp quy trình; `measurement_001` là cá thể một lần đo; `450` là giá trị của một thông số. Object property nối hai tài nguyên; datatype property nối tài nguyên với literal. Bài nói các thực thể ontology được mô hình bằng owl:Class, nhưng các hình và phần triển khai rõ ràng cũng có named individuals. Do đó câu đó nên hiểu là cách giới thiệu các **loại khái niệm**, không phải tuyên bố rằng mọi thứ trong knowledge graph đều là lớp.

Các sơ đồ thường đặt lớp trong hình chữ nhật và cá thể trong hình thoi. Đường subclass giữa lớp khác đường nối các cá thể bằng property. Chẳng hạn một process “có” hardware tham gia không có nghĩa process là lớp con của hardware. Nhầm hai loại cạnh sẽ phá toàn bộ cách hiểu một đồ thị ontology.

#### I.6.1. Mục 5.1.1 và Hình 1: quy trình tổng thể

![BTO Hình 1: quy trình characterization và các task](assets/BTO_Fig_01.png)

Hình 1, trang 5, có một cá thể BatteryCharacterizationMethod nối bằng `emmo:hasTask` tới calibration, sample preparation và measurement. Measurement có `emmo:hasNext` đi từ các bước tiền xử lý sang nó. Lớp mẹ là các lớp CHAMEO tương ứng. Cách đọc là một lần characterization có thể được phân rã thành các nhiệm vụ, và nếu có chuẩn bị/hiệu chuẩn thì chúng phải đứng trước phép đo.

Không nên thêm một thứ tự cứng giữa calibration và preparation nếu hình chỉ nối cả hai tới measurement. Có thể một bước chuẩn bị cơ học và một bước hiệu chuẩn diễn ra theo thứ tự tùy quy trình, miễn các điều kiện cần trước khi đo được thỏa. Trong hệ triển khai, nếu cần đảm bảo lịch thực thi, timestamps và quy tắc workflow phải được kiểm tra riêng; quan hệ `hasNext` biểu diễn thứ tự chưa tự phát hiện mọi nhật ký chạy sai.

Mục 5.1.1 dùng nhãn CalibrationForBatteryMeasurement tại một chỗ, trong khi hình và Mục 5.1.2 dùng CalibrationForBatteryCharacterization. Đây là khác biệt đặt tên trong trình bày. Khi triển khai không nên tự coi hai IRI là một lớp chỉ vì ý nghĩa gần nhau; cần đọc ontology cụ thể. Hình 1 cũng dùng chameo:CalibrationProcess, còn Hình 2 và phần hiệu chuẩn dùng CalibrationMeasurementProcess. Điều này đòi hỏi kiểm tra quan hệ kế thừa trong source để biết hai mức quy trình được nối thế nào.

#### I.6.2. Mục 5.1.2 và Hình 2: hiệu chuẩn là một quá trình có đầu ra

![BTO Hình 2: hiệu chuẩn phần cứng và dữ liệu tham chiếu](assets/BTO_Fig_02.png)

Hình 2, trang 5, mô tả CalibrationForBatteryCharacterization với hai temporary participants: BatteryCharacterizationHardware và VoltageSource. VoltageSource thuộc lớp ReferenceSample của CHAMEO. Đầu ra là VoltageData, nằm trong chuỗi kế thừa VoltageData → TraceData → RawData → CharacterisationData.

Điểm giảng dạy quan trọng là chuyển từ một ô “calibrated = true” sang một hoạt động có nguồn chuẩn và dữ liệu kết quả. Ta có thể hỏi thiết bị nào được hiệu chuẩn, dùng nguồn nào và data nào sinh ra. Cách biểu diễn này tạo chỗ cho provenance chi tiết hơn. Tuy vậy, trong hình chưa thấy uncertainty của chuẩn, chứng chỉ, dải hiệu chuẩn, điều kiện áp dụng hay ngày hết hiệu lực. Bài không cung cấp một uncertainty budget số có đầy đủ chuỗi liên kết tới chuẩn SI.

Ví dụ giảng dạy: thiết bị được hiệu chuẩn ở mức 10 V không tự đảm bảo accuracy tương tự ở 450 V. Một record hiệu chuẩn không đủ nếu không biết dải, phương pháp và điều kiện. Cũng vậy, output VoltageData chưa chứng minh phần đo dòng fA được hiệu chuẩn bằng đúng quy trình. Hãy đọc mô hình như khả năng tổ chức record, và yêu cầu bằng chứng đo lường khi cần khẳng định metrological traceability.

#### I.6.3. Mục 5.1.3 và Hình 3: chuẩn bị mẫu và fixture

![BTO Hình 3: trạng thái mẫu và cấu tạo holder](assets/BTO_Fig_03.png)

Hình 3, trang 7, nối BatterySamplePreparation tới RawBatterySample bằng hasInput, tới PreparedBatterySample bằng hasOutput, và tới Fixture bằng hasTemporaryParticipant. RawBatterySample và PreparedBatterySample đều là BatterySample, đồng thời kế thừa trạng thái mẫu raw/prepared từ CHAMEO. Quan hệ hasNext giữa hai cá thể mẫu thể hiện chuyển tiếp theo thời gian.

Phần bên trái cho thấy BatteryHolder có lớp con Fixture. Fixture có proper parts là BatteryConnector và Cable, đều là BatteryHolderComponent rồi tới emmo:Component. Đây là mô hình của hệ gá và kết nối, hữu ích vì cáp, kẹp và holder có thể tác động lên phép đo dòng nhỏ. Diễn giải “có thể tác động” là lý do kỹ thuật; BTO không mô hình đầy đủ điện trở, dòng rò hay tiếp xúc của từng thành phần trong hình.

Hình còn biểu diễn **Fixture equivalentClass elchem:OutputCable**. Đây là cam kết rất mạnh: theo ngữ nghĩa lớp tương đương, một phần mềm suy luận có thể coi hai tập cá thể tương đương. Một fixture cơ học tổng quát và một output cable nghe không tự nhiên là cùng một loại. Không đủ thông tin để tuyên bố ngay đây là lỗi trong file ontology, vì cần kiểm tra định nghĩa và phiên bản; nhưng đây là một điểm mapping cần audit rõ, không nên bỏ qua vì sơ đồ nhìn hợp lý. Kết quả OOPS! không phát hiện pitfall cũng không xác nhận sự tương đương miền này đúng.

Ví dụ giảng dạy: sau khi thay cáp, cùng một separator được đo lại. Nếu chỉ ghi một ID mẫu và bỏ record preparation mới, hai phép đo không phân biệt được trạng thái nối. Cần liên kết phép đo mới với cấu hình preparation/fixture thích hợp. Ngược lại, không nên tự coi raw/prepared là hai vật thể hoàn toàn độc lập không liên hệ; hình thể hiện trạng thái kế tiếp của mẫu trong quy trình.

#### I.6.4. Mục 5.1.4 và Hình 4: measurement là tâm liên kết

![BTO Hình 4: mẫu, thiết bị, môi trường, tham số và output](assets/BTO_Fig_04.png)

Hình 4, trang 7, đặt BatteryMeasurementProcess ở trung tâm. Các liên kết gồm mẫu qua `chameo:hasMeasurementSample`, hardware qua `emmo:hasTemporaryParticipant`, environment qua `chameo:hasCharacterisationEnvironment`, operator/lab/accuracy qua các property CHAMEO tương ứng, và MaxVoltage/EndTime/SamplingTime qua `hasMeasurementParameter`. Output là VoltageData, CurrentData, TimeData bằng hasOutput. Lớp measurement vừa là specialization của CHAMEO vừa được vẽ tương đương battery:BatteryMeasurement.

Đây là hình nên học thuộc theo **vai trò**, không theo vị trí hộp: ai thực hiện, ở đâu, dùng gì, trên mẫu nào, trong môi trường nào, với cấu hình nào, tạo dữ liệu gì. Nó trả lời vì sao một file số không đủ làm bằng chứng khoa học: số phải có ngữ cảnh tạo ra nó.

Phân biệt MaxVoltage của lần đo với VoltageSpecification của thiết bị. Thông số thiết bị 1000 V không có nghĩa phép đo đã đặt 1000 V. Tương tự, SamplingTime không phải EndTime, và độ nhạy/dải nhỏ nhất của thiết bị không phải Accuracy. Mục CQ5 có chỗ cho Accuracy nhưng bài không đo mức cải thiện accuracy của BTO so với baseline metadata.

Một hạn chế cần thấy là ba output traces mới nêu **loại** dòng, áp, thời gian. Hình chưa chứng minh số phần tử đồng bộ, thứ tự sample, kiểu float, mất mẫu, time zone hay quan hệ từng phần tử dòng với từng timestamp. Những điều này thuộc hợp đồng dataset và kiểm tra dữ liệu. OWL class hierarchy không tự phát hiện một file có 50.000 dòng điện nhưng 49.999 timestamps.

#### I.6.5. Mục 5.1.5 và Hình 5: môi trường có đại lượng và đơn vị

![BTO Hình 5: environment properties và units](assets/BTO_Fig_05.png)

Hình 5, trang 9, triển khai bốn thuộc tính môi trường: AmbientPressure, AmbientTemperature, AmbientHumidity và AmbientLight. Các lớp này kế thừa BatteryCharacterizationEnvironmentProperty, rồi CHAMEO CharacterisationEnvironmentProperty. Mỗi thuộc tính có reference unit qua `emmo:hasReferenceUnit`, và lớp đơn vị cụ thể kế thừa BatteryCharacterizationEnvironmentMeasurementUnit rồi MeasurementUnit của EMMO.

Giá trị được tách khỏi tên thuộc tính: “15” chỉ thành nhiệt độ khi liên kết với AmbientTemperature và đơn vị phù hợp. Bài minh họa nhiệt độ 15 °C, độ ẩm 65%, áp suất 102 kPa ở Hình 9. Ánh sáng được thể hiện bằng chuỗi “room light” ở Hình 13. Điều này cho thấy mô hình tổng quát và dữ liệu cụ thể có thể không đạt cùng độ chi tiết định lượng: một chuỗi ánh sáng chưa là illuminance với giá trị lux, phổ hoặc đặc tính chiếu sáng.

Ví dụ giảng dạy: hai phép thử “temperature = 15” và “temperature = 288,15” có thể cùng nhiệt độ nếu đơn vị lần lượt là °C và K. Một truy vấn chỉ so số sẽ sai. BTO tạo chỗ liên kết đơn vị, nhưng việc chuyển đổi đơn vị và kiểm tra tính tương thích vẫn cần phương thức triển khai. Cũng cần biết độ ẩm là tương đối hay đại lượng khác; riêng dấu % chưa thay thế định nghĩa phép đo.

Đặc biệt, AmbientPressure là áp suất môi trường. Nó không được phép đại diện cho lực kẹp/áp lực cơ học lên separator. Vì thế không dùng Hình 5 để kết luận CQ9 đã được giải quyết.

#### I.6.6. Mục 5.1.6 và Hình 6: thông số thiết bị và hierarchy của quan hệ

![BTO Hình 6: hardware specifications](assets/BTO_Fig_06.png)

Hình 6, trang 10, chia specification thành CurrentSpecification, VoltageSpecification, HardwareManufacturer, HardwareModel và HardwareType. Các relation cụ thể `hasCurrentSpecification`, `hasVoltageSpecification`, `hasHardwareManufacturer`, `hasHardwareModel`, `hasHardwareType` là subproperties của `hasBatteryCharacterizationHardwareSpecification`, rồi `chameo:hasHardwareSpecification`.

Lợi ích hiện rõ trong Hình 11: query có thể dùng predicate chung để thu nhiều loại thông số. Đây là cơ chế liên thông có thể kiểm tra, không chỉ lời hứa “ontology giúp interoperability”. Tuy vậy, bật reasoning và dùng imports nào sẽ quyết định những cạnh khái quát được nhận. Trong source chưa tải đủ axiom, query generic có thể mất dòng dù dữ liệu instance vẫn ở đó.

HardwareModel là kiểu máy, HardwareType là phân loại chức năng, manufacturer là tổ chức. Ba thông tin này không xác định duy nhất một **thiết bị vật lý**. Nếu phòng lab có hai B2985A, cần serial/asset ID riêng để tránh gán hiệu chuẩn của máy A cho máy B. Đây là bổ sung giảng dạy về triển khai; bài không cung cấp một benchmark quản lý nhiều máy cùng model.

Hình có nhãn `bmt:HardwareManufacturer` thay vì prefix BTO ở một hộp. Đây là chi tiết trình bày phải ghi nhận; không dùng nó để tự suy ra namespace mới hay chứng minh file ontology dùng đúng prefix đó. Khác biệt label/prefix trong hình cần được đối chiếu IRI nguồn khi tái lập.

#### I.6.7. Mục 5.1.7 và Hình 7: mẫu thử với căn cước và kích thước

![BTO Hình 7: battery sample identity và quantities](assets/BTO_Fig_07.png)

Hình 7, trang 10, đặt BatterySample dưới cả chameo:Sample và battery:Battery. Nó có production date, manufacturer, part number, và các thuộc tính Width, Length, Height của EMMO. Kích thước được nối bằng hasProperty, mỗi quantity có measurement unit. Trong tình huống separator, Height được dùng làm thickness.

Việc gán một dry electrode/separator stack là BatterySample và cũng là Battery cần được đọc trong bối cảnh khái niệm miền: mẫu thử đại diện pin có thể chưa là cell hoàn chỉnh vận hành được. Đây là lựa chọn mô hình cần rõ, nhất là khi dữ liệu nhiều nguồn phân biệt linh kiện separator với battery assembly. Không nên kéo theo kết luận rằng mọi separator rời đều là battery chỉ từ cách minh họa một mẫu.

Mục văn bản và hình không hoàn toàn thống nhất ở tên property: phần mô tả có hasManufacturer/hasProductionDate, còn sơ đồ thể hiện hasBatteryManufacturer/hasProductionDate; Hình 12 đặt hasProductionDate dưới datatype property. Vì production date cũng được liệt kê như lớp ở phần khái niệm, người triển khai phải xác nhận cách biểu diễn thực, thay vì tự dựng triple object-property nối ngày như một resource. Giảng dạy nên phân biệt “cách bài nói về thông tin” với “schema cụ thể được kiểm tra từ TTL”.

Trong ví dụ, width 70 mm, length 50 mm và thickness 23 μm. Nếu chỉ ghi tuple “70×50×23” mà không vai trò và đơn vị, chiều dày rất dễ bị hiểu thành 23 mm. Việc phân lớp quantity và nối unit làm sai khác này hiện rõ hơn, nhưng dữ liệu nhập sai 23 mm vẫn cần kiểm tra hợp lý miền; một literal có đơn vị không bảo đảm đo đúng.

### I.7. Mục 5.2 và Hình 8: FAIR và pitfall scans cần đọc đúng mức

Mục 5.2, trang 8, giải thích bốn chiều FAIR. Findable được hỗ trợ bằng URI, persistent URLs, namespace/version IRI và metadata. Accessible là truy cập qua HTTP và repository công khai. Interoperable dựa trên RDF/RDFS/OWL, từ vựng metadata chuẩn và alignment. Reusable dựa vào tài liệu HTML, label, elucidation, provenance và license. Bài báo tuyên bố đáp ứng đầy đủ FAIR và báo cáo FOOPS! đạt **100%**.

![BTO Hình 8: OOPS! và FOOPS!](assets/BTO_Fig_08.png)

Hình 8, trang 11, có hai panel. Panel (a) OOPS! báo không phát hiện pitfall. Panel (b) FOOPS! cho 100%, các nhánh hiển thị Findable 9/9, Accessible 3/3, Interoperable 3/3 và Reusable 9/9. Tổng là 24/24 mục kiểm tra được giao diện thể hiện, không phải 24 thử nghiệm vật lý hay 24 tình huống công nghiệp.

Điểm 100% là bằng chứng rằng công cụ đã chấm những tiêu chí mà nó kiểm tra tại lần chạy được tác giả chụp. Nó không chứng minh calibration hợp lệ, sample classification đúng, data không thiếu, query tối ưu, mapping Fixture/OutputCable đúng nghĩa, hay hiệu quả trên một ontology version hiện tại. Chính màn hình OOPS! có thông điệp rằng công cụ không bao phủ mọi pitfall. Do đó “no pitfalls detected” phải giữ nguyên nghĩa có điều kiện của một bộ dò.

Một ví dụ giảng dạy rất hữu ích: ontology A có đủ license, label, metadata, HTTP endpoint và imports, nhưng người nhập dữ liệu gán dòng bằng mA thành fA. FOOPS! có thể vẫn chấm ontology tốt; phép đo và annotation instance vẫn sai. Ngược lại, dữ liệu đo chuẩn có thể được lưu trong một file riêng thiếu metadata và khó reuse. FAIR readiness và scientific validity là những chiều liên quan nhưng không thay thế nhau.

Bài gốc và ontology có license khác nhau. Trang đầu của bài ghi CC BY-NC-ND; Hình 8 hiển thị license ontology CC BY 4.0. Không dùng license của ontology để suy ra mọi hình trong bài hoặc mọi dataset liên quan cũng cùng license. Đây là vấn đề provenance khi tái sử dụng nguồn, không ảnh hưởng việc đọc khoa học của hình.

### I.8. Mục 6.1: tình huống kiểm tra separator bằng điện áp cao

Mục 6.1, trang 8-9, mô tả quality control của dry cell trước electrolyte filling và forming. Hai công đoạn sau được giải thích là tốn vật liệu và thời gian, nên phát hiện lỗi sớm có giá trị kinh tế. Separator là màng polymer, đôi khi phủ ceramic, cho phép ion lithium di chuyển nhưng ngăn chập giữa anode/cathode. Lỗi separator có thể gây hotspot và liên quan thermal runaway. Tác giả dùng động cơ này để giải thích vì sao thử nhanh, chính xác và không phá hủy là quan trọng; bài BTO không báo một tỷ lệ lỗi thực tế hay một phép thử safety chứng minh giảm thermal runaway.

Tình huống cụ thể sử dụng **Keysight B2985A**, có nguồn bên trong **1000 V** và minimum current specification **0,01 fA**. Chồng cell khô dùng separator **70 mm × 50 mm**, thickness **23 μm**; điện cực và separator không có pouch foil housing. Partial discharge được đo ở **15 °C**, **65% humidity**. Hình 9 bổ sung môi trường **102 kPa**; Hình 13 ghi room light.

Về thuật ngữ, 0,01 fA là specification tối thiểu mà bài nêu. Nó không bằng “sai số ±0,01 fA”, không phải toàn bộ accuracy spec và không chứng minh dòng thực của mẫu bằng giá trị này. Tương tự, 1000 V là khả năng nguồn của thiết bị; Hình 13 có giá trị MaxVoltage 450 trong cấu hình phép đo. Phải luôn phân biệt **capability** với **configured parameter** và **observed signal**.

Các mô tả “partial discharge”, “separator test” và “dry cell stack” cần được giữ trong bối cảnh được tác giả nêu. BTO không cung cấp trong bài này đồ thị waveform, phân bố discharge, số mẫu lỗi/không lỗi hay đường cong sensitivity/specificity. Muốn nghiên cứu chi tiết cơ chế phép thử phải đọc các công trình thực nghiệm mà tác giả dẫn, như Hoffmann và cộng sự, 2021; không nên coi ba query metadata là kết quả phát hiện lỗi separator.

### I.9. Mục 6.2: ba truy vấn minh họa và các vấn đề khi đọc screenshot

Mục 6.2, trang 9-12, nói dữ liệu named individuals được lưu vào Stardog 7+, query thực hiện trong Stardog Studio, reasoning bật với mức “SL”. Hình 13 cung cấp đồ thị cá thể. Hình 9-11 cho query ở phần trên và bảng kết quả ở dưới. Đây là bằng chứng retrieval trên một graph mẫu, không có baseline relational database, không có tập truy vấn benchmark đa lab và không có phép đo chất lượng suy luận trên ground truth.

#### I.9.1. Hình 9: môi trường thí nghiệm

![BTO Hình 9: truy vấn environment và ba dòng kết quả](assets/BTO_Fig_09.png)

Hình 9, trang 11, chọn `?ambientSpecs ?value ?unitName`. Query bắt đầu từ một tài nguyên có type BatteryCharacterizationEnvironment, theo hasCharacterisationEnvironmentProperty tới các thuộc tính, theo hasReferenceUnit tới unit, đọc hasStringValue của unit và hasNumericalValue của thuộc tính. Nó sắp theo ASC(unitName).

| Thuộc tính hiện trong ảnh | Giá trị hiện | Đơn vị hiển thị |
|---|---:|---|
| AmbientHumidity1 | 65 | % |
| AmbientTemperature1 | 15 | C |
| AmbientPressure1 | 102 | kPa |

Ba dòng cho thấy giá trị và đơn vị đã nối được. Tuy nhiên, query không buộc environment vào một BatteryMeasurementProcess cụ thể; nếu graph có nhiều environment, nó có thể trả thông tin nhiều thí nghiệm. Tình huống bài chỉ có graph nhỏ nên vấn đề này dễ không lộ. Một query triển khai cho “measurement_001” cần có cạnh nối từ measurement đó tới environment và dùng biến/ID ràng buộc phù hợp.

AmbientLight không xuất hiện trong kết quả vì pattern yêu cầu giá trị số và reference unit. Hình 13 ghi ánh sáng bằng hasStringValue “room light”, nên không phù hợp pattern hiện tại. Không thấy dòng light không có nghĩa ontology không mô hình ánh sáng. Đây là bài học về selection bias của query: đầu ra chỉ phản ánh những dữ liệu khớp pattern, không phải mọi thông tin graph biết.

Một chi tiết kiểm tra được bằng mắt: dòng đọc unitName trong screenshot không thấy dấu chấm kết thúc trước triple tiếp theo. Hồ sơ hiện có `research/bto_reproduction/paper_expected.json` đã chép điểm này và ghi rằng bản chép nhìn thấy không qua parser RDFLib 7.6.0, trong khi bản local được bổ sung dấu chấm qua parser. Điều đó **không chứng minh query gốc tác giả thất bại trong Stardog**; ảnh và bản đã chạy có thể khác, hoặc cần xác minh parser/nguồn gốc query. Phải giữ riêng bản chép ảnh và bản sửa để chạy.

Ảnh ghi 3 Results, 77 ms. Số dòng 3 là quan sát trực tiếp; 77 ms chỉ là thời gian UI của một lần chạy, không dùng làm benchmark có thể tái lập hay để so với Hình 10-11.

#### I.9.2. Hình 10: thuộc tính mẫu và một vấn đề query-scope cụ thể

![BTO Hình 10: truy vấn thuộc tính và tám dòng kết quả](assets/BTO_Fig_10.png)

Hình 10, trang 12, dùng SELECT DISTINCT, lấy sampleProperty, predicate p, value và unitName. Pattern đầu tiên là `?sample ?sp ?sampleProperty`; filter cho phép `?sp` bằng emmo:hasProperty hoặc bto:btoObjectProperty. Sau đó lấy hasStringValue hoặc hasNumericalValue, và dùng OPTIONAL để lấy unit được typed LengthUnit. Có ORDER BY ASC(sampleProperty).

Tám dòng hiển thị gồm:

| Dòng | Thuộc tính | Giá trị | Unit trong ảnh |
|---:|---|---|---|
| 1 | BatteryPartNumber1 | FS 3011-23 | ô trống |
| 2 | BatterySampleHeight1 | 23 | μm |
| 3 | BatterySampleLength1 | 50 | mm |
| 4 | BatterySampleWidth1 | 70 | mm |
| 5 | CurrentSpecification1 | 0.01 | fA |
| 6 | FormFactor1 | electrodes and separators without pouch foil housings | ô trống |
| 7 | HardwareModel1 | B2985A | ô trống |
| 8 | VoltageSpecification1 | 1000 | ô trống |

Có một vấn đề quan sát trực tiếp từ query: biến tên `?sample` **không có type constraint BatterySample**, cũng không ràng buộc vào ID mẫu. Tên biến không tạo ra type trong SPARQL. Kết quả vì vậy chứa hardware model và specifications cùng với thuộc tính của mẫu. Có thể các quan hệ subproperty và reasoning làm predicate khái quát nhìn được nhiều cạnh; nhưng không cần biết mọi inferred triple để thấy query đã không giới hạn subject là mẫu. Đây là một hạn chế query-scope đã chứng minh từ pattern hiển thị, chưa phải bằng chứng rằng chính ontology gán hardware spec sai cho BatterySample.

Một cải tiến giảng dạy là thêm type constraint và anchor vào mẫu thuộc phép đo cụ thể, sau đó lựa chọn predicate phù hợp theo model. Phải kiểm tra lại expected output; không được sửa query rồi tuyên bố vẫn “reproduce Hình 10” vì ý nghĩa query đã đổi.

OPTIONAL giúp giữ các thuộc tính không có unit, chẳng hạn mã part number. Nhưng phần OPTIONAL chỉ yêu cầu unit thuộc LengthUnit, trong khi cột fA lại xuất hiện cho CurrentSpecification1. Ảnh không đủ để biết nguyên nhân: cần audit type assertions, suy luận, imports và phiên bản graph. Không nên kết luận ngay fA đã bị model như đơn vị chiều dài; cũng không nên che khác biệt này bằng tự động sửa unit. Đây là một bất nhất giữa pattern nhìn thấy và loại kết quả cần giải thích bằng source/engine cụ thể.

Ô đơn vị trống ở giá trị 1000 không có nghĩa “1000 là vô thứ nguyên” hay thiết bị thiếu đơn vị. Văn xuôi cho biết nguồn 1000 V; screenshot riêng không hiển thị V. Khi lập expected từ ảnh, giữ ô trống và chỉ bổ sung ngữ cảnh văn xuôi ở trường provenance riêng. Ký hiệu μ trong ảnh raster cũng không đủ xác nhận Unicode U+03BC hay U+00B5 của literal gốc.

Ảnh ghi 8 Results, 144 ms. Bài không chứng minh 144 ms là thời gian ổn định của query, hay DISTINCT là nguyên nhân có đúng tám dòng. DISTINCT loại binding trùng nhau theo RDF terms, không đơn giản gộp mọi chuỗi nhìn giống nhau trong UI.

#### I.9.3. Hình 11: hardware specifications và ngày hiệu chuẩn

![BTO Hình 11: truy vấn hardware và sáu dòng kết quả](assets/BTO_Fig_11.png)

Hình 11, trang 12, bắt đầu bằng subject typed BatteryCharacterizationHardware. Nó lấy predicate bằng hasHardwareSpecification hoặc hasDateOfCalibration, rồi OPTIONAL đọc hasStringValue, hasNumericalValue hay foaf:name của đối tượng specification. Kết quả có sáu dòng: minimum current 0.01; model B2985A; loại Femto/Picoammeter and Electrometer/High Resistance Meter; nhà sản xuất Keysight Technologies; voltage specification 1000; calibration date 2020-01-25T00:00:00.

Tên resource voltage specification trong bảng bị cắt thành `bto:VoltageSpecificatio...`. Không khôi phục IRI đầy đủ chỉ từ ảnh; văn xuôi hoặc TTL là nguồn khác phải được dẫn riêng. Cột kết quả không có unit. Vì vậy 0.01 và 1000 trong hình cần được nối với mô tả 0,01 fA và 1000 V của Mục 6.1 khi diễn giải, nhưng không ghi thêm unit vào expected screenshot.

Ngày hiệu chuẩn được hiện trực tiếp ở cột hardwareSpecs, còn hai cột p/value của dòng đó trống. Đây là hệ quả dễ hiểu của OPTIONAL: nếu đối tượng là literal date thay vì một resource specification có property con, phần OPTIONAL có thể không bind p/value nhưng dòng ngoài vẫn tồn tại. Từ ảnh riêng chưa thể xác nhận datatype/timezone hay binding thực của các ô trống. Không có “RDF null” được chứng minh trong ảnh.

Một điểm cần giữ nguyên khi chép query: SELECT DISTINCT hiển thị `?hardwareSpecs` hai lần, dù bảng chỉ có một cột cùng tên. Query còn có ORDER BY ASC(hardwareSpecs). Hồ sơ local `paper_expected.json` ghi bản query cục bộ khác ảnh ở DISTINCT, projection và ORDER BY. Nếu số dòng giữa hai lần chạy lệch nhau, ORDER BY tự nó không loại dòng; DISTINCT chỉ là một khả năng khi có bindings thực sự giống nhau. Trước khi quy nguyên nhân, cần đối chiếu IRI, literal datatype/language, imports, ontology version và reasoning.

Ảnh ghi 6 Results, 294 ms. Ba hình 9-11 tổng cộng **17 dòng quan sát**; hồ sơ chép ảnh hiện có **65 ô, 6 ô trống, 1 tên bị cắt và 1 ô đơn vị có Unicode không xác định chắc chắn**. Các con số này mô tả expected ở mức hiển thị. Chúng không phải kết quả tái lập thành công, không chứng minh RDF-term parity và không đo sức mạnh ontology.

### I.10. Mục 6.3: availability, stack triển khai và reproducibility

Mục 6.3, trang 9, nêu RDF/RDFS/OWL, Stardog phiên bản 7, Java 1.8+ cho công cụ hỗ trợ, repository công khai và redirect tới TTL. Bài dùng [repository battery-testing-ontology](https://github.com/emmo-repo/battery-testing-ontology) và [dataset Zenodo](https://doi.org/10.5281/zenodo.11384737). Đây là nguồn để kiểm tra và phát triển, nhưng địa chỉ nhánh main không đóng băng toàn bộ môi trường bài báo.

Tái lập tối thiểu cần ghi hash PDF, snapshot ontology, ontology IRI/version IRI, toàn bộ imports, dataset/instance graph, prefix đầy đủ, ba query chính xác và engine/reasoning. Parser RDFLib chỉ trả lời bản query có hợp cú pháp theo parser đó hay không. Chạy query bằng RDFLib trên asserted graph không mặc nhiên tương đương Stardog SL với imports và reasoning bật.

Đối với workspace hiện tại, `paper_expected.json` có chính sách expected độc lập từ ảnh bài. Chương này sử dụng nó để giữ các unknowns, rồi đối chiếu lại trực tiếp Hình 9-11 trong PDF. Việc có file expected, hash hay parser check là chuẩn bị tốt cho reproduction, **chưa phải reproduction đã hoàn thành**. Chương cũng không thực thi lại toàn bộ pipeline BTO hoặc xác nhận một database snapshot gốc tác giả.

Một trường hợp cần thử sau này: tắt reasoning rồi chạy query generic về hardware; bật reasoning rồi chạy lại trên cùng graph. Nếu có thêm dòng, ghi từng binding và axiom hỗ trợ. Không được chỉ ghi “reasoning giúp nhiều hơn” vì nhiều kết quả hơn có thể là coverage mong muốn hoặc do query quá rộng. Cần hỏi thêm liệu tất cả kết quả có đúng scope của phép thử được yêu cầu hay không.

### I.11. Hai hình tổng hợp: taxonomy và toàn bộ instance graph

#### I.11.1. Hình 12: inventory không thay thế definition

![BTO Hình 12: taxonomy lớp và thuộc tính](assets/BTO_Fig_12.png)

Hình 12, trang 13, là hình khổ ngang tổng hợp classes, object properties và datatype properties. Caption nói phần in đậm là phần BTO định nghĩa, phần chữ thường đến từ ontology aligned. Các nhánh chính gồm environment/property/unit; hardware/specification; characterization method; holder/component; measurement parameter/process/property; sample/raw/prepared; sample property; calibration; trace data và voltage source.

Đọc hình này theo chiều từ lá lên gốc để biết reuse. CurrentData, VoltageData, TimeData thuộc TraceData. AlligatorClamps là specialization của BatteryConnector; HipotCable dưới Cable. Có Accuracy trong nhánh measurement-process property. Các sample properties xuất hiện thêm gồm BatteryChemistryType và BatteryElectrolyteType, bên cạnh manufacturer, part number, production date. Tức là taxonomy chứa khái niệm không được diễn giải riêng sâu trong bảy tiểu mục 5.1; không nên coi phần văn xuôi là inventory đầy đủ.

Phía object properties có các nhánh hardware và sample: hasBatterySampleProperty với hasBatteryManufacturer, hasCellForm, hasChemistryType, hasElectrolyteType, hasPartNumber; các predicate chuyên biệt nằm dưới hasProperty/hasHardwareSpecification theo phần hierarchy hiển thị. Phía datatype property có hasProductionDate. Hình cho biết bộ từ vựng có tổ chức, nhưng không cho đầy đủ domain/range, cardinality, disjointness, restriction hay annotation của từng IRI.

Ở taxonomy còn thấy Fixture = OutputCable và OutputCable = Fixture. Đây không nên được giảng như hai quy tắc khác nhau; đó có thể là cách UI thể hiện equivalence từ hai chỗ hierarchy. Muốn biết hệ quả thật cần source axioms. Nếu người học hỏi “đếm hộp vàng ra số class BTO”, câu trả lời là không hợp lệ: nhiều lớp aligned xuất hiện lặp ở các view, lớp tương đương có thể được thể hiện nhiều lần và màu riêng không phải nguồn đếm schema.

Không có bảng thống kê tổng số classes/properties/axioms hay logic expressivity trong bài. Vì vậy không tự bổ sung các con số này từ một repository version khác rồi gọi chúng là “metric bài báo”.

#### I.11.2. Hình 13: đọc một graph lớn bằng sáu đường đi

![BTO Hình 13: các cá thể của tình huống thử separator](assets/BTO_Fig_13.png)

Hình 13, trang 14, là đồ thị cá thể khổ ngang. Legend phân biệt instances bằng hình thoi; lớp BTO màu xanh dương, CHAMEO màu nhạt, EMMO màu vàng, Battery màu cyan và Electrochemistry màu xanh lá; quan hệ cũng có màu theo nguồn. Mục đích là nối các mẫu thiết kế của Hình 1-7 vào một scenario cụ thể.

**Đường đi 1: từ method tới nơi thực hiện.** BatteryCharacterizationMethod có task preparation và measurement, liên kết chameo:Lab. Lab có location và label liên quan Keysight; hình thể hiện “Keysight Laboratories Linz”. Method có comment giải thích optical quality control trong cell production không phát hiện được các lỗi nhỏ nhưng vẫn liên quan chất lượng separator. Đây là một lý do thử điện bổ sung kiểm tra quang học, không phải benchmark cho thấy optical inspection kém hơn bao nhiêu phần trăm.

**Đường đi 2: từ preparation tới holder.** BatteryHolder/Fixture có comment “Cable and alligator clamps”, chứa AlligatorClamps và HipotCable. Preparation có input/output liên hệ mẫu và temporary participant là hệ gá. Đây là thông tin kết nối thực tế, giúp một người khác biết mẫu không được đo “tự do” mà qua cáp và kẹp cụ thể.

**Đường đi 3: từ mẫu tới căn cước và geometry.** Sample có manufacturer “Freudenberg”, part number “FS 3011-23”, form factor “electrodes and separators without pouch foil housings”, width 70 mm, length 50 mm, height 23 μm. Ngày sản xuất được hình ghi dạng chuỗi “04/12/2018”. Chương giữ biểu diễn gốc, không tự gán quy ước tháng/ngày hoặc datatype. Part number định danh một loại hàng, không đủ thay cho serial của từng specimen nếu sau này có nhiều mẫu cùng loại.

**Đường đi 4: từ measurement tới parameter và thời gian.** Hình có MaxVoltage giá trị 450, SamplingTime 0.0001 và EndTime 1, cùng timestamp của phép đo hiển thị “10/08/2020 15:39:35”. Đây là các giá trị trên graph; hình không thể hiện unit cho tất cả parameter ngay tại cạnh, nên không mặc định mỗi số đã có RDF datatype/unit hợp lệ. Measurement còn có comment “Controlled by temperature chamber”. Comment này cung cấp ngữ cảnh nhưng chưa xác định rõ quy trình điều khiển nhiệt, setpoint hay stability tolerance.

**Đường đi 5: từ measurement tới hardware và environment.** Hardware ghi B2985A, loại Femto/Picoammeter and Electrometer/High Resistance Meter, manufacturer Keysight Technologies, current specification 0.01 fA, voltage specification 1000; hình ghi calibration date “25/01/2020”. Environment có 15, 102, 65 lần lượt gắn C, kPa, %, và AmbientLight bằng “room light”. Liên kết môi trường là metadata của phép thử, chưa là time series môi trường để phát hiện drift trong lúc đo.

**Đường đi 6: từ output tới dataset bên ngoài.** VoltageData, CurrentData và TimeData nối bằng hasDataset tới battery:BatteryTimeSeriesDataSet. Dataset có hasUriValue chỉ tài nguyên Zenodo Matlab hiển thị trong hình. Như vậy graph có thể tham chiếu file chứa mảng số thay vì nhét từng sample của trace vào RDF. Đây là lựa chọn kiến trúc hợp lý cho dữ liệu dày, nhưng URI không tự bảo đảm file còn truy cập được, checksum đúng, schema parse được hay ba trace đồng bộ.

Một điểm bằng chứng quan trọng: toàn cảnh Hình 13 không vẽ đầy đủ task calibration cùng VoltageSource như Hình 2. Nó có record ngày hiệu chuẩn của hardware. Vì vậy scenario graph minh họa chưa thể hiện mọi chi tiết mô hình calibration mà BTO cho phép. Mô hình có khả năng biểu diễn một quá trình và dataset instance đã thực sự dùng khả năng đó là hai vấn đề phải kiểm tra riêng.

### I.12. Mục 7: lập luận thảo luận và độ mạnh của bằng chứng

Mục 7, trang 10-12, đặt BTO trong số hóa MSE, nơi dữ liệu lab thường khó tìm, thiếu ngữ nghĩa chung và thiếu interoperability. Tác giả liên hệ các ontology nền/mức giữa để xử lý đa dạng lĩnh vực. Ý tưởng chính là đưa metadata có sẵn vào một framework có khái niệm và quan hệ, để tên trường có nghĩa ổn định hơn và dùng chung được.

Tác giả lập luận thông tin về environment, geometry và hardware hỗ trợ lab lên kế hoạch/thực thi thử điện, tăng hiệu quả và giảm thất bại/downtime. Đây là lợi ích hợp lý theo cơ chế: nếu biết thiết bị không đủ dải áp, có thể tránh một thiết kế thử không phù hợp. Nhưng bài không đo số thử thất bại giảm bao nhiêu, thời gian thiết kế giảm bao nhiêu hay downtime giảm bao nhiêu. Không nên biến phần thảo luận thành kết quả thực nghiệm định lượng.

| Mệnh đề | Bằng chứng bài cung cấp | Mức kết luận phù hợp |
|---|---|---|
| Metadata của phép thử có cấu trúc chung | Schema, figures 1-7/12 và graph 13 | Có mô hình ngữ nghĩa cụ thể để mô tả scenario |
| Có thể truy vấn môi trường/mẫu/hardware | Screenshots 9-11, 3/8/6 dòng | Có retrieval trên graph minh họa; query 10 cần chú ý scope |
| Ontology đáp ứng tiêu chí công cụ FAIR/pitfall | FOOPS! 100%; OOPS! không phát hiện pitfall | Công cụ kiểm tra đạt tại lần chạy được báo cáo |
| Phép đo có metrological traceability cao | Lớp calibration, hardware, accuracy và liên kết dữ liệu | Framework hỗ trợ biểu diễn; thiếu chuỗi chứng chỉ/uncertainty số để xác nhận đầy đủ |
| BTO cải thiện accuracy | Lập luận về thông tin cần cho test design | Chưa có so sánh định lượng accuracy trước/sau |
| BTO giảm chi phí, lỗi và downtime | Động cơ công nghiệp và discussion | Chưa có metric thực nghiệm đo mức giảm |
| BTO đánh giá SoH/second life | Định hướng tích hợp toàn chuỗi giá trị | Chưa có mô hình SoH/classification được đánh giá trong bài |

Điểm mạnh khoa học là scope được khai báo, mô hình có provenance của quá trình, reuse ontology có hierarchy và có dữ liệu tình huống từ công nghiệp. Điểm yếu là đánh giá còn thiên về cấu trúc, metadata và truy vấn minh họa; không có baseline, số lượng scenario nhỏ, thiếu metric đáp ứng đầy đủ CQs, thiếu đánh giá portability giữa engines và thiếu xác nhận ngữ nghĩa domain mappings. Đây là khoảng trống nghiên cứu có thể làm tiếp, không có nghĩa bài vô giá trị.

### I.13. Mục 8 và các phần cuối: kết luận, đóng góp và bối cảnh xuất bản

Mục 8 bắt đầu trang 12 và tiếp ở trang 15 sau hai hình khổ ngang. Bài kết luận BTO cung cấp framework biểu diễn và chia sẻ kết quả thử pin, nhờ alignment EMMO/BDO/EDO/CHAMEO. Các lợi ích an toàn, reliability và efficiency được đặt là mục đích cuối cùng và tiềm năng. Tác giả dự kiến mở rộng scenario, xem xét đưa một số yếu tố hoặc ontology lên mức miền, và liên hệ phát triển EMMO 1.0.0 còn được kỳ vọng hoàn thiện ở thời điểm viết. Đây là **kế hoạch lịch sử của bài**, không phải trạng thái EMMO hiện nay.

CRediT, trang 15, cho thấy đóng góp kết hợp học thuật và công nghiệp: Del Nostro có methodology/validation/visualization; Goldbeck có conceptualization/supervision/project administration; Kienberger có conceptualization/resources/funding và validation; Moertelmaier có data curation/resources; Pozzi có investigation/validation; Al-Zubaidi-R-Smith có software/resources/investigation/data curation; Toti có conceptualization/methodology/software/supervision cùng viết và validation. Phân công này giúp hiểu provenance của thiết kế, nhưng không dùng author contribution làm bằng chứng thay cho test.

Declaration of competing interest nói không có xung đột đã biết có thể ảnh hưởng công trình. Acknowledgments nêu NanoMECommons, grant **952869**, và DigiCell, grant **101135486**, cùng cảm ơn Amin Moradpour cung cấp dữ liệu điện áp cao. Data availability chỉ rằng ontology và instances của sample scenarios có sẵn ở các liên kết bài. References, trang 15-16, là đường dẫn sang kiến thức characterization, thử điện, FAIR và kỹ thuật ontology; không phải toàn bộ kết quả của tài liệu được dẫn đều đã được BTO tái kiểm nghiệm.

### I.14. Ví dụ giảng dạy có lời giải: từ mẫu tới dữ liệu xử lý

Ví dụ sau bổ sung một quy trình học dựa trên scenario bài, không phải bản chép pipeline tác giả. Ta có một mẫu separator thuộc dry stack, thickness 23 μm, mặt phẳng 70 × 50 mm, và một B2985A có nguồn 1000 V. Người học cần chuẩn bị record đủ để người khác hiểu một lần thử.

**Bước 1: xác định đúng specimen.** Tạo một ID mẫu riêng, ghi part number FS 3011-23, manufacturer và geometry với units. Nếu có ba specimen cùng mã sản phẩm, ba ID cá thể vẫn phải khác nhau. Không suy ra chemical composition hay single/multi-layer từ part number nếu chưa có metadata miền. CQ6 là ngoài phạm vi riêng BTO, nên dùng BDO/BattINFO hoặc nguồn thiết kế phù hợp khi cần.

**Bước 2: xác định thiết bị vật lý và capabilities.** Model B2985A và manufacturer chưa đủ định danh máy. Ghi thêm ID tài sản/serial bằng extension phù hợp. CurrentSpecification 0,01 fA là spec tối thiểu bài nêu; VoltageSpecification 1000 V là khả năng nguồn. Đừng biến một spec thành actual reading.

**Bước 3: ghi hiệu chuẩn có thể kiểm tra.** Dùng CalibrationForBatteryCharacterization để gắn hardware, voltage reference source và calibration output. Trong bài, Hình 13 có ngày hiệu chuẩn; ví dụ học mở rộng để hỏi dải, sai số, provenance chuẩn và thời hạn. Nếu chỉ có ngày, câu trả lời cho “đủ chứng minh traceability chưa” là chưa. Chuỗi cần có bằng chứng đáp ứng mục đích phép đo.

**Bước 4: ghi preparation và fixture.** Xác định cáp, kẹp alligator và holder, tạo preparation task cho lần cấu hình. Raw/prepared phải nối đúng state transition. Nếu thay cáp giữa hai phép đo, tạo record cấu hình tương ứng. Không ghi “ambient pressure 102 kPa” thay cho lực ép fixture. Nếu muốn nghiên cứu áp lực ép, mở rộng model và đo đại lượng riêng; CQ9 vẫn là ngoài scope hiện tại.

**Bước 5: cấu hình và environment.** Ghi parameter MaxVoltage 450, SamplingTime 0,0001 và EndTime 1 từ graph ví dụ, rồi chỉ định unit hợp lệ trong thực thi. Trong tính toán giảng dạy, **giả sử** sampling time là giây, end time là 1 giây và đo đều không thiếu mẫu. Khi đó số khoảng lấy mẫu là 1/0,0001 = 10.000. Nếu lưu cả thời điểm t=0 lẫn t=1 s thì có 10.001 điểm; nếu chỉ một đầu biên thì khác. Đây là phép tính giả định, không phải số hàng dataset đã kiểm tra. Nó dạy vì sao chỉ ba parameter chưa đủ quyết định chính xác shape file.

**Bước 6: thực hiện measurement và xuất traces.** Liên kết measurement với sample, hardware, preparation liên quan, operator/lab/environment. VoltageData, CurrentData, TimeData dẫn tới dataset. Kiểm tra hash, format, units, missing values, đồng bộ trace và timestamps bằng công cụ dữ liệu. Nếu graph có cả ba loại TraceData nhưng file thiếu TimeData, kiến trúc đã có metadata mà nguồn dữ liệu chưa đáp ứng contract.

**Bước 7: xử lý dữ liệu trong một record mới.** Ví dụ có thể trừ offset hiệu chuẩn, tính một đặc trưng dòng rò, rồi áp ngưỡng chất lượng. Đây là **bổ sung ngoài mô hình ứng dụng hiện tại của bài**, nên cần mô tả software version, thuật toán, input/output và rule. CHAMEO được bài chỉ ra có thể hỗ trợ post-processing; CQ11 vẫn không có classifier good/medium/bad trong BTO. Không gán nhãn đạt chỉ từ schema nhất quán.

**Bước 8: trả lời truy vấn với claim giới hạn.** Từ graph có thể nói mẫu S được đo bằng máy H trong environment E, với parameter P và output D. Nếu rule đã xác nhận và dataset xử lý đủ, mới nói classifier C gán nhãn cho S theo rule/version cụ thể. Câu “S chắc chắn an toàn khi vận hành xe điện” đòi hỏi bằng chứng vượt rất xa một phép thử separator này.

### I.15. Phản ví dụ và bài kiểm tra hiểu thật

1. **Cùng model, khác hiệu chuẩn.** Hai máy B2985A cùng model, một máy có record hiệu chuẩn cũ. Query theo model trả cả hai; gộp chúng thành một hardware là sai định danh. Giải pháp là phân biệt individual và model/specification.
2. **Có pressure nhưng sai vai trò.** Ambient pressure là 102 kPa; người dùng hỏi fixture có ép 102 kPa không. Không suy ra được. Cần đại lượng tải/áp lực tại fixture riêng và phương pháp đo.
3. **Không có light trong Hình 9.** Không kết luận graph không biết light. Query lấy numerical values, còn Hình 13 ghi room light bằng string.
4. **Query tên sample nhưng trả hardware.** Tên biến ?sample không đảm bảo subject là BatterySample. Thêm type và experiment anchor, rồi kiểm tra expected mới.
5. **FOOPS! đạt 100% nhưng uncertainty chưa có.** Hai kết luận này hoàn toàn tương thích. Một công cụ đánh giá metadata ontology không thay thế uncertainty budget của phép đo.
6. **Trace có URI nhưng file hỏng.** Link dataset có thể tồn tại trong graph dù file không parse được hoặc đã thay đổi. Cần integrity/shape checks bên ngoài schema.
7. **Thiết bị có 1000 V nên chạy 1000 V.** Sai. Hình 13 ghi cấu hình MaxVoltage 450, tách biệt với capability. Không tự suy ra actual waveform bằng một parameter.
8. **Sáu dòng giống Hình 11 nên reproduction xong.** Chưa. Cần RDF terms, imports, engine/reasoning và query đúng phiên bản; chuỗi hiển thị giống không đảm bảo IRI/datatype/language giống.

**Câu hỏi 1:** BTO là domain ontology hay application ontology theo bài? **Đáp án:** Application ontology cho thử pin; tác giả xem xét khả năng đưa yếu tố lên domain level trong tương lai.

**Câu hỏi 2:** Tại sao CQ1 có Yes nhưng impedance chưa được xét? **Đáp án:** Yes đánh dấu phạm vi của câu hỏi có phần được mô hình, không bao phủ mọi đại lượng liệt kê. Bảng chú thích rõ power/impedance/capacitance chưa nằm trong BTO tại thời điểm bài.

**Câu hỏi 3:** Truy vấn hardware dùng hasHardwareSpecification có thể thấy hasVoltageSpecification nhờ đâu? **Đáp án:** Nhờ subproperty hierarchy, nếu axioms/imports và reasoning được dùng đúng; cần phân biệt inferred với asserted relation khi audit.

**Câu hỏi 4:** Hình 2 chứng minh thiết bị đã được hiệu chuẩn đúng chưa? **Đáp án:** Nó chứng minh thiết kế có cấu trúc mô tả process/participants/output. Muốn xác nhận một thiết bị cụ thể cần instance evidence, dải, chuẩn, uncertainty và điều kiện phù hợp.

**Câu hỏi 5:** Sự tương đương Fixture/OutputCable nên xử lý thế nào? **Đáp án:** Ghi nhận cam kết mạnh trong hình, mở source/definition/versions để kiểm tra semantics và consequences. Chưa đủ để kết luận ontology file lỗi, nhưng đủ để đặt một vấn đề audit cụ thể.

**Câu hỏi 6:** Tại sao OPTIONAL quan trọng ở Hình 11? **Đáp án:** Nó giữ dòng calibration date dù không có property con p/value. Nếu thay bằng mandatory join, có thể mất dòng ngày và làm người dùng tưởng không có thông tin hiệu chuẩn.

**Câu hỏi 7:** Điểm yếu lớn nhất trong chứng minh hiệu quả của BTO là gì? **Đáp án:** Các kết quả chủ yếu là structural/metadata checks và retrieval một scenario. Bài chưa đo lợi ích downstream, hiệu quả kinh tế, độ đúng classification hay cải thiện phép đo bằng benchmark có baseline.

**Bài teach-back:** Trong năm phút, hãy kể một lần đo separator theo sáu vai trò: specimen, preparation/fixture, calibration, hardware, measurement/environment/parameters, traces/dataset. Sau đó nói riêng một điều BTO trả lời được và một điều cần mô hình bổ sung. Một lời giải đạt yêu cầu phải nêu được “biểu diễn được record” khác “record đủ chứng minh phép đo chính xác”, và không biến nhãn good/medium/bad hay SoH thành đầu ra đã được bài xác nhận.

**Kết luận học tập:** Sau chương này, người học cần đọc được từng cạnh quan trọng trong 13 hình và hiểu mọi loại trừ của 11 CQs. Giá trị thực của BTO là một cấu trúc nối ngữ cảnh phép thử điện với dữ liệu và ontology miền. Muốn dùng nó cho nghiên cứu mạnh hơn, bước tiếp theo là xác nhận mappings, đóng băng phiên bản, kiểm thử CQs, kiểm tra dataset và đánh giá một nhiệm vụ downstream có tiêu chí độc lập.

## 2. BattINFO: ngôn ngữ chung cho dữ liệu pin

### 2.0. Phạm vi, nguồn và cách học

Bài chính là **Toward a Unified Description of Battery Data**, Simon Clark và 10 đồng tác giả, *Advanced Energy Materials*, 12(17), 2102702, DOI [10.1002/aenm.202102702](https://doi.org/10.1002/aenm.202102702). Đây là **review**, trình bày nhu cầu, cơ sở khái niệm, các hoạt động đang diễn ra và tầm nhìn ứng dụng. Bài không phải một thử nghiệm đối chứng chứng minh rằng dùng BattINFO làm giảm bao nhiêu lỗi dữ liệu hay tăng độ chính xác AI bao nhiêu phần trăm.

Danh sách tác giả: Simon Clark; Francesca L. Bleken; Simon Stier; Eibar Flores; Casper Welzel Andersen; Marek Marcinek; Anna Szczesna-Chrzan; Miran Gaberscek; M. Rosa Palacin; Martin Uhrin; Jesper Friis. Thành phần chuyên môn trải từ điện hóa, vật liệu, modelling tới software/ontology, phù hợp với tính liên ngành của vấn đề. Có thể dịch tiêu đề là “Hướng tới một mô tả thống nhất về dữ liệu pin”; “thống nhất” ở đây nhắm vào cách diễn đạt có nghĩa chung, không làm mọi dữ liệu có cùng giá trị.

Nguồn phân tích trực tiếp là bản publisher PDF từ DTU đã lưu tại `sources/BattINFO_Clark_2022.pdf`. Tài liệu có 28 trang: hai trang đầu thuộc phần bao của repository, sau đó là 26 trang bài báo. Trong chương này, **trang bài = trang PDF − 2**; ví dụ, trang bài 11 tương ứng trang PDF 13. Năm trích dẫn là 2022 theo số tạp chí; publisher ghi công bố trực tuyến ngày 07-12-2021. Footer của bản PDF vẫn có năm 2021. Ba thông tin này không mâu thuẫn: ngày online và năm của số tạp chí có thể khác nhau.

Chương phân biệt ba loại nội dung: **bài báo trình bày** là thông tin đọc được trong nguồn; **giải thích giảng dạy** là diễn giải để giúp hiểu; **nhận xét phản biện** là đánh giá giới hạn của lập luận. Những ví dụ có tiền tố `ex:` và các bộ số tính toán dưới đây do bài giảng tạo ra, không phải dữ liệu thực nghiệm của Clark. Chương giữ nguyên bối cảnh phát triển 2020–2021 mà bài mô tả; không lấy số class hoặc release hiện nay trên GitHub làm số liệu của bài báo.

Mục tiêu học là: giải thích được vì sao chuẩn hóa tên cột chưa đủ; phân biệt class, instance, quan hệ, annotation và axiom; đọc đúng mười hình và bốn bảng; hiểu định nghĩa điện cực, điện giải, ion bridge và battery; nối được phép đo với mô hình qua đại lượng; đánh giá được đâu là kiến trúc đã được mô tả, đâu là lời hứa ứng dụng cần kiểm chứng.

### 2.1. Abstract và Section 1 — Introduction: vấn đề thực sự là gì?

**Nguồn: trang bài 1–3, PDF 3–5.** Abstract đi từ một thực tế đến một đề xuất: nghiên cứu và sản xuất pin tạo dữ liệu ở nhiều ngành; thiếu từ vựng, định dạng và công cụ máy đọc chung cản trở tái sử dụng; ontology có thể cung cấp một bản đồ khái niệm và quan hệ làm nền cho liên thông dữ liệu, AI và battery passport. Tác giả không định nghĩa ontology đơn giản là danh sách thuật ngữ. Điểm cốt lõi là gán nghĩa và cấu trúc quan hệ để con người và phần mềm cùng trao đổi theo một mô hình khái niệm.

Introduction sử dụng nhu cầu pin rẻ, an toàn, mật độ năng lượng cao và chuyển dịch năng lượng để tạo động lực. Con số doanh thu sản xuất pin **300 tỉ USD/năm vào 2030** là dự báo được bài dẫn từ báo cáo World Economic Forum năm 2019, không phải doanh thu đã đo và cũng không phải dự báo mới cập nhật trong bài giảng. Sau đó lập luận chuyển sang chi phí bỏ phí dữ liệu: nhiều dataset tồn tại nhưng phân tán ở repository, server hoặc máy cá nhân; nhiều nguồn dùng format, thuật ngữ và metadata khác nhau.

Một gigafactory là ví dụ rõ: dữ liệu nhà cung cấp nói về nguyên liệu; cảm biến dây chuyền nói về nhiệt độ, tốc độ phủ, độ dày; cell formation nói về chu kỳ đầu; kiểm tra chất lượng nói về tiêu chí đạt; R&D nói về cơ chế vật liệu. Tất cả có thể cùng liên quan đến một cell nhưng không cùng mức phân giải hay cùng ý nghĩa. Để ghép chúng, cần biết mẫu nào, công đoạn nào, thời gian nào, phép đo nào và thông số nào. Chỉ có số `25` hoặc chuỗi `capacity` không đủ.

Ví dụ trung tâm là từ **battery**. Nhà sản xuất cell có thể dùng nó để chỉ cell; hãng xe có thể chỉ cả pack; một nhóm dùng *accumulator*; một nhóm dùng từ ngôn ngữ khác. Ngoài lĩnh vực này, *battery* còn có nghĩa khác. Con người thường suy ra nghĩa từ văn cảnh; máy cần định danh và mô tả rõ. Vấn đề có hai chiều: nhiều nhãn có thể cùng một nghĩa, nhưng một nhãn có thể nhiều nghĩa. Bởi vậy, ép mọi dataset dùng cùng chuỗi chữ không giải quyết đầy đủ.

Tác giả đặt vấn đề trong FAIR: Findable, Accessible, Interoperable, Reusable. FAIR được mô tả là **nguyên tắc hướng dẫn**, không phải một chuẩn kỹ thuật đã tự quy định mọi cấu trúc triển khai. Ontology hỗ trợ nhất là từ vựng có thể máy đọc, liên kết metadata và các chuẩn theo miền. Tuy nhiên, dữ liệu có ontology vẫn có thể không tìm được nếu thiếu index, không truy cập được nếu thiếu cơ chế quyền, hoặc khó tái sử dụng nếu thiếu license và provenance. Trong bài giảng, nên hiểu ontology là một thành phần hỗ trợ FAIR, không phải chứng chỉ hoàn thành FAIR.

Tác giả nhắc các checklist, benchmark, guideline và từ điển điện hóa. *Electrochemical Dictionary* có hơn **3000 thuật ngữ**; số lượng lớn đó không đồng nghĩa đã có formal semantics để máy suy luận. Gene Ontology là tiền lệ cộng đồng: hơn **20 năm** phát triển theo thời điểm bài viết, cung cấp tri thức tính toán về chức năng gene. So sánh này nhằm cho thấy mô hình tổ chức và giá trị của cộng đồng, không phải bằng chứng rằng BattINFO đã đạt độ trưởng thành tương đương GO.

#### Figure 1 — Ontology, các thành phần và ứng dụng

![BattINFO Figure 1: ontology, aspects and applications](assets/BattINFO_Fig_01.png)

**Vị trí: trang bài 3, PDF 5.** Đọc hình từ dưới lên. Phần nền có *Knowledge* và *Code*: tri thức được hình thức hóa để phần mềm xử lý. Tầng giữa có *Annotations* và *Logical Concept Hierarchy*: lời giải thích giúp người đọc; quan hệ và phân loại tạo cấu trúc logic. Tầng trên có *Consistent vocabulary*, *Software design*, *Data interoperability*, *Automation*: những hướng ứng dụng của cấu trúc đó.

Ví dụ điện cực ở giữa hình giúp thấy khác nhau giữa `isA`, `hasPart` và `hasContactWith`: một thành phần điện hóa có thể là một loại thành phần; điện cực có thành phần; vật liệu hoạt tính tiếp xúc với điện giải. Không thể thay tất cả các mũi tên bằng “liên quan đến”. Mỗi kiểu quan hệ trả lời một câu hỏi khác nhau và cho phép suy luận khác nhau.

Hình là **sơ đồ khái niệm**, không có trục số, sample size, sai số hay phép so sánh. Nó cho thấy các ứng dụng được kỳ vọng, không đo hiệu quả của chúng. Nếu người học kết luận “Figure 1 chứng minh ontology tăng tốc sản xuất”, họ đã đọc biểu tượng robot như một kết quả thực nghiệm. Kết luận đúng là tác giả trình bày một đường liên hệ từ mô hình tri thức đến các khả năng ứng dụng.

**Bài tập dừng:** Nếu chỉ thêm một cột `ontology_term` chứa chữ “Battery” vào CSV, đã có ontology-driven interoperability chưa? **Đáp án:** chưa; cần định danh rõ, nghĩa của thuật ngữ, mapping tới trường dữ liệu, loại đối tượng, units, bối cảnh và phần mềm sử dụng được các mô tả ấy.

### 2.2. Section 2 — The Semantic Web of Data

**Nguồn: trang bài 3–4, PDF 5–6.** Web of Documents giúp người đọc liên kết tài liệu. Semantic Web hướng tới Web of Data, trong đó dữ liệu và metadata được diễn đạt để máy có thể xử lý quan hệ. “Semantic” ở đây nói đến nghĩa trong một mô hình biểu diễn, không có nghĩa phần mềm tự sở hữu hiểu biết điện hóa như nhà nghiên cứu.

RDF biểu diễn bằng triple **subject–predicate–object**. Subject là điều được nói tới; predicate là quan hệ; object là đích của quan hệ hoặc giá trị. Mũi tên có hướng: `LithiumIonBattery isA Battery` không thể đảo thành `Battery isA LithiumIonBattery`. Bài minh họa trực quan bằng “Li-ion battery là battery”. Khi triển khai phải tách **quan hệ giữa hai class** (`rdfs:subClassOf`) với **instance thuộc một class** (`rdf:type`). `ex:cell17 rdf:type BatteryCell` nói một cell cụ thể thuộc lớp; `LithiumIonBattery rdfs:subClassOf Battery` nói mọi instance của lớp con thuộc lớp cha.

Một triple RDF cũng có thể có literal làm object; vì vậy câu mô tả hai đầu đều là “resource” trong review là cách giới thiệu giản lược. Ví dụ `ex:result17 ex:numericValue "2.0"^^xsd:decimal` khác với `ex:result17 ex:hasUnit ex:AmpereHour`: triple đầu có giá trị, triple sau có đối tượng được định danh. IRI định danh tài nguyên; label giúp người đọc; URL chủ yếu chỉ địa chỉ truy cập. Việc có IRI không tự bảo đảm trang đích tồn tại mãi, và hai IRI khác nhau không tự bảo đảm chúng là hai vật khác nhau. Cơ sở này phù hợp với [RDF 1.1 Concepts của W3C](https://www.w3.org/TR/rdf11-concepts/).

Linked Data kết hợp dữ liệu về đối tượng cụ thể với metadata mô tả loại đối tượng, loại quan hệ và thuộc tính. Ontology cung cấp phần từ vựng cùng ý nghĩa và ràng buộc logic; dataset chứa các assertion cụ thể. Do đó, không nên gọi mọi graph chứa số đo là “ontology”: một knowledge graph có thể sử dụng ontology, trong khi ontology không nhất thiết chứa toàn bộ dữ liệu đo.

**Ví dụ giảng dạy:** hai lab có cột `Q` và `capacity`. Nếu cả hai được mapping vào cùng khái niệm electric-charge-based capacity, ta mới giải quyết một phần. Lab A dùng Ah, lab B dùng mAh; A đo ở 25 °C sau formation, B đo ở −10 °C sau 300 chu kỳ. Sau đổi đơn vị, kết quả vẫn không thể coi là cùng điều kiện. Semantic interoperability phải giữ được các khác biệt có ý nghĩa, không xóa chúng để làm bảng đẹp hơn.

### 2.3. Section 3 — Applied Ontology

**Nguồn: trang bài 4–8, PDF 6–10.** Review đặt ontology ở giao điểm triết học, logic và khoa học máy tính. Ontology ứng dụng không chỉ đặt tên thông tin mà mô tả những loại vật, quá trình và quan hệ trong miền quan tâm. Tác giả minh họa bằng *ion transport number* và *transference number*: một khái niệm có thể được gắn nhiều tên. Dùng một định danh cùng annotation về định nghĩa và nguồn sẽ giúp mapping từ vựng. Tuy nhiên, việc kết luận hai trường là đồng nghĩa phải dựa trên định nghĩa và quy ước, không chỉ giống chữ.

Review giới thiệu Description Logic và OWL. Lợi ích quan trọng của một ngôn ngữ logic được giới hạn thích hợp là có thể quyết định bài toán suy luận; nhưng “decidable” không có nghĩa reasoner sẽ nhanh trên mọi ontology và mọi dataset. Thời gian và bộ nhớ vẫn có thể trở thành giới hạn. OWL 2 xuất hiện năm **2009** theo bài; Protégé hỗ trợ biên tập và reasoner; Owlready2 nối OWL với Python và dùng HermiT/Pellet; EMMO-Python là công cụ dành cho phát triển và kiểm tra ontology theo EMMO, bài cũng nhắc FaCT++.

#### 2.3.1. Section 3.1 — Ontological Concepts

Ví dụ phân loại `GraphiteLCOBattery → LithiumIonBattery → Battery` cho thấy taxonomy. Điểm cần hiểu là subclass không phải bộ phận: một lithium-ion battery **là một loại** battery, còn một electrode **là bộ phận** trong electrochemical cell. Nhầm hai quan hệ sẽ tạo ontology sai ở mức nền tảng.

#### Table 1 — Các phần tử cơ bản của ontology

![BattINFO Table 1: primitive ontological elements](assets/BattINFO_Table_01.png)

**Vị trí: trang bài 5, PDF 7.** Bảng có sáu hàng, nên đọc từng hàng như sáu vai trò phối hợp:

| Phần tử trong bảng | Ý nghĩa diễn giải | Ví dụ giảng dạy | Sai lầm cần tránh |
|---|---|---|---|
| Individuals | Đối tượng cụ thể được nói tới | Cell17; phép đo M17; dataset phiên bản 2 | Lấy tên một hãng máy làm một máy cụ thể |
| Classes | Tập/cấu trúc phân loại các instance | BatteryCell; BatteryCycler | Đồng nhất class BatteryCell với một cell duy nhất |
| Relations | Quan hệ giữa các thực thể | cell17 có bộ phận electrode17 | Dùng một quan hệ chung cho cả subclass và part |
| Restrictions | Điều kiện về đối tượng liên kết, lượng tồn tại hoặc số lượng | Cell cần có một electrode liên quan theo mô hình | Hiểu `some` là ô dữ liệu bắt buộc phải có |
| Annotations | Nhãn, nguồn và giải thích cho người đọc | “Điện cực dương”, link IEC | Nghĩ label tự trở thành ràng buộc suy luận |
| Axioms | Mệnh đề logic biểu diễn tri thức | LithiumIonBattery là subclass của Battery | Cho rằng một comment dài đã thay cho axiom |

Điểm mạnh của bảng là buộc người mới học phân biệt **nội dung phục vụ người** với **nội dung có formal semantics**. `skos:altLabel "Batterie"@de` giúp giao diện và tìm kiếm nhưng không tự tạo một quan hệ `owl:equivalentClass` giữa bất kỳ hai class nào. Một axiom cũng không đồng nghĩa một bằng chứng thực nghiệm: nó là điều mô hình khẳng định, có thể cần được chuyên gia kiểm tra.

#### Hộp logic: đọc ví dụ suy luận của bài với điều kiện đi kèm

Trang bài 4 cho ví dụ `BatteryCell hasPart some ElectrochemicalCell` và `ElectrochemicalCell hasPart min 2 Electrodes`, rồi nói có thể suy ra BatteryCell có ít nhất hai electrode. Trực giác cấu tạo đó hợp lý, nhưng **hai biểu thức một mình không bảo đảm kết luận phẳng** nếu chưa biết đặc tính `hasPart`. Để đi từ bộ phận của bộ phận tới bộ phận của vật ban đầu cần tính bắc cầu hoặc một cơ chế quan hệ tương ứng. Với `hasDirectPart` không bắc cầu, kết luận không tự theo sau.

Còn một giới hạn kỹ thuật: trong OWL 2 DL, cardinality restriction áp dụng lên object property thuộc loại *simple*; một property bắc cầu không đáp ứng điều kiện ấy. Vì vậy, không nên chép thẳng ví dụ giản lược thành “hasPart bắc cầu + min 2 trên chính hasPart” rồi khẳng định đã có một ontology OWL 2 DL hợp lệ. Khi triển khai, cần tách quan hệ cấu tạo trực tiếp dùng để đếm khỏi quan hệ bao hàm bộ phận rộng hơn, hoặc chọn biểu diễn đáp ứng đúng profile và reasoner. Đây là **nhận xét kỹ thuật về cách hiện thực**, không phải cáo buộc đã chạy và thấy lỗi trong release lịch sử của BattINFO. Nền ngữ nghĩa được giải thích trong [OWL 2 Primer, phần cardinality, property characteristics và OWL 2 DL](https://www.w3.org/TR/owl2-primer/).

Ba câu hỏi thực hành thường bị bỏ qua: thông tin không có trong graph là **chưa biết** hay **sai**; các tên khác nhau đã được khẳng định là các vật khác nhau chưa; axiom có mô tả tri thức hay đang được dùng nhầm làm kiểm tra điền đủ biểu mẫu? OWL sử dụng open-world reasoning: thiếu một electrode được khai báo không tự chứng minh cell không có electrode. Muốn kiểm tra dataset bắt buộc khai báo hai electrode khác nhau, cần thiết kế quy tắc validation dữ liệu riêng. Bài review không trình bày một bộ validation hoàn chỉnh cho việc này.

#### Figure 2 — Cây nho của bốn tầng ontology

![BattINFO Figure 2: ontology hierarchy](assets/BattINFO_Fig_02.png)

**Vị trí: trang bài 5, PDF 7.** Trên cùng là *Top* với ví dụ *Units*; tầng *Middle* có *Measurement*; tầng *Domain* có *BatteryCycling*; tầng *Application* có *CyclerX*. Càng xuống dưới, nội dung càng gắn với một miền hoặc một tình huống cụ thể. Hình cây nho cho thấy nhiều nhánh cùng chia sẻ phần nền, thay vì mỗi nhóm định nghĩa lại đơn vị và phép đo.

Không nên đọc đây là cây inheritance duy nhất: hình mô tả **tổ chức các ontology/module**. Một application ontology có thể dùng nhiều domain ontology; các phụ thuộc có thể thành graph. Cũng cần phân biệt class BatteryCycler dùng cho mọi nơi với instance CyclerX trong một lab. Tác giả nói domain ontology thường định nghĩa class và ít chứa individuals; application level chứa cả khái niệm chuyên biệt và individuals.

Câu hỏi nghiên cứu rút ra: thông tin nào đủ phổ quát để đặt ở tầng chung, thông tin nào chỉ đúng với phòng thí nghiệm của mình? Đặt serial number của cycler vào ontology miền sẽ làm mọi người phải nhập một nội dung không có giá trị chung. Ngược lại, mỗi lab tự định nghĩa “ampere” sẽ làm mất liên thông. Review cũng nhắc survey **37 top-level ontologies** năm 2020; lựa chọn EMMO là một lựa chọn nền tảng có commitments, không chứng minh chỉ có một top-level ontology khả dụng.

#### 2.3.2. Section 3.2 — Elementary Multiperspective Material Ontology

EMMO được bài mô tả là framework top- và mid-level cho khoa học ứng dụng, dựa vào vật lý, phân giải đa tỉ lệ và quá trình diễn biến theo thời gian. “Multiperspective” nghĩa một thế giới có thể được phân loại theo những cách nhìn phục vụ những câu hỏi khác nhau; không có nghĩa tạo bốn bộ dữ liệu mâu thuẫn tùy ý.

| Perspective trong bài | Câu hỏi chủ đạo | Ví dụ pin dùng để học |
|---|---|---|
| Reductionistic | Những thành phần trực tiếp và mức phân giải nào tạo vật này? | Pack → module/cell; cell → thành phần điện hóa |
| Physicalistic | Đây là loại vật theo mô tả vật lý nào? | Ion, molecule, material, continuum |
| Perceptual | Mẫu hình, dấu hiệu, ký hiệu được nhận biết ra sao? | Ký hiệu V, chữ “capacity”, phương trình ghi trên tài liệu |
| Holistic | Quá trình diễn ra và các participant đóng vai trò gì? | Phép đo, observer, sample, kết quả; electrode trong một quá trình điện hóa |

Reductionistic dùng **direct parthood không bắc cầu**. Ví dụ của bài: nhạc công là phần của dàn nhạc, cánh tay là phần của nhạc công, nhưng gọi cánh tay là một thành viên trực tiếp của dàn nhạc sẽ làm sai mức phân giải. Trong pin, vật liệu hoạt tính nằm trong electrode và electrode nằm trong cell; khi đếm bộ phận trực tiếp của cell không nên đếm luôn mọi atom. Tính không bắc cầu giúp giữ mức tổ chức, còn quan hệ parthood rộng hơn có thể phục vụ một truy vấn khác.

Holistic dẫn tới **semiosis**, quá trình gán dấu hiệu cho đối tượng thông qua một interpreter. Bài dùng nhà nghiên cứu nhìn con mèo rồi nói “Cat!” để giải thích; object là con mèo, sign là tiếng/biểu thức, interpretant là biểu diễn trong quá trình diễn giải. Khi học phép đo, có thể hình dung sample là đối tượng, thiết bị và quy trình giúp tạo dấu hiệu định lượng, kết quả số là biểu diễn về một thuộc tính. Phải giữ vật thật, phép đo và giá trị số tách nhau: `3.7 V` không phải cell, và file CSV không phải bản thân điện thế vật lý.

#### Figure 3 — Ba “thế giới”: vật thật, phép đo, mô hình

![BattINFO Figure 3: physical, characterization and modelling worlds](assets/BattINFO_Fig_03.png)

**Vị trí: trang bài 7, PDF 9.** Hình có ba vùng màu. *Physical World* chứa Material Entity, Physical Property, Physical Quantity. *Material Characterization World* chứa Measurement Process và Measurement Data. *Modelling World* chứa Model, Material Relation, Physics Equation và Physical Variable.

Đọc các mũi tên theo hướng subject tới object: Material Entity **hasProperty** Physical Property; Physical Quantity được đặt trong cấu trúc property; Measurement Process có participant liên quan và dữ liệu đo; Measurement Data **isMeasureOf** Physical Quantity; Physical Variable **isEstimateFor** Physical Quantity và **isValidatedBy** Measurement Data. Model có phần là material relation và physics equation; phương trình chứa biến vật lý.

Ý tưởng cốt lõi: vật thật có thuộc tính; đo tạo bằng chứng số; mô hình dùng biến để ước lượng đại lượng. Nhờ cùng nói về một đại lượng có định danh, hai workflow có thể nối nhau. Tuy nhiên, cạnh `isValidatedBy` trong một sơ đồ không tự chứng minh mô hình đúng. Để validation thực tế, phải biết dataset nào, phạm vi nhiệt độ/SOC nào, metric nào, sai số nào và tiêu chí chấp nhận. Hình mô tả cấu trúc mà một hoạt động validation có thể dùng.

**Ví dụ:** một mô hình dự đoán điện thế 3.70 V, thiết bị đo 3.68 V. Graph có thể nối dự đoán và phép đo với cùng cell và thời điểm, nhưng đánh giá độ phù hợp cần xét uncertainty, độ trễ, dòng điện và protocol. Nếu hai số khác thời điểm, phép so sánh đã không có cùng miền áp dụng. Đây là ứng dụng suy luận của bài giảng, không phải kết quả mô hình trong review.

#### 2.3.3. Section 3.3 — Domain ontologies and resources

Tác giả giải thích vì sao không nên tự viết lại toàn bộ tri thức cho một dự án pin: cần điện hóa, thermodynamics, mô hình, thiết bị, quy trình sản xuất, logistics và recycling. Một ecosystem có module tái sử dụng được là điều kiện để tránh scope creep. Ontology miền phải đủ cụ thể để mô tả vấn đề nhưng đủ tổng quát để nhiều application dùng được; phát triển phải hợp tác với chuyên gia và cân nhắc tiêu chuẩn đang có.

RoMM (*Review of Materials Models*), khi đó ở lần xuất bản thứ **sáu**, tạo từ vựng chung cho mô hình. MODA (*Model Data*) tạo metadata bằng bảng văn bản và sơ đồ để người dùng mô tả mô hình, computational details và coupling. Điểm phê bình của review: nhãn thuần văn bản và mũi tên coupling chưa rõ nghĩa không tự tạo linked RDF resources; có thể làm mơ hồ reproducibility. OSMO hình thức hóa MODA để giải quyết phần máy đọc và semantics. CHADA (*Characterization Data*) đóng vai tương tự cho characterization, cũng cần mô tả ngữ nghĩa tốt hơn nếu muốn linked data.

#### Table 2 — Hệ sinh thái ontology dựa trên EMMO

![BattINFO Table 2: EMMO domain and application ontologies](assets/BattINFO_Table_02.png)

**Vị trí: trang bài 8, PDF 10.** Bảng có **18 dòng liệt kê**, nhưng “Mechanical testing” và “Mechanical testing domain ontology” có mô tả lặp tương tự; không nên lấy 18 dòng làm bằng chứng chắc chắn của 18 dự án độc lập. Bảng là inventory tại thời điểm review, không phải leaderboard về độ trưởng thành.

| Dòng/nhóm trong bảng | Vai trò và cách dùng khi nghĩ về một dự án pin |
|---|---|
| Atomistic and electronic modelling | Mô tả mô hình ở thang atom/electron; liên quan nguồn tham số từ mô phỏng |
| BattINFO | Cell, vật liệu và interface; nền cho các thuật ngữ điện hóa |
| BVCO | Chuỗi giá trị: nguyên liệu, sản xuất, tái chế |
| Crystallography | Cấu trúc tinh thể và ngôn ngữ dựa trên CIF |
| Data model ontology | Data model đơn giản để liên thông dữ liệu của application |
| Mechanical testing; Mechanical testing domain ontology | Miền thử cơ học; bảng có hai mục tương tự |
| General Process Ontology (GPO) | Input/output là vật chất, năng lượng, thông tin; tool là device hoặc algorithm |
| Mappings domain ontology | Mapping giữa domain và các khái niệm ontology |
| MACRO | Tài nguyên dữ liệu, hardware và hạ tầng tính toán |
| MMTO | Hình thức hóa EMMC Translation Case Template, nối nhu cầu với modelling |
| Microstructure | Miền vi cấu trúc phục vụ luyện kim/vật liệu |
| OSMO | Hình thức hóa MODA cho workflow modelling/simulation/optimization |
| OTRAS | Chủ đề đào tạo, learning outcomes và năng lực chuyên gia |
| VICO | Metadata trao đổi message và participant trên VIMMP |
| VISO | Software, features và license |
| VIVO | Lỗi model/solver/processor, tài nguyên và benchmark |
| VOV | Đại lượng, biến trong model và solver |

Bài học quan trọng là chọn module theo **competency question**, không theo số lượng namespace nhập vào. Muốn hỏi “kết quả này do solver/version nào tạo?” cần vocabulary về software và provenance; muốn hỏi “dung lượng đo dưới protocol nào?” cần measurement; muốn hỏi “CO₂ phát sinh từ công đoạn nào?” cần process/value chain. Việc hai ontology cùng dựa trên EMMO chưa tự bảo đảm mọi mapping của chúng đã nhất quán, toàn phần và chạy được.

### 2.4. Section 4 — Battery Domain Ontologies

**Nguồn: trang bài 8–17, PDF 10–19.** Review chỉ ra khoảng trống điện hóa: có ontology nhắc “battery” nhưng không bao trùm bản thân domain; vẫn cần một lớp điện hóa vững chắc dựa trên IUPAC, IEC và textbook. Bài nhắc ECS có từ điển/encyclopaedia hơn **1000 thuật ngữ**; Deepak và cộng sự năm 2019 có proof-of-concept **18 thuật ngữ** cho cell và reaction. Quy mô nhỏ này được dùng để giải thích nhu cầu mở rộng, không phải để kết luận chất lượng chỉ dựa trên đếm term.

Landscape tiêu chuẩn gồm IEC 60050 cho thuật ngữ, IEC 60086 cho primary batteries và các yêu cầu về kích thước, nomenclature, terminals, marking, test, performance, safety, môi trường; ANSI cho Mỹ; IEEE glossary về stationary battery. Tác giả nhắc ontology ProZell cho life-cycle engineering có BatteryDataObject nối Battery, LifeCycleStage, origin, AnalysisMethod, TargetInfluence; theo bài, mô tả đã công khai nhưng ontology khi đó chưa openly available. Không được chuyển câu này thành đánh giá hiện trạng năm 2026.

Hai hoạt động trọng tâm là **BattINFO** và **BVCO**. BattINFO tập trung cell và xuống dưới: component, material, interface, electrochemical process, model, characterization. BVCO tập trung process chain, manufacturing và recycling. Cả hai dùng EMMO; sự phân vai là bổ sung nhau, không phải một ontology thay thế hoàn toàn ontology kia.

#### 2.4.1. Section 4.1 — Battery Interface Ontology

BattINFO được BIG-MAP phát triển để có mô tả **chemistry-neutral**, phục vụ interoperable data và AI workflow cho khám phá vật liệu, thiết kế cell. *Chemistry-neutral* không có nghĩa bỏ thông tin chemistry; nghĩa là class chung không mặc định tất cả pin đều là một loại lithium-ion composite. Các subclass sẽ thêm cấu tạo và chemistry cụ thể khi cần.

Theo review: bắt đầu tháng **9-2020**; phiên bản đầu công khai tháng **2-2021**; stable release đầu **được dự kiến** vào tháng **2-2022**; repository công khai và license CC-BY-4.0. Bài giảng giữ đúng động từ “dự kiến”, không coi lịch trình này là bằng chứng release đã diễn ra. Một mô tả ontology tối thiểu cần elucidation, properties và relations, dựa trên chuẩn và kiến thức chuyên môn.

#### Figure 4 — Annotation của Battery trong Protégé

![BattINFO Figure 4: Battery annotations in Protégé](assets/BattINFO_Fig_04.png)

**Vị trí: trang bài 10, PDF 12.** Đây là screenshot, không phải class hierarchy hay output reasoner. `skos:prefLabel` có “Battery” với tag ngôn ngữ `en`; `skos:altLabel` có “ElectricBattery” và “Batterie” (`de`). Các mục dbpediaEntry, IECEntry, wikipediaEntry trỏ nguồn tham khảo. Elucidation diễn giải battery theo IEC 60050-482: một hay nhiều cell, kèm các thiết bị cần cho sử dụng như case, terminal, marking, protective device.

Đọc hình theo ba câu hỏi: **tên hiển thị là gì**, **nghĩa được giải thích bằng nguồn nào**, **máy có axiom nào để suy luận**? Hình trả lời hai câu đầu tốt; không nên suy ra câu thứ ba từ cửa sổ annotation. Một link Wikipedia hữu ích cho người đọc nhưng không có địa vị logic giống một restriction. Tag ngôn ngữ giúp quản lý tên; không có nghĩa hệ thống tự dịch tất cả metadata.

#### 2.4.2. Section 4.1.1 — Electrode: định nghĩa đủ rộng nhưng không mơ hồ

**Nguồn: trang bài 10–11, PDF 12–13.** Đây là một phần quan trọng nhất về phương pháp xây ontology. Bốn nguồn định nghĩa electrode theo bốn điểm nhìn: IUPAC nhấn mạnh electron conductor nối mạch ngoài; IEC nhấn mạnh conductive part tiếp xúc một medium và trao đổi charge carrier/tạo electric field; *Electrochemical Systems* nhấn mạnh electron là species chuyển động; *Handbook of Batteries* nhấn mạnh site/area/location diễn ra electrochemical process.

Tác giả chọn IEC vì nó mô tả vật trong quan hệ với medium khác và interface cần cho chức năng. BattINFO làm rõ *conductive* là **electronically conductive**. Các định nghĩa khác được giữ làm comment để người đọc có văn cảnh. Một phần điện cực phải hỗ trợ dẫn electron và tương tác điện hóa với medium cạnh nó; material tham gia ở interface được gọi là active electrochemical material.

Chemistry-neutral thể hiện qua phản ví dụ **zinc foil**. Nếu định nghĩa mọi electrode bắt buộc có current collector + active material + binder + additive thì điện cực zinc foil đơn giản sẽ bị loại sai. Mô hình đúng hơn là lớp electrode tổng quát, rồi subclass composite electrode có thêm cấu tạo phù hợp. Đây là nguyên tắc *tránh overconstraint*: lấy mô hình quen thuộc ở lab mình làm luật toàn domain là một nguồn sai ontology.

#### Table 3 — Mười hai định nghĩa, ba thuật ngữ, bốn nguồn

![BattINFO Table 3: authoritative electrochemical definitions](assets/BattINFO_Table_03.png)

**Vị trí: trang bài 10, PDF 12.** Bảng gồm 3 thuật ngữ × 4 nguồn. Nó không đưa bốn số đo để tính trung bình; nó đặt cạnh nhau **những khác biệt ontological commitments**.

| Thuật ngữ | IUPAC | IEC | Electrochemical Systems | Handbook of Batteries | Quyết định/phân tích của bài |
|---|---|---|---|---|---|
| Electrode | Electron conductor trong cell, nối external circuit | Conductive part tiếp xúc medium và có chức năng trao đổi hạt tải/tạo trường | Material có electron là mobile species | Vị trí diễn ra quá trình điện hóa | Chọn IEC, làm rõ dẫn electron; giữ nguồn khác làm context |
| Electrolyte | Medium dẫn điện nhờ ion chuyển động | Chất lỏng/rắn chứa mobile ions làm nó dẫn điện | Ion là mobile species, electron bị chặn | Medium vận chuyển ion giữa hai electrode | Chọn mô tả nhấn mạnh dẫn ion và chặn electron |
| Electrochemical cell | Ít nhất hai electron conductor tiếp xúc ionic conductor | Hệ composite chuyển điện năng↔năng lượng phản ứng | Hai electrode được ngăn bởi electrolyte dẫn ion/chặn electron | Đơn vị tạo điện trực tiếp từ hóa năng với các part và enclosure | Kết hợp tính bao quát số electrode với yêu cầu separation/ionic connection |

Điểm tinh tế: “ít nhất hai” của IUPAC bao quát cell ba điện cực, trong khi đọc chặt “hai” có thể vô tình loại reference electrode. IEC cho cell nhìn theo **chuyển đổi năng lượng**; một cấu trúc chỉ có hai vật dẫn chưa chắc mô tả đủ chức năng. Handbook đưa một danh sách assembly hợp với ứng dụng battery nhưng không tự phù hợp mọi electrochemical cell nghiên cứu. Ontology cần chọn và giải thích, không hợp nhất mọi câu bằng cách nối chúng thành một định nghĩa rất dài.

#### Figure 5 — Kiến trúc battery, cell, electrode và ion bridge

![BattINFO Figure 5: core battery concepts](assets/BattINFO_Fig_05.png)

**Vị trí: trang bài 11, PDF 13.** Legend có ba quan hệ: `isA` màu sáng, `hasPart` đỏ, `hasContactWith` xanh. BatteryPack và BatteryCell đều `isA Battery`; pack `hasPart` cell; cell `hasPart` electrochemical cell. ElectrochemicalCell có positive electrode, negative electrode và ion bridge; hai loại electrode đều `isA Electrode`. Electrode có ActiveElectrochemicalMaterial; material đó `hasContactWith Electrolyte`; IonBridge có Electrolyte; Electrolyte có ChargeCarrierIon.

Đường đọc đầu tiên là **type chain**: PositiveElectrode → Electrode. Đường thứ hai là **composition chain**: BatteryPack → BatteryCell → ElectrochemicalCell. Đường thứ ba là **interface**: ActiveElectrochemicalMaterial → Electrolyte. Hình làm rõ interface không phải phụ kiện bổ sung: nó là quan hệ gắn cấu tạo với hoạt động điện hóa.

Hình không viết đầy đủ cardinality, existential/universal restriction và axioms cho từng cạnh; không nên suy ra “đúng một positive electrode, đúng một negative electrode” chỉ từ việc mỗi class được vẽ một ô. Một ô là khái niệm trong sơ đồ, không phải đếm số part của một thiết bị cụ thể.

**Lỗi trong nguồn cần sửa khi học:** trang bài 11 viết *oxidation (cathode)* và *reduction (anode)*; hai nhãn trong ngoặc bị đảo so với định nghĩa chuẩn. Quy tắc đúng là **anode: oxidation; cathode: reduction**, như [IUPAC anode](https://old.goldbook.iupac.org/html/A/A00370.html) và [IUPAC cathode](https://goldbook.iupac.org/terms/view/C00905/PDF). Ngay đoạn tiếp theo của bài nói positive electrode là cathode khi discharge và anode khi charge, phù hợp quy tắc đúng. Đây là lỗi câu chữ trong bài đã được đối chiếu, không phải OCR: nó nhìn thấy trên trang PDF.

Vì role thay đổi khi đổi hướng vận hành, BattINFO chọn positive/negative electrode theo thế điện ở open circuit thay vì cố gắn mãi anode/cathode vào vật. Khi discharge: electrode dương thường đóng cathode role; electrode âm đóng anode role. Khi charge: các role đảo. Ghi role phải kèm quá trình hay chế độ vận hành; chỉ lưu `electrode17 isCathode` mà không nêu bối cảnh dễ gây nhầm.

#### 2.4.3. Section 4.1.2 — Electrolyte: ion dẫn điện và electron bị cản

**Nguồn: trang bài 11–12, PDF 13–14.** Electrolyte cần cho đường ion khép kín và việc buộc electron đi mạch ngoài. Bài bao quát electrolytic solution aqueous/organic, gel dẫn ion, polymer membrane và ceramic solid-state. Điểm chung là ionic conduction và electronic insulation; chi tiết composition là bước tiếp theo.

Tác giả dùng ChargeCarrierIon cho ion mobile tải điện, CounterIon cho ion mang điện trái dấu; tổng điện tích dương và âm, mobile hoặc immobile, cân bằng cho electroneutrality của electrolyte toàn thể. Ví dụ Li-ion trong bài dùng Li⁺ và thường PF₆⁻. Không được biến ví dụ thành luật “mọi electrolyte Li-ion phải dùng PF₆⁻”, hoặc “mọi counter ion đều mobile”. Cũng nên phân biệt electroneutrality ở mức bulk với phân bố điện tích cục bộ tại double layer: sơ đồ tổng quát không phải mô hình phân giải mọi interface.

#### Figure 6 — Phân loại và composition của electrolyte

![BattINFO Figure 6: electrolyte relations](assets/BattINFO_Fig_06.png)

**Vị trí: trang bài 12, PDF 14.** ChargeCarrierIon `isA IonicSpecies`; Electrolyte `hasPart` ChargeCarrierIon và IonicSpecies. LiquidElectrolyte và SolidElectrolyte là các loại Electrolyte. IonicLiquid và ElectrolyteSolution thuộc LiquidElectrolyte. ElectrolyteSolution có Solute và Solvent; AqueousElectrolyte và OrganicElectrolyte nằm dưới ElectrolyteSolution trong sơ đồ.

Hình phối hợp hai chiều: taxonomy theo trạng thái hoặc dạng material, và composition theo constituents. `ElectrolyteSolution hasPart Solvent` không có nghĩa solvent là subclass của solution. IonicLiquid xuất hiện cùng mức dưới LiquidElectrolyte nên không nên bắt mọi liquid electrolyte có một solvent tách biệt theo dạng salt-in-solvent. Sơ đồ không vẽ counter ion thành một ô riêng; vai trò và electroneutrality phải đọc trong văn bản đi kèm.

**Phản ví dụ:** electrolyte rắn có thể cần ionic species nhưng không phù hợp một schema bắt buộc trường `solventName`. Nếu application dùng schema ấy cho mọi Electrolyte, lỗi đến từ application overconstraint chứ không từ định nghĩa chung. Figure 6 giúp người học phát hiện đúng nguồn lỗi.

#### 2.4.4. Section 4.1.3 — Electrochemical Cell và IonBridge

**Nguồn: trang bài 12, PDF 14.** Cell không chỉ là hai electrode: cần ionic connection và physical separation để tránh short circuit nội bộ. Tác giả đưa ra thuật ngữ **IonBridge** cho domain nối ion giữa electrode/half-cell. Từ *separator* có thể chỉ một vùng giữa electrode hoặc một vật liệu cụ thể, ví dụ film polymer xốp được thấm electrolyte; đồng nhất hai nghĩa sẽ gây ambiguity. *Salt bridge* cũng vừa có nghĩa chức năng nối điện giải vừa có thể chỉ thiết bị cụ thể, và từ “salt” không bao quát mọi cơ chế vận chuyển ion.

IonBridge có hai nhiệm vụ trong mô hình: giữ hai half-cell cách nhau và cho charge carrier ion đi qua. Nó chứa electrolyte; có thể chứa thành phần electrochemically inert để ổn định cấu trúc hoặc làm separation. Separator trở thành một component trong một loại ion bridge, với IRI riêng. Sự tách tên giúp hỏi “vật liệu nào?” và “vùng chức năng nào?” mà không trộn chúng.

**Ví dụ giảng dạy:** film polypropylene khô trên bàn là fabricated separator material. Sau khi được lắp, thấm electrolyte và đặt giữa electrode, hệ tạo một đường ion có chức năng trong cell. Film và vùng chứa cả electrolyte không đồng nhất. Trong solid-state cell, một lớp dẫn ion rắn có thể đảm nhiệm separation mà không cần cùng kiểu film. Đây là lý do khái niệm chức năng rộng hơn vật liệu quen dùng.

#### 2.4.5. Section 4.1.4 — Battery: nhiều trục phân loại

**Nguồn: trang bài 13, PDF 15.** BatteryCell và BatteryPack được phân biệt trong cấu trúc Battery; cell chứa ElectrochemicalCell. Một vật có thể được mô tả theo nhiều trục: primary/secondary nói về khả năng recharge; Li-ion/Zn-air nói về chemistry; cylindrical/pouch nói về format. Không nên biến các trục này thành một chuỗi “cylindrical là subclass của secondary là subclass của Li-ion” tùy tiện. Cần quan hệ hoặc lớp kết hợp đúng nghĩa để không gộp format với chemistry.

Trong đoạn này bài dẫn cấu trúc BatteryPack/Cell “as shown in Figure 3”, nhưng sơ đồ cấu trúc tương ứng là **Figure 5**; Figure 3 là ba thế giới EMMO. Đây là một cross-reference cần đọc bằng nội dung thực tế, không chỉ số hình. Nếu người học không kiểm tra hình, có thể tưởng EMMO đã định nghĩa toàn bộ class battery ở hình tổng quan.

#### 2.4.6. Section 4.1.5 — Measurements, Properties, and Material Relations

**Nguồn: trang bài 13–15, PDF 15–17.** Bài giải thích capacity là property của battery, có thể biểu diễn bằng đại lượng electric charge, SI là A·s. Cell, property, quantity, measurement process, measurement result và unit là các tầng khác nhau. Một cycler tạo dữ liệu để mô tả capacity; cycler không phải quantity, file không phải property vật lý, và số 2.0 không có nghĩa nếu thiếu unit.

**Giải thích đơn vị:** 1 Ah = 3600 A·s = 3600 C; 2 Ah = 7200 C; 2000 mAh = 2 Ah. Không gọi Ah là năng lượng: Wh có dimension khác và liên quan tích phân điện thế theo điện tích. Với điện thế không đổi minh họa 3.7 V, 2 Ah tương ứng 7.4 Wh; đó là **ví dụ lý tưởng do bài giảng tạo**, không phải thông số một cell của bài. Nếu điện thế thay đổi khi discharge, phải dùng tích phân thích hợp, không nhân một số tùy ý rồi coi là năng lượng đo.

EMMO coi measurement là semiosis định lượng bằng so sánh property với standard reference. Trong bối cảnh bài, characterization ontology từ CHADA đang phát triển; BattINFO dự định phối hợp/import khi hoàn thành. Phần công việc trước mắt tập trung measuring instrument và quantity theo nhu cầu BIG-MAP. Điều này thể hiện roadmap, không phải bằng chứng rằng mọi loại instrument trong mọi synchrotron hay gigafactory đã được mô tả đầy đủ.

#### Figure 7 — Quan hệ trong quy trình đo

![BattINFO Figure 7: measurement relations](assets/BattINFO_Fig_07.png)

**Vị trí: trang bài 13, PDF 15.** Measurement `isA Observation`; Observation có participant là Observer và Property. Measurement có MeasurementResult và MeasuringSystem; MeasuringSystem có MeasuringInstrument. BatteryMeasuringInstrument là một loại MeasuringInstrument; Galvanostat, BatteryCycler, Potentiostat và MeasuringCell là các loại BatteryMeasuringInstrument trong sơ đồ. MeasuringCell cũng thuộc ElectrochemicalCell; OpenMeasuringCell và ClosedMeasuringCell thuộc MeasuringCell.

Điểm thú vị là một measuring cell vừa được nhìn như electrochemical cell vừa đóng vai trong thiết bị đo. Một ontology có thể hỗ trợ nhiều phân loại cùng lúc thay vì buộc mỗi vật vào một cây duy nhất. Nhưng không được đọc hasParticipant như hasOutput: một participant là thứ tham gia quá trình, không nhất thiết chỉ là thứ quá trình sinh ra.

Hình đặt nền cho provenance nhưng chưa vẽ đầy đủ protocol, thời gian, calibration, uncertainty hay file format. Để trả lời “2 Ah này được đo như thế nào?”, application vẫn phải khai báo cell cụ thể, instrument cụ thể, cutoff voltage, current profile, temperature, cycle index và nguồn result. Việc lớp BatteryCycler tồn tại không có nghĩa một phép đo bằng máy chưa hiệu chuẩn sẽ đúng.

#### Table 4 — Mười một quantity và physical dimension

![BattINFO Table 4: battery quantities](assets/BattINFO_Table_04.png)

**Vị trí: trang bài 14, PDF 16.** Đọc theo năm cột: class name; parent relation; nghĩa; dimension; source. Ký hiệu T là time, L length, M mass, I electric current, Θ thermodynamic temperature, N amount of substance, J luminous intensity. **J trong vector dimension này không phải joule**. Bảng vừa phân loại quantity vừa cho một phép kiểm tra dimension; hai quantity cùng dimension chưa chắc cùng nghĩa.

| Hàng | Diễn giải chi tiết và điều cần giữ |
|---|---|
| ChargeNumber | Số electron truyền trong reaction với một entity xác định; không thứ nguyên. Phải biết reaction/entity; không nhầm với số charge của cả cell |
| ChargeTransferCoefficient | Phần năng lượng điện thế tác động vào nhánh tốc độ reduction theo định nghĩa được chọn; không thứ nguyên. Phải giữ convention của phương trình |
| ElectrodePotential | Electric potential của electrode được báo như chênh lệch so với reference electrode. “0.2 V” chưa đủ nếu thiếu reference |
| ElectrodeSurfaceArea | Diện tích electrode–solution interface; dimension L². Phải phân biệt diện tích interface với diện tích hình học thay thế trong một approximation |
| EquilibriumElectrodePotential | Potential khi không có cell current và các local charge-transfer/chemical equilibria phù hợp đã thiết lập; là subclass OpenCircuitPotential trong bảng |
| ExchangeCurrent | Giá trị chung của anodic và cathodic partial current ở equilibrium; dimension I. Net current bằng 0 không có nghĩa exchange current bằng 0 |
| FaradaicCurrent | Current do electrooxidation/electroreduction của electroactive substance; không nên gộp mọi current đo vào đây |
| OpenCircuitPotential | Working-electrode potential so với reference khi không áp potential/current; open circuit chưa tự bảo đảm mọi chemical equilibrium đã đạt |
| Overpotential | Electrode potential trừ equilibrium electrode potential của reaction; không phải chỉ bất kỳ chênh áp hai đầu cell |
| SurfaceOverpotential | Potential liên quan reference cùng loại đặt gần surface ngay ngoài double layer, theo nguồn textbook; cần vị trí/quy ước reference |
| TransportNumber | Current do một ionic component mang chia tổng current; không thứ nguyên. Cần xác định component và hệ/quy ước |

Dimension của electric potential là T⁻³L²MI⁻¹, current là I, surface area là L²; ba quantity ChargeNumber, ChargeTransferCoefficient và TransportNumber không thứ nguyên vẫn có **semantics khác nhau**. “Không thứ nguyên” không có nghĩa là chỉ cần lưu một số không có type. Đặc biệt ChargeNumber và TransportNumber đều dimensionless nhưng thay thế cho nhau trong equation sẽ vô nghĩa.

Quan hệ `EquilibriumElectrodePotential isA OpenCircuitPotential` mang một ý nghĩa quan trọng: mọi equilibrium potential trong cách phân loại này đáp ứng trường hợp open circuit thích hợp, nhưng đo open circuit không tự chứng minh đã equilibrium. Nếu lấy mọi OCP vừa đo làm Eeq, mô hình overpotential có thể dùng sai input. Như vậy taxonomy có tác dụng giữ một giả định vật lý, không chỉ sắp xếp từ.

#### Figure 8 — Nernst, Butler–Volmer và cầu nối surface overpotential

![BattINFO Figure 8: Nernst and Butler–Volmer coupling](assets/BattINFO_Fig_08.png)

**Vị trí: trang bài 15, PDF 17; equations (1)–(2) ở trang bài 14.** Hình có hai nhóm equation cùng nối tới ThermodynamicTemperature, FaradayConstant, ChargeNumber và MolarGasConstant. NernstEquation nối tới StandardElectrodePotential, ReactionQuotient và EquilibriumElectrodePotential. ButlerVolmerEquation nối tới ChargeTransferCoefficient, SurfaceOverpotential, InstantaneousCurrent và ExchangeCurrent. `isA` thể hiện các loại potential/current; `hasSpatialDirectPart` thể hiện quantity xuất hiện trong cấu trúc biểu diễn phương trình.

Bài viết ba phương trình:

![Phương trình (1) theo Clark: bản typeset phục vụ bài giảng](assets/equation_01.png)

![Phương trình (2) theo Clark: bản typeset phục vụ bài giảng](assets/equation_02.png)

![Phương trình (3) theo Clark: bản typeset phục vụ bài giảng](assets/equation_03.png)

Ở đây Q là reaction quotient, **không phải electric charge capacity**; ký hiệu trùng nhau ở các ngữ cảnh không có nghĩa quantity giống nhau. R là molar gas constant; T thermodynamic temperature; n charge number; F Faraday constant; α charge-transfer coefficient; i₀ exchange current. Eelde và Eelyte trong công thức (3) là các potential phía electrode/electrolyte theo biểu thức bài dùng. Khi ghép dataset cần biết reference và convention; không lấy một full-cell voltage thay mọi potential trong phương trình.

Một material relation trong EMMO là phương trình biểu diễn physical assumption riêng cho material, cho dependent quantity theo những biến/quantity/data khác. Hình cho thấy **dependency** chứ không trình bày một solver. Eeq không hiện trực tiếp trong công thức Butler–Volmer (2), nhưng hiện trong ηsurf ở (3), và Eeq do Nernst (1) mô tả. Graph quan hệ làm điểm coupling ấy có thể truy vấn được.

**Ví dụ tính minh họa, không phải số liệu của paper:** chọn T = 298.15 K, n = 1, Q = 10. Với R≈8.314 J·mol⁻¹·K⁻¹ và F≈96485 C·mol⁻¹, RT/(nF)≈0.02569 V, nên Eeq−E°≈−0.0592 V. Nếu dùng sai 25 thay vì 298.15 cho T, equation vẫn nhận một số nhưng nghĩa vật lý sai. Nếu Q được hình thành từ các concentration không chuẩn hóa theo trạng thái chuẩn, cách lấy log cũng cần được làm rõ. Mục đích bài tập là nhìn thấy units và semantics tham gia kết quả.

Chọn thêm α = 0.5 và ηsurf = 0.010 V, ta có i/i₀ = 2sinh[nFη/(2RT)]≈0.392. Khi ηsurf = 0 thì net i = 0, còn i₀ vẫn có thể khác 0. Đây là phép kiểm tra hiểu ExchangeCurrent ở Table 4. Khi Eeq tăng trong lúc Eelde−Eelyte giữ nguyên, ηsurf giảm theo (3), từ đó i thay đổi theo (2). Một graph biết đường phụ thuộc không tự tính các số: muốn tự động tính còn cần expression, parameter, solver, assumptions và kiểm tra unit.

**Phản biện:** ontology hóa equation không tự chứng minh equation phù hợp mọi pin, mọi overpotential hoặc mọi giới hạn truyền khối. Butler–Volmer trong bài là mô hình phenomenological về electrode kinetics. Để dùng trong mô phỏng đầy đủ, cần phân biệt charge transfer với transport, hoạt độ/nồng độ, hình học và điều kiện áp dụng. Không có đường cong thực nghiệm hoặc fitting error trong Figure 8.

#### 2.4.7. Section 4.1.6 — BattINFO Outlook

**Nguồn: trang bài 15, PDF 17.** Snapshot **tháng 8-2021** có **271 term**, trong đó **205** ở nhánh electrochemistry, khoảng **30** term generic được tách nhánh với dự kiến có thể vào EMMO sau này. Các số này mô tả phân module, không phải score chất lượng. Không suy ra 271 term đủ cho mọi task; cũng không suy ra 205/271 là phần trăm coverage của điện hóa, vì denominator là ontology đang xây chứ không phải toàn bộ domain knowledge.

Review nhắc Protégé, repository công khai, public comment và Semantic MediaWiki đang phát triển. Living repository đặt ra yêu cầu version pinning: nếu bài giảng tái hiện snapshot, phải lưu version phù hợp; nếu áp dụng bản mới, phải xem mapping và definitions đã thay đổi chưa. Tài liệu review không cung cấp trong nội dung này một benchmark completeness hoặc một test suite chứng minh mức cải thiện interoperability.

#### 2.4.8. Section 4.2 — Battery Value Chain Ontology

**Nguồn: trang bài 15–17, PDF 17–19.** BVCO là sister ontology của BattINFO, import BattINFO và tương tác GPO. Fraunhofer ISC điều phối theo các dự án EU/quốc gia; bài nói repository GitLab công khai, CC-BY-4.0. BVCO nhìn battery bằng process chain ở mức cao hơn: inputs/outputs; predecessor/successor; tool; subprocess. Matter, energy và information có thể là participants trong cách mô tả process được mở rộng. Điều này hỗ trợ nghĩ về LCA: năng lượng sử dụng và thông tin đo đều liên quan, không chỉ vật chất đầu ra.

#### Figure 9 — Battery value chain và vòng tái chế

![BattINFO Figure 9: battery value chain in BVCO](assets/BattINFO_Fig_09.png)

**Vị trí: trang bài 16, PDF 18.** BatteryValueChain `hasPart` các process: BatteryRawMaterialMining, BatteryRawMaterialRefining, BatteryManufacturing, BatteryApplication, BatteryRecycling. Mining có input BatteryRawMaterialDeposit và output BatteryRawMaterial; refining nhận raw material rồi tạo RefinedBatteryMaterial; manufacturing dùng refined material tạo Battery; application dùng Battery rồi có SpentBattery; recycling nhận spent battery và trả material có thể tái sử dụng theo sơ đồ.

Đọc mũi tên đúng legend: đỏ là `hasPart`, tím là `hasInput`, vàng là `hasOutput`. Mũi tên từ process tới input không có nghĩa dòng vật chất chảy cùng hướng hình học ấy; nó là một assertion “process này có input đó”. Đây là khác biệt giữa graph ontology và sơ đồ flow thông thường. Nếu quên legend, người đọc có thể đảo input/output.

Hình đóng vòng tri thức về value chain nhưng không cung cấp yield, recovery efficiency, năng lượng tiêu hao, carbon footprint hay kinh tế tái chế. Các thông số phải được thêm từ dữ liệu process. Cạnh recycling → refined material không bảo đảm mọi material đều thu hồi hoàn toàn. Hình cũng là mức tổng quan: các nhánh công nghệ và chuỗi cung ứng thực tế cần nhiều subprocess hơn.

#### Figure 10 — Alignment BVCO–BattINFO: khi nào vật trở thành functional component?

![BattINFO Figure 10: BVCO and BattINFO alignment](assets/BattINFO_Fig_10.png)

**Vị trí: trang bài 16, PDF 18.** Phần trên là BattINFO với Electrode, ElectrochemicalCell, Electrolyte; phần dưới là BVCO với fabricated objects và manufacturing/recycling processes. Legend có hasPart, hasInput, hasOutput, hasPredecessor. Sơ đồ nối Electrode với FabricatedElectrode, Electrolyte với FabricatedElectrolyte, ElectrochemicalCell với FabricatedElectrochemicalCell bằng các quan hệ qua trước/sau; không được đọc mọi đường qua ranh giới như `owl:equivalentClass`.

Văn bản trang bài 17 làm rõ ý nghĩa. Đối tượng được sản xuất để làm electrode gọi là **fabricated electrode**; theo định nghĩa của BattINFO, nó trở thành electrode chức năng khi material hoạt tính tiếp xúc electrolyte, ví dụ sau cell filling. Cell manufacturing gồm electrode stacking và cell filling; electrolyte extraction trong recycling là một điểm chuyển theo chiều khác. Cùng một vật có lịch sử và trạng thái chức năng thay đổi, nên ontology phải giữ context quá trình.

Đây là một bài học sâu: “đã sản xuất đúng hình dạng điện cực” khác với “đang là điện cực trong electrochemical system theo định nghĩa đã chọn”. Mô hình có thể tránh việc gắn label chức năng quá sớm. Nhưng cũng phải nói rõ quyết định ấy dựa trên định nghĩa BattINFO: trong hội thoại engineering, người ta vẫn có thể gọi tấm khô là electrode. Alignment không phải sửa ngôn ngữ người dùng bằng cấm gọi; nó phải mapping cách nói của manufacturing sang nghĩa formal.

**Bài tập:** tấm phủ active material nằm trong kho, chưa được lắp và chưa tiếp xúc electrolyte, có phải functional electrode theo trình bày này? **Đáp án:** được biểu diễn như fabricated electrode; muốn khẳng định functional electrode phải xét những điều kiện của định nghĩa, trong đó có contact với medium tương ứng. Đây là phân loại theo model, không tự xác minh tấm vật liệu ngoài đời.

### 2.5. Section 5 — Applications of a Battery Ontology

**Nguồn: trang bài 17–19, PDF 19–21.** Tác giả khởi đầu bằng communication giữa con người và/hoặc máy; sau đó dùng các tiền lệ để dẫn tới ba nhóm ứng dụng. Gene Ontology có ontology và các annotation truy vết bằng chứng nối gene product với function/location/process. BattINFO có thể đi theo mô hình tương tự, ví dụ nối molecule cụ thể với role trong battery system. **Có thể** ở đây là tầm nhìn; bài không báo một tập annotation pin đã được đánh giá tương đương GO.

Multi-scale modelling là tiền lệ khác. Bài dẫn một nghiên cứu nối VASP/DFT với COMSOL cho steel corrosion trong concrete qua JSON và HDF5. Đây là **nghiên cứu ở miền khác**, không phải thí nghiệm pin do review tiến hành. Nó cho thấy vì sao chuẩn về input/output và semantics hữu ích. Một battery model có thể cần parameter ở thang atom nhưng dự đoán ở thang cell; “cùng có diffusion coefficient” vẫn chưa đủ nếu một bên nói self-diffusion còn bên khác cần effective transport parameter ở điều kiện khác.

Digital twin được mô tả là biểu diễn số của component/system thật, liên kết property, model và sensor data, thường theo thời gian. Ontology hỗ trợ liên thông và đúng nghĩa của dữ liệu. Bài nhắc các nền tảng như Azure và DTDL như ví dụ tại thời điểm review. Không suy ra mọi ontology tạo thành digital twin; muốn có twin vận hành còn cần định danh đối tượng thật, cập nhật dữ liệu, model phù hợp, trạng thái theo thời gian và validation ứng dụng.

#### 2.5.1. Section 5.1 — Neutral Authoring

Neutral authoring là mô tả artifact bằng một ngôn ngữ chung để có thể chuyển sang nhiều dạng/hệ thống đích. Artifact có thể là dataset, software hoặc ontology khác. Ví dụ tác giả: người mô phỏng phổ hồng ngoại cần sample purity để so với model; nhà điện hóa thực nghiệm cần conditions như operando/post-mortem để hiểu ảnh hưởng cycling. Một format chỉ làm hài lòng một bên sẽ bỏ context bên kia.

Theo kiến trúc đề xuất: thống nhất descriptors và exchange language; developer xây parser/API; người dùng làm việc qua công cụ. Ví dụ microscope image có thể được chuyển từ proprietary format sang array, graph representation hoặc raster image tùy mục đích. Tuy nhiên, ontology không tự giải mã proprietary binary nếu chưa có reader; biết nghĩa của ảnh khác với biết cấu trúc byte của file.

Review mở rộng tới software: hierarchy khái niệm có thể giúp cấu trúc code và concept-object mapping có thể hỗ trợ chuyển ngôn ngữ, như Python sang C. Đây là khả năng kiến trúc, không phải chứng minh BattINFO tự dịch một chương trình bất kỳ mà giữ behavior/performance. Muốn kiểm chứng cần code generator, mapping rõ, test parity và benchmark. Các điều kiện ấy không hiện trong review như một kết quả định lượng.

Battery passport được đặt trong tầm nhìn chia sẻ environmental, social, governance và lifecycle information. Bài nhấn mạnh cần mô hình battery chung và mô tả máy đọc giàu semantics; nó không cung cấp một bản triển khai passport đã đạt tất cả nghĩa vụ pháp lý. Trong bài giảng này, nội dung là bối cảnh lịch sử của review, không phải hướng dẫn compliance hiện hành.

#### 2.5.2. Section 5.2 — Concept-Based Search

OBDB là ontology-based database, gắn semantic concepts vào dataset. Ví dụ gốc: ảnh X-ray tomography của composite electrode LiNiO₂. Một hệ tìm theo keyword đơn giản có tag “X-ray tomography”, “LiNiO₂”; người dùng hỏi “cathode particle volume expansion” có thể không khớp. Hệ dùng ontology có thể nối tomographic measurement với xác định particle volume và positive electrode với cathode trong bối cảnh phù hợp.

Điểm cần phản biện chính là **role cathode**: Section 4.1.1 đã nói role thay đổi theo charge/discharge. Vì thế “positive electrode là synonym tuyệt đối của cathode” trong ví dụ tìm kiếm là cách nói rút gọn cần giới hạn theo operation context. Search expansion hữu ích nhưng có thể tăng false positives nếu dùng mapping vô điều kiện. Một ontology cẩn thận phải giữ role/process, và search engine phải áp dụng policy phù hợp.

Một ví dụ khác của tác giả là continuum simulation tự tìm ab initio parameter rồi so sánh experimental voltage curve. Từ query semantic tới một workflow tự động vẫn cần lọc source, method, temperature, composition, units và quality. Ontology hỗ trợ thấy candidate; quyết định candidate đủ điều kiện để parameterize cần rules và evidence. Review không báo precision/recall của hệ search BattINFO hay một ablation ontology-on/off.

**Bài tập tìm kiếm:** query “electrode potential 0.2 V” trả hai dataset so với Li/Li⁺ và Ag/AgCl. Có được gộp ngay không? **Đáp án:** không; cùng quantity name và đơn vị V chưa đủ. Phải giữ reference system, điều kiện và cách quy đổi nếu được phép. Semantic search phải phát hiện khác biệt này thay vì che khuất nó.

#### 2.5.3. Section 5.3 — Common Access to Information

Đối tượng sử dụng có thể là người hoặc máy. Người có glossary/wiki để tra nghĩa và cùng báo cáo bằng vocabulary có nguồn; máy có dataset và software được annotation để truy vấn, trao đổi, tái sử dụng. Provenance và miền không–thời gian giúp người dùng hiểu result nói về đối tượng nào và được tạo thế nào.

Review phác họa một constellation API cho câu hỏi **coordination number của Li⁺ trong electrolyte cụ thể**. Client query; search service tìm resource; retrieval lấy Raman spectra hoặc cấu trúc từ DFT; service xác định raw/processed; service xử lý spectrum/cấu trúc; cuối cùng trả bảng. Ontology có thể mô tả quan hệ query–data–software và hỗ trợ interface generators. Đây là một **workflow giả định minh họa**, không có endpoint chạy, latency hay validation result trong paper.

Một phản ví dụ hữu ích: Raman spectrum và DFT structure cùng thuộc một electrolyte concept nhưng được tạo ở hai composition/temperature khác nhau. API trả được dữ liệu không chứng minh dữ liệu ghép được để tính coordination number. Cần nguồn, conditions, algorithm và uncertainty. “Common access” bao gồm truy cập được và hiểu đúng, nhưng phần correctness của phép suy ra vẫn cần chuyên môn.

Phần AI nói tới text mining bằng ChemicalTagger/ChemDataExtractor để lấy chemical entities, properties, relations từ paper; ontology có thể chuẩn hóa schema tiếp nhận. Việc extract được con số không tự bảo đảm đã xác định đúng unit, reference, condition hoặc distinction predicted/measured. Bài cũng đề cập simulation data để bổ sung experimental data và explicit knowledge để làm hybrid AI.

Tác giả kỳ vọng quan hệ vật lý/chemical constituents và các quan hệ yếu được hình thức hóa sẽ giảm yêu cầu dữ liệu của AI. Đây là lập luận hướng nghiên cứu; **không có số phần trăm giảm dữ liệu**, benchmark hay learning curve trong bài. Câu “không mất thông tin” khi chuyển human knowledge sang strict language nên đọc như tham vọng cần điều kiện: mọi formal model đều chọn phạm vi, mức trừu tượng và khả năng biểu đạt. Không được bảo đảm toàn bộ tri thức tacit hay uncertainty đã được encode chỉ vì có ontology.

### 2.6. Section 6 — Challenges

**Nguồn: trang bài 19–20, PDF 21–22.** Ba thách thức chính là tạo/tích hợp ontology miền đủ tốt; lôi cuốn cộng đồng; đưa ontology vào công cụ đang dùng. Chúng tương ứng ba tầng **tri thức, con người, triển khai**, và một dự án thất bại ở một tầng có thể làm vô hiệu lợi ích hai tầng còn lại.

Thách thức tri thức là scope creep: điện hóa nối physical chemistry, thermodynamics, kinetics và transport. Nếu ecosystem chưa có module phù hợp, nhóm làm pin bị buộc mở rộng quá nhiều. Tác giả đề xuất standards và coordinating body chủ động. Đây không chỉ là “cần thêm term”, mà là cần ownership, maintenance, imports, mapping và cách xử lý thay đổi.

Thách thức cộng đồng là người dùng không thể phải thành ontology expert mới chia sẻ dữ liệu. BIG-MAP dự kiến training materials, metadata dùng IRI của BattINFO trong JSON-LD, Semantic MediaWiki để browse/discuss/request changes. Giao diện giúp tiếp cận, nhưng wiki và ontology cần quy trình để một đề xuất thuật ngữ không âm thầm thay logic của một workflow đang chạy. Bài không cung cấp một nghiên cứu user adoption với số người/thời gian học/chi phí annotation.

Thách thức triển khai là gánh nặng chuẩn hóa và metadata. Review bàn bốn ví dụ theo trạng thái khi đó:

| Công cụ trong Section 6 | Vai trò được bài mô tả | Giới hạn nên giữ khi đọc |
|---|---|---|
| Kadi4mat | Electronic lab notebook + repository + analysis/workflow; beta đầu 2020 | Mục tiêu dài hạn tích hợp EMMO không đồng nghĩa mọi record đã semantic |
| Battery Archive | Visualization, analysis, comparison; chuyển dữ liệu nhiều nguồn về standard format | Format chung chưa tự giữ mọi nghĩa của protocol/source |
| BEEP | Python pipeline organize/parse/structure cycling data cho exchange và ML | Parser vận hành khác với một ontology đầy đủ |
| Galvanalyser | Thu thập raw test data, parse format chung, lưu PostgreSQL | Bài nói early trials/chưa rộng rãi; đó là tình trạng lịch sử |

Các công cụ chia sẻ mục tiêu giảm tải cho researcher và có format/metadata standards. Không được gộp chúng thành một stack đã tích hợp hoàn chỉnh chỉ vì được liệt kê cùng đoạn. Tác giả nói các nỗ lực đang hướng tới interoperable open-source suite; động từ ấy vẫn là trạng thái phát triển.

**Chuyển thách thức thành kiểm tra dự án:** chọn hai thiết bị có output khác; định nghĩa câu hỏi “so sánh capacity ở cùng điều kiện”; mapping ontology và units; giữ protocol/source/version; yêu cầu truy vấn trả đúng các record có thể so sánh; cố ý thêm missing reference, unknown unit, inconsistent process; kiểm tra hệ báo chưa đủ bằng chứng thay vì vẫn tính. Đây là phương án đánh giá do bài giảng đề xuất, không phải test suite tác giả đã báo.

### 2.7. Section 7 — Summary và phần cuối bài

**Nguồn: trang bài 20–21, PDF 22–23.** Summary nối lại vòng lập luận: data hỗ trợ materials discovery, manufacturing, health/lifetime và recycling; dữ liệu phân tán và annotation thiếu làm giảm giá trị; cần một ngôn ngữ vừa người đọc được vừa máy đọc được. EMMO cung cấp nền, BattINFO và BVCO cung cấp hai trọng tâm bổ sung; ontology có thể hỗ trợ passport, AI và standardized reporting.

Điều nhận được chắc từ review là **một kiến trúc và cơ sở thuật ngữ có lý do**, không phải một con số cải thiện áp dụng chung. Muốn kiểm chứng lợi ích cần tiến từ lớp schema sang annotation dataset thực, query/task có ground truth, lỗi trước/sau và đánh giá cost. Bài ứng dụng năm 2024 được trình bày ở tiểu mục tiếp theo là nơi xem một số ý tưởng được cụ thể hóa; kết quả của bài sau phải giữ riêng, không dùng ngược làm thí nghiệm của review năm 2022.

Phần cuối có Supporting Information, acknowledgements, conflict of interest và keywords. Tác giả tuyên bố không có conflict of interest; công việc được hỗ trợ bởi các dự án như BATTERY 2030PLUS và BIG-MAP. Thông tin tài trợ cho biết bối cảnh cộng đồng và mục tiêu phát triển, không làm đúng/sai một axiom. Các trang bài 21–23 chứa references; trang 24–26 chứa tiểu sử tác giả và bối cảnh chuyên môn. Chúng giúp truy nguồn tri thức và hiểu thành phần liên ngành, không phải dataset đánh giá.

Các metadata cuối bài gồm Received **31-08-2021**, Revised **29-10-2021**; acknowledgements nêu chương trình EU Horizon 2020 với grant **957213** cho BATTERY 2030+ và **957189** cho BIG-MAP. Keywords là batteries, battery passports, cheminformatics, interoperability, ontology, semantic web, standardization. Những keyword này cho biết giao điểm của review; không biến mọi chủ đề được nhắc thành một đóng góp đã được thực nghiệm kiểm chứng.

### 2.8. Supporting Information: phần nào đã đọc, phần nào chưa được thu nhận?

Main article chỉ tới phụ lục để đọc sâu top-level EMMO, thuật ngữ/relations, standards và quantity. Trong lượt thu nhận này, các đường dẫn supplementary được thử trên hai hostname của Wiley và endpoint downloadSupplement trả **HTTP 403**; tên file cụ thể chưa được xác minh từ một download thành công. Vì vậy không khẳng định đã đọc full SI, không dựng nội dung của từng hàng SI từ suy đoán, và không gắn hình/bảng mới có vẻ là bản gốc khi chưa có file.

| Dẫn chiếu trong main article | Nội dung main article nói tới | Trạng thái học liệu này |
|---|---|---|
| Table S1, trang bài 2 | Criteria dưới FAIR principles | Chưa xác minh full SI |
| Table S1, trang bài 3 | Glossary cho thuật ngữ người mới | Main text dẫn cùng số S1 cho hai mô tả; chưa đủ cơ sở kết luận numbering SI |
| Table S2, trang bài 5 | Common relations | Chỉ biết vai trò qua main text; chưa chép danh sách SI |
| Table S3, trang bài 9 | Relevant battery standards | Main text cho các ví dụ tiêu chuẩn; chưa coi đó là toàn bộ S3 |
| Table S4, trang bài 14 | Danh sách quantity dài hơn Table 4 | Chưa có full list nên không tuyên bố coverage tất cả quantity |
| Table S5, caption Table 4 | Hướng dẫn đọc physical dimension | Đã giải thích dimension của Table 4 từ nguồn chính; chưa phục dựng S5 |

Đây là một **giới hạn thu nhận nguồn**, không phải thiếu sót được che bằng tổng hợp từ GitHub mới. Người học vẫn có phân tích đầy đủ mười hình và bốn bảng của main article; phần phụ lục chỉ nên bổ sung sau khi có bản xác minh được.

### 2.9. Bài thực hành tổng hợp: từ CSV tới diễn giải có kiểm chứng

Tình huống do bài giảng tạo: Lab A báo Cell-A có capacity `2.00 Ah`; Lab B báo Cell-B có `1900 mAh`. A đo 25 °C, cutoff 2.5 V, cycle 10; B đo 0 °C, cutoff 3.0 V, cycle 100. Người quản lý muốn biết “cell nào tốt hơn?”.

**Bước 1 — Xác định câu hỏi.** “Tốt hơn” chưa operationalized. Cần chọn quantity: measured discharge capacity, retained capacity, energy, lifetime hay safety. BattINFO giúp xác định vocabulary, không tự quyết định tiêu chí kinh doanh.

**Bước 2 — Phân lớp đối tượng.** Cell-A/Cell-B là individuals của BatteryCell; mỗi phép đo là measurement process riêng; cycler cụ thể là instrument instance; result có value/unit. BatteryCell là lớp miền, serial number thuộc application data.

**Bước 3 — Mapping units.** 1900 mAh = 1.9 Ah. Không được trộn Ah với Wh. Hai số đã có cùng units, nhưng còn khác conditions và age. Kết luận “A tốt hơn 5.26%” chỉ là phép so số thiếu điều kiện; nó chưa phải nhận định chất lượng pin có kiểm soát.

**Bước 4 — Giữ provenance và process.** Record phải chứa source, version, protocol, temperature, cycle, cutoff và role charge/discharge. Nếu B thiếu cutoff, trạng thái là “không đủ thông tin để so sánh theo gate này”, không phải “cutoff mặc định chắc là 2.5 V”. Không dùng open-world ontology để tự bịa số còn thiếu.

**Bước 5 — Tạo một view có điều kiện.** Query “các capacity measurement cùng temperature range, cutoff và cycle range” trả candidate; một validation policy chặn record thiếu hoặc conflict. Nếu không có cùng conditions, có thể thiết kế thử nghiệm mới hoặc nêu limitation. Semantic annotation giúp phát hiện sự khác biệt và tránh so sai; nó không làm vật lý hai phép đo trở nên giống nhau.

**Bước 6 — Nếu nối model.** Một predicted capacity cần loại process là simulation, model/version và input; một measured capacity cần thiết bị/protocol. Hai result có cùng quantity type nhưng khác provenance. Figure 3 hỗ trợ nối model–measurement; tiêu chí validation vẫn cần metric và phạm vi xác định.

**Teach-back:** hãy giải thích tình huống này trong ba phút và dùng đúng năm từ: class, individual, quantity, process, provenance. Nếu chỉ nói “đổi đơn vị xong thì gộp”, bạn chưa nắm được đóng góp quan trọng của ontology.

### 2.10. Từ điển để đọc lại bài

| Thuật ngữ | Nghĩa dùng trong chương | Phân biệt cần nhớ |
|---|---|---|
| Ontology | Mô hình khái niệm/quan hệ/axiom có formal vocabulary | Không chỉ glossary hoặc một file CSV |
| Taxonomy | Phân cấp các class theo subclass | Không phải composition của vật |
| Class | Loại/tập instance trong mô hình | Không phải một object cụ thể |
| Individual | Đối tượng cụ thể được mô tả | Hai tên khác nhau chưa tự chứng minh hai vật khác nhau |
| Annotation | Nhãn, elucidation, nguồn phục vụ người và tool | Không tự là axiom phân loại |
| Restriction | Điều kiện logic về quan hệ/giá trị/cardinality | Không tự là form validation bắt buộc điền |
| IRI | Định danh quốc tế hóa | Khác label và khác yêu cầu luôn truy cập được |
| RDF triple | Assertion subject–predicate–object | Hướng predicate quan trọng |
| OWL | Ngôn ngữ ontology dựa trên logic | Khác solver điện hóa và database schema validation |
| EMMO | Nền top/mid-level đa perspective cho vật liệu/kỹ thuật | Không đồng nhất riêng BattINFO |
| Mereology | Lý thuyết quan hệ part–whole | Part-of khác is-a |
| Direct parthood | Bộ phận trực tiếp theo granularity | Không tự bắc cầu |
| Semiosis | Quá trình nối object và sign qua diễn giải | Sign/result không phải vật thật |
| Electrochemical interface | Quan hệ tiếp xúc nơi các quá trình điện hóa liên quan xảy ra | Không chỉ một label “surface” |
| IonBridge | Domain nối ion và giúp separation giữa half-cells | Không đồng nhất mọi loại separator material |
| Positive electrode | Electrode phía potential cao hơn theo định nghĩa open circuit của bài | Cathode/anode là role theo quá trình |
| Measurement result | Biểu diễn kết quả phép đo | Khác property vật lý và file chứa result |
| Physical quantity | Loại đại lượng có nghĩa vật lý/dimension | Cùng dimension chưa chắc cùng quantity |
| Material relation | Equation/assumption gắn quantity với các biến/material context | Không tự bảo đảm material thực tuân mô hình |
| OBDB | Database dùng semantic concepts cho dữ liệu | Cần engine, mapping và policy query |
| Neutral authoring | Biểu diễn chung để chuyển sang nhiều hệ đích | Không tự giải mọi binary format |
| BVCO | Ontology chuỗi giá trị/process pin | Bổ sung BattINFO về manufacturing/recycling |

### 2.11. Câu hỏi kiểm tra sâu và gợi ý trả lời

1. **Nếu hai lab cùng dùng label “Battery”, nghĩa đã thống nhất chưa?** Chưa. Một bên có thể nói cell, bên kia pack. Phải xác định concept và IRI, rồi mapping dữ liệu theo definition.

2. **Điểm khác nhau giữa Figure 2 và Figure 5 là gì?** Figure 2 nói về các tầng tổ chức ontology; Figure 5 nói về class, subclass, composition và contact trong battery domain. Không đọc một sơ đồ module như một cấu trúc vật lý.

3. **Vì sao không định nghĩa mọi electrode bắt buộc có binder?** Vì loại electrode như zinc foil không cần cấu tạo composite ấy. Binder phù hợp subclass cụ thể, không phải lớp tổng quát.

4. **Vì sao cần IonBridge nếu đã có Separator?** Để tách domain chức năng ionic connection/separation khỏi component/material cũng được gọi separator, và tránh giới hạn bằng chữ “salt”.

5. **Positive electrode có luôn là cathode không?** Không. Theo role điện hóa, cathode là nơi reduction; positive electrode là cathode khi discharge và anode khi charge trong bối cảnh rechargeable cell được bài xét.

6. **Trong Figure 7, Potentiostat có phải MeasurementResult không?** Không. Nó là instrument type; result là một participant/kết quả trong process đo. Nhầm chúng sẽ phá provenance.

7. **OpenCircuitPotential có tự là EquilibriumElectrodePotential không?** Không. Quan hệ subclass trong Table 4 theo chiều equilibrium → open circuit; no applied current chưa tự chứng minh equilibrium đã thiết lập.

8. **ExchangeCurrent có bằng zero khi net current bằng zero ở equilibrium không?** Không. Hai partial current có thể bằng nhau và triệt tiêu net current; i₀ là giá trị chung của chúng.

9. **Q trong Nernst có thể thay bằng capacity đo Ah không?** Không. Q trong equation là reaction quotient không thứ nguyên phù hợp logarithm, khác electric charge.

10. **Figure 8 có chứng minh tự động simulation không?** Không. Nó mô tả dependency và coupling; computation còn cần expression, values, units, assumptions và solver.

11. **Một instance BatteryCell không khai báo electrode có làm ontology inconsistent ngay không?** Không thể kết luận như vậy chỉ từ missing data; OWL open-world có thể cho tồn tại phần chưa khai báo. Kiểm tra completeness phải được thiết kế riêng.

12. **271 term có nghĩa ontology hoàn chỉnh 271/271 không?** Không. Đó là inventory tháng 8-2021, không có denominator toàn domain hay completeness metric tương ứng.

13. **Một fabricated electrode và functional electrode có phải hai vật khác nhau tuyệt đối không?** Không nhất thiết. Mô hình theo process có thể mô tả một vật qua trạng thái/role khác nhau; cần theo dõi identity và thời gian. Figure 10 không có nghĩa tự tạo hai vật vật lý.

14. **Vì sao một semantic query có thể tìm đúng loại dataset mà vẫn chọn sai parameter?** Vì concept match chưa đủ condition match: method, chemistry, temperature, reference, quality có thể khác. Candidate retrieval và suitability là hai bước.

15. **Bài có đo mức giảm dữ liệu cần cho AI không?** Không. Nó trình bày kỳ vọng hybrid AI dựa trên explicit knowledge, không cung cấp learning-curve/ablation result định lượng.

16. **Muốn chứng minh đóng góp ontology trong một ứng dụng mới, cần gì?** Cần task và ground truth rõ; baseline; cùng data/protocol; kiểm soát các thay đổi khác; đo error/retrieval quality/integration effort; báo cả missing/conflict cases. Query chạy được chỉ chứng minh một khả năng hẹp.

### 2.12. Nhận xét riêng về bài nền BattINFO

Đóng góp thuyết phục nhất của review là **cách đi từ standards tới definitions rồi tới relations**, với các phản ví dụ cụ thể: foil electrode thay cho composite mặc định; ba-electrode cell thay cho “exactly two”; separator region khác separator material; positive/negative khác anode/cathode role; fabricated object khác functional component. Những điểm này có ích ngay cả khi người học chưa triển khai OWL, vì chúng giúp thiết kế schema và đọc dữ liệu đúng hơn.

Phần mạnh thứ hai là cầu nối physical world–measurement–model, và việc xem quantities/equations là thành phần tri thức có cấu trúc. Nó giúp vượt khỏi thói quen coi dataset chỉ là bảng số. BVCO đưa ra một chiều khác: dữ liệu phải đi qua manufacturing và recycling, trong đó chức năng của vật thay đổi theo process.

Giới hạn lớn nhất là bài thiên về **review và roadmap**. Không có một thiết kế đánh giá thực nghiệm đủ để định lượng “ontology làm tốt hơn bao nhiêu” trên battery interoperability, AI, passport hay multi-scale workflow. Những hình đẹp và con số terms không thay thế đánh giá này. Ngoài ra, vài cách diễn đạt giản lược về RDF/DL, synonym cathode–positive electrode, một typo anode/cathode và cross-reference Figure 3/5 cần được xử lý cẩn thận khi dùng làm giáo trình.

Vì vậy, cách học đúng là dùng bài để xây **khung tư duy và vocabulary có nguồn**, rồi dùng bài ứng dụng cùng thí nghiệm của chính mình để kiểm chứng tác dụng. Khi thực hiện dự án, bắt đầu từ câu hỏi dữ liệu cụ thể, không từ mục tiêu “import càng nhiều ontology càng tốt”.

### 2.U. Bài ứng dụng: Demonstrating Linked Battery Data To Accelerate Knowledge Flow in Battery Science (2024)

#### 2.U.1. Định danh, vai trò và cách đọc

**Nguồn [L]:** Philipp Dechent, Elias Barbers, Simon Clark, Susanne Lehner, Brady Planden, Masaki Adachi, David A. Howey và Sabine Paarmann. Bản đang đọc là preprint **arXiv:2410.23303v1**, nộp ngày 16/10/2024, gồm 15 trang PDF; tài liệu bổ sung nằm cuối bản này. Nguồn công khai: [trang arXiv](https://arxiv.org/abs/2410.23303v1). Không gán trạng thái phản biện hay số liệu của một bản xuất bản khác cho bản v1 này.

Nếu bài Clark 2022 giải thích vì sao cần một ngôn ngữ chung cho dữ liệu pin, bài này hỏi một câu gần công việc thực tế hơn: **sau khi có ngôn ngữ chung, làm thế nào tổ chức thông tin datasheet, tài liệu khoa học và quy trình thử nghiệm để con người lẫn máy khai thác được?** Ba nhánh ứng dụng là kho thông tin cell và tìm toàn văn; hỏi đáp trên graph bằng LLM; và Battery Cycler Language (BCL). Chúng liên quan với nhau nhưng có đầu vào, đầu ra và mức đánh giá khác nhau. Không dùng kết quả của nhánh hỏi đáp để chứng minh nhánh điều khiển thiết bị đã hoàn tất.

Đọc bài theo chuỗi: nhu cầu ở Abstract/Introduction → mô hình ngữ nghĩa ở 2.1 → quá trình xây kho ở 2.2 → ba case study ở Mục 3 → phạm vi kết luận ở Mục 4 → nguồn, trách nhiệm tác giả và hai ví dụ bổ sung. Bản này có **7 hình chính, 2 hình bổ sung S1–S2, không có bảng được đánh số**. Những bảng số liệu dưới đây là bảng tôi dựng để giảng giải, không phải bảng gốc của tác giả.

#### 2.U.2. Abstract, Highlights và Mục 1: vấn đề thực sự là gì?

Tác giả nêu 14.388 bài có cụm “lithium-ion battery” trong Scopus cho năm 2023, xấp xỉ 40 bài/ngày. Đây là số đếm theo truy vấn, cơ sở dữ liệu và thời điểm của bài; không phải số mọi công trình pin trên thế giới và không phải thống kê cập nhật năm 2026. Nó giải thích động cơ: người đọc không thể kiểm tra từng bài, còn tìm title/abstract/keywords có thể bỏ sót loại cell xuất hiện trong phần Experimental.

Một ví dụ rất sát nhu cầu nghiên cứu: bạn muốn tìm công trình thử nghiệm LG MJ1. Tên cell có thể nằm ở phần vật liệu, được viết với dấu cách khác hoặc biến thể tên nhà sản xuất, trong khi abstract chỉ nói về “commercial lithium-ion cells”. Tìm abstract trả về ít bài không có nghĩa ít người đã nghiên cứu cell đó. Tuy nhiên, tìm toàn văn nhiều hơn cũng không tự bảo đảm đúng hơn: bài có thể chỉ dẫn datasheet, nhắc MJ1 để so sánh, hoặc trích một nghiên cứu khác.

Ba mức dữ liệu được phân biệt tại trang 2:

| Mức | Ví dụ dạy học | Máy làm được gì? | Điều chưa được bảo đảm |
|---|---|---|---|
| Structured | JSON có trường `capacity: 3.5` | Đọc và lọc theo cấu trúc | Chưa biết loại dung lượng, đơn vị, điều kiện |
| Semantic | Trường được ánh xạ sang RatedCapacity, gắn Ah và nguồn | Hiểu thuộc tính theo từ vựng chung | Giá trị nguồn có thể sai hoặc thiếu điều kiện |
| Linked | Cell có định danh; liên kết datasheet, bài thử nghiệm và test data | Truy vết và nối các nguồn | Liên kết có thể hỏng; quan hệ có thể bị gán sai |

Đây là các tầng tăng dần về ý nghĩa và khả năng liên kết. JSON đơn thuần chưa phải JSON-LD; JSON-LD có context vẫn cần ánh xạ đúng nghĩa. “FAIR” là mục tiêu tổ chức dữ liệu; không phải nhãn chứng nhận rằng tất cả dữ liệu công khai, chính xác và dùng được cho mọi phép phân tích.

Bài dẫn nghiên cứu khác về lợi ích của full-text mining và nêu số 11% thông tin thu được khi chỉ dùng abstract. **11% là kết quả được bài dẫn lại, không phải recall đo trên kho 80.000 bài của nghiên cứu này.** Tương tự, nhận xét về 15 triệu bài y sinh là bằng chứng từ miền khác. Hãy tách động cơ tham khảo khỏi đánh giá trực tiếp của tác giả.

#### 2.U.3. Mục 2.1 và Hình 1: RatedCapacity là một cam kết có điều kiện

![LinkedData Hình 1: định nghĩa RatedCapacity](assets/LinkedData_Fig_01.png)

**Vị trí:** PDF trang 3. Hình 1 hiển thị mục từ RatedCapacity: nhãn đọc được, IRI trong domain electrochemistry, định nghĩa và tham chiếu IEC 482-03-15. Giá trị rated capacity được xác định dưới các điều kiện cụ thể và do nhà sản xuất công bố.

Đọc hình từ trên xuống: nhãn giúp người dùng nhận diện → IRI giúp các hệ thống cùng chỉ đến một khái niệm → định nghĩa giới hạn ý nghĩa → tham chiếu làm rõ nguồn thuật ngữ. IRI dài có thể khó đọc nhưng tránh phụ thuộc vào một chuỗi tên cột riêng của phòng thí nghiệm. Hai cột đều tên “capacity” có thể chỉ rated capacity, measured discharge capacity, remaining capacity hoặc specific capacity; chúng không tự đồng nhất.

Ví dụ bổ sung: datasheet công bố 3,5 Ah, thí nghiệm hôm nay đo được 3,28 Ah, còn mô hình dự báo 3,31 Ah. Cả ba đều có chiều điện lượng nhưng khác trạng thái bằng chứng. Không thay rated bằng measured vì gần nhau về số; không đưa dự báo vào graph như phép đo. Mỗi thuộc tính cần loại đại lượng, giá trị, đơn vị, đối tượng, điều kiện và provenance riêng.

Hình 1 giúp giảm mơ hồ từ vựng. Nó không cho thấy một máy đã hiểu mọi điều kiện đo chỉ nhờ đọc IRI; cũng không cho thấy dữ liệu có kiểm tra tự động đầy đủ. Liên kết thuật ngữ đúng là điều kiện cần cho so sánh, còn tính tương thích phương pháp đo là câu hỏi khác.

Mục 2.1 dùng BattINFO cho các thuật ngữ miền pin, dùng Schema.org cho thông tin chung như nhà sản xuất, tên và product ID, và JSON-LD để biểu diễn. Cách phân công này hợp lý: không nên sáng tạo lại từ vựng chung khi đã có nguồn dùng được. Tuy vậy, cùng một tên sản phẩm chưa chắc cùng revision datasheet, chemistry hoặc mã lô. Định danh sản phẩm và định danh mẫu vật cần tách biệt.

#### 2.U.4. Battery Cycler Language và Hình 2: từ văn xuôi sang chuỗi thao tác

![LinkedData Hình 2: giao thức MinimalExample](assets/LinkedData_Fig_02.png)

**Vị trí:** mã ở PDF trang 5, caption ở trang 6. Hình 2 có tên `MinimalExample`, tham số Capacity = 2,5 và UpperCutoffVoltage = 4,2; instruction chỉ có một sequence: áp dòng với giá trị 1, đơn vị CRate, kết thúc khi điện áp đạt UpperCutoffVoltage, đơn vị Volt. Văn xuôi giải thích đây là sạc dòng không đổi 1C đến 4,2 V.

Đọc mã theo cấu trúc điều khiển: `parameters` là các giá trị được tham chiếu; `instructions` chứa trình tự; mỗi bước có loại thao tác, giá trị, đơn vị và điều kiện dừng. Giá trị `UpperCutoffVoltage` trong termination là tên tham số, không phải chuỗi chữ mô tả một điện áp chưa xác định. Converter cần giải quyết tham chiếu này trước khi tạo lệnh cho thiết bị hoặc mô phỏng.

**Ví dụ tính toán bổ sung:** nếu Capacity được hiểu là 2,5 Ah thì 1C tương ứng dòng 2,5 A. Đây là phép quy đổi với giả định đã nêu; trường Capacity trong mã hình không tự chứa đơn vị Ah. Thời gian sạc không được suy ra chắc chắn là một giờ vì bước dừng ở ngưỡng điện áp và không bao gồm phần CV. Cũng không thể suy ra 4,2 V phù hợp cho mọi chemistry.

Bài nói ví dụ có thể xuất sang PyBaMM để mô phỏng từng bước. Điều được minh họa là một bridge từ mô tả giao thức đến môi trường mô phỏng, trong phạm vi converter hỗ trợ. Không xem đây là chứng minh rằng mọi hãng cycler đã nhận và thực thi đúng BCL. Tác giả còn nêu interoperability giữa các thương hiệu là bước tiếp theo.

Một giao thức dùng được trong thực hành cần làm rõ thêm dấu dòng sạc/xả, logic AND/OR khi có nhiều điều kiện dừng, timeout, giới hạn thiết bị, độ chính xác thời gian, bước nghỉ, lặp và xử lý lỗi. Đây là **các câu hỏi kiểm tra bổ sung cho thiết kế**, không phải khẳng định BCL trong bài đã thiếu toàn bộ các tính năng này. Hình 2 rất tối giản, nên chỉ chứng minh cấu trúc cho trường hợp đang hiển thị.

#### 2.U.5. Mục 2.2 và Hình 3: repository của 400 loại cell

![LinkedData Hình 3: graph của LG Chem MJ1](assets/LinkedData_Fig_03.png)

**Vị trí:** PDF trang 6. Theo bài, repository có 400 tệp, mỗi tệp ứng với một loại cell có datasheet nhà sản xuất; nội dung gồm các thuộc tính thông dụng và nguồn của từng thông tin. Đây không phải 400 mẫu vật được đo độc lập, không phải 400 bộ ageing curve, và không phải 400 chemistry. Phạm vi ban đầu không cung cấp thêm ageing data và temperature-dependent discharge curves cho toàn bộ các cell.

Hình 3 liên kết LG Chem MJ1 với công ty LG Chem, vật liệu điện cực dương NMC và điện cực âm graphite. Thuộc tính trên hình gồm RatedCapacity 3,5 Ah, NominalVoltage 3,635 V, Mass 49 g; công ty có Country = South Korea và inception = 1947; NMC có Density = 4950 kg/m³, ElectronicConductivity = 0,18 S/m; graphite có Density = 2260 kg/m³ và ElectronicConductivity = 215 S/m. Đây là các số hiển thị trên sơ đồ. Trọng tâm của hình là graph có thể nối **cell → manufacturer**, **cell → vật liệu điện cực**, và các tập thuộc tính khác nhau.

Đừng đọc “NMC” như thành phần hóa học chi tiết đã biết. NMC là họ vật liệu; tỷ lệ Ni:Mn:Co, coating, porosity, kích thước hạt và cấu trúc điện cực có thể chưa được cung cấp. Một tính chất đặt ở node vật liệu không tự trở thành tính chất đo trên cell thành phẩm. Electronic conductivity của graphite chẳng hạn còn phụ thuộc hướng đo và điều kiện vật liệu. Hình không hiển thị provenance cho từng số, nên cần xem bản ghi nguồn trước khi dùng số cho mô hình.

Cũng cần giữ sự khác nhau giữa **3,5 Ah trong Hình 3** và **Capacity = 3,4 trong Hình 7**. Không tự lấy trung bình hay “sửa” một số cho khớp; chúng có thể thuộc tiêu chí hoặc revision nguồn khác nhau, nhưng bài không đủ thông tin để quyết định chắc chắn. Một graph có chất lượng phải lưu nguyên giá trị, loại thuộc tính, nguồn và điều kiện thay vì ép thành một con số duy nhất.

#### 2.U.6. Hình 4 và paper database: quy mô lớn vẫn có biên giới corpus

![LinkedData Hình 4: pipeline thu thập và tạo graph](assets/LinkedData_Fig_04.png)

**Vị trí:** PDF trang 7, giải thích tiếp ở trang 8. Pipeline gồm tạo danh sách DOI → tải XML/PDF → trích full text và metadata → đưa vào document database → trích thông tin cell/datasheet → tạo graph dựa trên BattINFO. Bài mô tả sử dụng Elasticsearch cho toàn văn; “semantic search” được tuyên bố có thể tìm thuật ngữ liên quan, nhưng không trình bày đủ cấu hình để mặc định đây là một vector-retrieval pipeline cụ thể.

Kho có **hơn 80.000 publications**, mục tiêu bao phủ tài liệu đến hết năm 2023. DOI được lấy từ Scopus và Semantic Scholar; bài cũng thừa nhận phụ thuộc metadata CrossRef và các chỉ mục nền. Corpus không chứa chắc chắn những công trình không được các dịch vụ này lập chỉ mục. Tác giả phát hiện khoảng trống quanh năm 2020 và đối chiếu với Scopus, nhưng không bảo đảm đã tìm được mọi tài liệu thiếu.

Danh sách publisher/DOI prefix được đưa ra trong văn xuôi, không phải bảng đánh số: Elsevier, Wiley, Springer/Nature, ECS, Taylor, IOP, IEEE, MDPI, Frontiers. Danh sách là mô tả chiến lược thu thập của bài. Nó có một mục ECS gắn 10.1016 trong bản v1; không dùng danh sách này như bảng tra prefix đúng tuyệt đối cho một downloader mới. Prefix DOI, publisher hiện hành và quyền truy cập đều phải kiểm tra theo từng nguồn.

Tác giả spot-check khoảng **100 bài mà họ biết** để giảm sai sót tải và xử lý. Đây là kiểm tra thực tế có ích nhưng không phải mẫu ngẫu nhiên đại diện cho 80.000 bài, không phải recall của corpus, và không chứng minh OCR/caption/table extraction đều đúng. Để đánh giá thêm, cần phân tầng theo publisher, năm, kiểu PDF và OCR, xác định mức mất văn bản và lưu nguyên trang nguồn cho kiểm tra.

Hai lợi ích tác giả nêu là tìm toàn văn và tìm thuật ngữ có liên quan. Hãy tách **coverage tài liệu**, **chất lượng text extraction**, **chất lượng truy hồi**, **độ đúng entity linking**, và **độ đúng fact extraction**. Một pipeline có thể tìm được bài nhưng gán cell sai; có thể gán cell đúng nhưng chỉ lấy công bố nhà sản xuất thay vì dữ liệu đo trong bài.

#### 2.U.7. Mục 3, Case Study 1: 44 bài nói điều gì?

Tại PDF trang 8, tác giả nêu truy vấn “LG Chem INR21700 MJ1” tìm được **44 papers**, kiểm tra thủ công rồi bổ sung vào tệp LG MJ1. Ngay trong cùng đoạn, liên kết tệp là `LG_Chem_INR18650_MJ1.json`. Đây là **bất nhất tên cell hiển thị trong bản thảo**: chuỗi truy vấn có 21700, còn tệp có 18650. Không lặng lẽ sửa số trong bài giảng, không dùng nó để khẳng định tồn tại một model MJ1 21700, và không suy ra 44 bài đã kiểm chứng một cell 21700.

Kết quả minh họa khả năng bổ sung DOI vào hồ sơ cell. Muốn tái lập con số 44, cần snapshot corpus, truy vấn đầy đủ, cơ chế expansion, danh sách DOI được nhận và quy tắc kiểm tra thủ công. Chỉ link đến repository hiện tại chưa giữ nguyên tập bài của năm 2024.

Một điều đáng học là tác giả nhận ra nhiều bài không nêu đầy đủ mã cell. Thông tin không được báo cáo thì ontology không tự khôi phục. Có thể ghi “không xác định model” hoặc giữ nhãn nhà sản xuất, chemistry, form factor với mức chắc chắn tương ứng; không suy mã model từ dung lượng và hình dáng rồi gán như sự thật.

**Bài tập bổ sung:** một bài dùng cụm “a commercial 3.5 Ah cylindrical cell” mà không ghi hãng. Bạn có thể ghi một capacity value 3,5 Ah với nguồn đoạn văn và loại capacity chưa xác định; không đủ căn cứ để tự chọn RatedCapacity, cũng không được gán `sameAs` LG MJ1. Một bài khác chỉ nói “as reported for MJ1 in Smith et al.”; đó là nhắc đến cell, chưa chắc thử nghiệm cell. Graph nên phân biệt `mentionsCell` với `testedCell` nếu mục tiêu tìm bằng chứng thực nghiệm.

#### 2.U.8. Case Study 2, Hình 5: LLM viết truy vấn rồi diễn đạt kết quả

![LinkedData Hình 5: câu hỏi → SPARQL → graph → câu trả lời](assets/LinkedData_Fig_05.png)

**Vị trí:** PDF trang 9. Người dùng hỏi rated capacity của INR21700 M50. LLM chuyển câu hỏi sang SPARQL; truy vấn tìm cell theo `schema:name`, theo liên kết hasProperty đến RatedCapacity, theo hasNumericalPart đến hasNumericalValue. Graph trả giá trị 4,8, rồi LLM diễn đạt thành 4,8 Ah.

Đi theo từng bước: tên cell xác định điểm xuất phát → type của property xác định đúng loại dung lượng → numeric node cung cấp giá trị → prose generator biến binding thành câu nói. Dấu `<{hasProperty}>` và các placeholder khác là hình biểu diễn mẫu với các IRI cần được thay thế. `WHERE {{` cũng có hình thức của template chứa braces; không chép nguyên ảnh rồi gọi đó là SPARQL đã chạy được.

Có một ranh giới quan trọng: query trên hình **không SELECT đơn vị, điều kiện đo hoặc nguồn**, chỉ trả value. Câu cuối có đơn vị Ah, nhưng binding hiển thị không tự chứng minh Ah. Đơn vị có thể đến từ graph/context/prompt không hiển thị; bài giảng không đoán cơ chế ấy. Một thiết kế kiểm soát hơn sẽ lấy kèm unit và source rồi chỉ diễn đạt những trường có bằng chứng.

Đây là RAG dựa trên truy vấn dữ liệu có cấu trúc, không chỉ tìm những đoạn văn giống câu hỏi. Nó giảm phụ thuộc trí nhớ của model nhưng tạo điểm thất bại mới: sai IRI, sai đường graph, sai điều kiện FILTER, sai tên cell, query không parse, query hợp lệ nhưng trả nhầm, hay kết quả đúng nhưng prose thêm thông tin. Nên đánh giá từng tầng để biết cần sửa prompt, mapping, query generation hay dữ liệu.

#### 2.U.9. Hình 6: đọc đầy đủ hai panel và đúng mẫu số

![LinkedData Hình 6: accuracy và tỷ lệ không biết trong câu trả lời sai](assets/LinkedData_Fig_06.png)

**Vị trí:** PDF trang 10. Bộ đánh giá có **314 câu hỏi**. Panel (a) ghi tỉ lệ Correct/All Questions; panel (b) ghi tỉ lệ I don't know/Incorrect answers, caption gọi đó là identifiable non-answers/all non-correct answers. Các giá trị dưới đây chép từ nhãn số trực tiếp trên hình, không ước lượng từ chiều cao cột.

| Model/thiết lập như trên hình | Accuracy A | Robustness R trong nhóm không đúng |
|---|---:|---:|
| gpt-4o + RAG | 0,60 | 0,45 |
| o1 + RAG | 0,42 | 0,83 |
| gpt-4o only | 0,27 | 0,12 |
| o1 only | 0,25 | 0,29 |
| gpt-4o-mini + RAG | 0,29 | 0,58 |
| llama3.1 + RAG | 0,14 | 0,92 |

Ở hai cặp có baseline tương ứng, gpt-4o tăng **33 điểm phần trăm**, o1 tăng **17 điểm phần trăm**. Đây là chênh lệch trong bộ câu hỏi này, theo các số làm tròn trên hình. Không gán hiệu quả của gpt-4o cho gpt-4o-mini hoặc llama3.1 vì không có cột “only” tương ứng để so sánh. Bài không đưa confidence interval hay kiểm định paired trong hình; từ “significantly” ở văn xuôi không được biến thành kết luận thống kê đã xác minh.

Panel (b) không phải accuracy và không phải tỉ lệ trả lời an toàn trên toàn bộ câu hỏi. Ví dụ R = 0,92 của llama3.1 + RAG đi cùng A = 0,14: model có thể từ chối nhiều trong khi trả đúng ít. Model an toàn hơn ở một góc nhìn vẫn có thể phục vụ người dùng kém vì coverage thấp.

**Phép suy ra phục vụ bài giảng:** nếu chia tất cả kết quả thành đúng C, không biết U và sai có trả lời W, thì A = C/N, R = U/(U+W). Khi các nhóm phân hoạch theo cách đó, U/N = (1−A)R và W/N = (1−A)(1−R). Đây là đại số trên số làm tròn, không phải raw count do tác giả cung cấp.

| Thiết lập | Đúng trên toàn bộ | Không biết trên toàn bộ, suy ra xấp xỉ | Sai có trả lời trên toàn bộ, suy ra xấp xỉ |
|---|---:|---:|---:|
| gpt-4o + RAG | 60% | 18% | 22% |
| o1 + RAG | 42% | 48,14% | 9,86% |
| gpt-4o only | 27% | 8,76% | 64,24% |
| o1 only | 25% | 21,75% | 53,25% |
| gpt-4o-mini + RAG | 29% | 41,18% | 29,82% |
| llama3.1 + RAG | 14% | 79,12% | 6,88% |

Sai có trả lời ở bảng này không tự là một đo lường độc lập của hallucination: cách phân loại câu trả lời cần được định nghĩa; câu sai cũng có thể do bug query hoặc lỗi nguồn. Không nhân các tỷ lệ làm tròn với 314 rồi trình bày số nguyên như count gốc. Ví dụ 0,60 × 314 = 188,4 cho thấy đã mất độ chính xác.

Nguyên nhân số một mà tác giả nêu là LLM viết query sai hoặc không tuân thủ graph, dẫn đến không có thông tin. Một non-answer có thể là model thừa nhận thiếu bằng chứng, nhưng cũng có thể là pipeline truy vấn thất bại. Để đo độ tin cậy, nên báo query validity, execution success, evidence correctness, answer correctness, abstention reason và latency riêng. Bài đề xuất pre-prompting và LoRA như hướng cải thiện, không trình bày kết quả fine-tuning hoàn chỉnh cho chúng.

#### 2.U.10. Case Study 3 và Hình 7: “400 chu kỳ” là một mệnh đề có giao thức

![LinkedData Hình 7: điều kiện thử cycle life LG MJ1](assets/LinkedData_Fig_07.png)

**Vị trí:** PDF trang 11. Protocol mang tên Cyclelifecondition, gắn subject LG Chem INR18650 MJ1, Wikidata ID và citation datasheet. Parameters gồm Capacity 3,4; LowerCutoffVoltage 2,5 V; UpperCutoffVoltage 4,2 V.

Sequence đầu có 5 bước, lặp 400 lần: sạc 1,5 A đến 4,2 V → giữ 4,2 V đến khi dòng 0,100 A → nghỉ 600 s → xả −4 A đến 2,5 V → nghỉ 600 s. Sequence tham chiếu cycle_401_reference_test gồm sạc 0,5C đến 4,2 V → giữ 4,2 V đến 0,050 A → xả −0,2C đến 2,5 V, lặp một lần. Văn xuôi nói reference capacity test là C/5, tương ứng độ lớn 0,2C.

**Ví dụ tính bổ sung nếu Capacity = 3,4 Ah:** 0,5C là 1,7 A và 0,2C là 0,68 A. Dòng xả 4 A ở phần lặp tương ứng khoảng 1,18C theo giả định này. Mốc 80% của 3,4 Ah là 2,72 Ah; nếu dùng 3,5 Ah làm tham chiếu thì mốc là 2,80 Ah. Chính vì các phép tính thay đổi theo capacity reference, phải xác định nó trước khi so sánh cycle life.

Caption nói protocol xác định capacity chưa giảm xuống dưới 80% rated capacity ở reference test. Mã hiển thị điều kiện cycling và phép đo tham chiếu; không thấy trường kiểm tra `capacity_retention >= 0.8` hoặc logic pass/fail rõ trong đoạn mã. Vì vậy, protocol trong hình là cơ sở để thực hiện/diễn giải phép thử, chưa phải toàn bộ validator của tiêu chí tuổi thọ.

Trong bản v1, một dấu ngoặc kép cuối chữ Second hiển thị dạng typographic quote. Giữ nguyên hình trích nguồn, nhưng đừng mặc định đoạn này là JSON có thể chạy nguyên xi. Code dùng cho thực hành phải parse, validate, kiểm tra đơn vị và tham chiếu. Một lỗi trình bày không phủ định ý tưởng BCL, nhưng nó ngăn việc dùng hình như artifact executable đã xác minh.

Giá trị khoa học của case study nằm ở việc bóc tách điều kiện khỏi con số marketing: **400 cycles ở protocol P** không đồng nghĩa 400 cycles ở mọi nhiệt độ, DoD và C-rate. Bài không cung cấp trong hình một đường suy giảm thực nghiệm đủ để ước lượng uncertainty hoặc phân bố tuổi thọ qua nhiều mẫu cell.

#### 2.U.11. Hai hình bổ sung S1–S2: mở rộng query và phát hiện điều kiện ngầm

![LinkedData Hình S1: tìm các bài dùng INR21700 M50](assets/LinkedData_Fig_S1.png)

**S1, PDF trang 15:** câu hỏi tìm bài dùng INR21700 M50; query đi từ tên cell đến `schema:subjectOf`. Kết quả minh họa có ba DOI và dấu ba chấm, không phải danh mục exhaustive được hiển thị đầy đủ. Quan hệ `subjectOf` cho biết cell là đối tượng của tài liệu; **từ cấu trúc này riêng lẻ chưa suy ra bài đã thực nghiệm cell**, nếu repository chưa có quy tắc gán mạnh hơn. Câu trả lời nên diễn đạt theo nghĩa quan hệ được thu thập và mô tả quy trình manual verification.

![LinkedData Hình S2: lọc rated capacity 3–4 Ah](assets/LinkedData_Fig_S2.png)

**S2, PDF trang 15:** query lấy batteryName/manufacturerName, theo RatedCapacity đến numeric value rồi FILTER từ 3 đến 4. Điểm thuận lợi là người dùng không cần biết đường đi chi tiết trong graph. Điểm cần kiểm tra là **FILTER chỉ xét số, không xét đơn vị** trong mã hiển thị. Một nguồn ghi 3500 mAh có thể bị bỏ, hoặc số 3,5 theo loại đại lượng khác có thể gây sai nếu mapping type không đúng. Nếu toàn bộ kho đã chuẩn hóa Ah thì lọc này có thể hợp lệ; hình không tự chứng minh điều kiện đó. Query tốt hơn cần kiểm tra hoặc quy đổi unit và giữ provenance của conversion.

#### 2.U.12. Mục 4, khai báo cuối bài và giới hạn kết luận

Conclusion gọi công trình là proof of concept, nêu ba thành quả: paper database cho tìm toàn văn; structured datasheets trong graph; và LLM làm giao diện truy vấn. Tác giả gắn ba case studies với Findability, Accessibility/Reusability và Interoperability. Họ mời cộng đồng bổ sung và tiếp tục phát triển. Phần thực hiện trực tiếp hỗ trợ kết luận rằng chuỗi ứng dụng này khả thi trong các ví dụ và bộ câu hỏi được thử; nó chưa chứng minh độ bao phủ toàn thế giới hay tốc độ cải thiện battery discovery bằng một thử nghiệm đối chứng.

Acknowledgements ghi các nguồn tài trợ dự án; ORCID và CRediT phân công conceptualisation, methodology, software, data curation, validation, writing, supervision. Các khai báo này cho biết trách nhiệm công trình; không phải chỉ số hiệu quả hệ thống. Disclaimer ghi sử dụng GPT4-o1/OpenAI để cải thiện cách viết, sau đó tác giả kiểm tra và chịu trách nhiệm. Đó là việc dùng AI trong soạn thảo, cần phân biệt với model đang được đánh giá trong Hình 6.

Data availability trỏ đến [CellInfoRepository](https://github.com/phdechent/CellInfoRepository) và [BCL](https://github.com/phdechent/BCL); bản thảo nói code sẽ được chuyển sang institutional repository trước khi xuất bản. Vì ta đọc v1, không trình bày ý định chuyển kho như đã hoàn thành. Tài liệu tham khảo [15] nối trực tiếp với bài Clark 2022; [18] xác định nguồn domain-battery được truy cập năm 2024. Những phiên bản này là bối cảnh lịch sử, không mặc định tương đương bản đang hoạt động năm 2026.

**Nhận xét có thể bảo vệ:** ontology và linked data tạo được hạ tầng để query và truy vết thông tin; graph augmentation nâng accuracy của hai model có baseline trong bộ 314 câu hỏi; và protocol hóa cycle life làm rõ điều kiện áp dụng. **Nhận xét chưa thể bảo vệ từ bài này riêng lẻ:** ontology tốt hơn mọi baseline SQL/vector; graph loại hết hallucination; 80.000 bài là corpus toàn bộ pin; BCL đã điều khiển tương thích mọi cycler; và protocol của một cell cho phép kết luận tuổi thọ của một pack BESS.

#### 2.U.13. Câu hỏi tự kiểm tra và đáp án

1. **400 tệp và 80.000 bài là cùng một tập dữ liệu không?** Không. Tệp mô tả loại cell và corpus publications có vai trò khác nhau; liên kết DOI mới nối chúng.
2. **Vì sao có JSON-LD vẫn có thể lấy sai capacity?** Type, unit, điều kiện, cell identity hoặc provenance có thể bị gán sai. Serialization hợp lệ không kiểm tra hết nghĩa.
3. **R = 0,92 có nghĩa model trả đúng 92% không?** Không. Nó là tỉ lệ non-answer trong nhóm không đúng; accuracy của llama3.1 + RAG trên hình là 14%.
4. **Hình 5 trả 4,8 thì có đủ để nói 4,8 Ah không?** Binding hiển thị chưa đủ; cần unit từ một bằng chứng riêng đã xác minh.
5. **Hai cell cùng 400 cycles có so sánh trực tiếp được không?** Chỉ sau khi xem protocol, DoD, temperature, charge/discharge rates, ngưỡng capacity retention và reference measurement.
6. **Tác giả chứng minh retrieval graph hơn SQL chưa?** Không thấy thí nghiệm baseline SQL trong bản v1. LLM-only so sánh với graph-augmented LLM chưa tách riêng lợi ích ontology khỏi lợi ích cung cấp dữ liệu.
7. **Bài nêu lỗi query số một; tăng tri thức vật lý của LLM có chắc sửa được không?** Không. Cần schema grounding và kiểm tra query; lỗi thao tác graph khác với thiếu kiến thức pin.
8. **Tại sao giữ bất nhất 21700/18650 và 3,4/3,5 Ah trong bài giảng?** Vì chúng ảnh hưởng identity và reference value. Ghi nhận để kiểm tra nguồn tốt hơn việc sửa ngầm rồi mất dấu vết.


## 3. Phân tích và nhận xét chung

### 3.1. Ba nguồn giải quyết ba tầng của cùng một vấn đề

Đóng góp quan trọng nhất khi đọc cùng nhau là chuỗi **ngôn ngữ miền → hồ sơ phép thử → khai thác thông tin**. BattINFO làm rõ đối tượng pin, thành phần và đại lượng; BTO tổ chức các quá trình, thiết bị, môi trường và dữ liệu của thử nghiệm; LinkedData nối datasheet và tài liệu, cung cấp giao diện query và một mô tả protocol. Các tầng bổ trợ nhau. Sự hiện diện của cả ba chưa tự tạo một hệ thống đã tích hợp hoặc đã kiểm chứng end-to-end.

| Tiêu chí | BTO [B] | BattINFO trong Clark [C] | Ứng dụng LinkedData [L] |
|---|---|---|---|
| Loại công trình | Ontology ứng dụng và case study | Review, giải thích nền và snapshot ontology | Proof of concept và một đánh giá hỏi đáp |
| Câu hỏi trung tâm | Biểu diễn thử nghiệm pin và các phụ thuộc như thế nào? | Dùng ngôn ngữ chung nào để mô tả dữ liệu pin? | Khai thác ngôn ngữ ấy trong dữ liệu, query và protocol ra sao? |
| Đơn vị trọng tâm | Process, sample, instrument, calibration, result | Cell, component, electrochemistry, quantity | Cell type record, publication, query, cycling procedure |
| Kết quả trực tiếp | Mô hình, CQs, ví dụ separator, truy vấn, QA ontology | Khái niệm, định nghĩa, alignment, ví dụ kiến trúc | 400 files, corpus >80.000 publications, case studies, 314 questions |
| Loại hình/bảng | Sơ đồ lớp/cá thể và screenshot công cụ | Sơ đồ khái niệm, định nghĩa, domain alignment | Sơ đồ pipeline, code protocol, screenshot query và chart |
| Giới hạn quan trọng | Ví dụ giới hạn; query/versions/imports ảnh hưởng tái lập | Review chưa có benchmark downstream đối chứng | RAG chưa cô lập tác dụng ontology khỏi việc cung cấp dữ liệu |

Không xếp bài nào “hay hơn” chỉ bằng số hình hoặc quy mô graph. BTO cụ thể hơn trong việc ghi chép phép thử; Clark rộng hơn về lý do thiết kế và nền điện hóa; Dechent tiến thêm về sử dụng thực tế và đo accuracy trong một setting cụ thể. Tiêu chí đánh giá phải phù hợp câu hỏi của từng loại công trình.

### 3.2. Vì sao đây không chỉ là đổi tên cột dữ liệu?

Một bảng có cột voltage, capacity và temperature giúp đọc số, nhưng còn thiếu quan hệ: temperature là ambient, cell surface hay chamber setpoint? Capacity là rated hay measured? Voltage là hardware range hay điện áp cuối bước? Object property nối đúng những đối tượng này; type của quantity phân biệt nghĩa; unit xác định cách tính; provenance cho phép quay lại nguồn.

**Ví dụ bổ sung:** hai nguồn cùng ghi 25 °C. Nguồn A là nhiệt độ phòng trong high-voltage separator test; nguồn B là setpoint của chamber trong cycling test. Chuỗi chữ và giá trị có thể giống, nhưng điều kiện thực nghiệm chưa tương đương. Nếu gộp cả hai thành `temperature=25`, hệ thống dễ đưa ra so sánh không có căn cứ. Ontology có ích khi mô hình hóa và sử dụng những khác biệt đó trong query/validation, không chỉ khi gắn một IRI lên trường số.

Ngoài ra, ontology giữ được phân tầng cell/pack và type/instance. Một `BatteryCell` là lớp; một model cell thương mại là mô tả kiểu sản phẩm; cell mang serial C001 là mẫu vật. Dữ liệu ageing của C001 không được biến thành cam kết tuổi thọ cho mọi sản phẩm cùng model; dữ liệu cell không tự chuyển thành dung lượng pack BESS. Nếu không có quan hệ thành phần, cấu hình nối tiếp/song song, điều kiện và sự không đồng nhất giữa cell, phép chuyển này không đủ căn cứ.

### 3.3. Năm tầng đánh giá cần tách biệt

| Tầng đánh giá | Câu hỏi | Ví dụ bằng chứng | Điều không suy ra được |
|---|---|---|---|
| Truy cập và FAIR metadata | Có định danh, giấy phép, truy cập, mô tả lại được không? | FOOPS, annotations, repository | Độ đúng của số đo hoặc hiệu quả AI |
| Cấu trúc và logic ontology | Parse được, nhất quán, lớp satisfiable không? | Parser, reasoner, OOPS | Dữ liệu đủ để trả mọi CQ |
| Tính đủ của dữ liệu | Có sample/unit/calibration/conditions theo yêu cầu không? | Validation trên records | Giá trị thực sự đúng ngoài đời |
| Năng lực nghiệp vụ | Query đúng, retrieval đúng, câu trả lời có nguồn không? | CQ answers, query/answer metrics | Tốt hơn mọi baseline hoặc mọi miền |
| Giá trị khoa học/thực tiễn | Giảm thời gian, giảm lỗi, cải thiện quyết định không? | Thí nghiệm đối chứng thực tế | Được chứng minh chỉ vì graph chạy |

BTO báo FOOPS 100% và không phát hiện pitfall qua OOPS trong cấu hình trình bày. Đây là kết quả công cụ theo các tiêu chí được kiểm tra; **100% không phải độ chính xác mọi fact**, “no pitfalls” không phải bằng chứng ontology hoàn hảo. Clark trình bày lý do ontology hữu ích; review không có nghĩa đã chứng minh causal benefit. Dechent có benchmark 314 câu hỏi, nhưng chưa đánh giá mọi dạng người dùng và mọi snapshot dữ liệu.

### 3.4. Ba ngộ nhận về OWL và truy vấn

**Ngộ nhận 1: khai báo `hasPart some Electrode` buộc tệp chứa sẵn một electrode cụ thể.** OWL theo open-world semantics có thể thỏa mãn existential bằng đối tượng chưa được đặt tên trong dữ liệu. Một reasoner chấp nhận ontology không tương đương một record đã có đủ metadata để query. Nếu nghiệp vụ yêu cầu electrode ID, hãy dùng kiểm tra completeness riêng. Ví dụ SHACL hoặc validator là phần bổ sung thiết kế, không phải tính năng được ba bài này đánh giá đầy đủ.

**Ngộ nhận 2: domain/range là điều kiện chặn nhập dữ liệu.** Trong RDFS/OWL, chúng chủ yếu cho phép suy type. Nếu gán quan hệ không phù hợp, hệ thống có thể suy ra type không mong muốn thay vì từ chối ngay. Cần disjointness, reasoning thích hợp hoặc shape validation để phát hiện các trường hợp cần báo lỗi; phải mô tả rõ ai thực hiện bước ấy.

**Ngộ nhận 3: query có kết quả là bằng chứng model đúng.** Query thiếu ràng buộc type có thể trả cả thuộc tính hardware dưới tên sample. Ngược lại, query rỗng có thể do prefix/version, imports, thiếu assertions, chưa bật inference hoặc điều kiện FILTER, không chứng minh đối tượng thực tế không có thuộc tính. Đọc query phải theo pattern bindings và tập dữ liệu được nạp, không chỉ caption.

### 3.5. Những điểm cần kiểm tra lại trong nguồn

| Quan sát nguồn | Mức kết luận hợp lý | Cách xử lý học thuật |
|---|---|---|
| BTO Fig.10 hiện các thuộc tính hardware trong query mang mô tả sample | Query minh họa có thể rộng hơn ý định caption | Phân tích type constraint và đường graph; không quy lỗi cho ontology toàn bộ |
| BTO Fig.3 hiển thị một equivalence liên quan Fixture/OutputCable | Một cam kết equivalence mạnh đáng kiểm tra theo version | Đối chiếu TTL/IRI, định nghĩa và intention; không tự thay bằng subclass |
| Clark dùng câu oxidation/cathode, reduction/anode trong phần electrode | Có dấu hiệu đảo vai trò trong câu nguồn | Giữ nguyên bằng chứng, giảng đúng oxidation ở anode/reduction ở cathode; phân biệt charge/discharge |
| Dechent Case Study1 nói INR21700 MJ1 nhưng link tệp INR18650 MJ1 | Bất nhất định danh hiển thị | Không suy model mới; cần source records và lịch sử repository |
| Dechent Fig.3 là 3,5 Ah, Fig.7 Capacity là 3,4 | Hai giá trị cùng cell label chưa được giải thích hết | Không hợp nhất; lưu loại capacity, revision và điều kiện |
| Dechent Fig.5/S2 không SELECT/filter unit trong mã hiển thị | Đơn vị có thể phụ thuộc chuẩn hóa ở nơi khác | Xác minh context/unit, không thêm đơn vị từ trí nhớ |
| Clark main text dẫn S1 cho hai nội dung; SI chưa tải được | Chưa biết lỗi cross-reference hay bảng thực tế chứa gì | Đánh dấu chưa xác minh, không dựng SI giả |

Các quan sát này giúp luyện đọc kỹ. Một sai sót trình bày cụ thể không phủ định mọi đóng góp, nhưng cũng không nên bị bỏ qua vì công trình có uy tín. Với lỗi logic hoặc query, mức ảnh hưởng cần được đo bằng artifact và thí nghiệm phù hợp.

### 3.6. Tái lập BTO: phải so sánh đúng thứ

Một screenshot Stardog gồm query, vài cột binding và elapsed time chỉ chứng minh hình hiển thị trạng thái ấy. Tái lập cần source snapshot, ontology/version IRI, imported closure, dữ liệu cá thể, query text đầy đủ, engine version và inference configuration. Query RDFLib chạy trên RDFS của một bộ TTL không tự tương đương Stardog 7+ SL trong bài.

Kiểm tra lại nguồn đang có cho thấy bộ expected T04 của workspace dựa trên Hình 9–11, với số dòng hiển thị 3/8/6. Đây là transcription độc lập có giới hạn cho ô trống, dấu ba chấm và ký tự micro-unit. Không coi nội dung screenshot là RDF serialization: cách UI hiển thị literal có thể ẩn datatype/language tag; một tên bị cắt không cho full IRI.

`DISTINCT` loại bindings giống hệt sau projection, không hợp nhất mọi chuỗi nhìn giống. `ORDER BY` đổi thứ tự, không tự đổi số dòng. Từ thiếu DISTINCT không được suy ngay nguyên nhân mọi chênh lệch count. Hãy so full RDF terms, language tags, datatype, imported data và namespace trước. Một query không parse từ chữ trong hình có thể là lỗi chép hoặc presentation; không suy rằng engine tác giả đã thất bại.

**Giới hạn bài giảng:** không chạy lại Stardog hay xác nhận full reproduction trong task này; mục tiêu là phân tích bài và vật chứng hiển thị. Tình trạng dự án tái lập cần xem các logs/manifests hiện hành; phần bài giảng không thay đổi baseline query hoặc sửa dữ liệu để khớp hình.

### 3.7. Ví dụ tích hợp xuyên suốt: một phép thử có đủ truy vết

Ví dụ sau **do người biên soạn tạo**, không phải dữ liệu thực nghiệm trong ba bài. Đối tượng là cell mẫu C001, có product type P01 và datasheet D01 công bố rated capacity 3,4 Ah. Protocol P_cycle đặt CC 1,5 A đến 4,2 V, CV đến 0,1 A, rest 600 s, discharge 4 A đến 2,5 V. Không coi đây là hướng dẫn thực hiện ngoài đời; ta dùng các trường để học mô hình dữ liệu.

**Bước 1, định danh bằng BattINFO:** ghi rõ C001 là sample instance, P01 là kiểu sản phẩm, manufacturer record M01 là tổ chức. Gắn RatedCapacity cho công bố D01; MeasuredDischargeCapacity của C001 cần là thuộc tính kết quả riêng. Giữ vật liệu electrode, electrolyte và form factor ở mức nguồn có, không suy stoichiometry từ nhãn chemistry chung.

**Bước 2, mô tả phép thử bằng BTO:** tạo characterization method T001; kết nối sample preparation SP001, calibration CAL001 và measurement MEAS001 bằng lớp/quan hệ BTO đã kiểm tra. Data processing DP001 cần tái sử dụng CHAMEO hoặc extension phù hợp được kiểm tra riêng; không coi đây là một task BTO đã được minh họa đầy đủ ở Hình 1/13. Nhận diện instrument I001, environment E001, operator và algorithm khi có nguồn. Thời điểm calibration phải có provenance; ghi một quan hệ thời gian chưa đủ để chứng minh thiết bị đang đạt độ chính xác.

**Bước 3, ghi protocol bằng ngôn ngữ kiểu BCL:** một sequence có loại bước, trị số, unit, termination, repeat và tham chiếu parameter. Phải phân biệt mô tả kế hoạch và sự kiện thực thi. Protocol nói “400 repeats” chưa chứng minh lab đã thực hiện đủ 400; execution log cần ghi actual steps, interruption và deviation.

**Bước 4, kết nối dữ liệu:** raw.csv là dữ liệu đo, processed.csv là kết quả thuật toán, analysis report là diễn giải. Mỗi tệp có định danh, hash, thời điểm và liên kết nguồn. Hash chứng minh nhận diện bytes, không chứng minh sensor không lỗi; graph link chứng minh đường truy vết đã khai báo, không chứng minh quan hệ vật lý đúng.

**Bước 5, đặt câu hỏi:** “Dung lượng C001 sau 400 cycles là bao nhiêu?” Chỉ trả được khi có measurement/reference test đúng checkpoint, loại capacity và unit. “C001 đạt 80% không?” cần baseline capacity được xác định. “Pack BESS dùng P01 sẽ sống bao lâu?” không đủ dữ liệu chỉ từ một cell mẫu; không chuyển kết luận cell sang pack.

**Phép tính bổ sung:** nếu measured capacity tại reference test là 2,80 Ah và baseline 3,40 Ah thì retention = 2,80/3,40 ≈ 82,35%. Nếu baseline là một phép đo ban đầu 3,30 Ah thì retention ≈ 84,85%. Cùng numerator nhưng denominator khác cho kết quả khác. Chọn baseline theo tiêu chí thử nghiệm và nguồn, không theo con số khiến kết quả đẹp.

### 3.8. Bài tập so sánh: ba kết luận thay cho một câu trả lời cứng

Xét các records giả định:

| Record | Đối tượng | Kết quả | Điều kiện | Metadata còn thiếu |
|---|---|---|---|---|
| A | Cell model P01, sample A1 | 400 cycles đến 80% | 25 °C, protocol PA, reference C/5 | Không thiếu trong phạm vi yêu cầu |
| B | Cell model P02, sample B1 | 500 cycles đến 80% | 25 °C, protocol PB, discharge 2C | PA/PB khác, không có căn cứ hiệu chỉnh |
| C | Cell model P01, sample C1 | 450 cycles | Ghi “room temperature” | Ngưỡng retention, DoD, reference rate |
| D | Cell model P01, sample D1 | 410 cycles đến 80% | 25 °C, protocol PA, reference C/5 | Chưa có thông tin uncertainty và số mẫu |

**A với B:** không kết luận B tốt hơn về tuổi thọ chỉ vì 500 > 400; khác protocol làm phép so trực tiếp không được hỗ trợ. **A với C:** thiếu metadata để quyết định; kết luận là chưa đủ thông tin. **A với D:** có thể đặt cạnh nhau về điều kiện khai báo, nhưng 410 > 400 chưa chứng minh khác biệt có ý nghĩa hoặc tính tổng quát nếu thiếu replication và uncertainty.

Ba kết luận **có thể so trong phạm vi xác định / điều kiện khác không hỗ trợ so trực tiếp / chưa đủ thông tin** là quy tắc dạy học bổ sung. Ba bài không cùng công bố một benchmark chuẩn cho chính bài toán phân loại này. Nếu phát triển thành nghiên cứu, bạn phải định nghĩa decision rules, gold labels và protocol đánh giá riêng.

### 3.9. Thiết kế thí nghiệm để đo ích lợi thực sự của ontology

Nếu hỏi “ontology giúp gì cho nghiên cứu của tôi?”, không chỉ dựng graph rồi chụp giao diện. Hãy xác định tác vụ có đầu ra đo được, chẳng hạn tìm các phép thử có cùng model cell, đúng loại capacity và điều kiện tương thích; hoặc trả câu hỏi có bằng chứng, từ chối khi thiếu điều kiện quan trọng.

Một thiết kế **đề xuất bổ sung** giữ corpus, records, question set, model và context budget cố định. So các cách truy hồi/biểu diễn: full-text hoặc hybrid RAG; SQL trên cùng facts; graph retrieval với ontology; graph không có experimental conditions; graph không dùng expansion theo taxonomy. SQL cần được cung cấp metadata tương đương để phép so công bằng. LLM-only là baseline kiểm tra vai trò external evidence nhưng chưa cô lập riêng tác dụng ontology.

Đo recall/precision truy hồi bằng chứng, correctness từng fact, correctness quyết định so sánh, tỷ lệ phát biểu không có nguồn, query success, valid abstention, thời gian và chi phí. Tách lỗi corpus thiếu nguồn khỏi lỗi extractor, mapping, retrieval, query generator và prose generator. Dùng domain-reviewed labels; nếu dùng LLM hỗ trợ tạo câu hỏi, người kiểm tra cần kiểm tra answerable/unanswerable và provenance, không để model tự chấm chính nó làm ground truth duy nhất.

Giữ các tập train/dev/test tách theo paper hoặc product family khi có nguy cơ trùng nguồn; không cho ví dụ prompt làm lộ đáp án test. Ghi exact model ID/version và ngày gọi API cho phần model, exact query và inference config cho phần graph. Đánh giá trên snapshot cố định rồi mới khảo sát độ bền khi phiên bản thay đổi.

### 3.10. Nhận xét về tính mới, độ mạnh và khả năng ứng dụng

**BTO:** đáng học ở cách lấy yêu cầu công nghiệp thành CQs và nối ontology ứng dụng với EMMO/CHAMEO. Điểm mạnh là mô hình process và phụ thuộc thử nghiệm tương đối cụ thể; rủi ro là dễ đọc ví dụ separator như bằng chứng bao phủ mọi test hoặc mọi hệ pin. Các phép đo đánh giá ontology chưa thay thế thí nghiệm về giảm lỗi QC.

**Clark/BattINFO:** đáng học ở chuẩn hóa khái niệm điện hóa theo nguồn có thẩm quyền, nhận diện phần chung giữa vật liệu, đo lường và mô hình, cùng yêu cầu phát triển cộng đồng. Điểm mạnh là làm rõ ý nghĩa trước khi viết schema. Giới hạn là snapshot sớm và review, nên cần xem phiên bản artifact khi triển khai; định nghĩa và kế hoạch phát triển không tự là hệ thống đã vận hành hoàn chỉnh.

**Dechent/LinkedData:** đáng học ở việc đưa dữ liệu cấu trúc ra các case study và một đánh giá model có mẫu số rõ. Bài cho thấy external structured evidence giúp hai model có baseline trong 314 câu hỏi. Giới hạn là thành phần dữ liệu, graph, ontology và prompting chưa được tách hết; non-answer nhiều vẫn phải phân biệt với độ đúng cao; interoperability BCL còn bước triển khai tiếp.

Với Project 3, vai trò hợp lý là BTO làm xương sống hồ sơ thử nghiệm, BattINFO/domain-battery hỗ trợ các đối tượng và đại lượng đúng nghĩa, và bài 2024 làm mẫu thiết kế truy cập/linked data. Đây là gợi ý kiến trúc, không phải tuyên bố mapping BTO–BattINFO hiện tại đã tương thích. Hãy kiểm tra namespace/version/imports rồi làm một lát nhỏ có nguồn đầy đủ trước khi mở rộng sang BESS.

### 3.11. Teach-back: tự giảng lại trong 10 phút

1. Trình bày một khác biệt giữa rated capacity và measured capacity bằng hai records có provenance.
2. Vẽ đường sample → characterization → calibration/instrument/environment → data → processing/result; nói rõ nhánh nào lấy từ BTO, nhánh nào là ví dụ bổ sung.
3. Giải thích anode/cathode theo phản ứng, rồi positive/negative electrode theo sạc/xả.
4. Dùng Hình 6 Dechent để giải thích vì sao 92% robustness không phải 92% accuracy.
5. Chỉ ra một hình có mô hình khái niệm, một screenshot có kết quả query, và một chart có số liệu đánh giá; nói chúng hỗ trợ ba loại kết luận nào.
6. Chọn một claim bạn chưa chấp nhận và chỉ ra artifact/thí nghiệm cần có để kiểm tra.

**Tiêu chí tự đánh giá:** bạn phải nói đúng đối tượng, mẫu số, đơn vị, điều kiện, provenance và giới hạn. Nhớ tên class hoặc số hình chưa đủ. Nếu không giải thích được một kết luận bằng một đường bằng chứng cụ thể, hãy quay lại phần tương ứng của nguồn.

### 3.12. Glossary dùng cho cả bài giảng

| Thuật ngữ | Diễn giải trong bài giảng | Dễ nhầm với |
|---|---|---|
| Ontology | Mô hình hình thức về khái niệm/quan hệ/axiom của miền | Một danh sách thuật ngữ hoặc toàn bộ dữ liệu thực nghiệm |
| Knowledge graph | Tập thực thể/quan hệ và dữ liệu được biểu diễn dạng graph | Ontology schema riêng lẻ |
| IRI | Định danh tham chiếu tài nguyên | Nhãn đọc được hoặc một URL luôn tải được |
| Class / instance | Loại đối tượng / đối tượng cụ thể | Product type / sample nếu không phân biệt thêm |
| Subclass | Bao hàm lớp theo nghĩa logic | Part-of hoặc giống nhau về chuỗi chữ |
| Equivalent class | Hai lớp có cùng extension theo axiom | Tương tự hoặc mapping gần nghĩa |
| Object property | Quan hệ giữa các đối tượng | Cột numeric literal |
| Datatype property | Quan hệ từ đối tượng đến literal | Một đại lượng đã có đầy đủ unit/conditions |
| Measurement | Quá trình thu nhận/so sánh quan sát theo phương pháp | Kết quả số hoặc protocol dự định |
| Quantity / unit | Đại lượng / đơn vị biểu diễn đại lượng | Hai đại lượng cùng chiều là cùng nghĩa |
| Provenance | Thông tin nguồn và quá trình tạo dữ liệu | Một link trang web chung không chỉ đúng fact |
| Calibration | Thiết lập/kiểm tra quan hệ đo với chuẩn theo quy trình | Cam kết vĩnh viễn rằng mọi lần đo đều chính xác |
| Protocol / execution | Quy trình dự kiến / diễn biến đã thực hiện | Cùng một chuỗi thao tác nếu có deviation |
| FAIR | Nguyên tắc Findable, Accessible, Interoperable, Reusable | Open access hoặc chứng nhận physical truth |
| RAG | Cung cấp dữ liệu ngoài cho quá trình trả lời của model | Bảo đảm không hallucinate |
| CQ | Câu hỏi năng lực định hướng yêu cầu ontology | Một benchmark đã được đáp ứng đầy đủ tự động |

### 3.13. Checklist đọc lại toàn văn và vật chứng

Trong tài liệu đi kèm, `asset_inventory.json` nối từng hình/bảng đến file gốc, số trang, vùng trích và hash. Gallery mở được hình kích thước lớn; với taxonomy và graph cuối BTO, nên phóng to thay vì chỉ đọc hình thu nhỏ trong PDF bài giảng. Cả năm bảng gốc được giữ toàn bộ vùng nội dung để không mất hàng hoặc ghi chú.

Để đọc lại một claim, tìm đoạn trong bài giảng → xem citation [B]/[C]/[L] và số trang → xem hình/bảng → đối chiếu nguyên trang PDF. Để triển khai một class/property, bước tiếp theo mới là kiểm tra IRI và axioms trong phiên bản ontology chọn. Để sử dụng một số đo hoặc kết luận khoa học, cần kiểm tra dataset và conditions, không dừng ở hình sơ đồ.

Supporting Information riêng của Clark chưa được phân tích toàn văn. Những giải thích FAIR, EMMO hoặc units do bài giảng bổ sung không được gán là nội dung đã trích từ Tables S1–S5. Khi có SI, cần thêm bản gốc và mở rộng inventory/coverage, không đổi nhãn “chưa xác minh” thành “đã kiểm tra” chỉ dựa vào tham chiếu của main text.