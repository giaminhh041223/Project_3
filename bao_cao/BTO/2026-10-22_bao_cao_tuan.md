# Báo cáo Project 3 - Ontology tích hợp bằng chứng thử nghiệm cho hồ sơ BESS

**Đề tài:** Xây dựng ontology tích hợp bằng chứng thử nghiệm để kiểm tra tính nhất quán của hồ sơ kỹ thuật hệ thống lưu trữ năng lượng bằng pin (BESS).

**Ngày lập:** 22/10/2026, Asia/Saigon. **Kỳ rà soát:** 15-21/10/2026. Đây là báo cáo bổ sung sau [bản mang tên 20/10, lập sớm ngày 16/10](2026-10-20_bao_cao_tuan.md); không tính lại kết quả đã báo thành tiến độ mới sau 20/10. Chưa gửi/nộp cho giảng viên.

**Kế hoạch đối chiếu:** [KE_HOACH_BESS_2026-12-31.md](../../ke_hoach/KE_HOACH_BESS_2026-12-31.md). Các mã T08-T16 chỉ dùng truy nguyên công việc giai đoạn đầu, không thay timeline BESS. Kiểm tra dựa trên nội dung ghi chép, outputs và run log, không suy công việc hoàn thành từ timestamp.

## Mục tiêu tuần

Mốc 20/10 yêu cầu đối chiếu truy vấn BTO và quyết định cấp dữ liệu; kỳ 20-26/10 hướng đến baseline v1, sơ đồ BESS và mapping draft cho báo cáo 27/10. Báo cáo này phân biệt kết quả đã chạy ngày 16/10 với kiểm tra HermiT có log ngày 17/10.

## Những việc đã hoàn thành

| Công việc | Bằng chứng/file | Mức hoàn thành thực tế |
|---|---|---|
| Điều tra imports và sai khác query T08-T10, ngày 16/10 | [Manifest](../../research/bto_reproduction/results/t08_import_manifest.json), [snapshot CSV](../../research/bto_reproduction/results/t09_snapshot_scan.csv), [closure CSV](../../research/bto_reproduction/results/t09_snapshot_scan_closure.csv), [log](../../research/bto_reproduction/results/t10_closure_run.log) | Đã có outputs. Là tiến độ trong kỳ, đã xuất hiện trong bản 20/10; chưa tái lập đầy đủ Stardog SL |
| Xác minh mẫu Oxford và quyết định dữ liệu T11, ngày 16/10 | [Danh mục nguồn](../../research/bto_reproduction/data_sources.csv), [sample structure report](../../research/bto_reproduction/results/t11_exampledc_c1_structure.json), [ghi chép T11](../../research/bto_reproduction/GHI_CHEP_GIAI_DOAN.md) | Có README và tệp mẫu cell đã đọc; hash mẫu hiện tại khớp report. Tệp đặc tính hóa chính chưa tải theo ghi chép |
| Chuẩn bị bộ mở Protégé, kiểm giả thuyết bằng HermiT | [Hướng dẫn và diễn giải](../../research/bto_reproduction/protege/HUONG_DAN_HERMIT.md), [typed overlay](../../research/bto_reproduction/protege/typed/bto_typed_properties.ttl), [log HermiT 17/10](../../research/bto_reproduction/results/protege_typed_hermit_explain.txt) | Có log `isConsistent = false` cho cấu hình có lớp phủ khai báo kiểu, kèm justification 9 axiom. Đây là bằng chứng bổ sung so với báo cáo 20/10; không phải kết quả trên B nguyên trạng |

## Kết quả và nhận xét

### 1. Tái lập BTO

Manifest T08 có **52 mục**: 48 khớp ontology/version IRI, 3 có tệp nhưng IRI khác, 1 chưa giải quyết. Việc chọn commit theo ngày và redirect hiện tại chưa chứng minh snapshot của tác giả; chưa đóng import closure. Quét T09 có outputs của **9 commit, hai bộ dữ liệu và bốn chế độ**, nhưng có cấu hình parse lỗi; không báo tích số thiết kế là số lượt chạy thành công.

