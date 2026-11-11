# 00 — Master Plan v1.0

**Tên làm việc:** Kiểm chứng bằng chứng cho phát biểu kỹ thuật pin có cấu trúc — hồ sơ ứng dụng BTO–BattINFO và bộ đánh giá tái sử dụng  
**Tên tiếng Anh:** *Evidence-Aware Validation of Structured Battery Technical Claims: A BTO–BattINFO Application Profile and Evaluation Suite*  
**Mã nhánh:** `BEV-BESS`  
**Phiên bản:** 1.0 — sau 2 critic và 2 Q1-style reviewer  
**Ngày chốt:** 28/10/2026  
**Mốc Project 3:** 31/12/2026  
**Định vị:** resource + empirical study; **không** phải method paper tuyên bố thuật toán mới

---

## 1. Tóm tắt điều hành

Hồ sơ kỹ thuật pin chứa các phát biểu đến từ datasheet, báo cáo thử, dataset, tài liệu vận hành và tính toán nội bộ. Đưa chúng vào cùng một knowledge graph không làm chúng nhất quán. Một giá trị có thể:

- thuộc cell nhưng bị dùng như thể là của pack/BESS;
- là công bố nhà sản xuất nhưng bị đọc như kết quả đo;
- được đo ở nhiệt độ, C-rate hoặc SOC khác giá trị đối chứng;
- thiếu nguồn, phương pháp, hiệu chuẩn hoặc điều kiện;
- khác nhau hợp lệ vì khác định nghĩa tham số, không phải vì sai.

Đề tài xây dựng một **application profile bằng chứng** trên BTO + BattINFO/domain-battery, một **rule engine tất định** và một **bộ đánh giá tái sử dụng** cho các **structured claim bundle** (nhóm phát biểu kỹ thuật đã được mã hóa có kiểm soát). Đầu ra trả lời:

> Phát biểu này có đúng đối tượng, đúng đại lượng/định nghĩa, đủ điều kiện so sánh và đủ bằng chứng cho kết luận đã nêu không?

Kết quả là finding/assessment theo rule, có bốn trạng thái người dùng:

- `consistent_with_checked_rules`;
- `inconsistent`;
- `insufficient_evidence`;
- `not_comparable`.

Mỗi kết quả chỉ ra rule, input, evidence, context, phần thiếu và coverage.

### 1.1. Tuyên bố trung thực về phạm vi

Đề tài **không** kiểm tra dossier nguồn từ PDF/HTML. Nó kiểm tra **claim bundle có cấu trúc** do con người mã hóa, với provenance tới nguồn. Một **source-to-claim audit** nhỏ được thực hiện để đo mức traceability, nhưng không thay thế ingestion/annotation study.

Nếu sau này thêm ingestion/LLM extraction, đó là nghiên cứu riêng, không dùng để nâng claim của bản này.

### 1.2. Đóng góp dự kiến

1. **Application profile** cho claim/evidence/context trên nền BTO + BDO/BattINFO, có entity level, parameter definition, evidence profile và provenance.
2. **Finding algebra** phân biệt claim check, comparability assessment, conflict check và coverage gap; bốn status là kết quả chiếu, không phải nhãn dossier.
3. **Bộ quy tắc MVP 6 rule** (mở rộng 8) với domain explanation và JSON schema.
4. **Evaluation suite** 8–16 bundle, 20–42 finding, có negative/insufficient/non-comparable case, blind labels, B0′ same-rule-count và external-check attempt.
5. **Đánh giá thực nghiệm nhỏ** giữa structural-only, entity-aware, comparability-aware và evidence-aware; báo cáo descriptive, không suy rộng.

### 1.3. Không phải đóng góp

- Không phát minh SHACL/reasoner/proof engine.
- Không xây ontology BESS vạn năng.
- Không chứng nhận an toàn/hiệu năng/tuân thủ.
- Không SoH/RUL, EMS/MPC, digital twin.
- Không tự động trích xuất PDF hoặc LLM extraction.
- Không dùng LLM làm labels/oracle.
- Không tuyên bố “first” hay “benchmark chuẩn cộng đồng”.

---

## 2. Định vị sau khảo sát

