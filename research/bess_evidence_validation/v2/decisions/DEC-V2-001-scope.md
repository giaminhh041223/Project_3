# DEC-V2-001 — Scope và non-goals của v2

**Ngày:** 30/10/2026  
**Trạng thái:** G0 approved (self-approved by project owner, 31/10/2026); independent advisor vẫn chưa có  
**Người đề xuất:** R  
**Phạm vi:** BEV-BESS v2  
**Liên quan:** v1.0 pre-gate snapshot; `plan/v2/00_UPGRADE_MASTER_PLAN.md`; `DEC-V2-005-g0-approval.md`

---

## 1. Quyết định

v2 là bản nâng cấp **inheritance + real-data validation** của BEV-BESS, không phải một dự án mới.

v2 phải:

1. Pin và kế thừa có kiểm chứng BTO, BattINFO/BDO, QUDT/PROV/SHACL.
2. Thêm `CellModel`/`CellInstance`/`Module`/`Pack`/`Stack`/`BESS boundary`.
3. Tách `Claim`, `Measurement`, `Source`, `Context`, `Discrepancy`, `Assessment`.
4. Mở rộng provenance/evidence adequacy/comparability.
5. Đánh giá trên real cell claims và external baseline.
6. Giữ v1.0 làm regression baseline.

v2 **không** bao gồm:

- tính SoC/SoH;
- BMS/charger time-series;
- electrochemical/thermal simulation;
- EMS/MPC/digital twin;
- full battery passport;
- chứng nhận an toàn/hiệu năng;
- LLM extraction production/oracle;
- import toàn bộ EMMO/BTO/BattINFO.

SoH/SoC fast-charge là **v3 track riêng**, chỉ mở sau v2 G6 và chỉ khi có dữ liệu BMS/charger + ground truth.

Trong v2, các quantity/claim về `StateOfCharge`, `StateOfHealth`, `SOH_estimate`, `RUL`, `SOC_estimate` bị **cấm** ở core; test/SHACL phải reject. Capacity fade/resistance measurement có thể là quantity thường, nhưng không được gọi là SoH estimate.

---

## 2. Câu hỏi nghiên cứu v2

- **RQ2.1:** Có thể kế thừa semantics BTO/BattINFO/BDO mà vẫn giữ validation tất định không?
- **RQ2.2:** Claim/Measurement/CellInstance + comparability có giảm false inconsistency và false consistency trên dữ liệu thật không?
- **RQ2.3:** Coverage/abstention có cải thiện risk–coverage so với baseline structural không?
- **RQ2.4:** Có thể biểu diễn Module/Pack/BESS boundary mà không suy diễn cell→pack không?

---

## 3. Phạm vi dữ liệu

### Trong phạm vi

- BTO process/test/hardware/calibration.
- BattINFO/BDO cell/module/pack/electrode/electrolyte/quantity.
- BYD published stack, Oxford cell, BTO separator.
- Lecu 2026: 103 claim/124 cell Severson; HUST/Attia/SNL nếu licence.
- de la Vega pack, Pylontech module nếu verify.
- CIRPASS-2 mapping (không full import).

### Ngoài phạm vi

- BESS vận hành thực tế/log BMS.
- Đo pack/BESS thật nếu không có nguồn.
- Dữ liệu nội bộ/không licence.
- Dữ liệu synthetic dùng để chứng minh external validity.

---

## 4. Điều kiện vào v2

W0.1 chỉ là scope proposal. Để chuyển sang W0.2 cần:

- advisor chấp nhận scope/non-goals;
- xác nhận v1.0 là baseline regression;
- xác nhận tách v3;
- không có yêu cầu SoH/SoC trong v2.

Nếu advisor chưa xác nhận:

- v2 ở trạng thái **Proposed**;
- không mở W1–W6;
- chỉ làm W0.2 pins/W0.3 data register.

