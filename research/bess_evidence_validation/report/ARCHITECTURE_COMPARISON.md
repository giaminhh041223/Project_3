# Kiến trúc BEV-BESS và so sánh với BTO, BattINFO, Lecu

**Ngày:** 28/10/2026  
**Đối tượng so sánh:** bản MVP `BEV-BESS` hiện tại  
**Nguồn đọc toàn văn:**  
- BTO: `BTO_fulltext.txt` (Del Nostro et al., Computers in Industry 164:104203, 2025, DOI `10.1016/j.compind.2024.104203`).  
- BattINFO: `BattINFO_fulltext.txt` (Clark et al., Advanced Energy Materials 12(17):2102702, 2022, DOI `10.1002/aenm.202102702`; bài là snapshot 8/2021, không phải repo hiện tại).  
- Lecu: `lecu2026/paper.txt` và PDF local (Lecu, Hawizy & Groza, Batteries 12(8):314, 2026, DOI `10.3390/batteries12080314`).

> Quy ước: **[P]** là điều bài báo nêu; **[S]** là suy luận/đánh giá của người phân tích. Các con số của BEV-BESS lấy từ code/results ngày 28/10/2026.

---

## 1. Kiến trúc hiện tại của BEV-BESS

### 1.1. Định vị một câu

BEV-BESS hiện tại là một **application profile + deterministic rule engine + evaluation suite** cho **structured battery technical claim bundles**, không phải một ontology pin vạn năng và không phải hệ thống tính SoC/SoH.

Nó trả lời:

> Claim này có đúng đối tượng/cấp, đúng đại lượng/định nghĩa, đủ điều kiện so sánh và đủ bằng chứng cho kết luận đã nêu không?

### 1.2. Sơ đồ kiến trúc

```text
[Nguồn có kiểm soát]
 datasheet / test record / paper / dataset metadata
        │
        ▼
[Canonical bundle: JSON]
 assets.json
 claims.json
 evidence.json
 contexts.json
 policies.json
 comparison_groups.json
        │
        ▼
[Internal model]
 Asset, Claim, Evidence, Context, Policy, ComparisonGroup
        │
        ▼
[Deterministic rule engine]
 R01 CLAIM-FIELDS
 R02 UNIT-DEFINITION
 R03 ENTITY-SCOPE
 R04 EVIDENCE-ADEQUACY
 R05 COMPARABILITY
 R06 CONFLICT
        │
        ├── assessment algebra
        │     coverage / outcome / comparability
        │     → 4 status
        │
        ▼
[Output]
 assessments.json
 report.md
 coverage.json
        │
        ├── RDF/TTL export
        ├── SHACL structural shapes
        ├── RDF round-trip
        └── benchmark/ablation
```

### 1.3. Các lớp dữ liệu

| Lớp | Vai trò | Thành phần hiện tại |
|---|---|---|
| Asset | Đối tượng/cấp | cell, module, pack, stack, system, sample; `partOf` |
| Claim | Phát biểu kỹ thuật | subject, quantityKind, quantityDefinition, rawValue, rawUnitText, unitIri, assertionType, claimUse, context, evidence |
| Evidence | Nguồn/bằng chứng | SourceDocument, MeasurementRecord, QualifiedMeasurement, DerivationRecord |
| Context | Điều kiện so sánh | method, temperature, C-rate, SOC window, voltage window, humidity |
| Policy | Quy tắc so sánh | required axes, tolerance, value tolerance |
| ComparisonGroup | Cặp được phép so sánh | subject, quantity, definition, policy, claimIds |
| Assessment | Kết quả kiểm tra | rule, coverage, outcome/comparability, status, checks, evidence, missing |

### 1.4. Phân biệt ba khái niệm claim

BEV-BESS tách:

- `assertionType`: published / measured / derived.
- `quantityDefinition`: nominal / rated / usable / limit / test-reference.
- `claimUse`: descriptive / comparison / quality-qualified.

