# Báo cáo Project 3 - Ontology tích hợp bằng chứng thử nghiệm cho hồ sơ BESS

**Đề tài:** Xây dựng ontology tích hợp bằng chứng thử nghiệm để kiểm tra tính nhất quán của hồ sơ kỹ thuật hệ thống lưu trữ năng lượng bằng pin (BESS).

**Ngày lập:** 14/10/2026, Asia/Saigon. **Kỳ rà soát:** 07-13/10/2026, đủ 7 ngày. Báo cáo được lập sau mốc dự kiến 13/10 một ngày; không ghi là đã nộp hoặc đã được giảng viên duyệt.

**Kế hoạch dùng đối chiếu:** [KE_HOACH_BESS_2026-12-31.md](../../ke_hoach/KE_HOACH_BESS_2026-12-31.md). Kế hoạch BTO cũ chỉ dùng truy nguyên task. Bằng chứng gồm nội dung ghi chép, artefact và outputs đã lưu; ngày sửa tệp hoặc mục kế hoạch không được tính là công việc hoàn thành.

## Mục tiêu tuần

Theo mốc 13/10 của kế hoạch BESS: nghiên cứu BTO, phân loại CQ, xác định phạm vi BESS và kiểm kê nguồn/phiên bản. Mốc kế hoạch bao phủ 06-12/10; báo cáo này rà 07-13/10 vì lập ngày 14/10. Mốc khởi động 06/10 được dùng làm đối chiếu lịch sử, không tính lại vào tiến độ mới.

## Những việc đã hoàn thành

| Công việc | Bằng chứng/file/commit | Mức hoàn thành thực tế |
|---|---|---|
| T01-T03: xác nhận baseline, lập bảng CQ và lần theo use case separator | [Ghi chép 07/10](../../research/bto_reproduction/GHI_CHEP_GIAI_DOAN.md), [CQ register](../../research/bto_reproduction/cq_register.csv), [environment](../../research/bto_reproduction/results/environment.json) | Có 11 CQ phân loại; sơ đồ 11 cá thể/12 cạnh asserted được đối chiếu. Chưa chứng minh mọi CQ đạt hoặc thí nghiệm đã thực hiện |
| Thực thi truy vấn minh họa BTO | [Query summary](../../research/bto_reproduction/results/query_summary.json), [bảng kết quả](../../research/bto_reproduction/results/SUMMARY.md) | 3 query × 5 cấu hình = 15 lượt có outputs; asserted/RDFS trên các graph cục bộ. Chưa chạy Stardog SL/import closure |
| T04-T05: expected độc lập và ma trận phiên bản/imports | [Expected](../../research/bto_reproduction/paper_expected.json), ghi chép 07-08/10, [source inventory](../../research/bto_reproduction/results/source_inventory.json) | Expected 17 dòng/65 ô; kiểm kê 52 TTL; phát hiện sai khác query, namespace và phụ thuộc |
| T06: khảo sát nguồn cell và hồ sơ pack tham chiếu | [3 nguồn/26 trường](../../research/bto_reproduction/data_sources.csv), ghi chép 08/10, PDF BYD được dẫn trong danh mục | Có metadata Oxford/SNL và PDF BYD HVS BCU2.0 V1.0 đã tải/đọc. Chưa nạp tệp số đo cell hoặc pack |
| Biên soạn học liệu BTO/BattINFO và ứng dụng Linked Battery Data | [README học liệu](../../bai_giang_bto_battinfo/README.md), [nội dung](../../bai_giang_bto_battinfo/BAI_GIANG_BTO_BATTINFO.md), [QA 09/10](../../bai_giang_bto_battinfo/analysis/FINAL_QA.md) | Có bài giảng 78 trang và atlas 37 trang; đây là đầu ra nghiên cứu tài liệu, không phải mapping ontology hoặc thí nghiệm LLM của dự án |

Commit upstream được ghi và kiểm tra lại: `c4bcc82580861e18d08a6e3bebe893caf4c8c314`; checkout sạch. Lượt lập báo cáo chỉ đọc/kiểm tra artefact và tạo báo cáo, không chạy lại thí nghiệm.