**G0.5a — data/people (mục tiêu 14/11/2026, trước W6):** Lecu licence paper/data riêng + 3 claim-vs-measurement pilot pair đạt §2.2 + ≥1 source_native có locator + 1 campaign đo + second rater độc lập (không advisor COI) + 30h. Không đạt thì không mở W6.

**G0.5b — entity/external data (mục tiêu 28/11/2026, trước W2.2/W6.4/W7.2):** campaign đo độc lập thứ hai + 3 pilot pair từ DOI/hash gốc, không qua bảng harmonized Lecu; 0 cell trùng; de la Vega 1 derived quantity; Pylontech hash/drop; CIRPASS 5 attribute. Không đạt thì internal only, bỏ pack/CIRPASS, không mở target benchmark.

---

## 5. Tiêu chí thành công v2

### V2A — minimum

- **RQ2.1:** mapping/import BTO/BattINFO/BDO với precision ≥95%; CQ coverage; mapping audit.
- **RQ2.4:** CellModel/CellInstance/Module/Pack/Stack; test no cell→pack; BESS boundary chỉ khi có nguồn.
- Claim/Measurement/Source/Context/Assessment end-to-end; v1 regression pass.

### V2B — target

- **RQ2.2:** trên real data, B3 giảm missed finding/false inconsistency so với B2 trên case evidence/comparability; báo CI, không tuyên bố nếu CI rộng.
- 20 bundle/80 claim/60 finding/30 negative; ≥15 real measured pair từ ≥2 campaign; ≥10 real measured finding source_native; ≥5 consistent pair; ≥4 real measured bundle; ≥10 non-synthetic bundle; ≤10 synthetic; ≥20 real/reconstructed claim. Đây là binding target theo `v2/protocol/benchmark_protocol_v2.md`.
- ≥1 external data source (Lecu/Severson/HUST/Attia/SNL); single-rater chỉ là exploratory, **không** tính là validated.
- B3 vs B3-S2 equal-rule-count control; nếu không có, không claim causal do số rule.
- **RQ2.3:** risk–coverage/AURC tốt hơn random/structural baseline hoặc báo cáo kết quả âm.

### V2C — stretch

- Lecu subset và CIRPASS mapping (CIRPASS chỉ structural, không gọi external finding-level baseline nếu chưa chạy).
- Clean replay; report limitations; không claim certification.

### Không dùng làm success

- Single-rater labels.
- CIRPASS chưa chạy.
- Fixture F1=1.0.
- Synthetic-only data.

---

## 6. Effort và horizon

- 338h core (300h gốc + 10h freeze tool + 18h benchmark/IAA + 10h enumerator/B3-S2) + buffer ~398h.
- 9–12 tháng ở 10–15h/tuần; 6–9 tháng nếu 15–20h/tuần.
- Không cam kết hoàn tất trước 31/12/2026.
- V2A (~195h) chỉ mở sau G0/G0.5; V2B/V2C phụ thuộc data/người.
- 31/12/2026 chỉ giao v1 final + W0.1–W0.5 + pins/data register; W0.6/G0.5 nếu chưa xong chuyển 01/2027, không ảnh hưởng deliverable 31/12.

---

## 7. Hệ quả nếu không đủ điều kiện

- Không có advisor: giữ Proposed; không gọi approved.
- Không có Lecu/real data: dừng ở V2A; gọi “ontology/engine upgrade”.
- Không có human labels: author labels; không claim IAA.
- Không có pack/BESS: cell-only; không suy pack.
- Không có external data: không claim external validity.

---

## 8. Liên kết

- `plan/v2/00_UPGRADE_MASTER_PLAN.md`
- `plan/v2/01_INHERITANCE_MATRIX.md`
- `plan/v2/02_TARGET_ARCHITECTURE.md`
- `plan/v2/03_WORK_PACKAGES.md`
- `plan/v2/04_DATA_EVALUATION.md`
- `plan/v2/05_GATES_RISKS_REPRO.md`
- `plan/v2/06_V3_FASTCHARGE_TRACK.md`