### 2.1. Công trình gần nhất

| Công trình | Đã làm | Giới hạn | Vị trí của đề tài |
|---|---|---|---|
| **Lecu, Hawizy & Groza 2026**, Batteries 12(8):314, DOI `10.3390/batteries12080314` | Provenance-aware KG; claim/measurement/test; discrepancy có comparability; coverage-gated abstention; 103 claim; 124 cell | Cell-only; không profile pack/module; không rule-level structured claim bundle; benchmark gắn một họ cell | **Đối thủ trực tiếp**. Không claim first; tập trung profile nhiều cấp + rule trace + evaluation suite nhỏ; external check nếu code/data dùng được |
| **CIRPASS-2 battery-shapes v0.2.0 DRAFT** | SHACL cho battery passport; 86/100 attribute; structural; Apache 2.0 | Presence/datatype/cardinality; không evidence/comparability; draft/for exploration | Baseline cấu trúc tham chiếu, không phải đối thủ method |
| **Fierro 2026**, arXiv:2608.15948 | Evidence-carrying validation; satisfaction trace/failure witness; supporting triples | Generic KG; không battery domain | Tham chiếu trace; đề tài chỉ làm domain explanation, không claim proof |
| **BTO 2025**, Computers in Industry 164:104203 | Method/sample/hardware/calibration/environment/trace; 11 CQ | Không dossier validator; 1 use case | Nền method/evidence và CQ gốc |
| **BattINFO/BDO** | Object/quantity/hierarchy; BattINFO là implementation layer | Không validation layer | Vocabulary/entity/quantity nền |
| **BPO 2026**, JWS 89:100877 | Production traceability, material flows, passport alignment | Không claim-vs-evidence | Tham chiếu lifecycle; ngoài core |
| **Battery Data Commons 2026**, Joule | Metadata registry; dataset discovery/comparability | Dataset-level, không claim-level | Tham chiếu related work |
| **DP-AWB 2026**, Open Research Europe | SHACL assessment/coverage cho passport model | Structural/model coverage | Tham chiếu coverage baseline |
| **Mutation-based KG testing 2026**, EMSE | Mutation testing cho KG | Không battery/evidence | Tham chiếu phương pháp test; hold-out operator |
| **xpSHACL 2025** (preprint) | Explanation cho SHACL | Generic, không domain | Tham chiếu trace; không so trực tiếp nếu chưa đọc full |

### 2.2. Gap có thể bảo vệ

> Các công trình đã chứng minh provenance-aware claim reconciliation, SHACL conformance và evidence-carrying validation. Chưa có một **application profile mở cho structured battery claim bundles nhiều cấp**, kết hợp **entity-level evidence adequacy**, **comparability có điều kiện**, **rule-level domain explanation** và một **evaluation suite nhỏ có negative/insufficient/non-comparable case** để so sánh structural-only với evidence-aware.

Đây là gap hẹp, có thể bị phản biện tiếp. Nếu tìm thấy công trình trùng, cập nhật trước khi công bố.

### 2.3. Loại công bố phù hợp

- **Resource/applied paper** trước: profile + suite + empirical comparison.
- **Method paper** chỉ sau khi có external validation và lớn hơn 30–42 finding.
- Không hứa Q1; mục tiêu là nghiên cứu trung thực, tái lập, có thể mở rộng.

---

## 3. RQ

### RQ1 — Biểu diễn và provenance

Application profile BTO–BattINFO có biểu diễn được claim/evidence/context cho ít nhất cell, module/stack và pack, giữ được entity level, assertion type, quantity definition, evidence profile và source locator không?

**Đo:** CQ coverage, mapping coverage/precision, term reuse có denominator, round-trip fidelity, source-locator audit.

### RQ2 — So sánh và bằng chứng

Evidence-aware validation có giảm false `consistent` trên case thiếu bằng chứng và false `inconsistent` trên case không so sánh được so với structural-only/entity-aware baseline không?

**Đo:** finding-level F1 theo rule; false consistency; false inconsistency; missed conflict; not-comparable accuracy.

### RQ3 — Đóng góp thành phần

Comparability và evidence-adequacy đóng góp bao nhiêu vào kết quả, và có tương tác tiêu cực nào không?

