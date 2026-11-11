# Báo cáo Project 3 - Ontology tích hợp bằng chứng thử nghiệm cho hồ sơ BESS

**Đề tài:** Xây dựng ontology tích hợp bằng chứng thử nghiệm để kiểm tra tính nhất quán của hồ sơ kỹ thuật hệ thống lưu trữ năng lượng bằng pin (BESS).

**Ngày lập:** 16/10/2026, Asia/Saigon. **Kỳ báo cáo:** 14-20/10/2026. Báo cáo lập sớm ngày 16/10, chỉ tính việc có bằng chứng đến ngày lập; việc 17-20/10 nếu có sẽ bổ sung. Chưa gửi, chưa nộp và chưa được giảng viên duyệt.

**Kế hoạch dùng đối chiếu:**

- [KE_HOACH_BESS_2026-12-31.md](../../ke_hoach/KE_HOACH_BESS_2026-12-31.md), mốc 20/10: nạp BTO, chạy Hình 9-11 và gate dữ liệu.
- [Plan chi tiết](../../ke_hoach/PLAN_CHI_TIET_GIAI_DOAN_BTO_07-27_10_2026.md), task T08-T12.

Bằng chứng gồm script, outputs và ghi chép trong `research/bto_reproduction`.

## Mục tiêu tuần

1. **T08:** lập import manifest cho baseline B.
2. **T09:** giải thích từng sai khác của Hình 10/11 ở mức binding.
3. **T10:** quyết định mức suy luận dùng được.
4. **T11:** kiểm tra Readme và mẫu dữ liệu, chốt hướng dữ liệu cho gate 20/10.
5. **T12:** báo cáo những gì thay đổi so với 13/10.

Tiêu chí: mỗi kết luận có triple/commit/output dẫn chứng; điều chưa biết giữ là chưa biết; không sửa upstream hoặc ghi đè baseline.

## Những việc đã hoàn thành

| Công việc | Bằng chứng/file | Mức hoàn thành thực tế |
|---|---|---|
| T08: import manifest cho B | [import_closure.py](../../research/bto_reproduction/import_closure.py), [t08_import_manifest.json](../../research/bto_reproduction/results/t08_import_manifest.json), [ghi chép T08](../../research/bto_reproduction/GHI_CHEP_GIAI_DOAN.md) | Đã chạy. 52 mục / 47 tệp có commit/SHA-256: 48 khớp đúng IRI, 3 có tệp nhưng IRI khác, 1 không tìm thấy. **Hoàn thành điều tra, chưa hoàn thành import closure** |
| T09: quét binding Hình 9-11 qua lịch sử BTO | [snapshot_scan.py](../../research/bto_reproduction/snapshot_scan.py), [t09_snapshot_scan.csv](../../research/bto_reproduction/results/t09_snapshot_scan.csv), [rows JSON](../../research/bto_reproduction/results/t09_snapshot_rows.json), [query biến thể Hình 11](../../research/bto_reproduction/queries/variants/figure11_hardware_image_distinct_order.rq) | Đã chạy 9 commit × 2 bộ dữ liệu × 4 chế độ, có self-check bằng assert. Mỗi sai khác được phân loại: đã chứng minh, đã loại trừ hoặc còn là giả thuyết |
| T10: chạy B + closure và chốt chế độ suy luận | [log chạy closure](../../research/bto_reproduction/results/t10_closure_run.log), [t09_snapshot_scan_closure.csv](../../research/bto_reproduction/results/t09_snapshot_scan_closure.csv), [ghi chép T10](../../research/bto_reproduction/GHI_CHEP_GIAI_DOAN.md), [GAPS G5](../../research/bto_reproduction/GAPS.md) | Đã chạy đủ 4 chế độ trên 33.666 triple; riêng OWL RL mất khoảng 44 phút. Quyết định có giới hạn: **không có Stardog SL**, chỉ đối chiếu chức năng |
| T11: đọc Readme và tệp mẫu Oxford, chốt hướng dữ liệu | [data_sources.csv](../../research/bto_reproduction/data_sources.csv) (DS01), [inspect_mat.py](../../research/bto_reproduction/inspect_mat.py), [t11_exampledc_c1_structure.json](../../research/bto_reproduction/results/t11_exampledc_c1_structure.json), [GAPS G7](../../research/bto_reproduction/GAPS.md) | ORA trả 200 (08/10 là 403). `Readme.txt` và `ExampleDC_C1.mat` đã tải sau khi người thực hiện đồng ý, có SHA-256; biến và đơn vị khớp Readme. **Chốt hướng 2** |
| Cập nhật tài liệu theo dõi | [GAPS.md](../../research/bto_reproduction/GAPS.md), [ghi chép T08-T11](../../research/bto_reproduction/GHI_CHEP_GIAI_DOAN.md), [STATUS.md](../../STATUS.md), checklist plan | Đã cập nhật ngày 16/10 |