Điểm quan trọng: `claimUse` không phải “độ mạnh tự khai”. Nếu claim nằm trong comparison group, engine nâng mức sử dụng tối thiểu lên `comparison`; R04 dùng `effectiveUse`. Đây là bài học từ review: không cho phép hạ nhãn để pass evidence.

### 1.5. Evidence profile

R04 tính evidence profile từ chính evidence:

```text
none < documented < reported-test < qualified-test
                       derivation (nhánh riêng)
```

Yêu cầu:

- published → documented;
- measured → reported-test;
- derived → derivation;
- quality-qualified → qualified-test.

R04 **không bao giờ trả inconsistent** cho thiếu bằng chứng; thiếu/không đủ là `insufficient_evidence`.

### 1.6. Bốn trạng thái

- `consistent_with_checked_rules`
- `inconsistent`
- `insufficient_evidence`
- `not_comparable`

Ba trục hỗ trợ:

- `coverage`: evaluated / not_applicable / not_selected;
- `outcome`: pass / fail / unknown (claim/conflict checks);
- `comparability`: comparable / not_comparable / unknown (R05).

Không roll-up toàn bundle thành một nhãn duy nhất. Report có flags/counts/coverage.

### 1.7. Comparability

R05 chỉ so sánh trong `comparisonGroup` khai báo trước, không all-pairs, không transitive. Các trục bắt buộc theo policy:

- subject/level;
- quantityKind;
- quantityDefinition;
- method;
- temperature;
- C-rate;
- SOC window/voltage window;
- các trục khác nếu policy yêu cầu.

Quy tắc:

```text
unknown axis       → insufficient_evidence
mismatch axis      → not_comparable
all required match → comparable
```

R06 chỉ chạy khi R05 comparable; nếu không, không có conflict finding.

### 1.8. RDF/SHACL

- Profile local `urn:bev:`, 21-term crosswalk.
- Không import BTO/BattINFO/BDO closure.
- RDF export/import cho claim/evidence/context/policy/group/assessment.
- SHACL hiện chỉ là **structural shapes** (R01/R04-like), không thay rule engine.
- Có RDF-authored bundle `B-00-rdf` và test round-trip.

### 1.9. Evaluation hiện tại

- 8 bundle, 48 claim, 24 author-labeled finding.
- Test: 4 bundle, 28 claim, 20 finding; 6 negative claim.
- Baseline B0/B0′/B1/B2/B3; B0P-S6 claim-level structural control.
- Metrics: finding-level precision/recall/F1, missed finding rate, wrong inconsistent share, not-comparable accuracy, trace completeness.
- Không dùng p-value; không claim statistical superiority.

Kết quả hiện tại:

| Profile | Micro-F1 | Ghi chú |
|---|---:|---|
| B0 | 0.1818 | structural tối thiểu |
| B0′ | 0.3333 | R01-strict proxy |
| B1 | 0.7500 | entity-aware |
| B2 | 0.8571 | comparability-aware |
| B3 | 1.0000 | full 6 rule trên fixture |
| B0P-S6 | 0.5263 | structural sáu check, claim-level |

**B3 F1=1.0 không phải external validity**: test là controlled fixture, labels do một tác giả tạo, chưa có human second rater.

### 1.10. Những gì kiến trúc hiện tại không có

- Không có ingestion từ PDF/HTML.
- Không có time-series/BMS/charger.
- Không có SoC/SoH estimator.
- Không có pack/BESS measurement.
- Không có OWL reasoning; rule engine là Python.
- Không có uncertainty propagation, temporal revision.
- Không có external data.

---

## 2. Tóm tắt ba bài

### 2.1. BTO

**[P]** BTO là application ontology dưới EMMO/CHAMEO, mô hình hóa quá trình thử điện cell: calibration → sample preparation → measurement; hardware, fixture, environment, parameters, trace data. Có 11 CQ, 8 trong scope, 3 ngoài scope. Case study là separator high-voltage: 70×50 mm, dày 23 µm, 15 °C, 65% RH, Keysight B2985A, 1000 V, 0.01 fA. Ba truy vấn Stardog trả environment, sample dimensions, hardware spec. OOPS no pitfall; FOOPS 100%; một cá thể sample.

