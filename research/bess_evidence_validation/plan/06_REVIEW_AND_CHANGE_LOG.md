# 06 — Review và change log v1.0

**Trạng thái:** Chốt sau 2 critic + 2 Q1-style reviewer  
**Ngày:** 28/10/2026  
**Nguyên tắc:** giữ nguyên review gốc; ghi quyết định, thay đổi và điều kiện còn mở.

---

## 1. Lịch sử

| Version | Ngày | Thay đổi | Trạng thái |
|---|---|---|---|
| v0.1 | 28/10 | Master + chuyên đề ban đầu | Archive `plan/archive/v0.1/` |
| v0.2 | 28/10 | Sau 2 critic: novelty, benchmark, JSON-first, status | Đã thay bằng v1.0; thay đổi ghi tại mục 5 |
| v1.0 | 28/10 | Sau Q1: đổi đối tượng, 6 rule MVP, 8 bundle/20 finding, evidenceProfile, assessment algebra | **Hiện hành** |

---

## 2. Review vòng 1

### Critic A — Methodology/novelty

File: `reviews/round1/critic_a_methodology.md`  
Recommendation: Major revision.

Vấn đề chính:
- Lecu 2026 là đối thủ trực tiếp (provenance KG + comparability + abstention, 103 claim/124 cell).
- CIRPASS-2 shapes là baseline structural ngoài, không chỉ bối cảnh.
- Fierro 2026 là proof object; v0.1 chỉ domain explanation.
- Bốn status không phải phân hoạch; roll-up làm mất `not_comparable`.
- Evidence adequacy checklist; comparability chưa test thật; metric thiếu deferral/risk.
- Số case/lịch mâu thuẫn.
- Title BESS quá rộng.

### Critic B — Feasibility/data/engineering

File: `reviews/round1/critic_b_feasibility.md`  
Recommendation: Major revision — go có điều kiện.

Vấn đề chính:
- 123h thực tế 150–170h; 48–60 case quá tải.
- BYD + Oxford chỉ đủ 4/8 rule thật.
- de la Vega pack CC BY 4.0 là nguồn thứ hai.
- JSON-first một engine; RDF/SHACL export.
- `qudt:Energy` sai; tách parameterDefinition.
- Generator leakage; B3 nhiều rule hơn B0.
- Oracle 30% + advisor COI.
- Licence/Git/SciPy.

---

## 3. Review vòng 2

### Q1 Reviewer 1 — Theory/method

File: `reviews/round2/q1_reviewer_1_method.md`  
Recommendation: Major revision có điều kiện; reject nếu nộp như method paper.

Vấn đề chính:
- Resource nhỏ đang bị đánh giá như method paper.
- Validator đang validate annotation, không phải dossier.
- Status algebra chưa toàn phần; R07 type error; pair universe/finding identity thiếu.
- `claimStrength` circular; calibration theo self-label.
- Comparability chưa test thật; baseline chưa công bằng.
- Metric/power; status-level F1; natural vs injected.
- Related work/literature trống.

### Q1 Reviewer 2 — Systems/data/repro

File: `reviews/round2/q1_reviewer_2_systems.md`  
Recommendation: Major revision — go có điều kiện.

Vấn đề chính:
- 133h thực tế 162–192h; P3/P4 overlap.
- Source–claim–rule matrix thiếu; R06–R08 chủ yếu synthetic.
- 8–10 test bundle quá nhỏ cho thống kê; mâu thuẫn số lượng.
- JSON-first làm ontology decorative; round-trip chưa đủ.
- Licence mixed-source; ODbL share-alike.
- Labels/IAA; B0′/B-CIRPASS/B-LECU chưa đủ.
- RQ4 nên bỏ; local Git; SciPy.

---

## 4. Response matrix v1.0