Kho BTO giữ checkout `c4bcc82`; các commit lịch sử chỉ đọc bằng `git show`. Query baseline, `paper_expected.json` và outputs 07/10 không thay đổi.

## Kết quả và nhận xét

### 1. Tái lập BTO: thay đổi so với 13/10

Expected từ ảnh bài là 3/8/6 dòng cho Hình 9/10/11. Các số dưới đây chạy trên B@`95934b3` (bộ combined), ghi theo dạng "số dòng trả về / số dòng expected khớp".

| Hạng mục | Trạng thái 13/10 | Trạng thái 16/10 | Thay đổi gây ra |
|---|---|---|---|
| Hình 9 | 3/3 với RDFS | 3/3 ở mọi chế độ khi chỉ có B. Thêm closure với owlrl RDFS: 4/3; RDFS strict: 3/3 | Dòng thừa khi có closure: EMMO có `skos:prefLabel "C"@en`, bị owlrl RDFS gộp với đơn vị `"C"` |
| Hình 10 | 9 dòng, chưa đối chiếu binding | 9 dòng, **khớp 7/8**: thiếu đơn vị fA, thừa HardwareType1. OWL RL + closure: 11 dòng, vẫn khớp 7 | Đối chiếu binding T09; 2 dòng thừa ở OWL RL do gộp Length1/Width1 (mục 2) |
| Hình 11 | 7/6, nguyên nhân chưa rõ | owlrl RDFS 7/6; **RDFS strict literals và OWL RL: 6/6** | Bỏ luật gộp literal khác language tag của owlrl |
| C+A, Hình 11 | 1 dòng, nghi do namespace | Đã chứng minh: 6/6 ở `3a9af93`, còn 1 dòng từ `135c2bf` khi root đổi namespace CHAMEO | Commit `135c2bf` |
| Imports của B | 1/6 imports trực tiếp có ứng viên trong catalog 52 tệp | Manifest 52 mục, 51 mục có tệp đã khóa; closure **không định nghĩa** 26 thuật ngữ CHAMEO cũ B dùng | T08, khóa theo ngày |

Các sai khác còn lại của Hình 10:

- **fA:** không có trong bất kỳ commit công khai nào. Query yêu cầu đơn vị có kiểu `emmo:LengthUnit`, nên một đơn vị dòng điện muốn hiện ra phải mang kiểu sai.
- **HardwareType1:** mức suy luận đã được loại trừ là nguyên nhân. Thuộc tính của nó có cùng cha và cùng super-property với HardwareModel, và query đơn điệu. Ba giả thuyết còn mở, không kiểm chứng được khi không có DB/Stardog của tác giả: DB tác giả liên kết khác, ảnh đã cắt, hoặc hành vi riêng của Stardog.
- **Đơn vị Length/Width:** chỉ khớp mm/μm từ `95934b3`; các commit trước dùng "nm". Điều này ủng hộ `95934b3` làm cận dưới của snapshot bài, chưa phải bằng chứng snapshot chính xác.

