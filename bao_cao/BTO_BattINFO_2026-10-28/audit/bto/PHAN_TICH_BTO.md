# Đọc toàn văn và phản biện Battery Testing Ontology

Ngày kiểm: 28/10/2026. Nguồn chính: Pierluigi Del Nostro và cộng sự, *Battery testing ontology: An EMMO-based semantic framework for representing knowledge in battery testing and battery quality control*, Computers in Industry 164 (2025), 104203. [DOI bài báo](https://doi.org/10.1016/j.compind.2024.104203). Bài được accepted ngày 26/10/2024, online 08/11/2024; năm volume là 2025, do đó DOI có 2024 không phải sai năm tài liệu.

Đã đọc đủ **16/16 trang PDF**, toàn bộ section 1-8, Table 1 và 13 hình. Đã kiểm lại PDF gốc và bản sao cùng SHA-256 `82c34c7d36167e8fb7c8eec670659d67dc6850ccedaef17c11284c9bc87cd4ea`. Cả **14 crop hình/bảng** khớp hash inventory và khớp từng pixel với render lại trực tiếp từ PDF hôm nay. Đối với trang 13-14, nội dung sơ đồ được kiểm bằng ảnh đúng chiều vì text extraction không giữ thứ tự chữ trong hình xoay. Bằng chứng: [source_audit.json](source_audit.json), [ảnh toàn bộ trang nguồn](source_pages_contact.png).

## 1. Luận điểm cần nói đúng ngay từ đầu

BTO cung cấp **mô hình ngữ nghĩa cho quá trình thử nghiệm pin**: thử cái gì, bằng thiết bị nào, chuẩn bị ra sao, ở môi trường nào, dùng tham số nào và tạo ra dữ liệu gì. Thế mạnh của bài là liên kết thông tin thử nghiệm với thuật ngữ chung, tổ chức bằng chứng metrology và truy vấn bằng SPARQL. BTO không trình bày thuật toán tối ưu điều độ BESS, không chứng minh giảm chi phí vận hành một tỷ lệ cụ thể và không tự sinh mô hình vật lý từ các triple.

Ba tầng cần phân biệt trong buổi báo cáo:

1. **Ontology và inference**: định nghĩa loại thực thể, quan hệ, các tiên đề và hệ quả logic; ví dụ một quan hệ cụ thể thuộc quan hệ thông số phần cứng tổng quát.
2. **Kiểm tra dữ liệu/quy tắc ứng dụng**: yêu cầu một hồ sơ phải có nguồn, đơn vị, đúng đối tượng, còn hiệu lực; thiếu thông tin có thể trả về chưa đủ bằng chứng. Đây không tự động là chức năng của OWL open-world.
3. **Bộ điều khiển/optimizer**: tính toán lịch sạc-xả, chi phí, đỉnh tải, hay chọn phép thử theo hàm mục tiêu và ràng buộc số. Tầng này phải được viết, kiểm thử và đánh giá riêng.

Một hệ rule-based được chuẩn hóa đầy đủ có thể cho cùng quyết định với hệ ontology trên cùng thông tin. Đóng góp có thể kiểm chứng của ontology là giảm chi phí tích hợp, làm rõ ngữ cảnh, truy nguyên và phát hiện dữ liệu thiếu/sai nghĩa; không nên dựng baseline cố ý yếu rồi gán toàn bộ chênh lệch cho OWL.

## 2. Phân tích lần lượt từng section

### Section 1 - Introduction (PDF trang 1-2)

Bài đặt vấn đề từ sự đa dạng chemistry, loại cell và ứng dụng khiến BMS và thiết kế thử nghiệm khó chia sẻ kiến thức. Cách giải quyết được chọn là một application ontology để diễn đạt kiến thức thử nghiệm pin một cách thống nhất. Các phép thử được nhắc đến gồm EIS, tự phóng điện và cao áp lớp phân cách. BTO mô tả hardware, cơ cấu gá, hiệu chuẩn và tham chiếu dữ liệu điện theo thời gian.

Ví dụ công nghiệp cụ thể là chuẩn bị thử cao áp separator: độ dày separator liên quan yêu cầu mức điện áp, thiết bị cần đáp ứng thông số điện áp và độ chính xác. Đây là **động lực cho việc liên kết metadata**, chưa phải một mô hình số đã xác định được điện áp tối ưu cho mọi separator. Bài không công bố hàm chuyển `độ dày -> điện áp thử tối ưu` hay benchmark lựa chọn thiết bị tự động.

Vị trí của BTO nằm dưới EMMO và các domain ontology CHAMEO, BDO, EDO. Luận điểm học thuật là tái sử dụng hệ khái niệm chung thay vì đặt tên bảng cục bộ. Tuy vậy, việc cùng nằm trong hệ sinh thái không tự chứng minh imports tương thích hoặc mọi equivalence đều hợp lệ ở phiên bản đang dùng.

**Câu nói khi thuyết trình:** “BTO làm cho một kết quả đo có bối cảnh và có đường đi về thiết bị, mẫu, môi trường. Bước tính toán điều khiển sẽ phải xây bên trên lớp mô tả đó.”

### Section 2 - Related work (PDF trang 2-3)

Bài khảo sát ontologies cho battery data, truy xuất nguồn gốc sản xuất, SoC, disassembly và liên kết hệ thống tòa nhà-lưu trữ năng lượng. BattINFO được trình bày như ontology giao diện, tích hợp domain battery, electrochemistry và chemical substances; CHAMEO giúp mô tả đặc trưng hóa vật liệu. Điểm khác của BTO là làm rõ **thử nghiệm điện và metrological traceability**, không chỉ taxonomy loại pin hay lịch sử sản xuất.

Cần đọc phê phán cách bài diễn đạt phạm vi “full value chain”: đó là tham vọng sử dụng metadata thử nghiệm xuyên các giai đoạn, trong khi use case thực nghiệm trong Section 6 là thử cao áp separator. Không được suy ra bài đã chạy cả ước lượng SoH module/pack hay định tuyến second-life. Table 1 còn loại CQ11 về phân loại mẫu khỏi phạm vi.

Từ phần này, hướng phát triển hợp lý là kết nối kết quả thử với hồ sơ pin/BESS, giữ quá trình đo và định nghĩa đại lượng của BTO/BattINFO, rồi đánh giá tác dụng khi các đối tượng, đơn vị hoặc điều kiện không đồng nhất. Một contribution “thêm LLM + graph” đơn thuần chưa giải quyết câu hỏi học thuật đó.

### Section 3 - Competency questions và phạm vi (PDF trang 3-4)

Yêu cầu được xây cùng đối tác công nghiệp, dựa trên use case và metadata MATLAB/JSON. Bài sử dụng 11 competency questions (CQ) theo hướng tiếp cận LOT để gắn nhu cầu miền ứng dụng với lựa chọn mô hình. **8 CQ được đánh dấu Yes và 3 CQ No (CQ6, CQ9, CQ11)**. Đây là nhãn phạm vi, không phải accuracy hay kết quả 8/8 câu hỏi đã kiểm thử đạt.

| CQ | Nghĩa và cơ chế trong BTO | Ranh giới phải giữ |
|---|---|---|
| CQ1 | Đại lượng đang đo: `CurrentData`, `VoltageData`, `TimeData` và dataset liên quan | Danh sách câu hỏi có power, impedance, capacitance nhưng bài nói chưa mô hình các đại lượng này; nhiệt độ môi trường khác tín hiệu nhiệt độ cell |
| CQ2 | Đại lượng đo được lựa chọn thể hiện qua loại trace và tham chiếu dataset | Thông số giới hạn của thiết bị không phải dữ liệu đo của mẫu |
| CQ3 | Quá trình hiệu chuẩn, thiết bị, nguồn tham chiếu và dữ liệu đầu ra | Có ngày hiệu chuẩn không đồng nghĩa hiệu chuẩn đạt/còn hiệu lực; các cá thể công khai chưa có đầy đủ quá trình |
| CQ4 | `CurrentSpecification`, `VoltageSpecification` và đặc tính hardware | Cần phân biệt resolution/minimum current với operating current limit; không suy ra ngưỡng an toàn BESS |
| CQ5 | `MaxVoltage`, `EndTime`, `SamplingTime`, `Accuracy` của lần đo | Schema có lớp không có nghĩa use-case graph đã có đủ giá trị/đơn vị; `EndTime` không tự là duration |
| CQ6 (No) | Cell/module/pack và bản chất single/multilayer giao cho domain battery | BTO không giải quyết đầy đủ cấu trúc BESS; không gán Cell1 từ một tên file |
| CQ7 | Chuẩn bị mẫu, holder/fixture, cable/connector, raw/prepared state | Quan hệ part-of không chứng minh cách mắc điện đúng hay có sơ đồ wiring hoàn chỉnh |
| CQ8 | Độ dày separator biểu diễn bằng đặc trưng `emmo:Height` nối từ mẫu | `Height` là lớp đặc trưng, `hasProperty` là quan hệ; cần nguồn để diễn giải height là thickness |
| CQ9 (No) | Ảnh hưởng của lực/áp suất fixture lên kết quả cần mô hình vật lý/toán | Áp suất môi trường 102 kPa không phải áp lực ép fixture và không chứng minh quan hệ nhân quả |
| CQ10 | Môi trường có nhiệt độ, độ ẩm, ánh sáng, áp suất | Air/noise chưa được mô hình; query Hình 9 chỉ lấy ba thuộc tính số và bỏ room light dạng chuỗi |
| CQ11 (No) | Chất lượng good/medium/bad sau hậu xử lý chưa có trong BTO | Cần rule/model, ngưỡng và nhãn tham chiếu; không tự phân loại từ một dòng điện/điện áp |

Table 1 là điểm tựa mạnh khi trả lời câu hỏi của giảng viên: BTO có taxonomy cho dữ liệu thử nghiệm, nhưng ảnh hưởng vật lý và đánh giá chất lượng sau đo không thuộc đóng góp đã đánh giá trong bài. Register hiện tại của dự án giữ nguyên nhãn phạm vi này và chưa xác nhận toàn bộ CQ như một test suite.

### Section 4 - Alignment với ontologies (PDF trang 3-6)

**4.1 EMMO (trang 4).** Tầng nền tảng cung cấp cách nhìn đối tượng/quá trình theo không-thời gian, quan hệ phần-tổng và nhân quả; quantity, unit, data và các “perspective” tạo cơ sở chia sẻ nghĩa. Việc tái sử dụng quan hệ có tiên đề mạnh cần đúng mô hình metrology; dùng lại một cá thể unit không đúng ngữ cảnh có thể kích hoạt gộp đối tượng ngoài ý muốn.

**4.2 CHAMEO (trang 4-5).** Tầng domain cho characterization: method, sample preparation, measurement, calibration, instrument, raw data, environment, operator, lab, accuracy. BTO chuyên biệt hóa những khái niệm này. Lợi ích là một phép thử battery có thể được đọc như một characterization method mà vẫn giữ đặc thù hardware và sample.

**4.3 BDO (trang 5-6).** Mô tả battery systems, materials, methods và data. BTO dùng `Battery`, `BatteryMeasurement`, `BatteryTimeSeriesDataSet`. Phân loại cell/module/pack cần nguồn ở tầng domain, đúng với CQ6 ngoài phạm vi BTO.

**4.4 EDO (trang 6).** Cung cấp electrochemical systems/materials/methods/data, ví dụ `FormFactor`, `OutputCable`. Các lớp/quan hệ ngoài BTO xuất hiện trong sơ đồ dùng prefix riêng; không nên ghi tất cả là thuật ngữ BTO.

**Kiểm tái lập hiện nay:** phải khóa cả commit và version IRI. Tập imports lịch sử có 52 mục IRI, 51 tham chiếu có tệp, 49 repo/commit/path và 47 nội dung hash khác nhau; còn 3 mục khác declared IRI và 1 import chemicalsubstance thiếu. Không được gọi đây là author-identical import closure. Các con số này là kiểm tra artifact của dự án, không phải kết quả công bố của bài.

### Section 5 - Structure, formalisms và thành phần (PDF trang 6-8; hình trang 5, 7, 9-10, 13)

Bài phân biệt `owl:Class`, `owl:ObjectProperty` và datatype property. Các đặc trưng như độ dày hay thông số dòng được reify thành đối tượng có giá trị, đơn vị và ngữ cảnh. Ví dụ “mẫu -hasProperty-> đối tượng Height -hasNumericalValue-> 23” khác một cột `height=23` không có unit/source.

**5.1.1 BatteryCharacterizationMethod.** Method gồm các task calibration, sample preparation và measurement, nối bằng `hasTask`; `hasNext` thể hiện thứ tự trước-sau. Hình 1 mô tả calibration và preparation, nếu thực hiện, xảy ra trước measurement. OWL/RDF ghi được thứ tự nhưng không tự bảo đảm phần mềm đã thực hiện task đúng lúc; điều đó cần log và validation.

![Hình 1 gốc của BTO: các lớp và quan hệ mô tả quy trình thử nghiệm pin](../../../../bai_giang_bto_battinfo/assets/BTO_Fig_01.png)

*Ảnh gốc Fig. 1, PDF trang 5: quy trình thử nghiệm và các task hiệu chuẩn, chuẩn bị mẫu, đo lường. Del Nostro et al., 2025; DOI: 10.1016/j.compind.2024.104203. Crop nguyên bản, CC BY-NC-ND 4.0.*

**5.1.2 CalibrationForBatteryCharacterization.** Calibration measurement có hardware và nguồn điện áp tham chiếu là temporary participants, đầu ra `VoltageData`. Chuỗi kế thừa trace -> raw data -> characterization data gắn ý nghĩa đầu ra. Hiệu chuẩn cần hồ sơ tham chiếu và uncertainty; một literal ngày tháng là một phần metadata chứ không đủ để chứng minh metrological validity.

**5.1.3 BatterySamplePreparation.** Raw sample là input, prepared sample là output; holder tham gia và có cable/connector là thành phần. Đây là cách mô hình hóa trạng thái/pha của mẫu. Chỉ thấy một cá thể BatterySample tham gia không tương đương với đã ghi đầy đủ raw/prepared states và input/output trong artifact.

**5.1.4 BatteryMeasurementProcess.** Trục trung tâm nối hardware, environment, sample, measurement parameters, accuracy, lab, operator và trace output. Các tham số của phép đo phải phân biệt với khả năng thiết bị. Ví dụ tester có maximum 1000 V nhưng lần đo có thể đặt 450 V; không thay hai đại lượng cho nhau. Cụ thể, file B có 12 restrictions cho lớp này, trong đó có exactly-one cho hardware/sample/environment/parameters/accuracy/lab/operator và some-values-from cho ba trace. **Open-world OWL không biến thiếu triple thành dữ liệu không hợp lệ**; một cá thể có thể thỏa tiên đề qua đối tượng tồn tại chưa đặt tên. Muốn yêu cầu hồ sơ đầy đủ phải dùng shapes/quy tắc ứng dụng riêng.

**Sai khác paper-artifact cần nêu:** §5.1.4 và Hình 4 nói `BatteryMeasurementProcess` equivalent class với `BatteryMeasurement` của BDO. Tuy nhiên file B khóa hiện tại chỉ khai báo `rdfs:subClassOf domain-battery:BatteryMeasurement` cho cặp này. Không được nói hai biểu diễn là đồng nhất, và không tự sửa TTL để ép hình/schema khớp.

![Hình 4 gốc của BTO: quá trình đo liên kết mẫu, thiết bị, môi trường, tham số và dữ liệu đầu ra](../../../../bai_giang_bto_battinfo/assets/BTO_Fig_04.png)

*Ảnh gốc Fig. 4, PDF trang 7: cấu trúc ngữ cảnh của quá trình đo. Del Nostro et al., 2025; DOI: 10.1016/j.compind.2024.104203. Crop nguyên bản, CC BY-NC-ND 4.0. Mũi tên equivalentClass trong hình cần được phân biệt với subclass trong artifact B đã kiểm.*

**5.1.5 Environment.** Các property ambient pressure/temperature/humidity/light có unit liên quan. AmbientTemperature là nhiệt độ môi trường thử; không tự là nhiệt độ bề mặt cell, lõi cell hay module. `T=40.663` trong Oxford chưa rõ vị trí sensor nên không gán trực tiếp sang AmbientTemperature của BTO.

**5.1.6 Hardware.** Hardware có current/voltage specs, manufacturer, model, type. Các quan hệ cụ thể là subproperties của relation thông số hardware chung. RDFS có thể suy ra một triple general từ triple specific; vì vậy query chỉ cần hỏi general predicate. Đây là ví dụ inference rõ nhất để giải thích trong talk, nhưng rule forward-chaining hoặc SQL mapping cũng có thể thực hiện được phép nối đó.

**5.1.7 Sample.** Sample có production date, part number, manufacturer và các đặc trưng width/length/height. Cell/module/pack và chemistry vẫn đòi hỏi domain ontology và metadata nguồn. Production date/date-of-calibration/date-of-measurement là ba sự kiện khác nhau, không được dùng thay nhau.

**5.2 FAIR.** Bài trình bày findability, accessibility, interoperability và reusability, cùng screenshot FOOPS 100% và OOPS không phát hiện pitfall. Các kết quả tool này là **paper-reported tại thời điểm đánh giá**, không phải lần audit online mới hôm nay. Điểm FAIR và không có pitfall không chứng minh physics, unit conversions, query answers, consistency của mọi import hoặc optimizer safety đã đạt.

File B công khai được parse hôm nay có 752 triple, 51 lớp BTO được khai báo `owl:Class`, 13 object properties BTO, 2 datatype properties BTO, 32 restriction nodes và 36 named individuals. Đây là count theo namespace/type của một file B cụ thể, không phải tổng số term trong toàn import closure hay claim bài báo.

### Section 6 - Implementation và use case (PDF trang 8-9, 11-12, 14)

**6.1 Use case vật lý.** Kiểm tra cao áp separator ở dry stack trước electrolyte filling/formation giúp phát hiện lỗi sớm, khi các công đoạn sau còn tốn chi phí. Bài mô tả Keysight B2985A có nguồn 1000 V, minimum-current specification 0.01 fA; separator 70 mm x 50 mm, dày 23 µm, không có pouch foil housing; ambient 15 °C và 65% humidity. Đây là mô tả use case paper. Không biến 1000 V hay 0.01 fA thành limits vận hành BESS.

**6.2 Tái hiện kiến thức.** Tác giả tạo named individuals và nạp schema+instances trong Stardog 7+, dùng reasoning mức SL; ba query minh họa lấy môi trường, thuộc tính mẫu và thông số thiết bị. Bài không báo một thử nghiệm đối chứng no-ontology/rule-based về cost/efficiency vận hành. Tốc độ query hiện trên screenshot không là benchmark có repeats/hardware/workload chuẩn hóa.

**6.3 Artefacts.** Ontology/code GitHub và sample data [Zenodo DOI](https://doi.org/10.5281/zenodo.11384737) giúp thực hiện đối chiếu. Bản tái lập hiện tại của Project 3 dùng RDFLib/owlrl và RDFS strict literals, không có Stardog SL. Phải báo tên engine, file input, chế độ inference, phiên bản query và chính sách so sánh displayed strings.

### Section 7 - Discussion (PDF trang 10-12)

Bài đặt BTO trong bức tranh dữ liệu vật liệu chưa FAIR và thiếu vocabulary thống nhất. BTO gắn nghĩa cho metadata và làm dữ liệu thử nghiệm có cấu trúc biểu đạt cao hơn. Các claim “tăng hiệu quả thí nghiệm, giảm failure/downtime” được lập luận từ khả năng truy xuất thông tin liên quan; bài không đưa số lượng thí nghiệm lỗi được giảm hay randomized comparison.

Giá trị có thể kế thừa là design rationale và chain metrological context. Để nâng thành bài nghiên cứu thực nghiệm mới, cần operationalize lợi ích: tỷ lệ chọn đúng dữ liệu đủ điều kiện, sai đơn vị/ngữ cảnh, bỏ sót calibration expiry, số quyết định thiếu bằng chứng, công sức thêm một nguồn dữ liệu và khả năng truy nguyên quyết định. Các outcome này có thể đo với oracle/fixtures độc lập thay vì suy luận rằng “có ontology thì tối ưu hơn”.

### Section 8 - Conclusion (PDF trang 12 và 15)

Kết luận nhấn mạnh standardized comprehensive framework, chia sẻ kiến thức thử nghiệm, alignment và tiềm năng cải thiện test design/accuracy. Tác giả dự định mở rộng application ontology hoặc đưa các thành phần lên domain level cùng diễn tiến EMMO. Đó là future work của thời điểm bài, không phải tình trạng latest release tháng 10/2026.

Phần sau kết luận có CRediT, tuyên bố xung đột lợi ích, tài trợ, data availability và references (trang 15-16). Không có phụ lục kết quả tối ưu hay thí nghiệm điều khiển BESS bị bỏ sót trong hai trang cuối.

## 3. Phân tích đủ 13 hình và Table 1

Tất cả liên kết dưới đây trỏ tới crop bóc trực tiếp từ PDF, giữ nguyên nội dung gốc. Attribution: Del Nostro et al., 2025, DOI 10.1016/j.compind.2024.104203; bài mang CC BY-NC-ND 4.0. Các crop chỉ xoay đúng chiều khi cần; không vẽ lại sơ đồ, không dịch chữ trong ảnh. `source_audit.json` giữ tọa độ, caption, source/asset hash và kết quả render kiểm hôm nay.

| Hình/bảng | Trang PDF | Cách đọc và ý nghĩa | Điều hình chưa chứng minh |
|---|---:|---|---|
| [Fig. 1](../../../../bai_giang_bto_battinfo/assets/BTO_Fig_01.png) | 5 | Từ method xuống ba task, đọc `hasTask` và `hasNext`; phân biệt lớp hình chữ nhật với instance hình thoi | Không chứng minh task thực sự đã chạy đúng thời gian hoặc có hồ sơ hiệu chuẩn đầy đủ |
| [Fig. 2](../../../../bai_giang_bto_battinfo/assets/BTO_Fig_02.png) | 5 | Hardware và voltage source tham gia calibration; output là VoltageData/TraceData | Không có calibration uncertainty/range/certificate value cụ thể trong hình |
| [Fig. 3](../../../../bai_giang_bto_battinfo/assets/BTO_Fig_03.png) | 7 | Raw input -> preparation -> prepared output; holder và connector/cable | Dây nối/ngõ vào/tiếp xúc thực và complete preparation records không được chứng nhận |
| [Fig. 4](../../../../bai_giang_bto_battinfo/assets/BTO_Fig_04.png) | 7 | Measurement process là tâm nối hardware/sample/environment/params/accuracy/operator/lab và trace | Không tự là validator; equivalentClass trong hình khác subclass-only trong file B hiện tại |
| [Fig. 5](../../../../bai_giang_bto_battinfo/assets/BTO_Fig_05.png) | 9 | Environment -> property -> corresponding unit; kế thừa từ CHAMEO/EMMO | AmbientTemperature không đại diện mọi sensor T, air/noise không được bao phủ |
| [Fig. 6](../../../../bai_giang_bto_battinfo/assets/BTO_Fig_06.png) | 10 | Taxonomy specifications và hierarchy subproperties; từ relation cụ thể suy ra general hardware specification | Không tính admissible operating range hoặc tối ưu chọn tester |
| [Fig. 7](../../../../bai_giang_bto_battinfo/assets/BTO_Fig_07.png) | 10 | Sample liên kết manufacturer/date/part number và quantity objects height/length/width | Không chứng minh cấu trúc cell-module-pack hoặc nguồn gốc mọi con số |
| [Fig. 8](../../../../bai_giang_bto_battinfo/assets/BTO_Fig_08.png) | 11 | Screenshot OOPS no pitfalls và FOOPS 100% tại thời điểm tác giả đánh giá | Không là full scientific acceptance, benchmark hay online check mới hôm nay |
| [Fig. 9](../../../../bai_giang_bto_battinfo/assets/BTO_Fig_09.png) | 11 | Query environment có inference SL; kết quả 3 dòng humidity65, temperature15, pressure102 | Query không trả light dạng chuỗi; không đánh giá CQ9 pressure effect hay control performance |
| [Fig. 10](../../../../bai_giang_bto_battinfo/assets/BTO_Fig_10.png) | 12 | Query thuộc tính có DISTINCT/ORDER BY/OPTIONAL unit; screenshot 8 dòng, gồm cả hardware metadata | Query không lọc sample type; blank unit không là zero/null; exact RDF-term equivalence không suy từ screenshot |
| [Fig. 11](../../../../bai_giang_bto_battinfo/assets/BTO_Fig_11.png) | 12 | Hardware specifications và calibration date; screenshot 6 dòng | Date không chứng nhận calibration còn hiệu lực; DISTINCT chỉ gộp binding trùng, ORDER BY chỉ sắp xếp |
| [Fig. 12](../../../../bai_giang_bto_battinfo/assets/BTO_Fig_12.png) | 13 | Taxonomical view: class tree, object-property tree và datatype-property tree; đọc theo namespace/bold legend | Cây tên lớp không thay thế kiểm axioms; số term không đo quality |
| [Fig. 13](../../../../bai_giang_bto_battinfo/assets/BTO_Fig_13.png) | 14 | Instance chain nối method-preparation-measurement-fixture-sample-hardware-environment-trace/dataset; nhãn màu theo ontology | Caption gọi sample discharge nhưng Section6 là high-voltage separator; một số giá trị/cạnh vẽ không có trong asserted B. Giữ khác biệt này rõ ràng |
| [Table 1](../../../../bai_giang_bto_battinfo/assets/BTO_Table_01.png) | 4 | 11 CQ, cách đáp ứng và In scope; 8 Yes/3 No | CQ scope không phải 8/8 passed; Yes của CQ1/CQ10 chỉ bao phủ một phần danh sách |

### Vì sao Hình 9-11 phải đọc ở cấp query

Hình 9 dùng các cạnh tới environment property, đơn vị và numerical value để trả ba thuộc tính số. Nó không tìm trực tiếp `AmbientTemperature` theo một tên cột. Suy luận/subproperty giúp truy vấn nhìn qua các quan hệ chuyên biệt, nhưng lỗi map sensor tới wrong subject vẫn có thể cho kết quả cú pháp hợp lệ mà sai ý nghĩa.

![Hình 9 gốc của BTO: truy vấn SPARQL và ba dòng kết quả môi trường trên Stardog SL](../../../../bai_giang_bto_battinfo/assets/BTO_Fig_09.png)

*Ảnh gốc Fig. 9, PDF trang 11: query và kết quả do tác giả công bố trên Stardog 7+, reasoning SL. Del Nostro et al., 2025; DOI: 10.1016/j.compind.2024.104203. Crop nguyên bản, CC BY-NC-ND 4.0; đây không phải screenshot của lần replay local.*

Hình 10 dùng pattern tổng quát `?sample ?sp ?sampleProperty`, filter predicate bằng `emmo:hasProperty` hoặc root `btoObjectProperty`, không đặt ràng buộc `?sample a bto:BatterySample`. Bởi vậy phần trả về chứa cả CurrentSpecification, HardwareModel, VoltageSpecification. Đây là lựa chọn của query trong bài, không phải chỉ chứng cứ chắc chắn ontology modeling bị sai. Muốn selector clean cho BESS phải có query/shape scope riêng, không sửa baseline query rồi gọi kết quả ấy là tái lập nguyên bản.

`OPTIONAL` ở Hình 10 giữ dòng dù không có unit binding. Unit query còn yêu cầu class `LengthUnit` nhưng screenshot có `fA` ở CurrentSpecification. Đây là điểm không thể “sửa bằng suy đoán”; cần author DB, ontology snapshot và engine để giải thích.

Hình 11 dùng một nhánh `OPTIONAL` cho giá trị thông số; calibration date là literal trực tiếp nên xuất hiện ở cột hardwareSpecs, còn p/value trống. Ảnh query còn có một biến projection lặp lại. Biến thể local `11_image` thêm DISTINCT và ORDER BY gần ảnh hơn nhưng bỏ projection lặp; không gọi byte-identical query. Khi so kết quả cần giữ datatype/lang tag/term identity thay vì chỉ xem string.

## 4. Tái chạy mới hôm nay và ý nghĩa kết quả

Đã chạy lại ngày 28/10/2026 từ đầu vào B local khóa commit `c4bcc82580861e18d08a6e3bebe893caf4c8c314`. Upstream working tree sạch lúc kiểm. File B trùng source pin trong manifest, cả 49 import paths local được kiểm hash (47 contents distinct). Run **không nạp imports** và dùng `rdfs_strict_literals`; source graph 752 triple, sau materialization 1.573 triple. Output riêng trong thư mục audit, không ghi đè T09/T16.

| Query | Dòng output thực | Dòng khớp expected | Dòng expected ảnh paper | Kết luận |
|---|---:|---:|---:|---|
| Fig. 9 | 3 | 3 | 3 | Khớp theo displayed-string policy |
| Fig. 10 | 9 | 7 | 8 | Còn sai khác, chưa tái lập đầy đủ |
| Fig. 11 baseline | 6 | 6 | 6 | Khớp theo displayed-string policy |
| `11_image` gần ảnh hơn | 6 | 6 | 6 | Cùng counts trong cấu hình này; query không byte-identical ảnh |

Sai khác Hình 10 có **một expected row bị thiếu và hai output rows thừa** theo phép so này: expected CurrentSpecification1 có unit `fA`; output vẫn có `0.01` nhưng unit trống; output còn thêm HardwareType1. Vì vậy “7/8” có nghĩa 7 expected rows khớp trên 8 expected, **không** có nghĩa output chỉ 7 hoặc 8 dòng. Hai cách đếm cần ghi riêng.

![Hình 10 gốc của BTO: truy vấn và tám dòng kết quả tác giả công bố để đối chiếu với replay local](../../../../bai_giang_bto_battinfo/assets/BTO_Fig_10.png)

*Ảnh gốc Fig. 10, PDF trang 12: bảng paper có 8 dòng; replay local hiện trả 9 dòng, khớp 7/8 expected theo chính sách displayed strings nêu trên. Del Nostro et al., 2025; DOI: 10.1016/j.compind.2024.104203. Crop nguyên bản, CC BY-NC-ND 4.0; không sửa hình hoặc dữ liệu để ép khớp.*

Bằng chứng mới: [verification.json](baseline_replay_20261028/verification.json), [query_rows.json](baseline_replay_20261028/query_rows.json). Script replay chỉ so với expected và saved counts, không chứng minh Stardog SL behavior. Không có Stardog installed/run ở lần kiểm này.

Lệnh tái chạy tại `D:\Project_3` (chọn tên output chưa tồn tại):

```powershell
& '.venv-bto\Scripts\python.exe' -X utf8 'research\bto_reproduction\replay_saved_baseline.py' --run --mode rdfs_strict_literals --out 'bao_cao\BTO_BattINFO_2026-10-28\audit\bto\baseline_replay_20261028_new'
```

Không diễn giải `PASS_REPLAY_VS_SAVED_COUNTS` thành full reproduction: input closure khác/missing, engine khác, RDF-term comparison chưa đầy đủ và CQ suite chưa có oracle độc lập.

### Reasoner consistency cũng cần giữ đúng cấu hình

Kết quả HermiT cũ của B nguyên trạng+catalog được ghi trong hướng dẫn là consistent, nhưng 16 triple B không dịch thành axiom OWL và chưa có raw log nguyên trạng riêng trong results. Đây là ghi chép được đọc lại, không có reasoner rerun mới hôm nay.

Một overlay riêng thêm 15 khai báo kiểu property (11 object, 4 data) có raw HermiT log inconsistent và justification 9 axioms. Chuỗi nguyên nhân: inverse-functional relation của measurement-unit làm Length1 và Width1 dùng chung unit cá thể bị gộp, sau đó functional numerical value gặp hai giá trị khác nhau `50`/`70`. Không gán kết quả overlay cho B nguyên trạng và không dùng “parse được” để chứng nhận đủ mọi axioms được hiểu.

## 5. Từ BTO sang BattINFO/BESS: đề xuất có thể bảo vệ

### Câu hỏi nghiên cứu hẹp

“Khi đưa thông số và bằng chứng thử nghiệm từ các nguồn không đồng nhất vào lựa chọn dữ liệu/ràng buộc vận hành, lớp ngữ nghĩa có giúp giảm sai liên kết đối tượng, đơn vị và ngữ cảnh trong khi giữ bằng chứng cho quyết định không?”

BTO cung cấp **test context**; BattINFO/BDO/EDO cung cấp **loại pin, đại lượng, đơn vị và process vocabulary**; một lớp ứng dụng mới cần cung cấp assertion, time validity, source evidence và decision status. Các predicate ứng dụng phải khai báo riêng và không gắn nhãn giả rằng đã có trong BTO.

### Chuỗi biểu diễn đề xuất

`Hồ sơ thiết bị -> battery entity có ID/scope -> assertion quantity + raw value/unit -> nguồn + locator + version -> ngữ cảnh thử nghiệm BTO -> validation -> trạng thái đủ/thiếu/bất tương thích -> optimizer chung -> quyết định + explanation`.

Vị trí từng bước cần có bằng chứng: test instrument maximum không tự là safe operating maximum; quantity kind khác nhau có thể cùng unit; nhiệt độ chamber không tự là cell temperature; một capacity statement không rõ rated conditions không tự là RatedCapacity; time-series q accumulated không tự là capacity/SoH. Không nối cell Oxford với datasheet pack BYD như physical part-of vì không có nguồn.

### Bộ kịch bản đánh giá đề xuất

| Kịch bản | Lỗi có thể xảy ra | Baseline và oracle cần giữ |
|---|---|---|
| Nguồn đồng nhất, đủ metadata | Không có lợi thế ngữ nghĩa rõ | Rule normalized và ontology phải có thể cho kết quả bằng nhau |
| Vendor đổi mA sang A hoặc W sang kW | Sai scale làm sai constraints | Cùng unit dictionary, cùng optimizer; đo adaptation effort và normalization correctness |
| Nhiệt độ thiếu sensor scope | Ambient bị lấy làm cell temperature | Cả hai baseline mạnh phải giữ unknown/abstain nếu cùng thiếu bằng chứng |
| Hardware max thay cho operating limit | Sai quantity role dù cùng unit V | Oracle phân biệt specification/test parameter/approved operating constraint |
| Calibration/source expiry | Sử dụng bằng chứng không còn hợp lệ | Quy tắc validity do application khai báo, không nói OWL tự biết “hiện tại” |
| Q tích lũy bị gán RatedCapacity | Sai quantity interpretation | Negative test phải từ chối mapping; không zero-fill missing value |
| Identifier/scope cell-module-pack lẫn lộn | Gán thông số nhầm đối tượng | IDs và subject scope độc lập, không suy part-of từ tên file |

Demo 3D giúp nhìn vị trí các thực thể và diễn tiến kịch bản; đây là visual interface của simulator, không tự là digital twin đã validate. Các giá trị mô phỏng phải có nhãn synthetic và mô hình vật lý đơn giản hóa nếu chưa có dữ liệu calibration.

### Thiết kế thí nghiệm công bằng

- Cùng dữ liệu raw, horizon, oracle, policy/optimizer, objective và budget thông tin cho mọi nhánh.
- Có raw rule baseline để minh họa failure và **normalized rule baseline mạnh** để tách ích lợi của chuẩn hóa khỏi ích lợi riêng của ontology.
- Ontology branch phải thực sự parse RDF và thực hiện query/validation; không chỉ đổi nút UI rồi gán trước một kết quả tốt hơn.
- So sánh theo từng mechanism: unit conversion, subject identity, quantity role, evidence validity, inference. Có ablation bỏ từng mechanism và có case bằng nhau.
- Outcome cốt lõi: semantic error rate, false acceptance, false rejection/abstention, provenance completeness, công sửa adapter, time-to-integrate. Cost/peak/energy/safety chỉ báo trong phạm vi mô hình số và assumption của simulator.
- Oracle/expected phải tạo độc lập trước khi đọc output; dữ liệu hỗn hợp missing/unknown/contradictory phải được giữ theo đúng trạng thái.

## 6. Các câu hỏi phản biện có thể gặp

**“Rule cũng làm được, cần ontology làm gì?”** Đúng, một baseline rule đủ thông tin có thể làm cùng việc. Đề tài phải chứng minh lợi ích khi mở rộng nguồn, truy nguyên, tái sử dụng nghĩa, phát hiện sai ngữ cảnh; không tuyên bố ontology là thuật toán tối ưu vượt trội chỉ vì một demo có nhiều rules hơn.

**“Có phải đã tái lập paper?”** Đã đối chiếu chức năng ba query bằng RDFLib/RDFS strict, trong đó Fig10 còn sai khác. Chưa tái lập đầy đủ Stardog SL hoặc author DB/import closure.

**“FOOPS 100% nghĩa ontology đúng chưa?”** Đó là đánh giá tiêu chí FAIR tại thời điểm tác giả chạy tool; chưa chứng minh numerical/physical correctness, consistency của các biến thể hay control safety.

**“Một record Oxford chứng minh được gì?”** Pilot hiện có 139 triple, 1 record, 5 số đọc MAT + 1 capacity statement từ README, 6 query rows và 3 negative checks trên graph copy. Nó chứng minh đường đi source/locator và ứng dụng metadata nhỏ chạy được; chưa là benchmark, validator BESS hay đầy đủ instance model EMMO.

**“Đóng góp phát triển là gì?”** Một evidence/context layer và bộ đánh giá có oracle để phân biệt comparable/incompatible/insufficient evidence, rồi đo tác dụng của constraints đáng tin cậy lên cùng optimizer. Không gọi việc chỉ merge file TTL hoặc vẽ 3D là đóng góp khoa học đã kiểm chứng.

## 7. Hình gốc ưu tiên cho tuyến báo cáo 20 phút

Tuyến BTO chiếm khoảng 5-6 phút trong talk hai bài; dùng 4 hình chính và giữ các hình khác làm backup. Có thể click phóng lớn crop nguyên bản, giữ caption/trang/DOI bên cạnh.

| Thứ tự | Asset gốc | Thời lượng | Lời thuyết trình gợi ý |
|---|---|---:|---|
| 1 | `BTO_Fig_01.png`, PDF p5 | 40 giây | “Ở đây battery test được coi là một method gồm các task. Màu xanh là lớp BTO; lớp vàng kế thừa từ CHAMEO. `hasTask` cho biết thành phần của quy trình, `hasNext` nói thứ tự. Đó là cấu trúc tri thức trước khi chúng ta nói tới điều khiển.” |
| 2 | `BTO_Fig_04.png`, PDF p7 | 60 giây | “Measurement nối mẫu, hardware, môi trường, accuracy, operator/lab và output. Điện áp giới hạn của tester nằm ở hardware specification, còn điện áp thiết lập nằm ở measurement parameter. Nếu nhập nhằng hai vai trò thì cùng đơn vị V vẫn có thể dẫn tới quyết định sai.” |
| 3 | `BTO_Fig_09.png`, PDF p11 | 40 giây | “Đây là query gốc chạy trên Stardog SL. Kết quả ba dòng là 15 C, 65%, 102 kPa. Điều tác giả chứng minh trực tiếp ở đây là retrieval metadata; chưa có lịch sạc-xả tối ưu hoặc tỷ lệ tiết kiệm.” |
| 4 | `BTO_Fig_10.png`, PDF p12 | 50 giây | “Trong ảnh paper có 8 dòng. Chạy lại hiện nay trả 9 dòng, trong đó khớp 7/8 expected. Sai khác unit fA và HardwareType1 được giữ công khai. Em không sửa dữ liệu để ép khớp.” |
| Backup A | `BTO_Fig_13.png`, PDF p14 | 60 giây | “Sơ đồ nối individual của mẫu, đồ gá, hardware, environment và trace dataset. Khi zoom chúng ta thấy đường đi giải thích một kết quả. Nhưng schema/hình dự định không hoàn toàn trùng asserted graph công khai, nên từng binding vẫn phải audit.” |
| Backup B | `BTO_Table_01.png`, PDF p4 | 40 giây | “8 CQ nằm trong phạm vi, 3 CQ ngoài phạm vi. CQ9 ảnh hưởng áp lực và CQ11 phân loại chất lượng cần physics/model bên ngoài; đó chính là ranh giới cho hướng phát triển.” |

Caption gốc đầy đủ và tọa độ crop từng hình nằm trong `source_audit.json`. Assets nằm tại `D:\Project_3\bai_giang_bto_battinfo\assets\`.

## 8. Hồ sơ bằng chứng của audit này

- `source_audit.json`: PDF hash, 16-page coverage, captions/tọa độ/hash 14 crops, tất cả pixel-identical khi render lại.
- `baseline_replay_20261028/verification.json` và `query_rows.json`: baseline replay mới, giữ đủ rows/matched/expected và limit.
- `claim_ledger.json`: phân biệt paper/reproduced/proposed cùng locators và acceptance boundary.
- `inspect_bto_sources.py`: script QA nguồn/crop; chỉ ghi trong audit riêng.
- Nguồn project đọc đối chiếu: `STATUS.md`, `research/bto_reproduction/GHI_CHEP_GIAI_DOAN.md`, query/expected/import manifest, typed HermiT raw log, T15 verification. Không sửa các nguồn hoặc kết quả lịch sử này.
