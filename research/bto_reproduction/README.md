# Môi trường khởi đầu tái lập BTO

Kho gốc: https://github.com/emmo-repo/application-battery-testing-ontology

Checkout: `D:\Project_3\external\bto`, khóa ở commit `c4bcc82580861e18d08a6e3bebe893caf4c8c314`.
Mã và dữ liệu của tác giả giữ nguyên; mã thử của dự án nằm ở thư mục này.

## Kết luận baseline hiện hành — T13 (24/10/2026)

Xem [báo cáo baseline T13](GHI_CHEP_GIAI_DOAN.md#t13--chốt-báo-cáo-baseline-bto-24102026): B tại commit đổi cuối `95934b3`, cùng nội dung B trong checkout đã khóa. Ở chế độ đối chiếu chính `rdfs_strict_literals`, Hình 9/10/11 trả **3/9/6 dòng**, khớp **3/3, 7/8, 6/6 expected** theo chính sách hiển thị T09. Chưa tái lập đầy đủ Stardog SL; imports còn ba mục khác IRI và một mục thiếu.

T13 có ma trận B riêng/B + imports cho ba chế độ, hash nguồn/query/script/outputs, phân loại gaps và lệnh chạy lại có sao lưu. Nguồn actual là `results/t09_snapshot_*`; `Run.ps1` bên dưới chỉ gọi smoke.py cho baseline 07/10, không tạo ma trận T09/T10.

[HermiT](protege/HUONG_DAN_HERMIT.md) có hai cấu hình riêng: kết quả nguyên trạng được ghi trong hướng dẫn, còn typed overlay có raw log bất nhất và chín axiom giải thích. Không gán kết quả typed cho B nguyên trạng. Phần T05/T06 phía dưới là mốc lịch sử; Oxford đã có README/mẫu ở T11, xem ghi chép và data_sources.csv cập nhật.

## Mapping thiết kế T14 (24/10/2026)

[T14](GHI_CHEP_GIAI_DOAN.md#t14--chọn-thuật-ngữ-cho-một-bản-ghi-oxford-24102026) chọn 8 nhóm trường Oxford và tra IRI/định nghĩa trong Battery Domain Ontology 0.9.0-beta, electrochemical quantities 0.12.1-beta và EMMO beta7 đã khóa commit. Các module đơn vị được tra cùng commit, chưa nạp vào baseline.

Sáu nhóm có lựa chọn dùng cho pilot ở mức thiết kế; 740 mAh chưa đủ căn cứ gán RatedCapacity và T giữ raw vì chưa rõ vị trí cảm biến/cách dùng Celsius. Điện lượng q không được coi là dung lượng đầy đủ. Bảng mapping chưa phải RDF pilot hoặc ontology BESS đã được kiểm chứng; T15 sẽ tạo query/expected riêng trên mẫu đã tải, không cần tệp chính mới.

## Cách chạy trên PowerShell

**Pilot/gói hiện hành 28/10:** xem [pilot T15](pilot/README.md) và [hướng dẫn gói T16](PACKAGE_README.md). `verify_pilot.py` kiểm record metadata; `replay_saved_baseline.py` kiểm pins mặc định và cho phép replay một mode vào output mới. Đây là cách phù hợp để tái kiểm gói không có Git history. Các lệnh smoke bên dưới là baseline lịch sử 07/10, không phải chạy pilot hoặc toàn bộ T09/T10.

```powershell
& 'D:\Project_3\research\bto_reproduction\Setup.ps1'
& 'D:\Project_3\research\bto_reproduction\Run.ps1'
```

Nếu chính sách PowerShell chặn script, có thể chạy trực tiếp Python đã cài:

```powershell
& 'D:\Project_3\.venv-bto\Scripts\python.exe' -X utf8 'D:\Project_3\research\bto_reproduction\smoke.py'
```

## Kiểm tra hiện có

- Parse từng TTL tại root và `ontologies`, lưu SHA-256 và imports chính xác.
- Chép truy vấn Hình 9–11 từ PDF bài BTO, bổ sung prefixes của bộ schema/cá thể cũ.
- Chạy trên cá thể riêng, schema-and-individuals cũ và root schema mới cộng cá thể cũ.
- So sánh đồ thị khai báo với suy luận RDFS trên chính bộ tệp được chọn.
- Lưu CSV/JSON cùng datatype và kết quả tổng hợp trong `results`.

RDFLib không tự nạp `owl:imports` ở quy trình này. RDFS không tương đương chế độ SL của StarDog; không thay thế kiểm tra OWL DL/coherence.
Kiểm tra số dòng là đối chiếu sơ bộ; chưa chứng minh từng binding, datatype và toàn bộ ngữ nghĩa đã tái lập.
Không gộp toàn bộ TTL tùy ý, không tự thay http/https hoặc namespace để làm số dòng khớp.

## Kết quả kiểm kê phiên bản T05 (08/10/2026)

Xem [ghi chép T05](GHI_CHEP_GIAI_DOAN.md) cho ma trận README/TTL/cấu hình chạy, các imports thiếu và IRI có nhiều ứng viên. Bộ combined B giữ vai trò đầu vào đối chiếu hiện hành; tên `paper_era_combined` chưa xác nhận snapshot tác giả. Root schema mới C ghép cá thể cũ A còn khác namespace CHAMEO. Các TTL có cùng ontology/version IRI không tự thay thế cho nhau.

Imports mới được kiểm kê, chưa được nạp hoặc xác minh closure. Sai khác bản chép query so với ảnh đã ghi ở T04 trong [gap log](GAPS.md); không coi ba `.rq` hiện hành là bản chép giống hoàn toàn ảnh bài báo.

## Khảo sát nguồn dữ liệu T06 (08/10/2026)

[data_sources.csv](data_sources.csv) là danh mục 3 nguồn khảo sát, không phải dữ liệu đo đã nạp: Oxford V1 (cell, còn lỗi truy cập README/mẫu), Battery Archive/SNL (metadata, tệp CSV/licence chưa xác minh) và BYD HVS BCU2.0 V1.0 (PDF công bố đã đọc). [Ghi chép T06](GHI_CHEP_GIAI_DOAN.md) giải thích trường có/chưa biết và vai trò từng nguồn.

BYD HVS 5.1 được chọn làm hồ sơ stack/pack tham chiếu; [PDF nguyên bản](source_documents/BYD_HVS_BCU2_0_V1_0_250328.pdf) có hash trong CSV. Điều kiện DC usable energy khác giới hạn nhiệt độ vận hành; không chuyển số đo cell Oxford sang pack BYD. Quyết định nguồn tệp và đọc mẫu thuộc T11, mapping BattINFO/BESS chưa triển khai.

## Việc còn lại

1. T15/T16 đã có pilot query/report và gói ngày 28/10. Tiếp theo thiết kế 4–6 CQ BESS, assertion/context/evidence và rule review theo kế hoạch tới 03/11.
2. Tách hồ sơ BYD công bố với dữ liệu cell Oxford; xây rubric/oracle và đối chứng trước validator/LLM. Pilot metadata chưa thay module BESS tích hợp.
3. Gaps vẫn mở: snapshot tác giả/Stardog SL, ba import khác IRI và một import thiếu, fA/HardwareType1 trong ảnh Hình 10, exact RDF-term comparison và CQ chưa kiểm thử đầy đủ. T13 đã khoanh kết luận, không bắt buộc giải quyết mọi gap trước khi mapping nhỏ.

Nguồn truy vấn: Del Nostro et al. (2025), Computers in Industry 164, 104203,
https://doi.org/10.1016/j.compind.2024.104203. BTO có giấy phép CC BY 4.0 theo README upstream.