**CQ:** không đổi so với 13/10, vẫn 11 CQ (8 Yes, 3 No) theo phạm vi bài. Chưa có CQ nào được kiểm thử đạt có chứng nhận; ba query trên không tương đương ba CQ đạt.

### 2. Mức suy luận (T10)

- Stardog SL theo bài **chưa dùng được**: cần bản quyền/tài khoản; việc tạo tài khoản không thực hiện trong lượt này.
- Quyết định dùng ba chế độ, đặt tên rõ trong mọi output:
  - **owlrl RDFS:** giữ làm baseline cũ để so với 07/10.
  - **RDFS strict literals:** chế độ đối chiếu chính, tuân RDF 1.1 về language tag.
  - **owlrl OWL RL:** kiểm tra chéo.
- Cả ba là **đối chiếu chức năng**, không tương đương Stardog SL, không phải kiểm tra OWL DL/coherence.
- Kết quả trên B: strict và OWL RL cho cùng kết quả.
- Nạp closure T08 không bớt dòng nào ở mọi chế độ, phù hợp lập luận đơn điệu. Ở chế độ chính, Hình 10/11 không đổi, phù hợp với việc closure không định nghĩa thuật ngữ CHAMEO cũ.
- **OWL RL + closure: 3/3, 11/7, 6/6.** Hai dòng thừa ở Hình 10 có nguyên nhân đã kiểm tra bằng truy vấn tĩnh:
  - B gán cùng `MeasurementUnit1` cho `BatterySampleLength1` và `BatterySampleWidth1`.
  - EMMO `disciplines/metrology.ttl` (beta5 và beta7) khai báo `hasMetrologicalReference`, thuộc tính cha của `hasMeasurementUnit`, là `owl:InverseFunctionalProperty`.
  - Reasoner suy ra hai cá thể là một (`owl:sameAs`), nên mỗi cá thể nhận cả 50 và 70 mm.
- Hệ quả, chưa kiểm bằng reasoner khác: `hasNumericalValue` là functional, nên theo ngữ nghĩa OWL 2 thì B + closure không nhất quán. Đây là vấn đề mô hình hóa của dữ liệu cá thể BTO khi đặt cạnh EMMO, đã ghi vào GAPS G5; không sửa B.

### 3. Dữ liệu và quyết định gate 20/10 (T11)

- **Cell, Oxford V1:** đã đọc Readme gốc trên ORA, có SHA-256 trong danh mục nguồn.
  - Đối tượng: 8 cell Kokam SLPB533459H4, dung lượng danh định 740 mAh do nguồn khai báo.
  - Thiết bị và điều kiện: Bio-Logic MPG-205, buồng 40 °C.
  - Phép đo: 1-C (740 mA) và pseudo-OCV (40 mA) sau mỗi 100 chu kỳ Artemis Urban.
  - Trường dữ liệu: `t` [s], `v` [V], `q` [mAh], `T` [°C].
  - Licence: ODbL 1.0 / DbCL 1.0, yêu cầu trích DOI và luận án Birkl 2017.
- **Tệp mẫu `ExampleDC_C1.mat` (đã kiểm chứng):**
  - Tải ngày 16/10 vào thư mục riêng `external/data_src/oxford_v1/exampledc_c1/`, 72.593 B, khớp dung lượng ORA công bố. SHA-256 `144cdf5a…a97d`; hash `Readme.txt` trùng lần đọc qua stream.
  - Cấu trúc: `.ch` (840 mẫu) và `.dc` (3.145 mẫu); mỗi nhánh có `t, v, q, T, i`, lấy mẫu 1 s. Khớp mô tả của Readme.
  - Đơn vị: tích phân `i` theo `t` khớp `q` với sai lệch tối đa 0,24 mAh (sạc) và 0,69 mAh (xả), dưới 0,15 %. Điều này xác nhận `t` [s], `i` [mA], `q` [mAh].
  - Giá trị: sạc CC khoảng 1.483 mA (2-C) từ 3,78 V đến 4,20 V, nạp 345,2 mAh; xả theo drive cycle từ −4.999 đến +1.596 mA, lấy ra 483,4 mAh; `T` 39,9–41,1 °C.
