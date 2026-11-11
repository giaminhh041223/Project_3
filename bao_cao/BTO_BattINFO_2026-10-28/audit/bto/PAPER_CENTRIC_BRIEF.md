# Brief cho PowerPoint: phân tích học thuật bài BTO

Nguồn duy nhất cho các mục gắn nhãn **[PAPER]**: Del Nostro et al., *Battery testing ontology: An EMMO-based semantic framework for representing knowledge in battery testing and battery quality control*, Computers in Industry 164 (2025), 104203. DOI: [10.1016/j.compind.2024.104203](https://doi.org/10.1016/j.compind.2024.104203). Locator dưới đây dùng số trang PDF 1-16, trùng trang bài. Các mục **[PHẢN BIỆN]** và **[ĐỀ XUẤT]** là phân tích/phát triển mới, không phải kết quả tác giả đã công bố.

Brief này tập trung vào nội dung paper. Không sử dụng số liệu replay, checkpoint hay tiến độ của Project 3 làm kết quả bài báo.

## 1. Domain, đối tượng và bài toán

**[PAPER | trang 1-3]** Domain là **battery testing và battery quality control**, đặc biệt thử nghiệm điện dựa trên dữ liệu dòng/áp theo thời gian. Bối cảnh nhu cầu gồm sản xuất cell, kiểm tra module/pack và ứng dụng second-life; use case được trình diễn cụ thể là **high-voltage test của separator trong dry cell stack**. BTO được đặt ở **application level** của hệ sinh thái EMMO, không phải một ontology nền tảng bao trùm mọi battery chemistry hoặc mọi nhiệm vụ BMS.

Đối tượng mô tả chính không chỉ là “pin” mà là **một phép thử có ngữ cảnh**: sample, preparation/fixture, instrument, calibration, environment, measurement parameters, accuracy, operator/lab, trace output và dataset. Đây là điểm cần làm rõ trên slide đầu: tên gọi Battery Testing Ontology nói đến **knowledge of testing**, không có nghĩa mọi chức năng điều khiển pin đều đã được xây dựng.

**[PAPER | trang 1-2, 8-9]** Vấn đề thực tế: một kết quả thử không thể diễn giải chỉ từ số dòng/áp. Thử separator dày khác nhau có yêu cầu điện áp khác nhau; khả năng và calibration của tester, cách gá mẫu và điều kiện môi trường ảnh hưởng cách sử dụng kết quả. Metadata rời rạc trong file và vocabulary khác nhau làm khó chia sẻ, truy vấn và tái sử dụng.

**[PHẢN BIỆN]** Paper diễn đạt lợi ích rộng tới safety, reliability, SoH và second-life, nhưng phép trình diễn không đo những outcome ấy. Cần phân biệt **domain motivation**, **modeled coverage** và **evaluated application**. Một slide tốt có thể đặt ba dòng này cạnh nhau, tránh biến tham vọng ứng dụng thành bằng chứng thành công.

## 2. Mục tiêu và đóng góp chính

**[PAPER | trang 1-3, 6-9]** Mục tiêu là cung cấp một framework ngữ nghĩa có cấu trúc, có vocabulary dùng chung và tái sử dụng được để biểu diễn kiến thức thử nghiệm điện và quality-control. Bài phát triển:

1. Phạm vi và modeling choices được giải thích qua **11 competency questions**.
2. Ontology RDF/RDFS/OWL chuyên biệt hóa EMMO, CHAMEO và liên kết BDO/EDO.
3. Mô hình liên kết quy trình thử, thiết bị, mẫu, môi trường, tham số và dữ liệu.
4. Một bộ individuals cho use case cao áp separator cùng **ba SPARQL queries** trong Stardog.
5. Tài liệu, metadata, persistent identifiers và đánh giá OOPS/FOOPS phục vụ FAIR/reuse.

**[PHẢN BIỆN]** Contribution có thể bảo vệ là **thiết kế conceptual model và semantic integration cho test metadata**. Paper không đưa thuật toán tối ưu lịch sạc/xả, không trình bày một mô hình mới tính SoH, không đánh giá nhãn good/medium/bad và không so sánh thực nghiệm ontology với rule-based.

**Câu chốt slide:** “Giá trị trung tâm của BTO là làm cho kết quả thử có nghĩa và có bối cảnh truy xuất được; việc dùng tri thức đó để tính toán hay điều khiển là tầng ứng dụng kế tiếp.”

## 3. Xây dựng dựa trên những gì?

### 3.1. Ontology architecture

| Thành phần | Vai trò trong bài | Locator |
|---|---|---|
| EMMO | Top-level framework: vật thể/quá trình, không-thời gian, parthood/causation, quantity, unit, data và các perspectives | §4.1, trang 4 |
| CHAMEO | Domain ontology cho characterization method/process: preparation, calibration, measurement, instrument, sample, raw data, environment, accuracy, operator/lab | §4.2 trang 4-5; §5.1 trang 6-8 |
| Battery Domain Ontology (BDO) | Battery systems/materials/methods/data; cung cấp `Battery`, `BatteryMeasurement`, `BatteryTimeSeriesDataSet` và tầng phân loại domain | §4.3 trang 5-6; Fig. 4, 7, 13 |
| Electrochemistry Domain Ontology (EDO) | Electrochemical systems/materials/methods/data; các khái niệm như `FormFactor`, `OutputCable` | §4.4 trang 6; Fig. 3, 13 |
| BTO | Application ontology chuyên biệt hóa các khái niệm trên cho battery testing và quality-control | §3-5, trang 3-8 |
| BattINFO | Bài đặt BattINFO trong related work như battery-interface ontology tích hợp vocabulary domain-battery/electrochemistry/chemical substances | §2, trang 2; không đồng nhất BTO với BattINFO |

**[PAPER]** BTO dùng subclass relations và `owl:Restriction` để căn chỉnh/tái sử dụng các lớp/quan hệ. Vai trò của BDO/EDO là cung cấp nghĩa ở tầng domain; CHAMEO cung cấp cấu trúc của một phép characterization; BTO thêm chi tiết application. Điều này giải thích tại sao CQ6 về cell/module/pack được coi là ngoài phạm vi BTO: bản chất/loại pin được giao cho ontology domain.

**[PHẢN BIỆN]** Không nên vẽ BattINFO như một “engine tối ưu” bên cạnh BTO. Liên hệ học thuật đúng hơn là **vocabulary/interface cho battery data** và những domain modules liên quan. “Cùng dựa EMMO” không tự chứng minh mọi release imports có thể merge an toàn. Alignment cần được đánh giá ở cấp IRI, phiên bản và axioms, không chỉ nhìn tên lớp giống nhau.

### 3.2. Chuẩn biểu diễn, metadata, dữ liệu và công cụ

| Nhóm | Bài sử dụng/báo cáo | Phạm vi của bằng chứng |
|---|---|---|
| Semantic Web standards | RDF, RDFS, OWL; SPARQL cho truy vấn | Formal representation/query; không thay mô hình vật lý |
| Requirement methodology | Competency questions, LOT-inspired practices, thảo luận use case với academic/industrial partners NanoMECommons | Giải thích nguồn gốc modeling choices; chưa có external CQ test benchmark |
| Metadata/documentation | Dublin Core Terms, VANN, labels/elucidations, namespace/version IRI, GitHub HTML documentation, persistent URLs | Hỗ trợ discovery/access/reuse |
| Scenario input | Keysight cung cấp metadata MATLAB/JSON; sample dataset tại Zenodo DOI **10.5281/zenodo.11384737** | Một tình huống công nghiệp cụ thể |
| Implementation | Stardog version 7+, Stardog Studio, reasoning **SL**; supporting tools Java 1.8+ | Thực thi ontology individuals và example queries |
| Ontology checks | OOPS và FOOPS | Paper báo no pitfalls và 100% FAIR score; không là kiểm định vật lý |

Locator: §3 trang 3; §5 trang 6; §5.2 trang 8; §6.2-6.3 trang 9; Fig. 8-11 trang 11-12.

## 4. Methodology LOT/CQ: bài đi từng bước như thế nào?

**[PAPER | §3 trang 3-4; §4-6]** Bài không trình bày một experimental pipeline thống kê, mà là ontology-engineering workflow. Có thể tái cấu trúc thành sáu bước dễ giảng; cần ghi đây là **sắp xếp lại nội dung paper để giải thích**, không phải tác giả đưa đúng một flowchart sáu bước.

1. **Elicit use case và yêu cầu công nghiệp.** Đối tác học thuật và Keysight thảo luận use cases trong NanoMECommons. Metadata MATLAB/JSON là đầu vào cụ thể, tránh dựng taxonomy hoàn toàn tách thực tế.
2. **Chốt phạm vi bằng CQ và lời giải thích.** 11 CQ có ID, câu hỏi, cách ontology đáp ứng và nhãn in-scope. CQ được gắn với technical requirements của electrical battery testing. LOT được viện dẫn để bổ sung yêu cầu bằng natural language và tables, không chỉ CQ rời rạc.
3. **Tái sử dụng domain/top-level ontology.** Căn chỉnh với EMMO/CHAMEO, dùng BDO/EDO cho những khái niệm đã có. Chuyên biệt hóa bằng subclass/subproperty/restriction thay vì tạo lại toàn bộ miền battery.
4. **Mô hình hóa class/property/process.** Định nghĩa method, calibration, preparation, measurement, environment, hardware, sample và outputs; biểu diễn bằng RDF/RDFS/OWL; tổ chức thứ tự task và ngữ cảnh.
5. **Instantiate và query use case.** Tạo named individuals cho high-voltage test, nạp schema/instances vào Stardog 7+, chạy ba SPARQL queries với reasoning SL; Fig. 13 minh họa instance chain.
6. **Công bố và kiểm FAIR/pitfalls.** Tài liệu và code ontology được công khai, source dataset liên kết Zenodo; OOPS và FOOPS cung cấp một loại structural/FAIR check.

**[PHẢN BIỆN]** CQ giúp truy từ requirement sang model nhưng chưa đủ để đánh giá: bài chưa đưa **bộ input/expected output có oracle độc lập cho từng CQ**, chưa đo coverage theo từng thành phần câu hỏi, và ba query minh họa không bao phủ đồng đều 8 CQ trong phạm vi. Nếu trình bày “methodology”, nên dành một bullet cho **traceability của thiết kế** và một bullet riêng cho **giới hạn validation**.

## 5. 11 CQ: phạm vi, cấu trúc và điểm gãy

**[PAPER | Table 1 trang 4]** 8 câu nằm trong phạm vi: CQ1, CQ2, CQ3, CQ4, CQ5, CQ7, CQ8, CQ10. Ngoài phạm vi: CQ6, CQ9, CQ11. **8 Yes không có nghĩa 8/8 câu được kiểm thử thành công**.

| CQ | Yêu cầu nghiệp vụ | Cách paper đáp ứng/phạm vi |
|---|---|---|
| CQ1 | Phép thử đo đại lượng gì? | Current/Voltage/TimeData và dataset references. Power, impedance, capacitance chưa được xem xét; pressure thuộc environment. Yes nhưng bao phủ một phần danh sách câu hỏi |
| CQ2 | Quantity nào được lựa chọn? | Loại trace/data và tham chiếu dữ liệu; không đồng nhất với instrument specification |
| CQ3 | Instrument đã hiệu chuẩn chưa? | Calibration process, các participants và output data; không chỉ một field boolean |
| CQ4 | Specs current/voltage của instrument? | CurrentSpecification và VoltageSpecification |
| CQ5 | Measurement parameters và accuracy? | MaxVoltage, EndTime, SamplingTime, Accuracy; các tham số của lần đo khác specs thiết bị |
| CQ6 - No | Cell/module/pack, separator single/multilayer? | Giao mô tả bản chất pin cho domain ontology, chẳng hạn BDO |
| CQ7 | Mẫu được đặt/gá/kết nối ra sao? | SamplePreparation, Holder/Fixture, Cable, Connector và states raw/prepared |
| CQ8 | Độ dày separator? | Height property của sample; phải biết ngữ cảnh để diễn giải Height là thickness |
| CQ9 - No | Áp lực trên fixture ảnh hưởng kết quả thế nào? | Cần mô hình toán và dữ liệu; pressure mô tả trong BTO là ambient pressure, không phải causal model |
| CQ10 | Environment ra sao? | Ambient temperature/humidity/light/pressure. Air/noise không được mô hình; Yes nhưng bao phủ một phần |
| CQ11 - No | Mẫu sau xử lý là good/medium/bad? | Post-processing có thể mô tả bằng CHAMEO; BTO chưa cung cấp classification model |

**[PHẢN BIỆN]** Câu hỏi ghép nhiều yêu cầu dẫn tới binary label Yes khá thô. Ví dụ CQ1 liệt kê impedance nhưng paper nói chưa xét, còn introduction nhắc EIS. Không phải mâu thuẫn tuyệt đối: framework có thể tham chiếu dữ liệu phép thử EIS nhưng chưa mô hình rõ impedance quantity/derived result. Nên giải thích mức hỗ trợ: **test metadata**, **raw signals**, **derived quantities**, **decision/classification** là các tầng khác nhau.

**[ĐỀ XUẤT]** Tách CQ1/CQ10 thành sub-CQ atomic, mỗi sub-CQ có schema path, mandatory/optional fields, SPARQL/shape, oracle và trạng thái supported/partial/out-of-scope. Cách này biến phạm vi thành framework evaluation có thể tái dùng.

## 6. Mô hình cốt lõi: nên bóc hình theo thứ tự nào?

### 6.1. Quy trình, không chỉ taxonomy (Fig. 1-3, trang 5 và 7)

**[PAPER]** Fig. 1 cho thấy `BatteryCharacterizationMethod` có calibration, sample preparation và measurement là tasks; `hasNext` thể hiện thứ tự. Fig. 2 làm rõ calibration có instrument/reference voltage source và output VoltageData. Fig. 3 tách raw sample/prepared sample với holder/cable/connector tham gia.

**Điểm hay có thể kế thừa:** mô tả sự kiện/quá trình giúp bảo toàn vai trò và thời điểm; cùng một cell trong preparation và measurement không phải chỉ một hàng chứa mọi thuộc tính bất biến. Khả năng trace task order rất có ích khi giải thích vì sao một kết quả đo được chấp nhận.

**Điểm cần phản biện:** quan hệ `hasNext` không tự xác minh execution log, calibration validity hay đúng kết nối vật lý. Một graph có thể ghi đúng thứ tự nhưng dữ liệu không chứng minh task đã diễn ra.

### 6.2. Measurement là trục tích hợp (Fig. 4, trang 7; §5.1.4 trang 6,8)

**[PAPER]** Process nối hardware, environment, sample, parameters, accuracy, operator/lab và output Current/Voltage/TimeData. Đây là hình quan trọng nhất cho câu hỏi “ontology thêm gì so với lưu CSV?”: nó làm rõ **quan hệ giữa dữ liệu và hoàn cảnh tạo dữ liệu**.

**Counterexample [PHẢN BIỆN]:** dòng dữ liệu có voltage=450 V, instrument max=1000 V. Nếu pipeline lấy 1000 V làm điện áp đã áp vào sample thì mọi node/đơn vị có thể hợp lệ về cú pháp, nhưng ý nghĩa sai. Ontology chỉ giúp khi quantity role và query path đúng.

**Khắc phục [ĐỀ XUẤT]:** tách instrument capability, configured setpoint, actual measured value và approved operating constraint; mỗi assertion có subject, quantity kind, role, value/unit, thời điểm và source evidence. Validation cần kiểm đúng role và đúng chủ thể trước khi cấp dữ liệu cho model/optimizer.

### 6.3. Environment và hardware (Fig. 5-6, trang 9-10)

**[PAPER]** Environment properties có đơn vị liên quan. Hardware có specifications/model/manufacturer/type. Property hierarchy giúp truy vấn general `hasHardwareSpecification` từ các relation chuyên biệt.

**Counterexample [PHẢN BIỆN]:** chamber 40 °C và cell surface 47 °C cùng unit °C nhưng không thể thay nhau. Không map chỉ theo nhãn “temperature” hoặc đơn vị. Tương tự “minimum current specification 0.01 fA” không phải maximum permissible cell current.

**Khắc phục [ĐỀ XUẤT]:** bắt buộc measurement subject/sensor placement, quantity role, validity interval và unit conversion rule có căn cứ. Một hệ rule-based mạnh có thể thực hiện kiểm này; lợi ích ontology cần đo ở reuse/traceability/integration effort, không giả định chỉ ontology biết kiểm.

### 6.4. Sample và attributes reified (Fig. 7, trang 10)

**[PAPER]** Sample liên kết manufacturer/part number/production date và quantity objects width/length/height có value/unit. Cách mô hình quantity thành object giúp gắn ngữ cảnh thay vì một literal không unit.

**Counterexample [PHẢN BIỆN]:** đối với separator, Height=23 µm được diễn giải là thickness; đối với một pack, height là chiều cao hình học chứ không phải độ dày separator. Cùng nhãn Height và unit length chưa đủ nối ngữ cảnh.

**Khắc phục [ĐỀ XUẤT]:** dùng subject type/part-of có nguồn và quantity role; tách geometry của thành phần với geometry hệ thống. Domain battery/BattINFO phù hợp bổ sung bản chất đối tượng theo CQ6.

### 6.5. Instance chain và truy vấn (Fig. 9-11,13; trang 11-12,14)

**[PAPER]** Fig. 13 nối instance của method, fixture, sample, hardware, environment và traces/dataset. Fig. 9 truy môi trường; Fig. 10 truy thuộc tính liên quan mẫu; Fig. 11 truy hardware specification/calibration date. Các screenshot là evidence về **retrieval trong một example graph**.

**[PHẢN BIỆN]** Fig. 10 không ràng buộc subject phải có type BatterySample nên kết quả có cả instrument specs. Đây là warning về query scope: nhãn Figure “properties of battery samples” rộng hơn dữ liệu trả về thực tế. `OPTIONAL` giữ row khi thiếu unit; `DISTINCT` chỉ xóa binding trùng, không làm dữ liệu đúng nghĩa. Đọc kết quả phải theo query semantics, không chỉ caption.

**[ĐỀ XUẤT]** Mỗi CQ nên có query có scope đối tượng/role rõ ràng, expected output và giải thích row provenance. Khi cho demo visual, một click từ object -> assertion -> source/query path giúp giải thích tốt hơn một scene 3D đẹp nhưng không có evidence chain.

## 7. Kết quả paper thực sự đã công bố

**[PAPER]** Có thể trình bày slide “Kết quả và mức bằng chứng” như sau:

| Kết quả | Bằng chứng trong paper | Kết luận được phép nói |
|---|---|---|
| Ontology design cho battery-testing | Các lớp/quan hệ/diagrams và §5; Fig. 1-7,12 | Có một conceptual/formal representation với domain alignment |
| Use-case instantiation | High-voltage separator scenario và Fig. 13 | Một tình huống thử nghiệm được biểu diễn bằng individuals |
| Example retrieval | SPARQL screenshots Fig. 9-11: 3,8,6 rows | Môi trường, metadata mẫu và hardware có thể được truy vấn với reasoning trong example setup |
| FAIR/pitfall assessment | Fig. 8, §5.2 và §6.3 | Tác giả báo OOPS no pitfalls và FOOPS100% tại thời điểm kiểm |
| Public availability | GitHub/persistent URLs, Zenodo dataset | Có artifact chia sẻ cho kiểm tra/tái sử dụng |

**Không có kết quả trong paper về:** mức giảm chi phí năng lượng, giảm đỉnh tải, phần trăm tăng tuổi thọ, tỷ lệ tăng accuracy SoH, precision/recall phân loại good/bad, hay ưu thế định lượng trước baseline rule-based. Query timings hiện trong ảnh là quan sát giao diện ở một lần minh họa, không phải benchmark hiệu năng có repeats, phân phối dữ liệu và cấu hình hardware kiểm soát.

**[PHẢN BIỆN]** Evidence mạnh về “mô hình và ví dụ retrieval”, còn các hiệu quả vận hành/quality improvement là **promising application/argument**, chưa là experimental outcome. Nên tránh slide “Ontology giúp tối ưu X%” nếu số đó chỉ do demo sau này tạo ra.

## 8. Điểm hay có thể kế thừa

1. **Use-case grounded ontology.** Bắt đầu từ metadata và needs của đối tác thử nghiệm thay vì chỉ tổng hợp danh sách thuật ngữ. Kế thừa bằng cách khóa một operational decision và yêu cầu dữ liệu cần cho quyết định ấy.
2. **Tách test process khỏi battery taxonomy.** CHAMEO giải quyết cách thực hiện phép đo; BDO/EDO giải quyết bản chất đối tượng/đại lượng; BTO nối vào application. Kiến trúc này giúp phân vai khi nối BattINFO.
3. **Quantity/context modeling.** Value/unit gắn qua đối tượng quantity/specification, hỗ trợ mở rộng source/conditions thay vì literal trần.
4. **Metrology perspective.** Instrument, calibration, accuracy, fixtures và môi trường trở thành một phần của tri thức thử nghiệm, không phải chú thích tùy ý bị bỏ đi.
5. **CQ làm cầu nối requirements-model.** Table1 cho thấy modeling choices và giới hạn; giữ No/partial rõ có giá trị hơn tuyên bố comprehensive không có ranh giới.
6. **Interoperability qua standards/ontology reuse.** RDF/RDFS/OWL và ontology alignment cho phép data graph truy vấn qua cấu trúc chung.
7. **Artifacts công khai.** Tăng khả năng kiểm tra, chẩn đoán khác biệt phiên bản và kế thừa thiết kế.

## 9. Điểm yếu/điểm gãy, counterexample và hướng sửa

Các nhận xét sau là **[PHẢN BIỆN]**; sửa đổi là **[ĐỀ XUẤT]**.

| Điểm gãy | Counterexample cụ thể | Cách khắc phục và thí nghiệm kiểm |
|---|---|---|
| CQ “Yes” quá thô với câu hỏi nhiều thành phần | CQ1 hỏi impedance nhưng chỉ raw current/voltage/time được mô hình rõ; CQ10 không có air/noise | Atomic sub-CQ, coverage matrix, query/shape và oracle cho từng output |
| Thiếu benchmark CQ độc lập | Ba query trả đúng example metadata nhưng calibration validity hoặc chuẩn bị mẫu vẫn chưa được test end-to-end | Bộ multi-case với source records, expected results độc lập; positive/negative/missing/contradictory cases |
| Ontology consistency/FAIR khác data completeness | Một process thiếu named accuracy/environment assertion vẫn không bị closed-world check tự động | Tách OWL reasoning với SHACL/application validation; công bố cả consistency, completeness và semantic correctness |
| Thông số cùng unit nhưng khác role | Maximum tester voltage bị dùng thay setpoint/approved safe limit | Role-aware assertions và query; kiểm false acceptance khi role swapped |
| Context/environment chưa đủ cho interpretation | Ambient/chamber/cell temperatures trộn lẫn | Subject/sensor placement, time, protocol, uncertainty; oracle context incompatibility |
| Query scope rộng | Fig10 có metadata thiết bị trong truy vấn gắn nhãn sample | Query templates theo subject/quantity role; test output scope và row-level provenance |
| Calibration chỉ được truy ngày trong minh họa | Ngày calibration cũ vẫn được trả, nhưng không biết certificate/range/uncertainty/expiry | Calibration evidence object, validity policy có nguồn, range compatibility; abstain nếu thiếu |
| Classification/causality ngoài phạm vi | 102kPa ambient không chứng minh fixture force làm thay đổi kết quả; current spike không tự good/bad | Physics/statistical/classification model riêng, protocol-controlled data và ground truth; không suy causal từ relation |
| Một use case chưa chứng minh generalization | Mô hình separator dry-stack có thể không đủ mô tả EIS hoặc pack thermal test | Thêm use cases có stress conditions, external dataset/vendor, holdout evaluation |
| Chưa tách lợi ích ontology khỏi normalization/rules | Ontology adapter được cấp đầy metadata còn baseline chỉ dùng raw numbers | Cùng data/knowledge/optimizer; normalized rule baseline mạnh, ablation theo mechanism, đo effort khi đổi schema |
| Reuse phụ thuộc versions/imports | Cùng nhãn nhưng thay IRI/axiom giữa releases làm query/reasoning khác | Pin commit/version/import closure; migration mapping và regression suite, không chỉ vocabulary names |

Không nên trình bày rằng mỗi điểm gãy là một bug thực nghiệm tác giả đã chứng minh. Nhiều điểm là **khoảng trống thiết kế/evaluation hoặc failure mode có thể xảy ra**, cần thí nghiệm mới xác nhận tần suất/tác hại.

## 10. Tiềm năng tái cấu trúc thành framework nghiên cứu

**[ĐỀ XUẤT]** Có thể nâng BTO từ application vocabulary + example graph thành **framework về khả năng sử dụng bằng chứng thử nghiệm**:

### Layer 1 - Domain identity và quantity vocabulary

Bổ sung bản chất cell/module/pack/component và quantity kinds bằng domain-battery/electrochemistry/BattINFO theo phiên bản khóa. Không suy identity/part-of từ tên file hay model number. Giữ battery object, instrument, sample description và dataset object khác nhau.

### Layer 2 - Test protocol/context của BTO-CHAMEO

Giữ measurement event liên kết preparation/calibration, subject, instrument, parameters, environment, uncertainty và outputs. Tách actual measurement khỏi specification. Test result phải gắn đúng protocol/condition, không chỉ cùng unit.

### Layer 3 - Evidence/assertion model

Mỗi phát biểu có quantity kind, role, subject scope, raw value/unit, normalized representation, source URI/hash/locator, extraction/transformation provenance, time/validity và interpretation status. Ba trạng thái useful: **đủ điều kiện sử dụng**, **không tương thích**, **chưa đủ bằng chứng**. Đây là vocabulary ứng dụng mới, không nói BTO gốc đã có đầy đủ.

### Layer 4 - Validation và reasoning tách trách nhiệm

OWL thực hiện class/property entailment; shapes/application rules kiểm mandatory fields, role/scope/unit/validity; mathematical model xử lý uncertainty, physics và derived metrics. Một hệ có thể reasoning-consistent nhưng validation-fail hoặc evidence-insufficient; nên hiển thị riêng các trạng thái.

### Layer 5 - Decision model và explanation

Sau validation mới cấp constraints/data cho rule/controller/optimizer chung. Mỗi quyết định giữ evidence chain và lý do từ chối/chờ dữ liệu. 3D thể hiện subject/location và diễn tiến trạng thái, không thay mô hình số hoặc bằng chứng thực nghiệm.

### Layer 6 - Evaluation framework

Thiết kế một dataset benchmark có oracle độc lập và holdout nguồn/schema. Baselines:

- raw rule adapter như cách tích hợp tối thiểu;
- normalized structured/rule adapter đủ thông tin;
- ontology + SPARQL/validation adapter;
- các ablation bỏ context, bỏ provenance, bỏ inference hoặc bỏ validity.

Giữ cùng raw data, optimizer, objective, numerical dynamics, horizon và information budget. Outcome chính: semantic/role/unit errors, false accept/reject, abstention đúng, provenance completeness, adaptation time/rules changed. Chỉ đo cost/energy/peak nếu simulation/physical model và constraints có nguồn; phải công bố uncertainty và model limits.

**Hypothesis có thể bác bỏ:** “Khi đổi vendor/schema hoặc thiếu ngữ cảnh, evidence-aware ontology giảm false acceptance và công tích hợp so với normalized rules mà không tăng abstention quá mức.” Nếu normalized rules cho kết quả tương đương và maintenance effort ngang nhau, hypothesis không được xác nhận; vẫn là kết quả có giá trị.

## 11. 10 luận điểm mạnh nhất cho slide, kèm hình/trang

| # | Luận điểm | Locator và hình gốc ưu tiên | Cách phát biểu ngắn |
|---|---|---|---|
| 1 | Domain là kiến thức battery testing, không phải mọi nhiệm vụ BMS | Abstract/§1 trang1-2; §3 trang3 | “Đơn vị kiến thức trung tâm là một phép thử có ngữ cảnh.” |
| 2 | Requirements đến từ use case+metadata công nghiệp, được scope bằng CQ/LOT | §3 trang3; Table1 trang4 | “11 CQ giải thích vì sao mô hình có những thành phần này và bỏ những phần khác.” |
| 3 | 8 Yes là scope, 3 No bảo vệ ranh giới | Table1 trang4 | “Cell/module/pack, pressure-effect và quality classification chưa phải đóng góp BTO đã giải quyết.” |
| 4 | Architecture tái sử dụng top/domain/application ontologies | §4 trang3-6; Fig1/4/7/13 | “CHAMEO cho cách đo; BDO/EDO cho đối tượng/đại lượng; BTO cho application.” |
| 5 | BTO mô hình process và context, hơn một taxonomy tên gọi | Fig1 trang5 và Fig4 trang7 | “Hardware, sample, environment, accuracy và output được nối với measurement event.” |
| 6 | Hardware capability khác measurement setting | §5.1.4/5.1.6 trang6,8; Fig4/6 | “Cùng đơn vị V không có nghĩa maximum tester voltage là setpoint hay safe limit.” |
| 7 | Kết quả trực tiếp là ontology+example retrieval | §6 trang8-9; Fig9-11 trang11-12; Fig13 trang14 | “Paper chứng minh mô tả/truy xuất metadata; chưa có benchmark ontology-vs-rules về tối ưu vận hành.” |
| 8 | FAIR/pitfall check không thay scientific validity | §5.2 trang8; Fig8 trang11 | “FOOPS100% và OOPS no pitfalls là một lớp QA, không chứng nhận physics hay control.” |
| 9 | Điểm gãy lớn là role/context/evidence và evaluation | Table1; Fig4,9-11; discussion trang10-12 | “Query hợp lệ vẫn có thể trả thông tin sai chủ thể hoặc sai vai trò đối với quyết định.” |
| 10 | Hướng mới mạnh là evidence-aware validation với strong baselines | Căn cứ scope Table1 + structure Fig4; nhãn ĐỀ XUẤT | “Đo false acceptance và effort khi mở rộng nguồn trước khi tuyên bố ontology tối ưu hơn.” |

## 12. Gợi ý 5 slide BTO trong talk 20 phút hai paper

1. **Bài toán và ranh giới:** domain/mục tiêu; hình Table1 hoặc Fig1. Nêu paper contribution và không có điều khiển tối ưu.
2. **BTO được xây như thế nào:** workflow LOT/CQ -> EMMO/CHAMEO/BDO/EDO -> RDF/OWL -> instances/SPARQL -> OOPS/FOOPS. Dùng Fig1 kèm sơ đồ typography do người trình bày giải thích, không gắn sơ đồ mới là hình paper.
3. **Bóc measurement model:** Fig4 nguyên bản, giải thích task/context/outputs; một counterexample voltage-role/temperature-subject.
4. **Kết quả thực sự và giới hạn đánh giá:** Fig9-11 chọn một hoặc hai hình query; bảng evidence level. Không đưa replay Project3 vào paper-results slide.
5. **Kế thừa và tái cấu trúc:** evidence/context layer, validation, mathematical model và baseline công bằng. Gắn nhãn phản biện/đề xuất rõ; nối sang BattINFO bằng domain quantity/identity vocabulary.

Các hình nguồn đã xác minh trong `D:\Project_3\bai_giang_bto_battinfo\assets\`; dùng nguyên bản kèm caption/trang/DOI. Nếu quá nhỏ trên slide, dùng một hình riêng mỗi slide hoặc phóng vùng trong animation, không ghép cả 13 hình vào montage khó đọc.
