# Project 3: tái lập và phát triển Battery Testing Ontology

> Kế hoạch lịch sử v1. Phạm vi hiện hành đã được định nghĩa lại trong [KE_HOACH_BESS_2026-12-31.md](KE_HOACH_BESS_2026-12-31.md), ngày 06/10/2026. Không dùng phạm vi dưới đây thay cho kế hoạch v2.

Ngày lập: 06/10/2026. Hạn hoàn thành: 31/12/2026. Múi giờ: Asia/Saigon (UTC+7).

Đây là kế hoạch đề xuất để trao đổi với giảng viên, chưa phải scope đã được giảng viên nghiệm thu. Giả định sinh viên dành khoảng 10-15 giờ mỗi tuần. Các mốc đánh giá là mục tiêu, không phải kết quả đã đạt.

## 1. Tên đề tài và mục tiêu

**Tái lập và mở rộng Battery Testing Ontology cho kiểm tra dữ liệu thử nghiệm pin và hỏi đáp có truy vết bằng chứng.**

Mục tiêu chính: tái lập khả năng biểu diễn và truy vấn của BTO; xây một lớp mở rộng nhỏ để kiểm tra tính đầy đủ, nhất quán và tương thích của metadata thử nghiệm; đánh giá liệu lớp kiểm tra đó giúp hệ thống LLM + KG trả lời đúng và biết giới hạn kết luận tốt hơn hay không.

Đầu ra là công cụ hỗ trợ kiểm tra hồ sơ thử nghiệm ngoại tuyến. Kết luận tương thích chỉ áp dụng cho các điều kiện được mô hình hóa, không chứng nhận toàn bộ thử nghiệm an toàn hoặc được phép thực hiện. Không triển khai điều khiển thiết bị, digital twin, MPC/MILP, dự báo SoH hay phân loại chất lượng cell trong scope cơ bản.

## 2. Bài báo và bằng chứng đã kiểm tra

Del Nostro et al., *Battery testing ontology: An EMMO-based semantic framework for representing knowledge in battery testing and battery quality control*, Computers in Industry 164 (2025), 104203. DOI: https://doi.org/10.1016/j.compind.2024.104203. Bài được chấp nhận 26/10/2024, trực tuyến 08/11/2024.

Nguồn tại máy: `D:\Project_3\Battery testing ontology.pdf` (16 trang).

- Đã đọc nội dung và xem bảng CQ, sơ đồ lõi, taxonomy, các ảnh truy vấn và sơ đồ cá thể.
- Bài có 11 CQ. CQ1,2,3,4,5,7,8,10 nằm trong scope; CQ6,9,11 được bài đặt ngoài scope. Một số CQ có phạm vi chỉ được đáp ứng một phần, ví dụ CQ1 không bao gồm mọi đại lượng liệt kê.
- BTO là application ontology, kế thừa EMMO, CHAMEO và liên kết BDO/EDO. Bài không triển khai LLM hoặc GraphRAG.
- Use case minh họa là thử nghiệm cao áp trên lớp separator; dữ liệu mẫu mô tả môi trường, thiết bị, mẫu, quy trình và liên kết tới dữ liệu đo.
- Hình 9,10,11 minh họa truy vấn trên StarDog 7+ với reasoning SL. Số dòng trong ảnh tương ứng là 3,8,6, không phải bằng chứng hiệu năng tổng quát.
- Bài báo cáo OOPS không phát hiện pitfalls và FOOPS 100%. Đây là kết quả công cụ trong bài, không phải điểm đã tái lập hay bằng chứng mọi quyết định nghiệp vụ đúng.
- Repository cũ chuyển hướng tới https://github.com/emmo-repo/application-battery-testing-ontology. Commit được kiểm tra: `c4bcc82580861e18d08a6e3bebe893caf4c8c314`, ngày 16/12/2025. Có schema, individuals, schema-and-individuals, tài liệu và ontology dependencies.
- README ghi EMMO 1.0.0-beta5, CHAMEO 1.0.0-beta3; TTL hiện tại có import EMMO 1.0.2 và các IRI domain không khóa phiên bản. Phải xác minh import closure, không mặc định toàn bộ repository hiện tại đúng môi trường của bài.
- TTL cá thể chứa một số numerical values dưới dạng chuỗi, measurement timestamp bị comment và liên kết dataset cần xác minh. Giữ nguyên bản gốc; các bản chuẩn hóa phải tách riêng, có log biến đổi.
- Zenodo được bài dẫn: https://doi.org/10.5281/zenodo.11384737. Cả API và trang record trả HTTP 403 trong phiên 06/10/2026. Chưa xác minh file bên trong, không kết luận dataset không công khai.
- Chưa chạy reasoner, OOPS/FOOPS, truy vấn tái lập hoặc đánh giá LLM. Runtime Python kiểm tra chưa có rdflib; đây là việc thiết lập môi trường tuần đầu, không phải lỗi ontology.

