# Data register — W0.3

**Ngày:** 30/10/2026  
**Phiên bản:** rev.2 (bổ sung campaign + claim-pair status sau review W0.4)  
**Mục đích:** xác định nguồn nào được dùng trong v2, ở mức nào, licence nào, và nguồn nào còn pending.

## Nguyên tắc

1. `verified` + `core` mới được dùng trong core.
2. `facts-only` chỉ dùng fact/locator, không tái phân phối PDF.
3. `pending` không được dùng làm external baseline/label.
4. `conditional` chỉ dùng sau khi hoàn tất G0.5a/b.
5. `reference-only` không đưa vào graph/metric.
6. `pending` không có hash/licence đầy đủ; không dùng dataset thiếu licence/hash.
7. Không trộn BTO stack (BDO 0.18.6/EDO 0.31.1) với BattINFO stack (BDO 0.21/EDO 0.39).
8. Không dùng datasheet làm measured.
9. Không suy cell→pack/BESS.
10. Real measured phải là **cặp claim–measurement** với hai locator; `real_source_recorded` không tính.

## Cột mới

| Cột | Giá trị | Nghĩa |
|---|---|---|
| `source_campaign` | oxford/severson/hust/attia/snl/de-la-vega/... | Campaign đo gốc; Lecu và Severson cùng `severson` |
| `claim_pair_status` | `source_recorded_only`, `claim_side_ready`, `candidate_pending`, `candidate_pending_derived`, `pair_ready`, `not_applicable` | Khả năng tạo real measured pair |

## Snapshot hiện tại — 31/10/2026

- Register: 22 dòng, 22 cột; `pair_register.csv`: **3 pair verified** (A123 capacity/voltage/cycle-life).
- `pair_register` bắt buộc `source_origin`, `independence_statement`, `tolerance_preregistered` cho từng pair.
- Campaign 2 phải lấy từ DOI/hash gốc, không qua bảng harmonized của Lecu; audit 0 cell trùng.
- Lecu claim side: paper CC BY 4.0; repo code/claims MIT đã verify; 3 YAML A123/LG/Panasonic có hash.
- Severson measurement: CC BY 4.0; đã tải `2018-02-20` + varcharge + initialdata, hash trong `severson/README.md`; full 27,9 GB chưa tải.
- `licence_matrix.csv`: 11 artifact; `w0.6_claim_candidates.csv`: 3 claim A123.
- W0.6 data-side **GO** (3 Severson pair, 2 source_native not_comparable); campaign 2 có 3 candidate SNL nhưng raw/licence pending; people-side **NO-GO** (chưa có second rater/30h).
- Verified ontology: BTO, BattINFO 0.8, BDO 0.18.6/0.21, EDO 0.31.1/0.39, CHAMEO 1.0.0, EMMO 1.0.2, QUDT allowlist.
- Real measured pair usable: **0**.
- Oxford: 1 record/5 reading, `source_recorded_only`; không phải pair.
- Lecu/Severson: cùng campaign `severson`; 103 claim/124 cell; chưa licence/hash.
- HUST/Attia/SNL/de la Vega: `candidate_pending`; là ứng viên campaign thứ hai.
- Vì vậy W6 bị chặn bởi G0.5a/b; không được gọi v2 là real-data validation.

## Trạng thái nguồn

| Nhóm | Nguồn | Trạng thái |
|---|---|---|
| Ontology | BTO, BattINFO 0.8, BDO 0.21, EDO 0.39, QUDT 3.5.3 | verified/pinned |
| Published | BYD HVS 5.1 | facts-only |
| Measured cell | Oxford V1 | partial — source_recorded, 0 pair |
| Reconstructed | BTO separator | method-only |
| External | Lecu 2026 | pending data licence; 3-pair gate pilot, 10 pair at W6.1 |
| External | Severson/HUST/Attia/SNL | pending; Severson cùng Lecu campaign |
| Pack | de la Vega, Pylontech | pending/verify; de la Vega derived |
| Structural | CIRPASS-2 | pending mapping |
| Reference | BatteryPass | reference-only |

## G0.5a — mục tiêu 14/11/2026

Đã có:

- Lecu paper CC BY 4.0; code/claims MIT.
- Severson measurement CC BY 4.0; 3 A123 pair verified.
- 3 pair có hai locator + hash; 2 source_native `not_comparable`.
- Campaign Severson xác nhận.

Còn thiếu:

- second rater độc lập có tên + COI;
- cam kết 30h cho review/IAA.

## G0.5b — mục tiêu 28/11/2026

Đã có:

- 3 candidate SNL LFP từ BatteryArchive query 26.
- 0 exact overlap cho 3 cell chọn với Severson `2018-02-20:c48`.

Còn thiếu:

- raw time-series/cycle file + licence/DOI gốc;
- audit full 86 SNL vs 124 Severson;
- de la Vega/Pylontech/CIRPASS check.

Không đạt G0.5a/b thì không mở target benchmark; chỉ internal 16 bundle.
