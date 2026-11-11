# 01 — Phạm vi và thiết kế nghiên cứu v1.0

**Trạng thái:** Chốt sau 4 review  
**Đối tượng:** structured battery claim bundle, không phải dossier nguồn  
**Mục đích:** chốt RQ, construct, mẫu, baseline và cách đánh giá cho MVP 31/12/2026.

---

## 1. Vấn đề

### 1.1. Phát biểu

Một claim bundle có thể đúng cú pháp nhưng vẫn sai về:

- đối tượng/cấp (cell, module, stack, pack);
- loại bằng chứng (published, measured, derived);
- định nghĩa đại lượng (nominal, rated, usable, measured);
- điều kiện so sánh (nhiệt độ, C-rate, SOC, method);
- provenance (source, locator, revision);
- mức đủ bằng chứng (evidence profile).

### 1.2. Câu hỏi trung tâm

> Làm thế nào để kiểm tra một structured battery claim bundle dựa trên bằng chứng, điều kiện so sánh và cấp đối tượng, với finding/assessment có thể giải thích và tái lập?

### 1.3. Giới hạn đối tượng

Đề tài **không** đánh giá ingestion từ PDF/HTML. Claim bundle do con người mã hóa, có source locator. Một **source-locator audit** nhỏ kiểm tra traceability, nhưng không phải annotation/extraction study.

Nếu dùng LLM/OCR để tạo bundle, đó là nghiên cứu riêng.

---

## 2. Mục tiêu

1. **O1:** Đặc tả 6 CQ và ánh xạ sang rule/assessment.
2. **O2:** Xây profile tối thiểu BTO + BDO/BattINFO + QUDT/PROV.
3. **O3:** Định nghĩa assessment algebra: coverage, outcome, comparability, bốn status.
4. **O4:** Cài 6 rule MVP, mở rộng 8 nếu đủ giờ.
5. **O5:** Xây evaluation suite 8 bundle/30 claim/20 finding MVP.
6. **O6:** So sánh B0/B0′/B1/B2/B3, descriptive.
7. **O7:** Đóng gói tái lập, licence, báo cáo giới hạn.

---

## 3. CQ

### ECQ1 — Đối tượng/cấp

Claim thuộc subject nào, cấp nào, quan hệ part-of ra sao?

**Output:** subject, level, part-of, source, unknown.
**Rule:** R03; assets cross-check.

### ECQ2 — Loại claim/provenance

Giá trị là published/measured/derived; từ nguồn/phương pháp/điều kiện nào?

**Output:** assertion type, evidence ID, locator, method, context, evidence profile.
**Rule:** R04 (MVP gộp provenance/adequacy); R07 target.

### ECQ3 — So sánh

Hai claim có đủ điều kiện so sánh?

**Output:** comparable/not_comparable/unknown; mismatch; policy.
**Rule:** R05.

### ECQ4 — Lỗi cấu trúc/ngữ nghĩa

Thiếu field, sai kiểu, sai đơn vị/định nghĩa, sai entity?

**Output:** finding theo rule, path, expected/actual.
**Rule:** R01, R02, R03.

### ECQ5 — Bằng chứng/conflict

Claim có đủ evidence; nếu đủ và comparable, có conflict?

**Output:** insufficient/inconsistent/consistent; evidence.
**Rule:** R04, R05, R06.

### ECQ6 — Hành động bổ sung (optional)

Cần bổ sung gì để kiểm tra tiếp?

**Output:** missing fields/evidence; safe transform.
**Rule:** R04; R08 target.

---

## 4. Rule staged

### 4.1. MVP 6 rule

| ID | Tên | Chức năng | Status |
|---|---|---|---|
| R01 | `CLAIM-FIELDS` | Required fields, identity, datatype | missing → insufficient; invalid → inconsistent |
| R02 | `UNIT-DEFINITION` | Quantity/unit dimension; quantity definition | invalid → inconsistent; unknown → insufficient |
| R03 | `ENTITY-SCOPE` | Subject/level/partOf, cross-level | explicit mismatch → inconsistent; unknown → insufficient |
| R04 | `EVIDENCE-ADEQUACY` | Source/locator + evidence profile vs claim use | thiếu → insufficient; đủ → consistent |
| R05 | `COMPARABILITY` | Context + policy | comparable/not_comparable/unknown |
| R06 | `CONFLICT` | Conflict in comparable context | inconsistent/consistent/insufficient |

### 4.2. Target 8 rule

- R07 `PROVENANCE` tách khỏi R04 (source/revision/locator).
- R08 `CONTEXT` tách khỏi R05 (context completeness).

Không triển khai target trước khi MVP chạy.

---

## 5. Assessment algebra

### 5.1. Coverage

`evaluated`, `not_applicable`, `not_selected`.

Coverage không phải status.

### 5.2. Outcome

`pass`, `fail`, `unknown` cho claim check/conflict check.

### 5.3. Comparability

`comparable`, `not_comparable`, `unknown` cho R05.

### 5.4. Status

- `consistent_with_checked_rules`: check pass hoặc comparable.
- `inconsistent`: claim/conflict fail.
- `insufficient_evidence`: unknown.
- `not_comparable`: R05 mismatch.

`not_applicable/not_selected` không có status; ghi coverage gap.

### 5.5. Không roll-up

Không có `bundleStatus`. Report có flags/counts/coverage.

---

## 6. Construct và metric

| CQ | Construct | Metric |
|---|---|---|
| ECQ1 | Entity scope | Entity accuracy; cross-level count |
| ECQ2 | Provenance/profile | Evidence completeness; type accuracy |
| ECQ3 | Comparability | Not-comparable accuracy; false inconsistency |
| ECQ4 | Structural validity | Finding F1 |
| ECQ5 | Evidence/conflict | False consistency; missed conflict |
| ECQ6 | Actionability | Optional; không nằm MVP |