## 3. Thiết kế ontology hợp lý

### 3.1. Ba lớp riêng biệt

1. **Lõi kế thừa:** giữ nguyên BTO cùng imports đã khóa. Dùng các lớp mẫu, quy trình, thiết bị, môi trường, calibration, measurement parameter và trace data của ontology gốc. Không tạo lớp mới nếu khái niệm gốc đã đáp ứng.
2. **Dữ liệu ứng dụng:** cá thể cho từng experiment, sample, instrument, calibration record, dataset và thuộc tính có value + unit + source. Dữ liệu chuỗi thời gian giữ trong file, KG lưu metadata, địa chỉ dataset và nguồn gốc.
3. **Mở rộng kiểm tra và bằng chứng:** namespace riêng cho TestRequirement, ValidationResult, EvidenceReference và quan hệ cần thiết. Chỉ thêm lớp khi CQ mới đòi hỏi. Ánh xạ chính xác sang BTO/CHAMEO/EMMO được ghi lại; tránh equivalentClass nếu mới chỉ gần nghĩa.

OWL/reasoner phục vụ ngữ nghĩa và suy luận kiểu; SHACL phục vụ kiểm tra dữ liệu yêu cầu có mặt và đúng cấu trúc; SPARQL/phép tính xác định phục vụ so sánh số, thời gian và truy xuất bằng chứng. OWL theo open-world không tự coi thiếu calibration record là thiết bị chưa được hiệu chuẩn.

SHACL theo chuẩn W3C: https://www.w3.org/TR/shacl/. OWL primer: https://www.w3.org/TR/owl2-primer/.

### 3.2. Bộ CQ

Lập ma trận đầy đủ 11 CQ gốc, nhưng triển khai trước 8 CQ trong scope và ghi rõ phần chưa thể trả lời vì thiếu dữ liệu. Không tuyên bố hoàn thành mọi CQ chỉ vì đã tạo tên lớp.

Thêm tối đa 6 CQ mới:

- ECQ1: hồ sơ của thử nghiệm cụ thể có đủ các trường bắt buộc theo profile đã chọn không?
- ECQ2: điện áp yêu cầu có vượt giới hạn thiết bị không, sau khi kiểm tra và chuẩn hóa đơn vị?
- ECQ3: bản ghi hiệu chuẩn có thuộc đúng thiết bị và còn hiệu lực tại thời điểm đo không, nếu có chính sách hiệu lực được cung cấp?
- ECQ4: sampling interval/end time và các đại lượng có đơn vị, kiểu dữ liệu hợp lệ không?
- ECQ5: mỗi giá trị và kết luận được hỗ trợ bởi tài liệu, dataset hoặc rule nào?
- ECQ6: lỗi nào được phép sửa bằng biến đổi xác định và lỗi nào cần người dùng bổ sung/xác minh?

Quy tắc nghiệp vụ phải có nguồn hoặc đánh dấu là chính sách giả lập được giảng viên duyệt. Không suy điện áp yêu cầu từ độ dày separator nếu chưa có quan hệ vật lý đã được xác nhận. Không tự đặt hạn hiệu chuẩn là một năm. Phân biệt độ chính xác, độ không đảm bảo đo và độ phân giải thiết bị.

### 3.3. Trạng thái và fallback

- `satisfies_checked_requirements`: đáp ứng các điều kiện đã kiểm tra, trong phạm vi xác định.
- `violates_checked_requirement`: có bằng chứng vi phạm một điều kiện cụ thể.
- `insufficient_evidence`: thiếu dữ liệu, đơn vị, policy hoặc nguồn cần thiết.
- `conflicting_evidence`: các nguồn liên quan mâu thuẫn mà chưa có quy tắc ưu tiên được xác nhận.