| ID | Vấn đề | Quyết định | Thay đổi v1.0 |
|---|---|---|---|
| A-M1 | Lecu overlap | Accepted | Resource positioning; Lecu/CIRPASS baseline; no first; external check |
| A-M2 | Annotation ≠ dossier | Accepted | Đổi tên **structured claim bundle**; source-locator audit; không claim ingestion |
| A-M3 | Status algebra | Accepted | Assessment types; bảng chiếu toàn phần; pair group; bỏ status F1 |
| A-M4 | claimStrength circular | Accepted | Bỏ `claimStrength`; dùng `claimUse` + `evidenceProfile` tính từ evidence |
| A-M5 | Comparability/baseline | Partially | MVP 6 rule; de la Vega derive ở G1; B0′ enumerated; external conditional |
| A-M6 | Metric/power | Accepted | Descriptive + CI; bỏ p-value/McNemar; tách false consistency/inconsistency |
| A-M7 | Related work/literature | Accepted | Thêm BDC/BattINFO Converter/ChemSusChem/Wintercorn/mutation; tạo `literature/` |
| B-M1 | 123h quá tải | Accepted | MVP 128h: 6 rule/8 bundle/30 claim/20 finding; target optional |
| B-M2 | Data–rule matrix | Accepted | `source_claim_rule_matrix.csv` bắt buộc G1 |
| B-M3 | Small n | Accepted | Không suy luận thống kê; descriptive; α chỉ khi n≥10 |
| B-M4 | JSON decorative | Accepted | 1 RDF-authored bundle; round-trip input/assessment; mapping precision |
| B-M5 | Licence | Accepted | `LICENSES.md`; tách Oxford-derived; locator-only BYD/Pylontech |
| B-M6 | Labels/baseline | Accepted | Single-rater disclosure; B-CIRPASS mapping assessment; external conditional |
| Q1-1-M1 | Genre | Accepted | Resource + empirical; method paper sau |
| Q1-1-M2 | Construct | Accepted | Structured claim bundle; source-locator audit |
| Q1-1-M3 | Status | Accepted | Assessment algebra; no bundle roll-up |
| Q1-1-M4 | Adequacy | Accepted | claimUse/evidenceProfile; effectiveUse từ comparison group |
| Q1-1-M5 | Baseline | Partially | B0′ 6 checks; B-CIRPASS mapping only; Lecu conditional |
| Q1-1-M6 | Metric | Accepted | One primary set; descriptive; no status F1 |
| Q1-1-M7 | Literature | Accepted | `literature/` + related work |
| Q1-2-M1 | Hours | Accepted | 128h MVP; target +25–30h |
| Q1-2-M2 | Data | Accepted | Source–claim–rule; de la Vega G1; Pylontech verify |
| Q1-2-M3 | Sample | Accepted | 8/12/16 bundle; 20/30/42 finding; descriptive |
| Q1-2-M4 | Ontology | Accepted | RDF-authored bundle; round-trip; mapping precision |
| Q1-2-M5 | Licence | Accepted | Per-file; ODbL separation; no large files |
| Q1-2-M6 | Labels | Accepted | 100% real review; raw agreement; no α n<10 |
| m2 | parameterDefinition overlap | Accepted | `quantityDefinition` only nominal/rated/usable/limit/test-reference |
| m3 | assets/partOf | Accepted | `assets.yaml`; R03 cross-check |
| m4 | uncertainty | Accepted | Optional; R06 dùng nếu có; nếu không tolerance proxy |
| m5 | 740 mAh | Accepted | 740 mAh = declared, không measured |
| m6 | natural/injected | Accepted | Báo riêng |
| m7 | RQ4 | Accepted | Ra khỏi MVP; optional post-project |
| m8 | version pins | Accepted | G1 pin de la Vega/CIRPASS/QUDT/Pylontech |
| m9 | package | Accepted | `CITATION.cff`, licence, no large files |
| m10 | metric semantics | Accepted | Denominators; coverage là design property |
| m11 | B0′ | Accepted | `baseline_checks.csv` 6 checks |
| m12 | natural error | Accepted | Báo riêng |

---

## 5. Thay đổi chính v1.0