**[S]** BTO mạnh về **quá trình đo và metadata thiết bị/hiệu chuẩn**, nhưng:
- không có Cell/Module/Pack/BESS (CQ6 out of scope);
- separator được mô hình là `BatterySample ⊂ Battery`, có vấn đề category;
- không có Claim/Evidence/Assessment;
- không có comparability policy/benchmark;
- 3 query là retrieval, không phải validation;
- OOPS/FOOPS không phải logical consistency.

### 2.2. BattINFO

**[P]** BattINFO là domain ontology dưới EMMO, chemistry-neutral, mô tả cell và thành phần: BatteryPack/BatteryCell/ElectrochemicalCell/Electrode/Electrolyte/IonBridge, quantity class, interface/material. Snapshot 8/2021 có 271 term, 205 term tách sang nhánh electrochemistry. Bài nêu measurement theo EMMO, nhưng không có CQ, SHACL, benchmark hay dataset case study. Stable release chỉ là dự kiến.

**[S]** BattINFO mạnh về **ngữ nghĩa đối tượng/đại lượng**, nhưng:
- phạm vi cell và dưới cell; `BatteryPack hasPart some BatteryCell` rất yếu, không có module/BMS/BESS;
- không có TestMethod/Protocol/Claim/Evidence;
- không có validation hình thức/benchmark;
- không có provenance chuẩn, uncertainty, comparability.

### 2.3. Lecu 2026

**[P]** Lecu xây property graph (Neo4j) cho claim, measurement, independent test, source và discrepancy; tách `Claim`/`Measurement`, `Cell`/`CellInstance`; lưu source page/fragment; comparability theo điều kiện; coverage-gated abstention; LLM extraction có validator. Dữ liệu: 103 claim gold, 124 cell Severson, 77 HUST, 45 Attia, 30 SNL; 43 claim-vs-claim comparisons; 276 cell/4 study; khoảng 231 instance/10 source. Kết quả cycle-life: graph feature không cải thiện đáng kể (135 vs 141 RMSE); coverage tương quan với error, giữ 60% giảm RMSE khoảng 40%; zero-shot HUST từ chối 77/77; LLM validator F1 0.78, held-out recall giảm.

**[S]** Lecu mạnh nhất trong ba bài về **real data + comparability + abstention + evaluation**, nhưng:
- cell-only, không pack/BESS;
- property graph, không OWL/SHACL/IRI/version;
- evidence adequacy không tách thành verdict riêng;
- rule trace không lưu rule ID/version/field-level;
- benchmark không phải benchmark mới cho dossier validation;
- LLM extraction chưa end-to-end vào graph production.

---

## 3. Ma trận so sánh 12 chiều