**Đo:** ablation/factorial nhỏ; descriptive; không tuyên bố significance nếu mẫu nhỏ.

### RQ4 — Trace usability (ngoài MVP, post-project)

Domain explanation có giúp người đọc xác định đúng status/hành động tốt hơn status-only không?

**Trạng thái:** optional sau 31/12; không nằm trong MVP.

### Giả thuyết

H1–H3 là **kỳ vọng định hướng**, không phải kiểm định thống kê:

- **H1:** evidence-aware giảm false consistent trên case thiếu evidence.
- **H2:** comparability-aware giảm false inconsistent trên case khác điều kiện.
- **H3:** full profile phát hiện entity-level errors tốt hơn structural-only.

Với 20–30 finding, chỉ báo count, tỷ lệ và CI mô tả; không dùng p-value để tuyên bố thắng.

---

## 4. Phạm vi staged

### 4.1. MVP bắt buộc (31/12/2026)

| Thành phần | MVP |
|---|---|
| Rule | 6: R01 fields, R02 unit/definition, R03 entity, R04 evidence/provenance, R05 comparability, R06 conflict |
| Bundle | 8 (4 dev + 4 test) |
| Claim | 30 |
| Expected finding | 20 |
| Negative claim | 12–16 |
| Nguồn | BYD, Oxford, de la Vega (nếu đọc được), Pylontech/BTO tùy licence |
| Profile | TTL + JSON Schema + 1 RDF-authored bundle |
| Evaluation | B0, B0′, B1, B2, B3; descriptive |
| External | Feasibility check Lecu/CIRPASS; chạy nếu map được |
| Report | Có limitations, licence, clean replay |

### 4.2. Mục tiêu mở rộng (nếu đủ giờ, trước 31/12)

- 8 rule: tách R07 provenance, R08 context.
- 12 bundle: 6 dev + 6 test.
- 30 finding.
- 48–72 claim.
- B-CIRPASS attribute-level nếu mapping khả thi.
- Lecu subset 10–20 claim nếu code/licence dùng được.

### 4.3. Ngoài 31/12/2026

- 16+ bundle, 8 rule, external Lecu 103 claim nếu khả thi.
- Ingestion/annotation study.
- Pack/module/BESS mở rộng.
- Battery passport/EMS data.
- Q1 resource paper, sau đó method paper.

### 4.4. Ngoài phạm vi

- Đo BESS tĩnh/log BMS.
- Suy diễn cell→pack.
- SoH/RUL, digital twin, EMS/MPC.
- Chứng nhận an toàn/pháp lý.
- Full passport.
- LLM extraction/oracle.
- Hợp nhất EMMO/BPO/CIRPASS vào core.

---

## 5. Kiến trúc và ngữ nghĩa

### 5.1. Kiến trúc

```text
Source facts + locator
   │  (manual structured encoding)
   ▼
Canonical claim bundle YAML/JSON
   │
   ├── JSON Schema
   ├── assets/partOf
   ▼
Internal model
   │
   ├── one Python rule engine (6 MVP / 8 target)
   ├── finding/assessment algebra
   └── domain explanation
   ▼
assessments.json + report.md + coverage.json
   │
   ├── RDF/TTL export + 1 RDF-authored bundle
   ├── SHACL export (structural)
   └── CIRPASS mapping assessment
```

### 5.2. Ba chiều

- `coverage`: evaluated / not_applicable / not_selected.
- `outcome`: pass / fail / unknown (claim/conflict checks).
- `comparability`: comparable / not_comparable / unknown (comparability assessment).
- `status`: bốn nhãn, chỉ trên assessment/finding theo bảng chiếu.

### 5.3. Loại assessment

| Loại | Rule | Status khả dụng |
|---|---|---|
| Claim check | R01–R04 | consistent / inconsistent / insufficient |
| Comparability assessment | R05 | consistent (comparable) / not_comparable / insufficient |
| Conflict check | R06 | consistent / inconsistent / insufficient |
| Coverage gap | bất kỳ | không có status; ghi coverage |

Không roll-up toàn bundle thành một nhãn. Report có flags/counts/coverage.

### 5.4. Adequacy không tự khai