Có thể đề xuất chuẩn hóa V/kV hoặc chuỗi số hợp lệ bằng phép biến đổi xác định, giữ nguyên raw value và provenance. Không dùng LLM điền chứng chỉ calibration, ngưỡng pass/fail, đơn vị còn thiếu hoặc sửa giới hạn thiết bị. Sửa chữa không được ghi đè dữ liệu gốc; bản derived luôn có change log.

## 4. Hệ thống và vai trò của LLM

Luồng: dữ liệu/metadata -> mapping đã xác minh -> KG -> validation và kiểm tra điều kiện -> kết quả cấu trúc + evidence -> diễn đạt cho người dùng.

LLM nhận câu hỏi, chọn intent/query template có tham số và diễn đạt kết quả. Trước mắt dùng template SPARQL, chưa cần text-to-SPARQL tự do. LLM không làm oracle nghiệp vụ hay quyết định thay validator. Mỗi kết luận phải có experiment ID, trạng thái, điều kiện đã kiểm tra, giá trị, đơn vị, nguồn và điều kiện còn thiếu.

Lõi tái lập không cần API LLM. Lớp LLM triển khai sau khi query và validation hoạt động. Dùng một model có ID phiên bản cố định, lưu prompt/config/response và cache; không so sánh hàng loạt model trong scope cơ bản.

## 5. Tái lập và đánh giá

### 5.1. Tái lập bài gốc

- Khóa repository, imports, môi trường, bộ dữ liệu và hashes.
- Tách asserted triples và inferred triples; ghi rõ entailment regime của mỗi truy vấn.
- Chép và chạy truy vấn Hình 9-11 trên dữ liệu gốc; đối chiếu từng binding/value/unit với ảnh.
- Hình 10 dùng mẫu truy vấn rộng: phải kiểm tra nó có lấy cả thuộc tính thiết bị không. Bản truy vấn sửa để ràng buộc theo experiment/sample là cải tiến, không âm thầm thay thế baseline gốc.
- StarDog theo bài là lựa chọn tái lập gần nhất nếu truy cập được. Nếu dùng công cụ khác, báo cáo đó là tái lập chức năng và ghi khác biệt reasoning; không mặc định owlrl tương đương StarDog SL hoặc reasoner OWL DL.
- Chạy lại kiểm tra ontology và ghi phiên bản/ngày/tool outputs; không đặt mục tiêu bắt buộc FOOPS 100% nếu điều kiện dịch vụ đã thay đổi.
- Nếu Zenodo tiếp tục không truy cập được, tái lập phần metadata bằng TTL cá thể công khai; phần dữ liệu đo chưa tái lập phải ghi rõ. Fixture từ hình trong bài là reconstructed data, không giả danh đo thực.

### 5.2. Đánh giá mở rộng

Câu hỏi nghiên cứu chính: lớp kiểm tra dữ liệu và bằng chứng trên BTO có cải thiện độ đúng và khả năng tránh kết luận quá mức của hệ thống LLM + KG khi metadata thiếu, sai đơn vị hoặc mâu thuẫn hay không?

So sánh trên cùng nguồn thông tin, tập câu hỏi và LLM:

1. Text RAG từ tài liệu/metadata.
2. LLM + BTO/KG với truy vấn, chưa có lớp validation mới.
3. LLM + BTO/KG + validation + evidence theo đề xuất.

Có thể dùng validator xác định không LLM làm mốc kết quả cấu trúc. Tách ablation chuẩn hóa đơn vị/bằng chứng nếu thời gian cho phép; không thêm kiến trúc lớn chỉ để có nhiều baseline.

Tập đánh giá mục tiêu: 60-80 hồ sơ tình huống có input-only, gồm đúng, sai, thiếu và mâu thuẫn; 100-120 câu hỏi gắn với các tình huống. Dữ liệu đo thật, dữ liệu reconstructed và synthetic phải có nhãn riêng. Mẫu synthetic dùng đánh giá logic kiểm tra, không chứng minh tính đúng vật lý của pin. Người có kiến thức miền duyệt rule, rubric và một phần oracle trước khi chốt.

Chia dev/test theo tình huống, experiment và họ mẫu câu; không chia ngẫu nhiên những paraphrase của cùng một hồ sơ. Expected outputs nằm ngoài KG được truy vấn. Test phải gồm nhiều experiment để phát hiện lẫn sample/hardware và các ca nằm đúng ngưỡng, ngay dưới/trên ngưỡng.