| Chiều | BTO | BattINFO | Lecu 2026 | BEV-BESS hiện tại |
|---|---|---|---|---|
| Domain chính | Test điện cell/QC, separator HV | Pin/điện hóa cell và thành phần | Commercial 18650 claim vs measurement | Structured battery claim/evidence validation |
| Vai trò | Application ontology cho test | Domain ontology cho đối tượng/đại lượng | Property-graph reconciliation system | Application profile + rule engine + evaluation suite |
| Formalism | OWL/EMMO/CHAMEO; Stardog SL | OWL/EMMO; TBox | Neo4j property graph; Python | JSON-first + Python rules; TTL/SHACL export |
| Cấp đối tượng | Sample/separator; không cell/module/pack | Cell và dưới cell; pack rất yếu | Cell/CellInstance; không pack | cell/module/pack/stack/sample trong profile |
| Test process | Rất mạnh: calibration→prep→measurement | Chỉ vocabulary measurement | Điều kiện cycling/claim | Evidence profile theo test/document |
| Quantity/unit | I/V/t, env, hardware spec | 11 quantity class, IUPAC/SI | Ah/cycle/C-rate/°C/%DOD, ad hoc | QUDT allowlist; 21-term crosswalk |
| Provenance | Calibration process; TraceData | Measurement process; không PROV | Source page/fragment; `unspecified` | source locator/hash/profile; PROV-style derivation |
| Evidence adequacy | Không có claim/evidence | Không có claim/evidence | Có comparability nhưng không verdict evidence đủ/thiếu riêng | **R04 explicit**, 4 profile, claimUse |
| Comparability | Hạn chế; không policy | Không có | **Mạnh**, điều kiện + tolerance + abstention | **R05 explicit**, unknown→insufficient, mismatch→not_comparable |
| Validation/reasoning | OOPS/FOOPS + 3 query | Định nghĩa chuyên gia; không test | Validator LLM + rule + mutation + risk–coverage | 6 rule + 29 test + benchmark; không OWL reasoner |
| Status/abstention | Không có | Không có | Coverage-gated abstention | **4 status**, coverage/outcome/comparability |
| Data/benchmark | 1 case, 3 query | Không case/benchmark | 103 claim/124 cell/4 study | 8 bundle/48 claim/24 label/20 test finding (fixture) |
| Điểm mạnh nhất | Test process/hardware/calibration | Entity/quantity semantics | Real data, comparability, abstention | Evidence adequacy + rule trace + 4 status |
| Điểm yếu nhất | Không pack/BESS, không validation | Không test/validation | Cell-only, không ontology formal | Fixture-only, không external, không pack/BESS measurement |

---

## 4. So sánh chi tiết

### 4.1. BEV-BESS so với BTO

**Cùng hướng:** BTO cung cấp process/measurement, hardware, calibration, environment; BEV-BESS dùng các khái niệm này làm nền cho evidence/context.

**BEV-BESS hơn BTO ở:**

- có Claim/Evidence/Assessment;
- phân biệt published/measured/derived;
- kiểm tra entity level;
- kiểm tra evidence adequacy;
- comparability policy;
- bốn status và rule trace;
- benchmark/fixture có negative case.

**BTO hơn BEV-BESS ở:**

- mô hình quá trình test chi tiết hơn;
- calibration/hardware/environment sâu hơn;
- CQ register và OOPS/FOOPS;
- nền OWL/EMMO/CHAMEO chính thức hơn.

**Kết luận:** BEV-BESS nên **kế thừa BTO cho process/evidence**, nhưng không nên thay BTO bằng profile local. Cần import/pin một subset BTO nếu muốn gọi là “BTO-based”.

### 4.2. BEV-BESS so với BattINFO

**Cùng hướng:** BattINFO cung cấp cell/module/pack, electrode/electrolyte, quantity kind; BEV-BESS dùng Asset/quantityKind/Claim.

**BEV-BESS hơn BattINFO ở:**

- claim/evidence validation;
- test context;
- evidence profile;
- comparability;
- finding/trace;
- benchmark.

**BattINFO hơn BEV-BESS ở:**

- định nghĩa đối tượng/đại lượng sâu;
- chemistry-neutral;
- interface/material;
- IUPAC/IEC definitions;
- hệ EMMO chính thức.

**Kết luận:** BEV-BESS hiện chỉ là **local crosswalk**, chưa phải application profile “dựa trên BattINFO” theo nghĩa import/axiom. Muốn mạnh hơn, phải pin BDO/BattINFO terms và ánh xạ quantity kind chính thức.

### 4.3. BEV-BESS so với Lecu

Đây là so sánh quan trọng nhất.

**Giống nhau:**

- tách claim và measurement;
- provenance theo nguồn;
- comparability theo điều kiện;
- không coi khác điều kiện là mâu thuẫn;
- quan tâm đến việc “không đủ căn cứ”.

**Lecu hơn BEV-BESS ở:**

