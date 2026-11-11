# 00 — Upgrade Master Plan v2

**Version:** 2.0-plan  
**Ngày:** 28/10/2026  
**Trạng thái:** Proposal; cần advisor review trước khi triển khai  
**Thời lượng ước tính:** 338 giờ core (300h gốc + 10h freeze tool + 18h benchmark/IAA + 10h enumerator/B3-S2) + ~398 giờ gồm buffer; không cam kết hoàn tất trước 31/12/2026  
**Nền tảng:** BEV-BESS v1.0 (6 rule, 8 bundle, 29 test, fixture benchmark)

---

## 1. Vì sao cần v2?

v1.0 đã chứng minh:

- application profile + rule engine chạy được;
- evidence adequacy/comparability có thể biểu diễn;
- bốn status có trace;
- RDF/SHACL export và fixture benchmark hoạt động.

Nhưng v1.0 còn:

- profile local `urn:bev:`, chưa import BTO/BattINFO/BDO;
- chỉ cell/stack/sample, chưa có Module/Pack/BESS hierarchy thực;
- chưa có real data/benchmark ngoài fixture;
- chưa có CellInstance/Claim/Measurement separation đủ sâu;
- chưa có coverage/abstention như Lecu;
- chưa có external baseline Lecu/CIRPASS;
- chưa có human labels/IAA.

v2 phải chuyển từ:

> “validator đúng trên fixture”

sang:

> “evidence-aware validation có ontology pin, real claims, abstention và đánh giá ngoài fixture — nhưng vẫn không phải chứng nhận BESS.”

---

## 2. Mục tiêu v2

### Mục tiêu kỹ thuật

1. Pin BTO/BattINFO/BDO subset và mapping có kiểm chứng.
2. Thêm `CellModel`/`CellInstance`/`Module`/`Pack`/`Stack`/`BESS` boundary.
3. Chuẩn hóa `Claim`/`Measurement`/`Source`/`Discrepancy`.
4. Thêm provenance per value, `unspecified`, calibration/method refs.
5. Mở rộng comparability theo test context và policy.
6. Thêm coverage/abstention ở mức evidence/context (không chỉ pass/fail).
7. Đánh giá trên real cell claims và external baseline.

### Mục tiêu khoa học

- **RQ2.1:** Có thể kế thừa semantics BTO/BattINFO mà vẫn giữ validation tất định không?
- **RQ2.2:** Claim/Measurement/CellInstance + comparability có giảm false inconsistency và false consistency trên dữ liệu thật không?
- **RQ2.3:** Coverage/abstention có cải thiện risk–coverage so với baseline structural không?
- **RQ2.4:** Pack/Module/BESS boundary có thể biểu diễn mà không suy diễn cell→pack không?

### Không phải mục tiêu v2

- Không tính SoC/SoH.
- Không mô phỏng điện hóa/nhiệt.
- Không BMS/EMS digital twin.
- Không chứng nhận an toàn.
- Không full battery passport.
- Không fine-tune LLM.

SoH/SoC fast-charge là track **v3** riêng, cần estimator và time-series.

---

## 3. Ba vòng nâng cấp

### V2A — Inheritance hardening (~195h)

Mục tiêu: làm cho profile “thật sự dựa trên” BTO/BattINFO và entity hierarchy.

Đầu ra:

- pinned ontology manifest;
- mapping exact IRI + audit;
- `CellModel`/`CellInstance`/`Module`/`Pack`/`Stack`;
- claim/measurement/source/provenance v2;
- SHACL shapes v2;
- regression v1 tests.

Gate: mapping + profile + entity test pass.

### V2B — Real-data validation (~62h)

Mục tiêu: benchmark ngoài fixture.

Đầu ra:

- Lecu 103 claim/124 cell subset (nếu licence/code);
- Severson/HUST/Attia/SNL manifest;
- real claim/measurement cases;
- benchmark binding 20 bundle/80 claim/60 finding/30 negative; planning ceiling 20–30/80–120/60–100;
- human labels/IAA;
- coverage/abstention evaluation.

Gate: external data + labels + risk–coverage report.

### V2C — External/publication (~40h)

Mục tiêu: so sánh và công bố.

Đầu ra:

- Lecu subset baseline;
- CIRPASS mapping;
- de la Vega/Pylontech pack where possible;
- resource paper draft;
- reproducibility package.

Gate: external comparison + limitations.

**Tổng:** 338h core (300h gốc + 10h freeze tool + 18h benchmark/IAA + 10h enumerator/B3-S2) + ~398h buffer; 9–12 tháng ở 10–15h/tuần hoặc 6–9 tháng ở 15–20h/tuần. Không nén vào 9 tuần.

---

## 4. Kiến trúc đích một câu

> **JSON authoring frontend + pinned BTO/BattINFO/BDO TBox + RDF ABox/claim graph + SHACL/SPARQL/rule validation + coverage evaluator.**

