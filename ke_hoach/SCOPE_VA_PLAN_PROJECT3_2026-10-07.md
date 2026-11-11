# Phạm vi và kế hoạch Project 3

Ngày cập nhật: 07/10/2026. Bắt đầu: 27/09/2026. Hạn hoàn thiện: 31/12/2026.

Các bước thực hiện của giai đoạn đầu: [PLAN_CHI_TIET_GIAI_DOAN_BTO_07-27_10_2026.md](PLAN_CHI_TIET_GIAI_DOAN_BTO_07-27_10_2026.md).

Tài liệu này là kế hoạch hiện hành, thay phần phạm vi/kế hoạch của các bản ngày 06/10. Đây là phương án thực hiện để trao đổi với giảng viên; không ghi rằng thầy đã duyệt các CQ, quy tắc hoặc đóng góp mới.

## 1 Tên đề tài làm việc

**Xây dựng ontology tích hợp bằng chứng thử nghiệm để kiểm tra tính nhất quán của hồ sơ kỹ thuật hệ thống lưu trữ năng lượng bằng pin BESS.**

BTO là bài nền chính để nghiên cứu và tái lập. BattINFO/domain-battery bổ trợ thuật ngữ và ánh xạ metadata. BESS là phạm vi ứng dụng của hồ sơ tham chiếu; mức xác thực bằng đo đạc phụ thuộc dữ liệu công khai thực sự có. Giữ tên làm việc này để không đổi hướng liên tục; nếu chỉ tìm được dữ liệu cell, cần trình giảng viên phần giới hạn trước khi chốt tên chính thức.

## 2 Mục tiêu và câu hỏi nghiên cứu

1. Tái lập mô hình và các truy vấn minh họa BTO, có phiên bản, đầu vào, đầu ra và giải thích sai khác.
2. Liên kết một hồ sơ pin/tham chiếu BESS với bằng chứng thử nghiệm và thuật ngữ đã có trong hệ BTO–BattINFO/domain-battery.
3. Kiểm tra trường thiếu, kiểu/đơn vị, đúng đối tượng và điều kiện so sánh; trả kết quả cùng nguồn và mã quy tắc.
4. Đánh giá bằng ca đúng/sai/thiếu/khác điều kiện, có kết quả chuẩn độc lập và đối chứng dùng cùng dữ liệu.

Câu hỏi nghiên cứu:

- **RQ1**: Tái lập được những truy vấn nào của BTO, và sai khác nào do dữ liệu, phiên bản, truy vấn hoặc suy luận?
- **RQ2**: Mô hình liên kết có trả lời được các CQ về đối tượng, thông số, phép thử và nguồn không?
- **RQ3**: Kiểm tra đối tượng/ngữ cảnh có giảm kết luận sai về bất nhất so với chỉ kiểm tra cấu trúc không?

LLM hỗ trợ hỏi đáp và diễn giải có nguồn là phần mở rộng có điều kiện. Nó không thay validator, không tự đặt giới hạn kỹ thuật và không quyết định nhãn chuẩn của bộ đánh giá. Chỉ thử API khi phần lõi chạy ổn và đã xác định ngân sách; hiện chưa chạy API tốn phí.

## 3 Phạm vi phải hoàn thành

| Phần | Phạm vi cơ bản | Điều kiện hoàn thành |
|---|---|---|
| BTO | Một use case thử cao áp separator; 11 CQ được phân loại; truy vấn Hình 9–11 | Kết quả từng truy vấn được đối chiếu theo binding, giá trị, đơn vị và giới hạn suy luận, kể cả trường hợp không khớp |
| BattINFO | Chọn thuật ngữ cần cho đối tượng pin, dung lượng/điện áp và metadata; thử một mapping nhỏ | Mapping có định nghĩa, IRI, phiên bản và nguồn; không gộp toàn bộ kho ontology |
| BESS | Một hồ sơ/cấu hình tham chiếu; ưu tiên pack nếu có nguồn phù hợp | Thông số và quan hệ thành phần có nguồn; ghi rõ mức nào được đo, mức nào chỉ tham chiếu |
| Phép thử mở rộng | Một loại thử dung lượng, trước mắt có thể ở cấp cell | Có ID đối tượng, đại lượng, đơn vị, phương pháp, điều kiện và nguồn; thiếu thì kết luận thiếu căn cứ |
| Quy tắc | 4–6 CQ mở rộng; khoảng 6–10 quy tắc cần thiết, không đặt mục tiêu số lớp | Mỗi quy tắc có căn cứ, ví dụ hợp lệ và ca lỗi; có ca thiếu/khác ngữ cảnh khi liên quan |
| Sản phẩm | KG và công cụ kiểm tra ngoại tuyến; giao diện tối giản hoặc CLI | Mở được hồ sơ, xem nguồn, chạy kiểm tra và đọc lý do; có hướng dẫn tái chạy |