- **Chưa kiểm chứng ở cell:**
  - chemistry (Readme không ghi);
  - tệp mẫu chỉ có pha CC đến 4,2 V, khớp mục ExampleDC; còn CCCV trong mô tả chung chưa kiểm chứng;
  - `T` là nhiệt độ cell hay buồng: dao động khoảng 1 °C theo tải gợi ý cảm biến trên cell, nhưng chưa đủ kết luận;
  - định dạng ngày bắt đầu "08/01/2015"; tệp không chứa ngày;
  - tệp chính 253,8 MB (dữ liệu đặc tính hóa) chưa tải.
- **Pack:** BYD HVS 5.1 (BCU2.0 V1.0) là hồ sơ công bố của nhà sản xuất, đã kiểm tra từ 08/10. Không có raw measurement pack/BESS.
- **Quyết định T11: hướng 2, đã kiểm điều kiện.** Giữ thử nghiệm ở cấp cell (Oxford), BYD là BESS/pack tham chiếu riêng, ghi rõ **không có xác thực thực nghiệm pack/BESS**.
  - Hướng 1 bị loại vì không có nguồn pack/BESS có số đo.
  - Không chuyển hướng 3, vì tệp mẫu không mâu thuẫn với Readme về biến hay đơn vị.
- Metadata Oxford khớp mẫu Hình 9-11 của BTO: môi trường, thiết bị, mẫu, dữ liệu đầu ra. Trong B có `TimeData`, `VoltageData`, `CurrentData`, `TraceData` và `AmbientTemperature` (nhiệt độ môi trường). **Chưa thấy lớp cho chuỗi nhiệt độ đo `T` hoặc điện lượng `q`.** Đây là gap cho T14 (tìm trong BattINFO/EMMO), chưa phải kết luận mapping.

### 4. Module BESS, validator, hỏi đáp LLM

Không đổi so với 13/10:

- chưa có artefact module BESS, mapping BattINFO, shapes/validator hoặc tích hợp LLM;
- chưa có số ca kiểm tra, precision/recall hoặc trạng thái hồ sơ do validator trả về.

Các mục này chưa đến mốc nghiệm thu.

### 5. Giới hạn kết luận

- 6/6 của Hình 11 và 7/8 của Hình 10 là kết quả đối chiếu hiển thị theo chính sách T09 trên RDFLib/owlrl. Đây **không phải tái lập đầy đủ** môi trường Stardog của bài.
- Import closure dùng redirect w3id hiện tại và khóa theo ngày; redirect lịch sử chưa kiểm chứng.
- Dữ liệu Oxford đã kiểm ở mức Readme và một tệp mẫu gồm một lượt sạc/xả. Chưa đọc dữ liệu đặc tính hóa 1-C/pseudo-OCV trong tệp chính; 740 mAh là danh định, không phải dung lượng đo.

## Khó khăn và thay đổi

- **Phát hiện công cụ:** RDFS của owlrl có luật gộp literal khác language tag, không theo RDF 1.1. Luật này gây ra cả 7/6 ở Hình 11 lẫn 4/3 ở Hình 9 khi có closure. Xử lý: thêm chế độ strict có tên riêng, giữ baseline cũ để so sánh; không sửa thư viện hay dữ liệu.
- **Imports:**
  - `emmo.info` lỗi chứng chỉ TLS, nên dùng fallback trong repo EMMO cùng tag, chỉ nhận khi versionIRI khớp chính xác (20/20 mục).
  - chemicalsubstance trỏ tới ref `0.4.0-beta` không tồn tại; không tự thay bằng tag `v0.4.0-beta`.
  - Các repo pinned đã đổi namespace, nên closure không thay được môi trường tác giả.
