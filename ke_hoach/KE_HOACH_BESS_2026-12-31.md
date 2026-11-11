# Kế hoạch Project 3: ontology tích hợp bằng chứng thử nghiệm cho hồ sơ BESS

> Bản ngày 06/10 được giữ làm lịch sử. Phạm vi và kế hoạch hiện hành từ 07/10: [SCOPE_VA_PLAN_PROJECT3_2026-10-07.md](SCOPE_VA_PLAN_PROJECT3_2026-10-07.md).

Phiên bản: v2, ngày 06/10/2026. Hạn hoàn thành: 31/12/2026. Múi giờ: Asia/Saigon (UTC+7).

Kế hoạch này thay thế phạm vi của `KE_HOACH_BTO_DEN_2026-12-31.md`. BTO tiếp tục là bài nền chính; dự án chuyển trọng tâm từ hồ sơ thử nghiệm riêng lẻ sang liên kết bằng chứng thử nghiệm với hồ sơ kỹ thuật BESS. Đây là kế hoạch thực hiện đề xuất theo trao đổi với sinh viên, chưa phải xác nhận giảng viên đã duyệt các CQ, quy tắc hoặc tiêu chí đánh giá. Giả định 10-15 giờ làm việc mỗi tuần.

## 1. Tên đề tài

**Xây dựng ontology tích hợp bằng chứng thử nghiệm để kiểm tra tính nhất quán của hồ sơ kỹ thuật hệ thống lưu trữ năng lượng bằng pin (BESS).**

LLM là lớp hỗ trợ hỏi đáp và giải thích trong hệ thống. Đóng góp chính được đánh giá ở biểu diễn tri thức, liên kết bằng chứng và kiểm tra tính nhất quán. BTO là nguồn phương pháp và baseline tái lập, không phải tên thay thế cho toàn bộ đề tài.

## 2. Bài toán và mục tiêu

Thông số từ datasheet, báo cáo thử và dataset có thể khác nhau về đối tượng, đại lượng, đơn vị, thời điểm và điều kiện thử. Một giá trị của cell có thể bị gán nhầm cho pack; một dung lượng đo được có thể bị hiểu thành dung lượng danh định; hai giá trị khác nhau có thể vẫn hợp lệ vì được đo ở điều kiện khác nhau. Việc gom các giá trị vào cùng một bảng chưa giải quyết những khác biệt ngữ nghĩa này.

Hệ thống cần trả lời: thông số thuộc đối tượng nào; được công bố hay được đo; có bằng chứng gì; có đủ thông tin để so sánh không; nếu có thì các phát biểu có mâu thuẫn theo quy tắc kiểm tra đã xác định không?

Mục tiêu:

1. Tái lập mô hình và truy vấn minh họa của BTO, ghi rõ kết quả khớp và sai khác.
2. Xây dựng một module BESS nhỏ, liên kết đối tượng thử với thành phần của hệ thống.
3. Mô hình hóa phát biểu thông số cùng nguồn, loại thông số, điều kiện và thời gian áp dụng.
4. Kiểm tra dữ liệu thiếu, sai kiểu/đơn vị, sai đối tượng và mâu thuẫn trong cùng ngữ cảnh.
5. Hỗ trợ hỏi đáp bằng LLM có truy vấn và bằng chứng; giải thích khi chưa đủ căn cứ.
6. Đánh giá bằng đối chứng và ca kiểm thử độc lập, không mặc định ontology phải tốt hơn mọi cách biểu diễn khác.

Đầu ra là kiểm tra hồ sơ kỹ thuật ngoại tuyến. Kết luận nhất quán trong các điều kiện đã kiểm tra không chứng nhận tính đúng vật lý, chất lượng toàn bộ pin hoặc khả năng vận hành an toàn.

## 3. Cơ sở kế thừa và hiện trạng

### 3.1. Bài nền chính

Del Nostro et al., *Battery testing ontology: An EMMO-based semantic framework for representing knowledge in battery testing and battery quality control*, Computers in Industry 164 (2025), 104203. DOI: https://doi.org/10.1016/j.compind.2024.104203. File: `D:\Project_3\Battery testing ontology.pdf`.

