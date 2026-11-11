# Báo cáo tiến độ Project 3 — 28/10/2026

**Đề tài:** Xây dựng ontology tích hợp bằng chứng thử nghiệm để kiểm tra tính nhất quán của hồ sơ kỹ thuật hệ thống lưu trữ năng lượng bằng pin (BESS).

**Kỳ cập nhật:** 21–27/10, có kết quả thực hiện bổ sung ngày 28/10. Báo cáo/đóng gói muộn một ngày so với mốc 27/10; chưa gửi/nộp cho giảng viên. Kế hoạch cả kỳ theo [kế hoạch BESS](../../ke_hoach/KE_HOACH_BESS_2026-12-31.md), phạm vi điều chỉnh và checklist đầu giai đoạn theo [scope 07/10](../../ke_hoach/SCOPE_VA_PLAN_PROJECT3_2026-10-07.md).

## Mục tiêu tuần

Chốt baseline BTO, chọn thuật ngữ có căn cứ và chạy pilot mapping nhỏ trước khi chuyển sang thiết kế CQ, assertions/context và quy tắc. T13/T14 ngày 24/10 là kết quả trong kỳ; T15/T16 hoàn thành ngày 28/10 được ghi riêng, không tính là đã có trước mốc 27/10.

## Những việc đã hoàn thành

| Task | Đầu ra có bằng chứng | Mức đã đạt |
|---|---|---|
| T13 | [Ghi chép baseline](../../research/bto_reproduction/GHI_CHEP_GIAI_DOAN.md), JSON/CSV T09/T10 và HermiT log | Chốt đối chiếu chức năng, bốn trạng thái bằng chứng; không tái lập đầy đủ Stardog SL |
| T14 | Bảng 8 nhóm trường trong ghi chép, có IRI/definition/version/hash | Sáu nhóm có lựa chọn thiết kế; 740 mAh và T giữ quyết định gán kiểu chưa chốt |
| T15, 28/10 | [RDF pilot](../../research/bto_reproduction/pilot/oxford_sample.ttl), [query](../../research/bto_reproduction/pilot/inspect_record.rq), [expected](../../research/bto_reproduction/pilot/expected.json), [verification](../../research/bto_reproduction/pilot/results/verification.json) | **139 triple, 1 record, 6 dòng khớp**, gồm 5 giá trị MAT và 1 phát biểu nguồn README; 3 negative checks bị từ chối |
| T16, 28/10 | [Hướng dẫn gói](../../research/bto_reproduction/PACKAGE_README.md), [replay report](../../research/bto_reproduction/results/t16_replay_strict_2026-10-28/verification.json), ZIP/manifest đi kèm | Replay B + strict từ local files khớp output đã lưu; đóng gói baseline/pilot và nguồn cần thiết, không phải gói runtime hoặc tất cả Git history |

## Kết quả và nhận xét

**BTO:** replay mới ngày 28/10 trả Hình 9/10/11 lần lượt **3/9/6 dòng**, khớp **3/3, 7/8, 6/6 expected** theo chính sách hiển thị T09. Hình 10 vẫn thiếu fA và có HardwareType1 bổ sung. Tập imports còn 3 mục khác IRI/1 mục thiếu. HermiT typed overlay có raw log bất nhất 9 axiom, không gán cho B nguyên trạng; toàn bộ CQ/coherence và Stardog SL chưa được xác nhận.

**Mapping và bằng chứng:** pilot là lớp metadata ứng dụng tham chiếu 9 lớp ontology từ 5 source files khóa commit/hash; chưa phải instance model EMMO hoặc module BESS đầy đủ. Record trích từ `.ch[839]` có locator/source hash. Đối tượng mới là mô tả nhóm pouch cell, physical Cell ID chưa biết. Dữ liệu cell Oxford tách hồ sơ pack BYD; không tạo quan hệ thành phần vật lý giữa hai nguồn.

**Dữ liệu:** đã đọc lại trực tiếp năm giá trị MAT và đối chiếu expected, gồm v 4.19986 V, i 1482.74 mA, q 345.193 mAh, t 189322 s, T 40.663 degC. Cảnh báo SciPy 1.14.1/NumPy 2.4.6 được giữ trong [report nguồn](../../research/bto_reproduction/pilot/results/mat_source_check.json); đây là kiểm đọc mẫu, không xác nhận mọi xử lý khoa học đúng. 740 mAh là phát biểu study-reported riêng, không RatedCapacity/SoH. T vẫn chưa rõ vị trí cảm biến/cách dùng Celsius. Tệp characterization chính chưa tải.

**Validator:** ba ca synthetic trên graph copy kiểm khả năng phát hiện sai mapping/mất provenance/giải quyết T không có căn cứ. Đây là regression/negative checks cho một pilot, **chưa có validator SHACL cho hồ sơ BESS, oracle chuyên gia hoặc precision/recall/F1**. Không dùng 6/6 query rows làm accuracy toàn hệ.