Trên B@`95934b3`, chế độ `rdfs_strict_literals` đối chiếu theo chính sách hiển thị T09:

| Query | Dòng trả về | Dòng expected khớp / tổng expected |
|---|---:|---:|
| Hình 9 | 3 | 3/3 |
| Hình 10 | 9 | 7/8 |
| Hình 11 | 6 | 6/6 |

Khi thêm tập imports T08 (B + tập nạp: **33.666 triple**), chế độ chính giữ kết quả trên. OWL RL + imports trả 11 dòng Hình 10, khớp 7/8; owlrl RDFS sinh dòng literal khác language tag. Hình 10 còn thiếu fA và thừa HardwareType1. fA không thấy trong **9 snapshot đã khảo sát**; chưa kết luận về cơ sở dữ liệu không công khai của tác giả. Không sửa nguồn để ép khớp.

**CQ:** register vẫn có 11 CQ, 8 trong scope, 3 ngoài scope theo bài. Chưa có bộ kiểm thử đầy đủ CQ được nghiệm thu; số query hoặc số dòng khớp không phải số CQ đạt. So khớp hiển thị cũng chưa chứng minh exact RDF-term equality khi ảnh không hiện datatype/language/full IRI. Stardog SL chưa chạy.

**Kiểm tra HermiT mới:** hướng dẫn ghi cấu hình nguyên trạng được OWL API đọc là nhất quán trong closure hiện có, nhưng còn 16 triple của B không dịch thành axiom logic. Không dùng kết quả ấy làm chứng nhận đúng mô hình. Cấu hình riêng `typed/` bổ sung khai báo kiểu cho 15 tên thuộc tính (11 object, 4 data); log ngày 17/10 ghi **50 ontology, 21.835 axiom, không nhất quán**, với **9 axiom** giải thích: chung cá thể đơn vị qua thuộc tính inverse functional dẫn đến gộp Length/Width, rồi hai giá trị chuỗi 50 và 70 xung đột trên thuộc tính functional.

Kết luận chỉ áp dụng cho cấu hình có lớp phủ đã mô tả; không gán `false` cho B nguyên trạng hoặc tuyên bố đã tái lập Stardog. Import chemicalsubstance vẫn thiếu. Log thô typed được đọc trực tiếp; kết quả nguyên trạng được dẫn ở mức ghi chép trong hướng dẫn, không chạy lại reasoner trong lượt báo cáo.

### 2. Module BESS và liên kết bằng chứng

Quyết định T11 giữ **cell Oxford + hồ sơ BYD HVS 5.1 tham chiếu riêng**, không có xác thực thực nghiệm pack/BESS. Có metadata về đối tượng, thiết bị, điều kiện và nguồn; **chưa tìm thấy artefact mapping BattINFO/BESS hoặc đường liên kết DUT-asset đã triển khai và kiểm chứng**. Không coi lựa chọn nguồn là hoàn thành module ontology.

### 3. Validator

Có kiểm tra logic ontology phục vụ điều tra baseline bằng HermiT. **Chưa có validator hồ sơ BESS**, bộ SHACL/rules mới với ca đúng/sai/thiếu hoặc validation report E1. Hai loại kiểm tra không thay thế nhau. Chưa có precision/recall/F1 hoặc trạng thái hồ sơ do hệ thống trả về.

### 4. Hỏi đáp LLM

Chưa tìm thấy tích hợp, model/prompt freeze, response log, token/cost hay kết quả E2. Không tính số liệu của bài nguồn hoặc bài giảng thành thực nghiệm LLM của dự án.

### 5. Dữ liệu và mức xác minh

- **Cell, real tại nguồn:** Oxford `ExampleDC_C1.mat`, **72.593 bytes**, SHA-256 khớp structure report; hai nhánh sạc/xả **840/3.145 mẫu**, có `t,v,q,T,i`. Ghi chép T11 nêu kiểm tra tích phân dòng/điện lượng; lượt báo cáo chỉ đọc kết quả, không tính lại. Chưa coi một lượt sạc/xả là bộ characterization đầy đủ; chưa rõ `T` đo cell hay môi trường và chemistry chưa xác nhận từ README.
- **Pack/BESS:** BYD là thông số nhà sản xuất công bố; chưa có raw measurement pack hay log vận hành BESS. Không gán cell Oxford vào BYD hoặc suy mAh thành kWh.
- **Reconstructed/derived:** expected từ ảnh bài là bản chép có nguồn; typed overlay là biến thể điều tra do dự án thêm, không phải ontology gốc. **Synthetic:** chưa có benchmark hồ sơ/oracle độc lập được kiểm chứng.