BTO cung cấp mô hình phương pháp thử, đối tượng thử, thiết bị, hiệu chuẩn, môi trường, tham số và trace data; kế thừa EMMO/CHAMEO và liên kết BDO/EDO. Tái lập use case cao áp separator ở bài gốc; kết quả của phép thử này không tự chứng minh đặc tính của battery pack hoặc BESS.

Bài có 11 CQ: 8 trong scope (CQ1,2,3,4,5,7,8,10), 3 ngoài scope (CQ6,9,11). Một số CQ trong scope chỉ được đáp ứng một phần theo bảng của bài. Truy vấn Hình 9-11 được minh họa bằng StarDog 7+ với reasoning SL. Kết quả OOPS/FOOPS trong bài không phải kết quả đã chạy lại của dự án.

Repository: https://github.com/emmo-repo/application-battery-testing-ontology. Commit đã kiểm tra ngày 06/10/2026: `c4bcc82580861e18d08a6e3bebe893caf4c8c314`. Có schema, cá thể, bản schema-and-individuals và dependencies. README ghi các bản beta của EMMO/CHAMEO trong khi TTL hiện tại đã có imports khác, nên phải khóa và kiểm tra import closure.

Zenodo được bài dẫn: https://doi.org/10.5281/zenodo.11384737. Trong phiên kiểm tra 06/10, trang/API trả 403; chưa kiểm tra file bên trong. Schema và cá thể GitHub truy cập được. Chưa chạy tái lập, reasoner, SHACL hay đánh giá LLM.

### 3.2. Nguồn phụ và vai trò

| Nguồn | Kế thừa dự kiến | Giới hạn |
|---|---|---|
| Battery Domain Ontology | Khái niệm về pin, thành phần, đại lượng và dữ liệu | Khóa phiên bản tương thích với BTO; không trộn các phiên bản latest |
| BIPV-BES-BEF, Yi et al. (2025) | Tham khảo thông số và ngữ cảnh O&M của BES | Không reproduce toàn bộ hệ PV/building |
| EMS4HESS/PECO, Stefan et al. (2026) | Tham khảo mô hình energy asset và thuộc tính tĩnh/động | Chỉ chọn phần cần cho module BESS, không kéo scope EMS/HESS/community vào dự án |
| BESOI, He et al. (2023) | Tham khảo kiểm tra nhập nhằng, bất nhất và dư thừa khi tích hợp | Không mặc định tương đồng nhãn hoặc embedding đủ để khai báo equivalentClass |

Chọn tối đa một nguồn ontology năng lượng để ánh xạ trực tiếp ngoài hệ BTO/BDO; các nguồn còn lại dùng thảo luận phương pháp. Không reproduce nhiều bài song song.

Nguồn:

- https://github.com/emmo-repo/domain-battery
- https://www.repository.cam.ac.uk/items/957cec22-210a-42a4-9dda-11b512aca8e6
- https://ietresearch.onlinelibrary.wiley.com/doi/10.1049/gtd2.70313
- https://repository.hkust.edu.hk/ir/Record/1783.1-167871

## 4. Phạm vi được đề xuất

| Nội dung | Phạm vi cơ bản |
|---|---|
| Hệ thống | Một cấu hình BESS tham chiếu; nhiều hồ sơ/tình huống gắn với cấu hình đó |
| Đối tượng chính | Battery pack; cell/module được biểu diễn khi nguồn cho phép; PCS/BMS chỉ ở mức nhận diện hoặc quan hệ cần cho CQ |
| Thông số | Điện áp, dòng điện, dung lượng Ah và năng lượng Wh/kWh khi nguồn có; nhiệt độ là ngữ cảnh đo/áp dụng |
| Bằng chứng | Datasheet công khai, báo cáo/dataset thử, metadata và provenance |
| Use case tái lập | Thử nghiệm cao áp separator theo BTO |
| Use case mở rộng | Liên kết một loại thử nghiệm dung lượng với hồ sơ đối tượng thử; ưu tiên pack nếu có dữ liệu đủ |
| Chức năng | Truy vấn, kiểm tra dữ liệu, giải thích kết quả và đề xuất thông tin cần bổ sung |
| Ngoài scope kỳ này | Digital twin hoàn chỉnh, điều khiển thời gian thực, MPC/MILP, dự báo SoH/RUL, phân loại chất lượng pin, toàn hệ PV-BESS-EVCS, huấn luyện LLM |