- TBox: class/property pin.
- ABox: asset/instance/test/claim/evidence.
- Validation: SHACL + SPARQL + Python rules.
- Numeric: **không thuộc v2**; SoC/SoH estimator chỉ ở v3. v2 reject các quantity/claim SoC/SoH.
- Benchmark: real/synthetic, freeze, labels, abstention.

---

## 5. Nguyên tắc kế thừa

### Từ BTO

Học:

- calibration → sample preparation → measurement;
- hardware/calibration/environment metadata;
- CQ và out-of-scope discipline;
- EMMO/CHAMEO alignment.

Không copy:

- separator-as-battery;
- class-level CQ không có instance test;
- OOPS/FOOPS như logical validation;
- thiếu provenance/evidence chain.

### Từ BattINFO

Học:

- cell/electrode/electrolyte/ion bridge;
- chemistry-neutral;
- quantity class/IUPAC;
- positive/negative electrode.

Không copy:

- `BatteryPack hasPart some BatteryCell` yếu;
- thiếu Module/BMS/BESS;
- không test/validation/provenance;
- snapshot 2021 không pin version.

### Từ Lecu

Học:

- Claim/Measurement/CellInstance;
- source page/fragment;
- `unspecified`;
- comparability + tolerance;
- coverage/abstention;
- LLM validator, real-data evaluation.

Không copy:

- property graph không OWL/SHACL;
- cell-only;
- evidence adequacy không verdict;
- rule trace không field-level;
- coverage proxy ngoài phân bố;
- tolerance 2% hiệu chỉnh trên corpus nhỏ.

---

## 6. Deliverables v2

| ID | Deliverable | Tiêu chí |
|---|---|---|
| V2-D1 | Ontology pin + mapping | BTO/BattINFO/BDO commit; mapping precision >=95% |
| V2-D2 | Entity hierarchy | CellModel/CellInstance/Module/Pack/Stack; no cell→pack |
| V2-D3 | Claim/evidence graph | Claim, Measurement, Source, Discrepancy, condition |
| V2-D4 | SHACL/SPARQL/rule v2 | R01–R10; trace |
| V2-D5 | Real data benchmark | Binding 20 bundle/80 claim/60 finding/30 negative; ≥15 real pair từ ≥2 campaign; ≥10 source_native real finding; ≥5 consistent pair; ≥4 real bundle; labels/IAA |
| V2-D6 | Abstention evaluation | risk–coverage/AURC; comparison to baseline |
| V2-D7 | External comparison | Lecu subset/CIRPASS mapping |
| V2-D8 | Paper/package | resource paper + reproducibility |

---

## 7. Gate tổng

| Gate | Khi nào | Điều kiện |
|---|---|---|
| G0 | Sau plan review | advisor chấp nhận scope v2; nếu chưa, v2 ở Proposed và chỉ W0.1–W0.5 được làm, W1 bị chặn |
| G0.5a | Trước W6 (mục tiêu 14/11/2026) | Lecu licence + 3 claim-vs-measurement pilot pair có 2 locator/hash + 1 campaign + second rater có tên + 30h |
| G0.5b | Trước W2.2/W6.4/W7.2 (mục tiêu 28/11/2026) | campaign đo độc lập thứ hai + 3 pilot pair + hash (HUST/Attia/SNL); de la Vega/Pylontech/CIRPASS 5 attribute |
| G1 | W1 xong | pin/mapping/entity pass |
| G2 | W2 xong | CellModel/CellInstance/Module/Pack/Stack, no cell→pack |
| G3 | W3 xong | claim/evidence/provenance pass |
| G4 | W4 xong | context/comparability pass |
| G5 | W5 xong | RDF ABox + SHACL/SPARQL/Python + v1 regression |
| G6 | W6 xong | 20 bundle/80 claim/60 finding/30 negative; ≥15 real pair/2 campaign; ≥10 source_native real finding; ≥5 consistent; ≥4 real bundle; labels/IAA; freeze |
| G7 | W7 xong | Lecu/CIRPASS external; error analysis |
| G8 | W8 xong | clean replay, licence, claims, package |

---

## 8. Quyết định mở

1. Có import BTO/BattINFO full hay subset?
2. Có dùng Lecu code/data không? Licence/version?
3. Có real pack/BESS data không, hay chỉ cell?
4. Có human reviewer cho labels không?
5. Có đủ thời gian cho 60 finding/80 claim/20 bundle không?
6. Có mở v3 SoH/SoC ngay hay chờ v2 xong?

---

## 9. Kết luận

v2 không phải “làm to hơn v1”. v2 là **làm đúng hơn**:

- ontology có nguồn;
- entity có instance;
- claim có measurement/source;
- comparability có điều kiện;
- validation có trace;
- benchmark có real data và abstention.

Nếu không có dữ liệu/người, v2 dừng ở V2A; không mở V2B/V2C bằng synthetic case.