- **Hiệu năng:** suy luận trên closure 33.666 triple mất khoảng 3,5 phút mỗi chế độ RDFS. OWL RL của owlrl mất khoảng 44 phút (đồ thị sau suy luận 167.955 triple), nên không phù hợp để chạy lặp. Nguyên nhân dòng thừa được tìm bằng truy vấn tĩnh thay vì chạy lại.
- **Dữ liệu:** ORA truy cập được từ 16/10. Tệp `.mat` được tải sau khi người thực hiện xác nhận. `.venv-bto` không có scipy, nên tệp được đọc bằng Python hệ thống (scipy 1.14.1). Scipy cảnh báo numpy 2.4.6 nằm ngoài dải hỗ trợ; phép kiểm tích phân dòng khớp `q` cho thấy dữ liệu đọc ra không bị sai.
- Không thay đổi phạm vi hay kế hoạch. Các giả thuyết H1-H3 về HardwareType1 cần DB/Stardog của tác giả nên không theo đuổi thêm trong giai đoạn này.

## Công việc 7 ngày tiếp theo

Kỳ 21-27/10, theo T13-T16 của plan chi tiết.

| Ưu tiên | Việc cần làm | Đầu ra/tiêu chí kiểm tra |
|---|---|---|
| 1 | T13: chốt báo cáo baseline BTO | Một bảng: B@`95934b3` + manifest × 3 chế độ × Hình 9-11, kèm gap đã chứng minh và giả thuyết; không gọi là tái lập đầy đủ |
| 2 | T14-T15: chọn thuật ngữ BattINFO cho một bản ghi Oxford, thử mapping nhỏ. Dùng tệp mẫu đã kiểm; tệp đặc tính hóa chính 253,8 MB chỉ tải nếu người thực hiện đồng ý | Bảng mapping theo định nghĩa có phiên bản; một pilot RDF/query nhỏ hoặc rào cản tương thích được nêu cụ thể (gồm gap nhiệt độ/điện lượng) |
| 3 | T16: đóng gói và báo cáo 27/10 | Manifest, outputs, ghi chép; không thêm LLM trước khi có dữ liệu và kiểm tra nền |

## Câu hỏi cần giảng viên hướng dẫn

1. **Mức tái lập:** có chấp nhận làm baseline: B@`95934b3` + import manifest, đối chiếu bằng RDFS strict/OWL RL (Hình 9: 3/3, Hình 11: 6/6, Hình 10: 7/8), với fA và HardwareType1 ghi là không tái lập được từ artefact công khai? Hay vẫn bắt buộc Stardog SL? Đề xuất chấp nhận mức chức năng có gap log, vì Stardog cần licence và DB tác giả không công khai.
2. **Gate dữ liệu:** có chấp nhận hướng 2 không? Tức là thử nghiệm cấp cell Oxford, BYD HVS 5.1 làm hồ sơ pack tham chiếu riêng, không claim xác thực pack/BESS. Đề xuất chấp nhận: tệp mẫu `.mat` đã khớp Readme về biến và đơn vị.
3. **Liên hệ tác giả BTO:** có nên liên hệ tác giả để hỏi snapshot dữ liệu dùng chụp Hình 10 (đơn vị fA, HardwareType1)? Đề xuất chỉ liên hệ nếu thầy thấy cần; hiện các sai khác này đã khoanh lại và không chặn bước mapping.

## Trạng thái so với kế hoạch

- **T09:** hoàn thành theo tiêu chí plan.
- **T08:** hoàn thành ở mức điều tra; import closure chưa hoàn chỉnh, vì 3 mục khác IRI và 1 mục thiếu.
- **T10:** có quyết định với giới hạn rõ, là đầu ra hợp lệ theo plan; không chứng nhận reasoning gốc đã khớp.
- **T11:** đóng với hướng 2. Gate 20/10 **đạt theo hướng 2**: hồ sơ pack công khai đã xác minh; metadata cell đủ ở mức Readme; tệp mẫu đã xác minh cấu trúc và đơn vị. Không có phép đo pack/BESS.

Đúng tiến độ với phần BTO và gate dữ liệu. Module BESS, validator và LLM chưa đến mốc.

Báo cáo chỉ được lưu tại workspace; chưa gửi hoặc nộp cho người khác.
