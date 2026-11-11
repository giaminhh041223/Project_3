# 01 — Inheritance matrix: BTO, BattINFO, Lecu

**Mục đích:** biến “học hỏi” thành quyết định kiến trúc cụ thể, có đầu ra và test.

---

## 1. BTO

### 1.1. Kế thừa

| Thành phần BTO | Lý do | Cách đưa vào v2 | Acceptance |
|---|---|---|---|
| Process pattern `calibration → sample preparation → measurement` | Giữ đúng trình tự thí nghiệm | `BTOActivityRef` + `precedes/follows` hoặc `hasNext` link | Một test record có 3 bước, trace được |
| `BatteryCharacterizationMethod` | Method là bằng chứng, không chỉ metadata | `TestMethodRef` trong `MeasurementEvidence` | Capacity/claimed quantity trỏ đúng method |
| Hardware + `HardwareSpecification` | Kiểm tra range/accuracy | `EquipmentProfile` (voltage/current range, accuracy) | Rule phát hiện claim vượt range |
| Calibration process | Evidence quality | `CalibrationEvidence` + validity window | R04 qualified branch dùng được |
| Environment (T/RH/light/pressure) | Context so sánh | `EnvironmentContext` | R05 so sánh T/RH |
| `TraceData` | Raw evidence | `MeasurementRecord.rawDataRef` | Source locator/hash |
| CQ + out-of-scope | Giữ kỷ luật phạm vi | CQ register v2; ghi rõ out-of-scope | CQ test table |
| EMMO/CHAMEO alignment | Liên thông | Pin subset, mapping IRI | Parse/import check |

### 1.2. Không copy

| Vấn đề BTO | Vì sao | Quyết định v2 |
|---|---|---|
| Separator được mô hình là `BatterySample ⊂ Battery` | Category error giữa component và battery | `ComponentSample` vs `BatteryCellInstance`; không dùng BatterySample cho separator |
| Không có Cell/Module/Pack | CQ6 out of scope | Thêm asset hierarchy v2 |
| Không có Claim/Evidence/Assessment | BTO là test process ontology | Thêm claim/evidence layer, không sửa BTO |
| Calibration không nối measurement | Không có evidence chain | `CalibrationEvidence appliesTo Measurement` |
| Accuracy không có value/unit/uncertainty | Không kiểm được metrology | `AccuracyValue` + unit + uncertainty |
| OOPS/FOOPS = validation | Chỉ là metadata/pitfall scan | Không dùng làm logical validation; v2 có SHACL/test |
| 3 query screenshot | Không tái lập | Query `.rq` + expected output + CI |
| Import không pin | Version drift | Manifest + commit + import closure |

### 1.3. Phạm vi cần giữ

- BTO **không** cung cấp pack/BESS; v2 phải thêm layer riêng.
- BTO **không** cung cấp SoC/SoH; không suy diễn.
- BTO là nguồn **process/evidence**, không phải validator.

---

## 2. BattINFO

### 2.1. Kế thừa

| Thành phần BattINFO | Lý do | Cách đưa vào v2 | Acceptance |
|---|---|---|---|
| `Battery`, `BatteryPack`, `BatteryCell`, `ElectrochemicalCell` | Entity hierarchy | `CellModel`, `ModuleModel`, `PackModel`, `StackModel` align BDO/BattINFO | Mapping exact IRI |
| `Electrode`, positive/negative | Tránh anode/cathode ambiguity | `PositiveElectrode`, `NegativeElectrode`; role-based | Test electrode role |
| `Electrolyte`, `IonBridge`, separator | Tách material/component | `ElectrolyteMaterial`, `IonBridgeComponent`, `SeparatorComponent` | Test part-of |
| Quantity class/IUPAC | Đại lượng chuẩn | QUDT/OM + BattINFO quantity alignment | Unit/dimension tests |
| Chemistry-neutral | Không khóa Li-ion | `chemistry` optional, not hard-coded | Test LFP/NMC |
| Material/interface relation | Giải thích cell | Interface link, không overmodel | Mapping review |

### 2.2. Không copy

| Vấn đề BattINFO | Vì sao | Quyết định v2 |
|---|---|---|
| `BatteryPack hasPart some BatteryCell` quá yếu | Không có Module/topology | Thêm `Module`, `Pack`, `Stack`, `series/parallel`, `cellCount` |
| Không có BMS/thermal/BESS | Ngoài scope BattINFO 2022 | BESS boundary module, chỉ khi có nguồn |
| Không có TestMethod/Protocol | Không kiểm tra test | Kế thừa BTO |
| Không có Claim/Evidence | Không kiểm chứng | Thêm claim/evidence layer |
| Không CQ/SHACL/benchmark | Không validation | v2 test suite |
| Snapshot 8/2021, living repo | Drift | Pin BDO/BattINFO commit; không dùng “latest” |
| “Battery Interface” không có class Interface rõ | Không overinterpret | Dùng relation/material, không tạo class nếu không cần |