Scope BESS là hồ sơ và mô hình tham chiếu, không phải đã có log vận hành thực của một trạm BESS. Nếu chỉ có thử nghiệm cell thì giữ kết quả ở cấp cell; không nhân/chuyển kết quả thành đo đạc pack. Khả năng áp dụng cấp BESS lúc đó được đánh giá bằng ca tham chiếu/synthetic có nhãn và giới hạn rõ.

## 5. Dữ liệu và điều kiện mở rộng

### 5.1. Nguồn và quy mô mục tiêu

1. Schema/cá thể BTO: làm đầu vào tái lập. Dữ liệu dựng lại từ hình trong bài phải ghi reconstructed.
2. Khoảng 5-10 tài liệu công khai đã xác minh liên quan tới battery pack/BESS và phương pháp thử, từ đó lập hồ sơ nguồn cho các thông số trong scope. Đây là mục tiêu thu thập, chưa phải số tài liệu đã có.
3. Một nguồn thử nghiệm có metadata đủ xác định đối tượng, đại lượng, đơn vị, phương pháp và điều kiện; không buộc tải toàn bộ chuỗi thời gian nếu CQ chỉ cần metadata/kết quả đã báo cáo.
4. Khoảng 60-80 hồ sơ tình huống để đánh giá logic, kèm 100-120 câu hỏi. Real, reconstructed và synthetic được tách nhãn, nguồn và kết quả báo cáo.

Tài liệu nguồn và artefact cục bộ phải có manifest: ID, URL, ngày thu thập, version/hash nếu phù hợp, phạm vi đối tượng và quyền sử dụng đã ghi nhận. Không đưa dữ liệu nội bộ vào benchmark công khai.

### 5.2. Gate dữ liệu ngày 20/10

- Xác minh được ít nhất một hồ sơ pack/BESS công khai có các thông số cần cho CQ.
- Kiểm tra dữ liệu thử dung lượng có đủ metadata hay không.
- Nếu chưa có test pack: chọn dữ liệu cell công khai cho phần thử nghiệm và dùng BESS tham chiếu riêng; ghi rõ không có xác thực thực nghiệm pack/BESS. Nếu điều này không đáp ứng tiêu chí giảng viên, giảm claim/use case mở rộng trước khi triển khai.
- Không bổ sung số đo, cấu hình hay quan hệ thành phần như dữ liệu thực khi nguồn không cung cấp.

## 6. Ontology và cơ chế kiểm tra

### 6.1. Ba module

**Module A - thử nghiệm:** tái sử dụng BTO/CHAMEO cho phương pháp, sample/DUT, môi trường, thiết bị đo, calibration, tham số và dataset. Giữ lớp/IRI gốc khi đáp ứng nghĩa cần dùng.

**Module B - BESS:** biểu diễn BESS tham chiếu và các battery pack/module/cell có căn cứ; quan hệ thành phần; thông số của đúng đối tượng. Tài sản BESS và DUT liên kết bằng định danh hoặc quan hệ tường minh, không bằng trùng tên đơn thuần. Không đồng nhất BESSSystem với BatterySample.

**Module C - phát biểu và bằng chứng:** biểu diễn ParameterAssertion, EvidenceReference, ComparisonContext và ValidationResult (tên lớp ứng dụng dự kiến, có thể tái sử dụng thuật ngữ tương đương từ ontology nguồn). Mỗi phát biểu gồm đối tượng, đại lượng, loại công bố/đo, giá trị, đơn vị, thời gian, điều kiện, nguồn và mức xác minh. Mỗi kết quả kiểm tra lưu rule ID, inputs, trạng thái, lý do và evidence IDs.

Chỉ thêm khái niệm khi CQ cần; không đặt chỉ tiêu số lớp. Lập bảng mapping có định nghĩa và căn cứ; không tự dùng owl:equivalentClass cho hai nhãn gần nghĩa. Kiểm tra coherence sau mỗi lần ánh xạ quan trọng.

### 6.2. Nhất quán khác với bằng nhau