### 6.1. RQ1 metric

- CQ coverage (6 CQ).
- Mapping coverage: mapped fields / required fields.
- Mapping precision: reviewed mappings đúng / tổng mapping.
- Term reuse: reused terms / total terms (có denominator).
- Source-locator audit: claims có locator đúng / audited claims.
- RDF round-trip: input + finding fields preserved.

### 6.2. RQ2/RQ3 metric

- Finding-level F1 theo rule (strict).
- False consistency rate.
- False inconsistency rate.
- Missed conflict count.
- Not-comparable accuracy.
- Trace completeness.
- Descriptive CI; không p-value.

---

## 7. Baseline

| ID | Baseline | Thành phần |
|---|---|---|
| B0 | Structural-only tối thiểu | Required fields, datatype, unit syntax |
| B0′ | 6 structural check | Cùng số check/coverage với MVP, không semantics |
| B1 | Entity-aware | B0′ + R02 + R03 |
| B2 | Comparability-aware | B1 + R05 |
| B3 | Evidence-aware MVP | B2 + R04 + R06 + explanation |
| B-CIRPASS | External structural | Chỉ nếu mapping; nếu không mapping assessment |
| B-LECU | External/conceptual | Subset nếu code/data/licence |

B0′ phải được liệt kê check cụ thể trong `protocol/baseline_checks.csv` trước test.

---

## 8. Mẫu

### 8.1. Quy mô

| Mức | Bundle | Claim | Finding | Split |
|---|---:|---:|---:|---|
| MVP | 8 | 30 | 20 | 4 dev + 4 test |
| Target | 12 | 48 | 30 | 6 dev + 6 test |
| Preferred | 16 | 72 | 42 | 6 dev + 10 test |

### 8.2. Phân tầng MVP 20 finding

| Nhóm | Số |
|---|---:|
| Structural | 3 |
| Unit/definition | 3 |
| Entity | 4 |
| Evidence/provenance | 4 |
| Comparability | 3 |
| Conflict | 3 |

Negative claim: 12–16, phân bố theo rule.

### 8.3. Nguồn

- Ít nhất 4 bundle real/reconstructed trong MVP.
- Synthetic ≤50%.
- BYD, Oxford, de la Vega, Pylontech/BTO.
- Source-claim-rule matrix bắt buộc ở G1.

### 8.4. Split/leakage

- Split theo `familyId`/base bundle.
- Validator chỉ đọc `input/`.
- Labels ngoài `input/`.
- 2 hold-out mutation operator.
- Near-duplicate audit trên claim.
- Freeze test 01/12.

---

## 9. Labels

- Tác giả tạo labels từ protocol, không chạy validator.
- Reviewer độc lập kiểm 100% real/reconstructed, ≥30% synthetic.
- Nếu có second rater: 20–25% subset, báo raw agreement; **không gọi α** nếu n<10.
- Advisor duyệt rule không phải reviewer độc lập; ghi COI.
- Gọi **adjudicated labels**, không gọi oracle độc lập nếu single-rater.

---

## 10. Phân tích

- Descriptive: count, proportion, Wilson/bootstrap CI theo bundle.
- Cluster bootstrap nếu đủ bundle; không bootstrap theo finding.
- Không McNemar/p-value với n nhỏ.
- Subgroup: rule, origin (real/reconstructed/synthetic), level.
- Error taxonomy.
- Báo cáo natural vs injected errors riêng.
- Không tuyên bố “B3 > B0′” nếu CI chồng lớn.

---

## 11. RQ4

Ngoài MVP. Nếu làm sau 31/12:

- 10–12 case.
- So domain explanation với SHACL report/xpSHACL-style report, không status-only.
- Task-based; không gọi blinded nếu trace chứa status.

---

## 12. Validity

| Loại | Đe dọa | Xử lý |
|---|---|---|
| Construct | Claim bundle không phải dossier | Đổi tên; source-locator audit; không claim ingestion |
| Internal | Mutation gần rule | Blind input; hold-out operator; natural error |
| Confound | B3 nhiều rule hơn B0 | B0′ same-check-count |
| External | Ít nguồn, pack EV | Ghi rõ; không claim BESS |
| Conclusion | 20–42 finding | Descriptive; CI; không p-value |
| Reliability | Single rater | Review 100% real; raw agreement; disclose |
| Ontology | JSON decorative | RDF-authored bundle; round-trip; mapping precision |
| Data | de la Vega capacity derived | R08 target; nếu không derive, synthetic-only |
| Licence | Mixed-source | `LICENSES.md`; locator-only |

---

## 13. Sản phẩm protocol

1. `cq_register.csv`.
2. `rule_register.csv` (6 MVP/8 target).
3. `source_claim_rule_matrix.csv`.
4. `baseline_checks.csv`.
5. `benchmark_protocol.md`.
6. `analysis_plan.md`.
7. `data_ethics.md`.
8. `deviation_log.md`.

---

## 14. Câu hỏi cho advisor

1. 6 rule MVP có đủ cho mục tiêu Project 3?
2. 8 bundle/20 finding có đủ cho báo cáo?
3. de la Vega pack EV có được dùng cho “BESS-oriented”?
4. Có cần reviewer thứ hai cho labels?
5. Có nên chạy Lecu subset?
6. Có nên bỏ Pylontech nếu không có datasheet gốc?
7. Có chấp nhận descriptive thay vì hypothesis testing?