Các số lượng là mục tiêu ban đầu, có thể giảm để giữ chất lượng. Phần lõi không bao gồm digital twin hoàn chỉnh, log nội bộ VinUni, điều khiển thiết bị, MPC/MILP, dự báo thời tiết, SoH/RUL, chứng nhận an toàn hay fine-tuning LLM.

## 4 Dữ liệu và quyết định ngày 20 tháng 10

| Nguồn ứng viên | Vai trò | Việc cần làm trước khi dùng |
|---|---|---|
| BTO schema/cá thể | Đầu vào tái lập | Khóa commit; kiểm tra imports và bộ tệp phù hợp bài gốc |
| Oxford Battery Degradation Dataset 1 | Thử nghiệm cấp cell | Đọc Readme, kiểm tra tệp/đơn vị/metadata và điều kiện sử dụng |
| Battery Archive | Nguồn bổ sung về cell và điều kiện cycling | Kiểm tra từng nghiên cứu, khả năng tải tệp; không mặc định đã có CSV đầy đủ |
| Datasheet pack/BESS từ nhà sản xuất | Hồ sơ công bố cấp pack/hệ | Chọn một tài liệu có phiên bản, model và định nghĩa thông số rõ |
| EIA 860 Energy Storage | Tham khảo tài sản cấp hệ thống | Kiểm tra từ điển dữ liệu; không dùng như log BMS hoặc phép thử điện hóa |
| FAIRBatteryData | Học mapping và truy vấn | Dữ liệu mô phỏng được ghi rõ, không gắn nhãn số đo thực |

Đến **20/10**, cần quyết định theo dữ liệu thực tế:

- Có thử nghiệm pack/BESS đủ metadata: chọn làm một use case mở rộng.
- Chỉ có thử nghiệm cell: giữ kết quả ở cấp cell; hồ sơ BESS tham chiếu là phần riêng, không suy diễn rằng thử nghiệm đã xác thực cả hệ.
- Thiếu metadata quan trọng: chọn nguồn khác hoặc giảm CQ; không tự điền như dữ liệu gốc.

Mục tiêu nguồn: một nguồn thử nghiệm dùng được và một hồ sơ pack/BESS tham chiếu; khoảng 3–5 tài liệu bổ trợ khi cần. Không gom nhiều dataset trước khi xác định CQ. Mỗi nguồn có ID, URL, ngày tải, version/hash, cấp đối tượng, quyền sử dụng và trường thiếu. Dữ liệu real, reconstructed và synthetic có nhãn riêng.

## 5 Cấu trúc ontology và CQ mở rộng

**Mô-đun thử nghiệm:** giữ BTO cho phương pháp, mẫu, thiết bị, môi trường, hiệu chuẩn và dữ liệu. Không sửa upstream để ép kết quả khớp.

**Mô-đun pin/BESS:** dùng lại thuật ngữ BattINFO/domain-battery theo phiên bản được chọn; thêm quan hệ tài sản và thành phần chỉ khi nguồn có. Không đồng nhất BESS với mẫu separator hoặc đồng nhất cell với pack.

**Mô-đun phát biểu/bằng chứng:** đối tượng, đại lượng, loại giá trị (công bố/đo), giá trị, đơn vị, điều kiện, thời điểm, nguồn; kết quả kiểm tra lưu rule ID và các input/evidence IDs.

| CQ | Câu hỏi | Kết quả cần trả |
|---|---|---|
| E1 | Thông số thuộc đối tượng nào và liên quan BESS như thế nào? | ID, cấp cell/pack/hệ và quan hệ có nguồn |
| E2 | Giá trị là công bố hay đo, từ phép thử/nguồn nào? | Loại phát biểu, điều kiện và evidence |
| E3 | Hai phát biểu có đủ điều kiện so sánh trực tiếp không? | Có/không/thiếu thông tin cùng lý do |
| E4 | Hồ sơ sai kiểu, đơn vị, quan hệ hoặc thiếu trường nào? | Mã quy tắc, field và bằng chứng |
| E5 | Trong cùng ngữ cảnh, các phát biểu có mâu thuẫn không? | Các phát biểu liên quan và quy tắc; không tự chọn nguồn đúng |
| E6 | Cần bổ sung gì để kiểm tra tiếp? | Trường/nguồn thiếu; phép chuẩn hóa được phép nếu có |