Chỉ so sánh trực tiếp khi hai phát biểu có cùng đối tượng/phạm vi, cùng đại lượng và ý nghĩa thông số, đơn vị tương thích, thời gian/điều kiện thích hợp theo quy tắc đã công bố. Dung lượng danh định và dung lượng đo khác nhau không tự là mâu thuẫn; hai lần đo theo thời gian/chu kỳ khác nhau cũng không tự là mâu thuẫn.

Ah không tự tương đương kWh. Không chuyển đổi khi chưa có định nghĩa phép tính và dữ liệu điện áp/điều kiện cần thiết. Không tự suy quy tắc vật lý từ độ dày separator hoặc suy giới hạn pack từ thông số cell.

### 6.3. CQ mở rộng tối đa 6 câu

| ID | Câu hỏi năng lực | Đầu ra mong muốn |
|---|---|---|
| ECQ1 | Thông số/kết quả thử thuộc đối tượng nào và đối tượng đó liên hệ với BESS ra sao? | Asset/DUT ID và đường quan hệ có nguồn |
| ECQ2 | Giá trị được công bố hay được đo, theo phương pháp/điều kiện nào? | Loại phát biểu, test context và source |
| ECQ3 | Hai giá trị có đủ điều kiện để so sánh trực tiếp không? | Comparable/not comparable/insufficient evidence cùng lý do |
| ECQ4 | Hồ sơ vi phạm quy tắc kiểu dữ liệu, đơn vị hoặc quan hệ đối tượng nào? | Danh sách lỗi cùng field và rule ID |
| ECQ5 | Có mâu thuẫn giữa các phát biểu trong cùng ngữ cảnh hay không? | Status và các bằng chứng liên quan; không tự chọn nguồn đúng |
| ECQ6 | Cần bổ sung gì hoặc được chuẩn hóa gì để hoàn thành kiểm tra? | Missing fields/safe transformations với nguồn và change log |

CQ gốc được lưu register riêng để tách mức tái lập với mức mở rộng. Không tính 3 CQ ngoài scope của BTO thành thất bại của bài gốc. Yêu cầu calibration validity hoặc so sánh giới hạn chỉ triển khai nếu CQ/use case đã chọn có policy có nguồn; không tự đặt thời hạn hoặc ngưỡng.

### 6.4. Trạng thái và phép sửa

- `consistent_with_checked_rules`: đủ dữ liệu cho các rule đã kiểm tra, không tìm thấy vi phạm trong phạm vi này.
- `inconsistent`: có bằng chứng vi phạm một rule, bao gồm mâu thuẫn nguồn trong ngữ cảnh có thể so sánh.
- `insufficient_evidence`: thiếu field, nguồn hoặc điều kiện cần kết luận.
- `not_comparable`: có thông tin cho thấy hai phát biểu khác đối tượng, đại lượng/loại thông số hoặc điều kiện nên không được so sánh trực tiếp.

Nếu một hồ sơ có nhiều vấn đề, lưu nhiều kết quả kiểm tra thay vì ép mọi phát hiện vào một nhãn duy nhất. Cần quy tắc tổng hợp report nếu UI hiển thị trạng thái chung.

Chuẩn hóa số và V/kV được phép bằng phép biến đổi xác định khi nghĩa/đơn vị đã biết; giữ raw value, normalized value và transform ID. Không tự điền giá trị, nguồn, đơn vị hay chứng chỉ còn thiếu. Đề xuất sửa chỉ áp dụng bản derived riêng; không ghi đè raw source. Missing record trong KG không chứng minh sự kiện chưa từng xảy ra.

OWL/reasoner: ngữ nghĩa và suy luận kiểu/quan hệ. SHACL: kiểm tra cấu trúc, trường bắt buộc theo profile và kiểu dữ liệu. SPARQL/phép tính xác định: đối chiếu ngữ cảnh, số học và bằng chứng. LLM: chọn truy vấn mẫu và diễn đạt output. Reasoner consistency và consistency của hồ sơ là hai mức đánh giá khác nhau.

## 7. Vai trò LLM và demo

Luồng: nguồn -> mapping -> KG -> truy vấn/validator -> kết quả cấu trúc + bằng chứng -> LLM giải thích.