## Kết quả và nhận xét

### 1. Tái lập BTO

- Register có **11 CQ: 8 Yes, 3 No** theo phạm vi của bài. Ba query Hình 9-11 liên quan CQ3/CQ4/CQ8/CQ10; tham chiếu CQ6/CQ9 chỉ phản ánh ngữ cảnh, không đưa hai CQ ngoài scope thành đã giải quyết. **Chưa có số CQ kiểm thử đạt được chứng nhận**; không đồng nhất 15 lượt query với 15 CQ.
- Với `paper_era_combined` + RDFS cục bộ, số dòng Hình 9/10/11 là **3/9/7**, ảnh bài là **3/8/6**. Hình 9 khớp đối tượng/giá trị/chuỗi đơn vị quan sát được; Hình 10/11 chưa khớp. Số dòng không chứng minh exact RDF-term equality hoặc đúng vật lý.
- T04 ghi 6 ô trống, 1 tên bị cắt và 1 ô đơn vị micro chưa xác định codepoint; không tự điền datatype/language/IRI đầy đủ. Query Hình 11 cục bộ thiếu DISTINCT/ORDER BY và bỏ biến chiếu lặp so với ảnh; chưa quy chênh lệch 7/6 dòng cho riêng DISTINCT.
- T05: bộ B cũ có **1/6** imports trực tiếp có ứng viên đúng IRI; bộ C mới có **5/6**, nhưng còn thiếu phụ thuộc phía sau. Catalog có **9 import IRI thiếu ứng viên, 5 IRI nhiều ứng viên**; không coi tất cả đều thuộc closure của B. C+A còn khác namespace CHAMEO với query cũ.

### 2. Module BESS và liên kết bằng chứng

Có hồ sơ công bố **BYD HVS 5.1** làm tham chiếu stack/pack. T06 phân biệt DC usable energy 5,12 kWh ở điều kiện công bố +25 °C với khoảng nhiệt độ vận hành; chưa biến datasheet thành số đo thực. **Chưa thấy artefact module BESS mở rộng, mapping BattINFO đã triển khai hoặc liên kết DUT-asset được kiểm chứng.** Thiết kế trong kế hoạch chưa tính là kết quả.

### 3. Validator

Chưa thấy shapes/rule engine mới hoặc validation report của dự án. Việc cài pySHACL không chứng minh validator đã hoạt động. Chưa có precision/recall/F1, số ca lỗi hoặc phân loại hồ sơ `consistent/inconsistent/insufficient evidence/not comparable`. “Thiếu bằng chứng triển khai” trong báo cáo này không phải kết quả do validator trả về.

### 4. Hỏi đáp LLM

Chưa thấy tích hợp LLM, response logs hoặc run report E2 của dự án. Chưa có model/prompt được khóa, tokens/cost hay metric hỏi đáp. Các số liệu LLM trong học liệu là của bài nguồn, không báo thành kết quả thực nghiệm của Project 3.

### 5. Dữ liệu và mức xác minh

- **Cell:** Oxford và SNL mô tả thử nghiệm vật lý tại nguồn, nhưng chưa lấy/parse tệp đo trong T06. Oxford trực tiếp trả 403; CSV SNL/licence cụ thể chưa xác minh tải được. Chưa có dữ liệu cell sẵn sàng cho pilot.
- **Pack:** BYD là thông số nhà sản xuất công bố, có version/hash; không phải raw measurement hoặc BESS vận hành. Không nối cell Oxford thành thành phần BYD, không chuyển mAh sang kWh bằng giả định điện áp.
- **Reconstructed:** expected T04 là bản chép từ ảnh bài có provenance; không phải phép đo mới. Cá thể BTO là use case nguồn, không gán nhãn log vận hành thực của dự án.
- **Synthetic:** chưa có bộ hồ sơ tình huống/oracle để evaluate. Chưa có xác thực thực nghiệm ở cấp pack/BESS.