Khác số không tự có nghĩa là mâu thuẫn. Dung lượng danh định khác dung lượng đo, hoặc số đo ở hai chu kỳ/nhiệt độ khác nhau, cần được phân biệt. Ah không tự đổi thành kWh. Một record thiếu trong KG không chứng minh sự kiện không xảy ra.

Trạng thái của từng kiểm tra: `consistent_with_checked_rules`, `inconsistent`, `insufficient_evidence`, `not_comparable`. Hồ sơ có thể có nhiều kết quả; không ép mọi vấn đề vào một nhãn. Đổi đơn vị chỉ khi đại lượng và đơn vị đã rõ, luôn giữ raw value và lịch sử biến đổi. Ngưỡng/tolerance cần nguồn hoặc quyết định có ghi nhận của chuyên gia.

## 6 Thiết kế đánh giá vừa sức

**E0 — tái lập BTO:** không đánh đồng số dòng khớp với tái lập đầy đủ. So sánh từng binding, kiểu literal, đơn vị, đối tượng và chế độ suy luận. Ghi gap log, không cắt/xóa dòng dữ liệu để khớp ảnh bài báo.

**E1 — phần lõi:** dùng cùng dữ liệu và quy tắc được phép, so sánh kiểm tra cấu trúc với cấu trúc + đối tượng/ngữ cảnh/bằng chứng. Một validator JSON với cùng rule có thể là đối chứng bổ sung; không mặc định RDF sẽ cho độ đúng cao hơn.

**E2 — có điều kiện:** cùng LLM và câu hỏi, so sánh hỏi đáp từ dữ liệu với hỏi đáp dựa trên kết quả truy vấn/kiểm tra. Chỉ làm khi E0/E1 và dữ liệu đủ ổn; không phát triển RAG/GraphRAG lớn trong kỳ này.

Pilot khoảng 15–20 hồ sơ; mục tiêu cuối 40–60 ca, mở lên 60–80 nếu dữ liệu và thời gian cho phép. Nhóm ca: hợp lệ, thiếu field, sai đơn vị/kiểu, sai cell/pack, nhầm công bố/đo, khác điều kiện, mâu thuẫn thật theo rule. Ca dựng thêm đo khả năng kiểm tra logic, không chứng minh vật lý BESS.

Oracle gồm expected findings, lý do và nguồn/rule, tách khỏi KG đầu vào và prompt. Nhờ giảng viên rà soát quy tắc và tập ca đại diện. Chia dev/test theo hồ sơ/tình huống, không để các paraphrase cùng hồ sơ rơi vào hai tập. Đóng băng test ngày 01/12.

Chỉ số: CQ correctness; precision/recall/F1 theo loại lỗi; nhầm `not_comparable` thành `inconsistent`; kết luận đủ căn cứ khi dữ liệu thiếu; thời gian chạy. Nếu thêm LLM: độ đúng, dẫn nguồn, từ chối đúng và chi phí. Báo cáo cả trường hợp cải tiến không tốt hơn đối chứng.

## 7 Lịch thực hiện và báo cáo tuần

| Kỳ | Ngày báo cáo | Nội dung | Đầu ra cần có |
|---|---|---|---|
| 27/09–06/10 | 06/10 | Học KG/ontology, đọc tài liệu, điều chỉnh hướng | Báo cáo tuần 2 và phân tích BTO/BattINFO |
| 07–13/10 | 13/10 | Cài môi trường, ma trận CQ và truy vấn đầu tiên | Checkout/lock, outputs Hình 9–11 sơ bộ, gap log |
| 14–20/10 | 20/10 | Imports/reasoning và quyết định nguồn dữ liệu | Import manifest, đối chiếu bindings, quyết định cấp thử nghiệm |
| 21–27/10 | 27/10 | Chốt baseline BTO và mapping BattINFO nhỏ | Báo cáo tái lập có giới hạn, metadata cell đã ánh xạ |
| 28/10–03/11 | 03/11 | Chốt CQ mở rộng và mô hình hồ sơ tham chiếu | Ontology draft, source manifest và rule/rubric được góp ý |
| 04–10/11 | 10/11 | Nạp dữ liệu, triển khai kiểm tra cấu trúc | KG mẫu, SHACL và ca đúng/sai/thiếu |
| 11–17/11 | 17/11 | Kiểm tra đối tượng, điều kiện và bằng chứng | Validator v1 và pilot 15–20 ca |
| 18–24/11 | 24/11 | Đối chứng E1; quyết định có thêm LLM hay không | Kết quả pilot, phân tích lỗi và demo lõi |
| 25/11–01/12 | 01/12 | Hoàn thiện bộ đánh giá | Input/oracle tách riêng, test đóng băng |
| 02–08/12 | 08/12 | Chạy thí nghiệm chính | Kết quả E1 và E2 nếu đã được chọn |
| 09–15/12 | 15/12 | Phân tích lỗi, chốt tính năng | Bảng kết quả, ablation nhỏ và giới hạn |
| 16–22/12 | 22/12 | Viết báo cáo, hướng dẫn tái chạy | Bản thảo hoàn chỉnh, sơ đồ và demo |
| 23–29/12 | 29/12 | Rà soát và chạy lại từ đầu | Gói nộp thử, các lỗi còn lại được xử lý |
| 30–31/12 | 31/12 | Buffer và hoàn thiện | Gói cuối kỳ; đây là mốc kết thúc, không phải một tuần mới |