- dữ liệu thực: 103 claim, 124 cell Severson, HUST/Attia/SNL;
- coverage-gated abstention có đánh giá risk–coverage;
- LLM extraction có validator;
- kết quả thực nghiệm và phân tích lỗi;
- cycle-life prediction.

**BEV-BESS hơn Lecu ở:**

- rule-level evidence adequacy (R04);
- bốn status tách bạch;
- explicit `not_comparable` / `insufficient_evidence`;
- application profile/RDF/SHACL export;
- benchmark fixture có negative case và ablation;
- rule trace (rule/policy/evidence/missing).

**Lecu không làm:**

- OWL/SHACL/ontology formal;
- pack/module/BESS;
- evidence adequacy verdict;
- rule-level trace;
- benchmark mới cho dossier validation.

**Kết luận:** BEV-BESS **không cạnh tranh trực tiếp** với Lecu về real data/abstention; nó bổ sung lớp **ontology profile + evidence adequacy + rule trace** mà Lecu chưa có. Nhưng BEV-BESS hiện yếu hơn rất nhiều về dữ liệu và external validity.

---

## 5. Vị trí của BEV-BESS

### Điều có thể claim

- Ứng dụng được **application profile + rule engine** cho claim/evidence bundle.
- Có thể **phân biệt** lỗi entity/context/evidence và conflict.
- Có **rule-level trace** và bốn status.
- Có **fixture benchmark + ablation + reproducibility**.
- Có thể làm nền cho một hệ kiểm chứng hồ sơ pin.

### Điều không thể claim

- Không phải ontology BESS hoàn chỉnh.
- Không phải hệ thống tính SoC/SoH.
- Không phải external validation.
- Không thay thế Lecu về real cell data/abstention.
- Không thay thế BTO về test process/calibration.
- Không thay thế BattINFO về domain semantics.
- Không chứng nhận an toàn/hiệu năng.

---

## 6. Nên kế thừa gì cho phiên bản tiếp theo

### Từ BTO

1. Process pattern calibration → preparation → measurement.
2. Hardware/calibration/environment metadata.
3. CQ discipline và CQ out-of-scope.
4. Pin commit/import closure.

### Từ BattINFO

1. Cell/module/pack hierarchy chính thức.
2. Quantity class và unit semantics.
3. Positive/negative electrode, electrolyte, ion bridge.
4. Chemistry-neutral vocabulary.

### Từ Lecu

1. `Claim`/`Measurement`/`CellInstance` separation.
2. Source page/fragment per value.
3. Comparability rules và `unspecified`.
4. Risk–coverage/abstention metrics.
5. LLM validator pattern.
6. Real data/evaluation discipline.

### Đề xuất kiến trúc tiếp theo

```text
BTO/BattINFO/BDO subset (pinned)
        +
Claim/Evidence/Context/Assessment profile
        +
R07 provenance
R08 context completeness
        +
time-series/BMS/charger module (nếu SoC/SoH)
        +
state estimator (EKF/ML/ECM)
        +
external benchmark (Lecu/CIRPASS/real pack)
```

---

## 7. Kết luận

**BTO** mạnh về quá trình thử và metadata thiết bị, nhưng không có claim/evidence validation.

**BattINFO** mạnh về đối tượng/đại lượng cell, nhưng không có test process/validation.

**Lecu** mạnh về real data, comparability và abstention, nhưng cell-only, property graph và không có ontology formal/evidence verdict.

**BEV-BESS** hiện tại là một **lớp kiểm chứng claim/evidence nhỏ, JSON-first, có rule trace và fixture benchmark**. Nó bổ sung đúng khoảng trống evidence adequacy/rule trace/not-comparable; nhưng chưa có dữ liệu thực, chưa external validation, chưa import BTO/BattINFO, và chưa thể dùng cho SoC/SoH fast-charge.

Định vị đúng:

> **BEV-BESS = evidence-aware validation layer cho structured battery claims; không phải BTO/BattINFO/Lecu thay thế, mà là lớp kiểm chứng bổ sung cần được nối với dữ liệu thực và ontology nền đã pin.**