LLM dùng một model có ID cấu hình cố định, query templates có tham số và output schema. Không cần fine-tuning, nhiều agents hoặc text-to-SPARQL tự do ở scope cơ bản. LLM không tự tạo rule/giá trị nghiệp vụ đã được chấp nhận. Đề xuất mapping từ LLM cần review trước khi dùng làm dữ liệu chính thức.

Demo hỗ trợ 4 nhóm việc: xem hồ sơ một asset; xem nguồn và điều kiện của thông số; chạy kiểm tra hai phát biểu/hồ sơ; hỏi tại sao kết luận nhất quán, bất nhất, thiếu hoặc không so sánh được. Kết quả có rule và source IDs có thể mở xem.

## 8. Kế hoạch nghiên cứu và đánh giá

### 8.1. Câu hỏi nghiên cứu

- RQ1: Mô hình liên kết BTO-BESS có biểu diễn và truy vấn đúng các thông số cùng đối tượng/điều kiện/nguồn cần cho CQ không?
- RQ2: Kiểm tra ngữ cảnh và bằng chứng có giúp phát hiện lỗi gán thông số và mâu thuẫn hồ sơ so với kiểm tra cấu trúc đơn thuần không?
- RQ3: LLM dùng kết quả kiểm tra có giảm kết luận không đủ căn cứ so với hỏi đáp từ văn bản hoặc KG không validation không?

Không tuyên bố novelty trước khi hoàn thành đối chiếu tài liệu. Tính học thuật nằm ở một mô hình liên kết có đặc tả, một bộ lỗi có oracle và thí nghiệm đối chứng có thể chạy lại.

### 8.2. Các thí nghiệm

**E0 - tái lập:** BTO gốc, dữ liệu gốc/công khai và truy vấn Hình 9-11; đối chiếu bindings, kiểu/đơn vị và reasoning regime. Truy vấn Hình 10 rộng có thể lấy cả thuộc tính thiết bị; ghi nhận kết quả gốc, tách bản truy vấn sửa như một thay đổi. Nếu thay StarDog, báo cáo tái lập chức năng và sai khác ngữ nghĩa. Không coi owlrl tự tương đương StarDog SL hoặc OWL DL.

**E1 - đóng góp lõi:** trên cùng module BTO-BESS và cùng inputs, so sánh kiểm tra cấu trúc với kiểm tra cấu trúc + đối tượng + ngữ cảnh + evidence. Tách ablation bỏ context checks để đo riêng vai trò ngữ cảnh. Validator trên JSON chuẩn hóa với cùng rule có thể dùng làm đối chứng bổ sung nhỏ; nếu cho kết quả tương đương, báo cáo trung thực và đánh giá lợi ích truy vấn/tái sử dụng thay vì ép kết luận KG tốt hơn.

**E2 - hỏi đáp:** Text RAG; LLM + BTO-BESS KG chưa có validator mới; LLM + KG + validator/evidence. Dùng cùng LLM, tài liệu nguồn, policies được phép dùng và ngân sách context hợp lý. BTO gốc không có CQ BESS được đánh giá ở E0, không dùng sự thiếu scope của bài gốc để làm lợi thế giả cho E2.

### 8.3. Benchmark và oracle

Mục tiêu 60-80 hồ sơ, 100-120 câu hỏi. Nhóm lỗi: kiểu/đơn vị; gán sai cell/module/pack; nhầm nominal/measured; khác điều kiện được nhận là mâu thuẫn; nguồn mâu thuẫn thật trong cùng context; metadata/evidence thiếu. Có hồ sơ hợp lệ, nhiều experiment và ca ngay tại biên nếu rule có ngưỡng.

Mỗi hồ sơ có input-only, expected findings/status, rationale và nguồn/rule. Oracle do người làm dự án lập theo rubric, nhờ giảng viên/người có kiến thức miền duyệt rule và một phần ca. LLM không phải oracle duy nhất. Synthetic kiểm tra logic dữ liệu, không dùng chứng minh đặc tính vật lý BESS.

Chia dev/test theo tình huống, experiment và họ lỗi/câu hỏi phù hợp; paraphrase cùng hồ sơ không được nằm cả hai tập. Tập test đóng băng 01/12, expected outputs không nằm trong KG mà hệ thống truy vấn. Sửa lỗi sau đánh giá phải có version mới và báo cáo rõ; không chọn riêng các ca thuận lợi.