Báo cáo cách 7 ngày từ 06/10 đến 29/12, chỉ phản ánh việc thực tế và bằng chứng. Kế hoạch này ghi lịch trong tài liệu, không tự thay lịch hay gửi báo cáo trong ứng dụng.

## 8 Đầu ra cuối kỳ và điều kiện kết thúc

1. BTO baseline có version/import manifest, CQ register, truy vấn/outputs và báo cáo sai khác.
2. Ontology extension tối thiểu cùng mapping BattINFO và hồ sơ nguồn công khai.
3. Bộ quy tắc/SHACL/truy vấn, mỗi rule có nguồn và ca thử.
4. Bộ đánh giá có raw inputs, oracle riêng và hướng dẫn chạy.
5. Demo xem hồ sơ, nguồn và lý do kiểm tra; thêm LLM nếu đáp ứng điều kiện.
6. Báo cáo kết quả, giới hạn và hướng dẫn tái lập trên máy khác.

Không bắt buộc mọi CQ gốc phải thành công để được báo cáo một nghiên cứu tái lập: các phần chưa khớp phải có đầu vào, phân tích và giới hạn rõ. Tuy nhiên, cần có ít nhất một luồng tái lập chạy được và một luồng kiểm tra mở rộng xuyên suốt. Không gọi toàn bộ reproduction thành công nếu imports và suy luận còn chưa xác minh.

Nếu chậm: giảm CQ mở rộng xuống 4, giảm số nguồn/giao diện, giữ E0 + E1 và bỏ E2 trước. Không thêm EMS/MPC hoặc nhiều loại thử để bù cho baseline chưa ổn.

## 9 Hiện trạng thực tế ngày 07 tháng 10

- Đã clone BTO tại `external/bto`, commit `c4bcc82580861e18d08a6e3bebe893caf4c8c314`; upstream giữ nguyên.
- Đã tạo `.venv-bto`, cài RDFLib 7.6.0, owlrl 7.6.2, pySHACL 0.40.1; `pip check` đạt.
- Đã parse 52/52 TTL; có manifest hash và imports, chưa xác minh full import closure.
- Đã chạy các truy vấn Hình 9–11 ở chế độ asserted và RDFS cục bộ. Hình 9 trả 65 %, 15 C, 102 kPa; Hình 10/11 còn sai khác, xem gap log.
- Chưa cài/chạy StarDog, chưa kiểm tra OWL DL, chưa reproduce OOPS/FOOPS.
- Chưa triển khai ontology mở rộng, chưa tải/đánh giá dataset thử nghiệm đầy đủ, chưa chạy LLM.

## 10 Nguồn và vị trí làm việc

- BTO: https://github.com/emmo-repo/application-battery-testing-ontology
- Bài nền: https://doi.org/10.1016/j.compind.2024.104203
- BattINFO: https://github.com/BIG-MAP/BattINFO ; domain-battery: https://emmo-repo.github.io/domain-battery/
- FAIRBatteryData: https://github.com/BIG-MAP/FAIRBatteryData
- Oxford: https://doi.org/10.5287/bodleian:KO2kdmYGg
- Battery Archive: https://www.batteryarchive.org/metadata.html
- EIA: https://www.eia.gov/electricity/data/eia860/

Môi trường: `research/bto_reproduction`. Kết quả: `research/bto_reproduction/results`.
Báo cáo tuần giữ trong `bao_cao/BTO`. File báo cáo ngày 06/10 giữ nguyên mốc lịch sử; việc triển khai ngày 07/10 sẽ được đưa vào báo cáo 13/10.

Các điểm cần thầy góp ý: mức tái lập khi đổi StarDog; cấp dữ liệu cell/pack được chấp nhận; quy tắc so sánh và phạm vi LLM. Việc chờ góp ý không ngăn học công cụ, tái lập truy vấn hoặc khảo sát nguồn công khai.