Lượt lập báo cáo đọc lại 15 JSON outputs và query hashes, đối chiếu 52 hash TTL, hash BYD và một số artefact học liệu với manifest: khớp. Đây là kiểm tra bảo toàn bằng chứng, không phải chạy lại reasoning, đo pin hoặc đánh giá mức hiểu của sinh viên. Chưa tìm thấy ghi chép/run mới sau học liệu ngày 09/10 trong phạm vi đã rà.

## Khó khăn và thay đổi

Ba điểm đang ảnh hưởng gate 20/10: chưa đủ imports đúng phiên bản, hai query chưa tái lập, chưa có mẫu cell có schema/đơn vị/licence được kiểm chứng. Chọn B làm đầu vào điều tra không có nghĩa đã xác nhận snapshot tác giả; không sửa upstream hoặc gộp ontology latest để ép khớp.

Có bất nhất về điều hướng kế hoạch: chỉ dẫn lượt báo cáo chọn `KE_HOACH_BESS_2026-12-31.md`, còn đầu tệp và STATUS dẫn bản scope 07/10 là hiện hành. Báo cáo theo tên đề tài và timeline BESS được chỉ định; chưa tự chỉnh các tài liệu kế hoạch. Cần thống nhất một nguồn lịch chính để tránh lệch mốc.

## Công việc 7 ngày tiếp theo

Kỳ hành động **14-20/10**, hướng tới báo cáo và gate dữ liệu ngày **20/10**; timeline gốc ghi kỳ làm việc 13-19/10.

| Ưu tiên | Việc cần làm | Đầu ra/tiêu chí kiểm tra |
|---|---|---|
| 1 | Khóa đầu vào BTO và xử lý phụ thuộc theo phiên bản | Import manifest có IRI, path/hash, lý do chọn; thiếu/nhập nhằng ghi riêng. Quyết định reasoner với giới hạn rõ |
| 2 | Điều tra Hình 10/11 ở mức binding và query version | Bảng expected/actual cùng datatype/language/unit; query chỉnh có phiên bản riêng; run report nếu thực sự chạy, không ghi đè baseline |
| 3 | Đọc README và một mẫu cell nhỏ; chốt hồ sơ pack tham chiếu | Xác minh ID, đại lượng, đơn vị, protocol/điều kiện và licence. Quyết định cell + pack tham chiếu nếu thiếu đo pack; ghi mức claim được chấp nhận |

Không tăng phần LLM trước khi chốt dữ liệu và nền kiểm tra. Module BESS/mapping là bước sau, không ghi hoàn thành từ sơ đồ dự kiến.

## Câu hỏi cần giảng viên hướng dẫn

1. Có chấp nhận tái lập chức năng bằng RDFLib/RDFS với gap log, hay bắt buộc chạy Stardog SL? Đề xuất giữ đối chiếu từng binding và tách rõ khác biệt engine/imports.
2. Nếu gate 20/10 chưa có đo pack, có chấp nhận phép thử cấp cell cùng hồ sơ BYD stack/pack tham chiếu riêng? Đề xuất giữ nguồn và cấp đối tượng tách biệt, không tuyên bố xác thực BESS thực nghiệm.
3. Có thể chốt use case mở rộng quanh thử dung lượng và ưu tiên quy tắc đối tượng-đại lượng-đơn vị-điều kiện-bằng chứng không? Đề xuất nhờ thầy duyệt CQ/rubric và một phần oracle trước khi triển khai benchmark.

## Trạng thái so với kế hoạch

**Mốc khảo sát/CQ/môi trường đã có đầu ra, nhưng source/import manifest chưa hoàn chỉnh để nạp closure và chưa có xác nhận scope của giảng viên.** Baseline truy vấn đã chạy sớm hơn lịch BESS, song tái lập đầy đủ chưa đạt. Module BESS, validator và hỏi đáp LLM chưa có bằng chứng triển khai; các mục này chưa đến mốc nghiệm thu, không được coi đã hoàn thành. Gate 20/10 có rủi ro nếu chưa giải quyết imports và đọc được mẫu dữ liệu cell.

Báo cáo chỉ được lưu tại workspace; chưa gửi hoặc nộp cho người khác.