- `assertionType`: published/measured/derived.
- `quantityDefinition`: nominal/rated/usable/limit/test-reference.
- `claimUse`: descriptive/comparison/quality-qualified.
- `evidenceProfile`: computed từ evidence: none/documented/reported-test/qualified-test/derivation.
- R04 so `evidenceProfile` với yêu cầu của `claimUse`; nếu claim tham gia comparison group, use tối thiểu là comparison (không được tự hạ xuống descriptive).

---

## 6. Dữ liệu

| Nguồn | Cấp | Loại | Dùng cho | Licence |
|---|---|---|---|---|
| BYD HVS 5.1 datasheet | stack 2 module | published | R01–R04, entity | facts/locator; no redistribution |
| Oxford V1 ExampleDC | cell | reported measurement | R01–R04, context | ODbL/DbCL; attribution |
| de la Vega 2025 pack | EV pack | reported measurement | R03–R06 nếu derive được | CC BY 4.0 |
| Pylontech US5000 | module | published candidate | nominal vs usable | facts only; datasheet gốc cần verify |
| BTO pilot | separator | method evidence | provenance/process | CC BY 4.0 |
| CIRPASS-2 shapes | DPP | structural | mapping assessment | Apache 2.0 |
| Lecu 2026 | cell | external | external check nếu code/licence | CC BY 4.0 (code cần verify) |

Không dùng de la Vega làm BESS tĩnh. Không dùng BTO separator làm hiệu năng pin.

---

## 7. Đánh giá

### 7.1. Baseline MVP

- **B0:** structural-only tối thiểu.
- **B0′:** 6 structural check, cùng số rule/coverage với MVP, không semantics.
- **B1:** B0′ + entity.
- **B2:** B1 + comparability.
- **B3:** B2 + evidence adequacy + conflict + explanation.
- **B-CIRPASS:** chỉ nếu mapping; nếu không, mapping assessment.
- **B-LECU:** conceptual; external subset nếu dùng được.

### 7.2. Metric

Primary:

- Finding-level F1 theo rule (strict).
- False consistency rate.
- False inconsistency rate.
- Missed conflict count.
- Not-comparable accuracy.

Secondary:

- Coverage.
- Trace completeness.
- Mapping precision.
- Round-trip fidelity.
- Runtime.
- Source-locator audit.

Không dùng status-level macro-F1; không p-hacking; không tuyên bố significance với n nhỏ.

---

## 8. Sản phẩm

| ID | Sản phẩm | Tiêu chí |
|---|---|---|
| D1 | Protocol/CQ/rule register | 6 MVP rule; 8 target |
| D2 | Profile + JSON schema + 1 RDF-authored bundle | Round-trip |
| D3 | Rule engine + CLI | 6 rule MVP; 8 target |
| D4 | Evaluation suite | 8 bundle/30 claim/20 finding MVP |
| D5 | Results | Baseline/ablation/descriptive CI |
| D6 | Reproducibility package | Clean run, licence |
| D7 | Báo cáo | 31/12 |
| D8 | Backlog/post-project | Q1 resource paper |

---

## 9. Timeline

| Gate | Ngày | Kết quả |
|---|---|---|
| G0 | 31/10 | Plan v1.0, 4 review, response |
| G1 | 07/11 | CQ/rule/source-claim-rule matrix |
| G2 | 21/11 | Profile + engine alpha 6 rule |
| G3a | 24/11 | Pilot 4 dev bundle/labels |
| G3 | 01/12 | Freeze 4 test bundle/20 finding |
| G4 | 08/12 | E1/E2/code freeze |
| G5 | 15/12 | Analysis |
| G6 | 23/12 | Report/package/clean replay |
| G7 | 31/12 | Final |

MVP 128h; target +25–30h nếu có 17–18h/tuần. Nếu chỉ 10–12h/tuần: 6 bundle/6 rule/16 finding.

---

## 10. Go / no-go

### Go MVP nếu

- 8 bundle/30 claim/20 finding adjudicate.
- 6 rule có positive/negative/unknown.
- 1 RDF-authored bundle, round-trip.
- External feasibility check có kết quả.
- Clean replay.
- Không có blocker licence.