**LLM:** chưa tích hợp, chưa chạy E2, chưa có token/cost/metric. Các số đo nguồn là real-at-source; RDF là bản chép/diễn giải có nguồn; ba lỗi thử là synthetic, không phải lỗi Oxford thật.

### Thiết kế tham chiếu cho giai đoạn sau — chưa triển khai

```mermaid
flowchart LR
    O[Oxford: MAT + README] --> P[Pilot metadata cấp cell]
    Y[BYD: datasheet] --> B[Hồ sơ công bố stack/pack]
    P -. thiết kế .-> E[Assertions + context + evidence]
    B -. thiết kế .-> E
    E -. chưa triển khai .-> V[Validator hồ sơ]
    V -. sau validator .-> L[LLM giải thích có bằng chứng]
```

Không có cạnh Oxford cell → thành phần BYD. Sơ đồ trên mô tả kiến trúc thông tin dự kiến, không phải as-built BESS hoặc ontology đã được suy luận kiểm chứng.

## Còn bao nhiêu task?

Checklist giai đoạn đầu có **16 task**. Sau T15/T16, **14/16 hoàn thành theo phạm vi task**; **T07/T12 còn mở ở việc nộp/xác nhận báo cáo**, dù đã có nội dung. T08 hoàn thành điều tra, không có nghĩa closure đầy đủ. Tỉ lệ checkbox **87,5% không phải tiến độ toàn Project 3**.

Kế hoạch cả kỳ còn **10 mốc đầu ra** sau 27/10, từ 03/11 đến tổng kết 31/12. Khối lượng còn lại gồm:

| Nhóm công việc còn lại | Đầu ra chính / mốc |
|---|---|
| CQ và ontology BESS/context/evidence | 4–6 CQ, schema và mapping/rule review — 03/11 |
| KG mapping + SHACL field/unit | Dữ liệu mẫu, shapes/targets và trace — 10/11 |
| Validator đối tượng/ngữ cảnh/bằng chứng | Demo chưa cần LLM, oracle pilot — 17/11 |
| LLM hỏi đáp có kiểm chứng | Query templates, report schema, cache/pilot — 24/11 |
| Benchmark và baseline | Oracle/rubric, dev/test, freeze — 01/12 |
| Thực nghiệm và phân tích lỗi | E1/E2, cost và ablation — 08/12, 15/12 |
| Báo cáo/demo/đóng gói cuối | 22/12, 29/12, 31/12 |

Đây là **7 nhóm để tổng hợp**, không tự đặt là 7 task nguyên tử đã chốt; plan hiện chưa có checklist từng bước cho toàn bộ phần tháng 11–12.

## Khó khăn và thay đổi

Mốc baseline/pilot cơ bản đã có nhưng **chưa có module BESS tích hợp** theo kỳ vọng mốc 27/10; hiện mới có sơ đồ tham chiếu và mapping metadata. Cần chuyển trọng tâm sang câu hỏi năng lực và quy tắc kiểm tra, đồng thời giữ các gaps BTO thay vì tiếp tục mở rộng việc tái lập không có điểm dừng. Chưa có xác nhận giảng viên về phạm vi cell + pack tham chiếu hay oracle.

## Công việc 7 ngày tiếp theo

1. Chốt 4–6 CQ mở rộng, kết quả mong muốn và trạng thái thiếu/khác ngữ cảnh; lấy pilot làm đầu vào minh họa, không làm oracle duy nhất.
2. Đặc tả schema assertion/context/evidence và một hồ sơ stack/pack BYD riêng; mỗi quan hệ có source, xác định field/rule nào đủ căn cứ để triển khai.
3. Lập rubric/ca đúng-sai-thiếu và đối chứng JSON dùng cùng thông tin/rule; tới 03/11 có thiết kế review được trước khi viết validator hoặc gọi LLM.

## Câu hỏi cần giảng viên hướng dẫn

1. Có chấp nhận dùng kết luận đối chiếu chức năng BTO với gaps Hình 10/SL được giữ riêng làm baseline kế thừa không?
2. Phạm vi cell Oxford + hồ sơ BYD tham chiếu độc lập có đủ cho đánh giá nhất quán hồ sơ, với giới hạn không xác thực vật lý BESS không?
3. Thầy có thể duyệt 4–6 CQ, quy tắc comparable/insufficient evidence và một phần oracle trước mốc 03/11 không? Đề xuất ưu tiên đúng đối tượng, ý nghĩa đại lượng, điều kiện và provenance.

## Trạng thái so với kế hoạch

**Đã có:** baseline audit, data-source decision, mapping thiết kế, pilot query và gói tái kiểm tra. **Còn thiếu:** ontology BESS tích hợp, validator, benchmark/oracle và LLM/evaluation. Không quy đổi số task giai đoạn đầu thành phần trăm toàn kỳ hoặc mặc định kết quả nghiên cứu sẽ tốt hơn đối chứng. Báo cáo/gói được lưu local; chưa gửi hoặc nộp thay sinh viên.