### 2.3. Cảnh báo thuật ngữ

Bài BattINFO 2022 **không dùng BDO/EDO** như tên gọi trong hệ sinh thái hiện tại. Trong v2:

- ghi rõ `BattINFO paper 2022` vs `BDO/domain-battery repo hiện tại`;
- không gộp hai nguồn thành một “BattINFO/BDO” mơ hồ;
- manifest ghi commit/tag từng nguồn.

---

## 3. Lecu 2026

### 3.1. Kế thừa

| Thành phần Lecu | Lý do | Cách đưa vào v2 | Acceptance |
|---|---|---|---|
| `Claim` / `Measurement` / `CellInstance` separation | Tránh trộn model với specimen | Thêm `CellModel` vs `CellInstance`; claim/measurement nodes | Test cell vs instance |
| Source page/fragment per value | Provenance thực | `SourceRef {page, table, row, file, line}` | 100% value có locator |
| `unspecified` explicit | Không điền điều kiện thiếu | `ConditionValue = unspecified` | Unknown → insufficient/not_comparable |
| Condition comparability | Tránh false conflict | Policy theo test type | R05 tests |
| Relative gap + comparable flag | Discrepancy first-class | `Discrepancy`/assessment với gap | R06 |
| Coverage-gated abstention | Có thể từ chối | `CoveragePolicy` + `abstainReason` | Risk–coverage curve |
| LLM validator pattern | Extraction có kiểm tra | Optional `ExtractionRecord` + validator; không oracle | F1 + zero-unsourced |
| Real data evaluation | External validity | Lecu 103 claim/124 cell; HUST/Attia/SNL | Benchmark report |
| Mutation/replay | Robustness | Mutation test cho rule; replay 43/43 | CI |

### 3.2. Không copy

| Vấn đề Lecu | Vì sao | Quyết định v2 |
|---|---|---|
| Neo4j property graph, không OWL/SHACL | Khó suy luận/chuẩn hóa | RDF/OWL TBox + SHACL; property graph optional |
| Cell-only | Không pack/BESS | Asset hierarchy v2 |
| Evidence adequacy không verdict riêng | Không phân biệt thiếu vs sai | R04 + R05 + 4 status |
| Discrepancy chỉ gap/flag/rationale | Không trace field-level | Finding có rule/version/checks/evidence |
| Tolerance 2% hiệu chỉnh trên 43 cặp | Có thể overfit | Policy theo nguồn; sensitivity analysis |
| Coverage proxy ngoài phân bố | Không ổn định | Test coverage–lifetime confound; không dùng làm lifetime proxy |
| LLM 70B/Groq phụ thuộc API | Không tất định | Core không dùng LLM; optional layer có cache |
| Không artifact DOI/version | Khó tái lập | Pin repo commit + data hash |

### 3.3. Bài học evaluation

Lecu đã làm đúng một số điểm mà v2 phải bắt chước:

1. Real data thay vì fixture.
2. Baseline rõ (random/quantile/condition-view).
3. Risk–coverage/AURC + CI.
4. Mutation test.
5. Human-gated extraction.
6. Công bố kết quả âm.

v2 phải giữ các chuẩn này, nhưng bổ sung:

- OWL/SHACL profile;
- pack/module;
- evidence adequacy verdict;
- rule-level trace.

---

## 4. Ma trận “học / không copy / thay bằng”

| Nguồn | Học | Không copy | Thay bằng |
|---|---|---|---|
| BTO | process/calibration/hardware/environment | separator-as-battery, class-only CQ | ComponentSample, instance test |
| BattINFO | entity/quantity/chemistry-neutral | weak pack hasPart, no validation | Module/Pack/Stack + SHACL |
| Lecu | claim/measurement/instance, provenance, comparability, abstention | property graph, cell-only, no rule trace | RDF/OWL + 4 status + trace |
| QUDT/OM | unit/dimension | ad hoc unit strings | unit allowlist + conversion policy |
| PROV-O | source/activity/derivation | flat source string | EvidenceRecord + activity |
| SHACL | closed-world constraints | OWL as validator | shapes + rule engine |
| CIRPASS-2 | DPP attributes | full draft import | mapping assessment only |

---

## 5. Kết luận

v2 học BTO cách **mô tả quá trình**, BattINFO cách **mô tả đối tượng/đại lượng**, Lecu cách **đối chiếu claim–measurement và abstention**.

Nhưng v2 chỉ thành công nếu:

- pin được ontology;
- có CellInstance/Measurement/Source;
- có Module/Pack/BESS boundary;
- có real data và human labels;
- có coverage/abstention evaluation.

Không nên “học” bằng cách import tất cả hoặc copy property graph.