1. **Đối tượng:** structured battery claim bundle, không dossier nguồn.
2. **Quy mô:** MVP 6 rule/8 bundle/30 claim/20 finding; target 8/12/48/30; preferred 16/72/42.
3. **Ngân sách:** 128h MVP; target +25–30h.
4. **Rule:** R01 fields, R02 unit/definition, R03 entity, R04 evidence/adequacy, R05 comparability, R06 conflict; R07 provenance/R08 context target.
5. **Algebra:** claim/comparability/conflict/coverage; bảng chiếu toàn phần; no bundle status.
6. **Adequacy:** `claimUse` + `evidenceProfile`; effectiveUse từ comparison group.
7. **Data:** source–claim–rule matrix; de la Vega; Pylontech verify; BYD stack; Oxford cell; BTO method.
8. **Baseline:** B0/B0′/B1/B2/B3; external mapping/check nếu khả thi.
9. **Evaluation:** descriptive, CI, no p-hacking; no status F1.
10. **Ontology:** RDF-authored bundle + round-trip + mapping precision.
11. **Labels:** adjudicated, blind, 100% real review, no α n<10.
12. **Licence/repro:** `LICENSES.md`, Python 3.12/SciPy, local Git proposal.

---

## 6. Vấn đề mở

| ID | Vấn đề | Mức | Kế hoạch |
|---|---|---|---|
| O1 | de la Vega derive capacity? | Cao | G1 P1.6 |
| O2 | Pylontech datasheet gốc? | Trung bình | G1; nếu không bỏ |
| O3 | Lecu code/data dùng được? | Cao | G1/P6.3 |
| O4 | CIRPASS mapping? | Trung bình | P6.3; mapping assessment |
| O5 | Reviewer thứ hai? | Trung bình | Nếu không single-rater |
| O6 | Local Git? | Trung bình | Đề xuất; chưa tự làm |
| O7 | Target 8 rule/12 bundle? | Trung bình | Chỉ sau G3a |
| O8 | de la Vega EV pack cho BESS? | Cao | Ghi rõ “BESS-oriented”, không BESS measured |
| O9 | 20 finding đủ? | Cao | Descriptive, không suy rộng |
| O10 | CIRPASS draft thay đổi? | Trung bình | Pin version/hash |

---

## 7. ADR

| ID | Quyết định | Lý do |
|---|---|---|
| ADR-001 | Thư mục độc lập thay Git branch | Repo không Git |
| ADR-002 | Structured claim bundle, không dossier | Construct validity |
| ADR-003 | QUDT unit IRI, không EMMO unit object property | Tránh inverse-functional |
| ADR-004 | Assessment algebra, không bundle roll-up | Tránh mất status |
| ADR-005 | JSON-first một engine | Tránh status drift |
| ADR-006 | claimUse/evidenceProfile | Tránh self-declared adequacy |
| ADR-007 | 6 rule MVP/8 target | Feasibility |
| ADR-008 | RDF-authored bundle | Ontology không decorative |
| ADR-009 | Descriptive, no p-value | n nhỏ |
| ADR-010 | Bỏ RQ4 khỏi MVP | Power/strawman |

---

## 8. Deviation log

| ID | Kế hoạch gốc | Thay đổi | Lý do | Duyệt |
|---|---|---|---|---|
| D-001 | 48–60 case | 8 bundle/20 finding MVP | Feasibility | Critic B/Q1 |
| D-002 | 8 rule MVP | 6 rule MVP | Time | Q1-2 |
| D-003 | 05/12 freeze | 01/12 | Gate order | Critic A |
| D-004 | Dossier/BESS title | Structured claim bundle | Construct | Q1-1 |
| D-005 | Status-only trace RQ4 | Out MVP | Power/strawman | Q1 |
| D-006 | 133h | 128h MVP | Re-level | Q1-2 |

---

## 9. Kết luận review

- 2 critic: major revision.
- 2 Q1: major revision có điều kiện.
- Plan v1.0 chấp nhận các sửa bắt buộc; một số điểm hạ claim thay vì giữ scope.
- Không còn review vòng 3 trừ khi advisor yêu cầu.
- Các vấn đề O1–O10 phải được xử lý ở G1/G3a; nếu fail, descope theo 04/05.

---

## 10. Tuyên bố cuối

Plan v1.0 là kế hoạch **khả thi cho MVP 31/12/2026**, không phải cam kết Q1. Kết quả Q1 phụ thuộc external validation, dữ liệu thật và chất lượng thực thi — không được hứa trước.