### Descope nếu

- de la Vega không dùng được: 6 bundle; R05/R06 chủ yếu synthetic; ghi rõ.
- Pylontech không verify: bỏ module, chỉ BYD/Oxford.
- <8 bundle: case study 6 bundle/16 finding, exploratory.
- B3 ≤ B0′: báo cáo trung thực.
- Không có reviewer thứ hai: single-rater labels.

### No-go nếu

- Labels sinh từ validator.
- Không xác minh licence/hash.
- Không tái lập.
- Phải sửa test để đạt kết quả.

---

## 11. Rủi ro

| Rủi ro | Giảm thiểu |
|---|---|
| Lecu/CIRPASS overlap | Resource positioning; external check; no first claim |
| Annotation ≠ dossier | Rename structured claim bundle; source-locator audit; no ingestion claim |
| 128h vẫn tight | MVP 6 rule/8 bundle; target optional |
| Data pack yếu | de la Vega; nếu fail, 6 bundle/synthetic |
| Ontology decorative | RDF-authored bundle; round-trip; mapping precision |
| Labels circular | Blind labels; review; IAA if ≥10; single-rater disclosure |
| Licence | `LICENSES.md`; locator-only; ODbL separation |
| Git/storage | Local Git proposal; snapshot/manifest |
| Overclaim | Title/abstract; limitations |

---

## 12. Quan hệ Project 3

- Không sửa baseline BTO.
- Kế hoạch này thay phần mở rộng BESS trong scope 07/10 khi xung đột.
- Không ghi “advisor đã duyệt” nếu chưa có.
- Báo cáo tuần giữ lịch hiện có.

---

## 13. Tài liệu nền

1. Del Nostro et al. (2025). BTO. *Computers in Industry* 164:104203. https://doi.org/10.1016/j.compind.2024.104203
2. Clark et al. (2022). BattINFO. *Advanced Energy Materials* 12(17):2102702. https://doi.org/10.1002/aenm.202102702
3. Lecu, Hawizy & Groza (2026). *Batteries* 12(8):314. https://doi.org/10.3390/batteries12080314
4. Fierro (2026). arXiv:2608.15948. https://arxiv.org/abs/2608.15948
5. Soufi et al. (2026). BPO. *J. Web Semantics* 89:100877. https://doi.org/10.1016/j.websem.2026.100877
6. CIRPASS-2. `ontologies-battery`, battery-shapes v0.2.0 DRAFT. https://github.com/CIRPASS-2/ontologies-battery
7. Boero & Las Heras Hernández (2026). DP-AWB. *Open Research Europe* 6:234. https://doi.org/10.12688/openreseurope.24195.2
8. de la Vega Hernández et al. (2025). Pack cycling dataset. https://doi.org/10.34810/data2395
9. Plainpan et al. (2025). BattINFO Converter. *Batteries & Supercaps* 8. https://doi.org/10.1002/batt.202500151
10. Clark et al. (2025). Semantic Resources. *ChemSusChem* 18. https://doi.org/10.1002/cssc.202500458
11. Hassini et al. (2026). Battery Data Commons. *Joule*. https://doi.org/10.1016/j.joule.2026.102712
12. Wintercorn et al. (2026). From Specification to Compliance. *Procedia CS* 277:2848–2858. https://doi.org/10.1016/j.procs.2026.02.321
13. John et al. (2026). Mutation-based testing of KGs. *EMSE* 31. https://doi.org/10.1007/s10664-026-10810-w
14. W3C SHACL. https://www.w3.org/TR/shacl/
15. QUDT. https://qudt.org/

---

## 14. Quyết định mở

1. Có chạy được Lecu subset không? Kiểm ở G1.
2. de la Vega có derive được capacity/charge không? Kiểm ở G1.
3. Pylontech có datasheet gốc/hash không? Nếu không, bỏ.
4. CIRPASS mapping có khả thi? Nếu không, chỉ mapping assessment.
5. Có reviewer thứ hai cho labels không? Nếu không, single-rater.
6. Có local Git không? Đề xuất, chưa tự làm.
7. Có đủ giờ cho target 8 rule/12 bundle không? Chỉ sau G3a.