### 8.4. Chỉ số và tiêu chí hoàn thành

- Ontology: parse/import closure, coherence theo reasoner được chọn, CQ correctness theo bindings, coverage có lý do và mapping review.
- Validator: precision/recall/F1 theo nhóm lỗi, độ đúng trạng thái, lỗi coi không-comparable thành inconsistent, lỗi kết luận consistent khi thiếu bằng chứng.
- LLM: độ đúng câu trả lời, mức hỗ trợ của evidence, khẳng định không có căn cứ, xử lý thiếu dữ liệu, latency và API tokens/cost.
- Chuẩn hóa: phép sửa đúng và thay đổi sai; giữ được trace raw -> derived.

Chỉ tiêu hoàn thành: có E0 cùng gap log; CQ mở rộng có expected outputs độc lập; mọi rule được triển khai có ca đúng/sai/thiếu hoặc không-comparable và biên khi thích hợp; E1/E2 có bảng kết quả và phân tích lỗi. Kết quả định lượng được báo cáo dù cải tiến không tốt hơn baseline. Không đặt sẵn tỷ lệ accuracy giả định là kết quả bắt buộc.

## 9. Timeline và báo cáo hằng tuần

Giữ các mốc báo cáo thứ Ba, 19:00 giờ Việt Nam, từ 13/10 đến 29/12; tổng kết 31/12 lúc 19:00. Ngày 31/12 là tổng kết sau 2 ngày, không phải một kỳ 7 ngày mới.

| Kỳ làm việc | Báo cáo | Trọng tâm | Đầu ra kiểm tra được |
|---|---|---|---|
| 06-12/10 | 13/10/2026 | Đọc BTO, xác định CQ và scope BESS, kiểm kê nguồn | Scope v2, CQ register, source/import manifest và môi trường |
| 13-19/10 | 20/10/2026 | Nạp BTO, chạy Hình 9-11; gate dữ liệu pack/test | Query outputs, bảng đối chiếu, gap log và quyết định cấp dữ liệu |
| 20-26/10 | 27/10/2026 | Hoàn thiện baseline BTO, đặc tả module BESS nhỏ | Baseline v1, ma trận 11 CQ, sơ đồ BESS và mapping draft |
| 27/10-02/11 | 03/11/2026 | Chốt 4-6 CQ mở rộng, assertions và context/rules | Ontology design v1, mapping review, rubric và benchmark protocol |
| 03-09/11 | 10/11/2026 | Mapping dữ liệu, SHACL và kiểm tra field/unit | KG mẫu, shapes có targets, ca đúng/sai/thiếu có trace |
| 10-16/11 | 17/11/2026 | Kiểm tra đối tượng/ngữ cảnh/nguồn và phép chuẩn hóa | Validator v1, demo không LLM, oracle pilot 15-20 hồ sơ |
| 17-23/11 | 24/11/2026 | LLM chọn query templates, diễn đạt report | Demo hỏi đáp, output schema, cache và pilot E2 |
| 24-30/11 | 01/12/2026 | Hoàn thiện benchmark và các baseline | Dataset v1, dev/test manifests, code/model/prompt freeze |
| 01-07/12 | 08/12/2026 | Chạy E1/E2, lưu kết quả/cost | Bảng metric đầu tiên, run manifest và response logs |
| 08-14/12 | 15/12/2026 | Phân tích lỗi, ablation context và độ nhạy | Error analysis, kết quả bổ sung có nhãn và kết luận giới hạn |
| 15-21/12 | 22/12/2026 | Viết báo cáo, sơ đồ, hướng dẫn tái lập | Bản thảo hoàn chỉnh, bảng kết quả và script/demo instructions |
| 22-28/12 | 29/12/2026 | Chạy lại, chỉnh sửa và luyện demo | Release candidate, checklist và demo ổn định |
| 29-31/12 | 31/12/2026 | Buffer và đóng gói | Báo cáo cuối kỳ, ontology, dữ liệu/manifest, code và phụ lục |