Chỉ số: CQ correctness theo bindings, precision/recall/F1 phát hiện lỗi theo từng nhóm, độ đúng trạng thái, tỷ lệ khẳng định không có bằng chứng, mức hỗ trợ bằng chứng, trả lời đúng khi thiếu dữ liệu, độ trễ và API token/cost. Với phép sửa: đo sửa đúng và thay đổi sai. Báo cáo khoảng tin cậy cho metric chính nếu mẫu đủ; chấm theo rubric và reviewer, không dùng LLM tự chấm làm nguồn chuẩn duy nhất.

Tiêu chí hoàn thành: đủ artefact tái lập, công khai toàn bộ sai khác; mọi rule trong scope có ca đúng/sai/thiếu/biên và trace; đánh giá đủ ba hệ thống; mọi hạn chế có ví dụ. Kết quả không cải thiện vẫn được báo cáo, không lựa chọn riêng những ca có lợi.

## 6. Timeline và đầu ra mỗi tuần

Mỗi tuần dành khoảng 20% cho đọc/ghi chép, 50% triển khai, 20% kiểm tra và 10% báo cáo. Tuần chạy thí nghiệm ưu tiên kiểm tra hơn đọc mở rộng. Các ngày báo cáo cách nhau đúng 7 ngày, từ 13/10 đến 29/12; ngày 31/12 có tổng kết riêng sau 2 ngày.

| Kỳ công việc | Ngày báo cáo | Công việc trọng tâm | Đầu ra cần kiểm tra |
|---|---|---|---|
| 06-12/10 | 13/10/2026 | Đọc BTO, lập ma trận CQ, kiểm kê nguồn và khóa môi trường | Tóm tắt bài, CQ register, manifest imports/data, scope v1 |
| 13-19/10 | 20/10/2026 | Nạp BTO và cá thể; chạy truy vấn Hình 9-11 | Query files, kết quả đối chiếu và reproduction gap log |
| 20-26/10 | 27/10/2026 | Hoàn thiện 8 CQ trong scope; kiểm tra reasoning | Baseline v1, bảng CQ chạy được/chưa đủ dữ liệu và lý do |
| 27/10-02/11 | 03/11/2026 | Thiết kế tối đa 6 CQ mới, rules và bộ tình huống | Extension design, unit/time policies có nguồn, benchmark protocol được review |
| 03-09/11 | 10/11/2026 | Mapping, SHACL và kiểu dữ liệu/đơn vị | Shapes có target, trace validation, ca đúng/sai/thiếu |
| 10-16/11 | 17/11/2026 | Kiểm tra yêu cầu-thiết bị, calibration theo thời gian và provenance | Validator v1, ca ngưỡng và ca nhiều experiment; demo không LLM |
| 17-23/11 | 24/11/2026 | LLM chọn template, trả lời và giải thích; fallback có kiểm soát | Demo hỏi đáp, response schema, cache, lỗi thiếu dữ liệu được giải thích |
| 24-30/11 | 01/12/2026 | Hoàn thiện và đóng băng benchmark/test; baseline Text RAG | Dataset v1, dev/test manifest, rubric, model/prompt freeze |
| 01-07/12 | 08/12/2026 | Chạy ba hệ thống trên test, lưu logs/cost | Bảng metric đầu tiên và run manifest; không sửa theo test để chọn điểm |
| 08-14/12 | 15/12/2026 | Phân tích lỗi và độ nhạy; chạy ablation giới hạn | Error taxonomy, đối chiếu bằng chứng, thống kê và giới hạn |
| 15-21/12 | 22/12/2026 | Viết báo cáo, sơ đồ, tài liệu và chuẩn bị demo | Bản thảo hoàn chỉnh, bảng kết quả và hướng dẫn tái lập |
| 22-28/12 | 29/12/2026 | Kiểm tra chạy lại từ môi trường sạch, chỉnh sửa và luyện trình bày | Release candidate, checklist và demo rehearsed |
| 29-31/12 | 31/12/2026 | Buffer, sửa lỗi trình bày và đóng gói | Báo cáo cuối kỳ, code/data manifest, ontology và phụ lục |

Các mốc quyết định:

- 20/10: nếu imports/reasoner khó tái lập, đóng một cấu hình chạy được, nêu khác biệt; chưa mở rộng sang test loại khác.
- 03/11: giảng viên review CQ/rules/oracle; chỉ triển khai số học khi có căn cứ.
- 17/11: nếu validator chưa ổn định, ưu tiên lõi và giảm giao diện/LLM; không tăng số lớp.
- 01/12: đóng băng test/model/prompt, từ đây không thêm domain hoặc tính năng lớn.
- 15/12: khóa tính năng, tập trung kết quả và báo cáo. Nếu cần sửa lỗi sau test phải đánh dấu và dùng tập test mới/đánh giá bổ sung rõ ràng.

## 7. Báo cáo 7 ngày một lần

Lịch đã được công cụ scheduler xác nhận tạo ở trạng thái ACTIVE ngày 06/10/2026: thứ Ba 19:00 giờ Việt Nam, từ 13/10/2026 đến 29/12/2026. Tổng kết riêng: 31/12/2026 lúc 19:00. Automation ID báo cáo tuần: `b-o-c-o-tu-n-project-3-bto`; ID tổng kết: `t-ng-k-t-project-3-bto-ng-y-31-12`. Lịch tuần được đối chiếu bằng tính recurrence và có đủ 12 ngày báo cáo trong bảng. Việc tạo lịch chưa chứng minh một lượt chạy tương lai đã thành công.

Lượt chạy cần đọc file máy tính nên giữ máy bật, ứng dụng Codex chạy và thư mục dự án còn truy cập được. Nguồn: https://learn.chatgpt.com/docs/automations?surface=app.

Báo cáo dài khoảng 1-2 trang, gồm mục tiêu tuần, việc có bằng chứng đã hoàn thành, kết quả định lượng, lỗi/khó khăn, điều chỉnh scope, việc tuần tới và câu hỏi cho giảng viên. Không chuyển câu trong kế hoạch thành tuyên bố đã làm. Nếu không có cập nhật thì ghi chưa có bằng chứng tiến độ mới.

Nguồn ưu tiên cho báo cáo: ghi chép sinh viên, CQ register, commit/run manifest, query outputs, validation reports và các báo cáo trước. Timestamp file chỉ giúp tìm tài liệu, không tự chứng minh hoàn thành. Mỗi báo cáo lưu `bao_cao\BTO\YYYY-MM-DD_bao_cao_tuan.md` và có thể copy sang Google Docs; không tự gửi cho giảng viên.

## 8. Tài nguyên và câu hỏi cần trao đổi với thầy

Ưu tiên máy cá nhân, Protégé, một triplestore/query runtime, validator SHACL và một LLM endpoint nếu môn học cần LLM. CPU/RAM khoảng 16 GB là điểm khởi đầu cho metadata nhỏ; import closure có thể làm nhu cầu reasoning tăng, cần đo thực tế trước khi mua tài nguyên. Chưa cần huấn luyện model hay mua GPU. API calls có cache và số lần chạy giới hạn; đặt ngân sách sau pilot thay vì ước lượng không có token count.

Các câu hỏi cần thầy định hướng:

1. Mục tiêu reproduce có bắt buộc StarDog SL hay chấp nhận tái lập chức năng bằng stack khác?
2. Có chốt high-voltage separator test làm use case duy nhất trong scope cơ bản không?
3. Phần mở rộng validation + truy vết + LLM có phù hợp tiêu chí Project 3 không?
4. Ai hỗ trợ duyệt rule điện áp, calibration policy và oracle? Có tài liệu công khai nào làm căn cứ?
5. Có thể dùng ca synthetic được gắn nhãn để đánh giá thiếu/sai metadata không?

## 9. Sản phẩm cuối kỳ

1. Baseline BTO cùng nguồn/phiên bản và reproduction report.
2. Ontology extension nhỏ, mapping và CQ register.
3. Shapes/rules/query templates và provenance schema.
4. Benchmark input-only, oracle riêng, rubric và dev/test manifests.
5. Kết quả so sánh, logs, error analysis và giới hạn.
6. Demo hỏi đáp/kiểm tra, hướng dẫn tái lập và báo cáo cuối kỳ.

Nguồn chính bổ sung:

- Repository: https://github.com/emmo-repo/application-battery-testing-ontology
- Individuals đã kiểm tra: https://github.com/emmo-repo/application-battery-testing-ontology/blob/c4bcc82580861e18d08a6e3bebe893caf4c8c314/battery-testing-ontology-individuals.ttl
- Dataset được bài dẫn: https://doi.org/10.5281/zenodo.11384737
- LOT methodology được bài sử dụng: https://doi.org/10.1016/j.engappai.2022.104755
