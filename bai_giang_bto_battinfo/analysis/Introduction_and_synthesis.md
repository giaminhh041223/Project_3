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

<!-- SYNTHESIS_START -->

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