Gate quan trọng: 20/10 quyết định dữ liệu/cấp thử nghiệm; 03/11 review CQ và rules; 17/11 validator phải chạy được trước khi tăng phần LLM; 01/12 đóng băng test và scope; 15/12 khóa tính năng. Nếu chậm, giảm số CQ hoặc độ rộng dữ liệu/giao diện, giữ E0 và một luồng kiểm tra xuyên suốt; không gộp thêm EMS/MPC.

## 10. Báo cáo và nguồn tiến độ

Báo cáo 1-2 trang: mục tiêu tuần; việc hoàn thành có evidence; CQ/mapping/validation metrics; lỗi; task 7 ngày tới; tối đa 3 câu hỏi cần thầy chỉ điểm. Tách phần kế thừa, phần mới và mức đã kiểm chứng. Nếu chưa có tiến độ mới phải ghi rõ, không biến mục kế hoạch thành kết quả.

Mẫu: `D:\Project_3\bao_cao\BTO\MAU_BAO_CAO_TUAN.md`. Báo cáo mới tiếp tục lưu trong `D:\Project_3\bao_cao\BTO` để giữ lịch sử và liên kết automation. Không tự gửi báo cáo cho giảng viên. Không đọc file API keys/credentials khi rà tiến độ.

Automation IDs được giữ để cập nhật nội dung, không tạo lịch trùng: `b-o-c-o-tu-n-project-3-bto` và `t-ng-k-t-project-3-bto-ng-y-31-12`. Lịch đã tạo trong phiên trước; công cụ scheduler xác nhận riêng việc cập nhật sang scope v2. Lượt chạy cần đọc file local nên máy/app và thư mục dự án phải truy cập được.

## 11. Tài nguyên và quản lý phạm vi

Ưu tiên máy cá nhân, Protégé, một môi trường RDF/SPARQL và validator SHACL, một reasoner thích hợp với imports/profile đã chọn. Chọn stack sau khi kiểm tra môi trường tái lập BTO; không mặc định công cụ suy luận nhẹ đủ cho toàn bộ EMMO. Chưa cần GPU hoặc fine-tuning nếu dùng LLM API.

Khoảng 10-15 giờ/tuần; theo dõi bằng artefact thực. API dùng một model, lưu version/prompt/response, cache và có cap số lần chạy. Đặt budget sau pilot token count; không tự phát sinh experiment tốn phí trong lượt báo cáo tự động.

Rủi ro chính và xử lý: imports khác phiên bản -> lock/import manifest; thiếu test pack -> giảm claim và gắn nhãn cấp cell/synthetic; rules không có căn cứ -> loại khỏi core hoặc chờ duyệt; scope lớn -> chỉ một cấu hình, một loại thử mở rộng; LLM không ổn -> giảm chức năng diễn đạt, bảo toàn validator và evidence.

## 12. Sản phẩm cuối kỳ và việc cần thầy định hướng

Sản phẩm:

1. Báo cáo tái lập BTO với queries, outputs và gap log.
2. Ontology BTO-BESS extension, source/version manifest và bảng mapping.
3. CQ register, SHACL/rules/query templates và mô hình provenance.
4. Benchmark input-only, oracle riêng, rubric và dev/test manifests.
5. Demo kiểm tra hồ sơ + hỏi đáp có evidence.
6. Bảng kết quả E1/E2, logs/cost, error analysis và báo cáo cuối kỳ.

Các điểm cần giảng viên review: tái lập chức năng có được chấp nhận nếu đổi StarDog; mức BESS tham chiếu khi không có đo pack thật; loại thử nghiệm mở rộng và dữ liệu; định nghĩa comparable/consistent cùng tolerance nếu cần; mức bắt buộc của lớp LLM và người hỗ trợ duyệt oracle.

## 13. Việc ngay trước báo cáo đầu tiên

1. Chốt với thầy tên đề tài, BTO là key paper và use case BESS giới hạn.
2. Lập register cho 11 CQ gốc và 4-6 CQ mở rộng; gắn expected answer/data needs.
3. Khóa repository/imports và chạy truy vấn môi trường Hình 9 trước.
4. Lập source manifest cho hồ sơ BESS và dữ liệu thử nghiệm, ghi rõ khoảng thiếu.
5. Ghi progress notes, query outputs và errors để báo cáo 13/10 có căn cứ.