## Khó khăn và thay đổi

Đã vượt trạng thái khảo sát ngày 08/10: Oxford có mẫu đọc được và sai khác Hình 11 được điều tra. Tuy nhiên imports chưa đồng bộ và Hình 10 vẫn thiếu bằng chứng để giải thích đầy đủ DB tác giả. Phát hiện HermiT đòi hỏi ghi rõ cấu hình, khai báo kiểu và triple không được parser sử dụng; không thể báo một nhãn “ontology nhất quán” chung.

Chưa thấy bằng chứng mới cho T13-T15 trong phạm vi đã rà. Kế hoạch được chỉ định và đầu tệp/STATUS còn dẫn bản scope 07/10 khác nhau; lượt này theo timeline BESS được yêu cầu và không tự sửa kế hoạch.

## Công việc 7 ngày tiếp theo

Kỳ hành động **22-28/10**, ưu tiên có đầu ra cho báo cáo **27/10**:

| Ưu tiên | Việc cần làm | Đầu ra/tiêu chí kiểm tra |
|---|---|---|
| 1 | Chốt baseline BTO có giới hạn | Một bảng input/version/query/reasoning/expected/actual; tách B nguyên trạng, imports chưa hoàn chỉnh và typed overlay; giữ gap Hình 10 và HermiT justification |
| 2 | Thiết kế module BESS nhỏ và mapping draft | Chọn thuật ngữ theo định nghĩa/IRI/version; thể hiện cell Oxford và stack BYD riêng, giá trị đo/công bố cùng context/evidence; không bịa quan hệ thành phần. Làm rõ gap `q`/`T` trước pilot |
| 3 | Hoàn thiện một pilot và báo cáo 27/10 | Một bản ghi mẫu có provenance + query/expected độc lập, hoặc rào cản mapping cụ thể; lập danh sách CQ/rules cần thầy duyệt cho mốc 03/11. Không tăng LLM trước nền dữ liệu/validator |

## Câu hỏi cần giảng viên hướng dẫn

1. Có chấp nhận baseline đối chiếu chức năng với gap Hình 10 và typed-overlay HermiT được báo riêng, hay vẫn bắt buộc Stardog SL? Đề xuất giữ nguyên dữ liệu và phạm vi kết luận theo từng cấu hình.
2. Có chấp nhận cell Oxford cùng hồ sơ pack BYD độc lập làm phạm vi mở rộng? Đề xuất giới hạn ở nhất quán hồ sơ, không tuyên bố kiểm chứng vật lý BESS.
3. Với `q` và `T`, nên ưu tiên điện lượng và nhiệt độ đo của cell hay chỉ giữ metadata có nghĩa chắc chắn? Đề xuất chỉ mapping khi đủ định nghĩa/đơn vị/context và thầy duyệt một số CQ/rules.

## Trạng thái so với kế hoạch

**Gate dữ liệu 20/10:** có bằng chứng cho phương án cell + pack tham chiếu, theo quyết định T11; chưa có xác nhận giảng viên chấp thuận. **Baseline:** có tiến bộ định lượng và điều tra reasoner, chưa tái lập đầy đủ. **Mốc 27/10:** chưa có bằng chứng hoàn thiện baseline v1, sơ đồ BESS/mapping draft; có rủi ro trễ nếu tiếp tục chỉ điều tra BTO. Validator/LLM chưa tới mốc nghiệm thu, không ghi hoàn thành.

Báo cáo mới được lưu riêng; không sửa ontology/code/data, không chạy thí nghiệm/API tốn phí và không gửi nội dung cho người khác trong lượt này.
