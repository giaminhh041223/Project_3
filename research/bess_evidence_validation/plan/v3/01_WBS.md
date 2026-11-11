# 01 — v3.0 WBS (aging-aware validation)

**Ngày:** 31/10/2026  
**Trạng thái:** **Proposed**, chưa có hiệu lực; mở task chỉ sau `DEC-V3-001`.  
**Effort:** **215h core + ~20% buffer ≈ 258h** — ước lượng tạm, **±40%**, chỉ chốt lại sau V1. Không phải deadline.  
**Owner:** R = researcher, A = advisor, IR = independent reviewer (người).  
**Chạy song song:** V0–V3 không cần benchmark, có thể làm song song với v2 (W2–W5), **miễn** không sửa `v2/`. V4 chờ G0.5b + dữ liệu BMS.

---

## V0 — Scope, định nghĩa, dữ liệu (19h)

| ID | Task | Owner | h | Dep | Output | Acceptance |
|---|---|---|---:|---|---|---|
| V0.1 | Chốt scope + D3-1…D3-4, D3-6…D3-8 | R+A | 8 | — | `plan/v3/00_SCOPE.md` rev.2; `DEC-V3-001`, `DEC-V3-002` | owner ký; advisor xác nhận nếu có; ghi rõ ngoại lệ so với DEC-V2-001 §35 |
| V0.2 | Data register v3 (trajectory + BMS) | R | 4 | V0.1 | `v3/data/register_v3.csv` | mỗi nguồn có licence/hash/locator; tách `has_bms_ground_truth` |
| V0.3 | Risk/decision log v3 | R | 3 | V0.1 | `v3/decisions/RISK_REGISTER_V3.md` | RK-V3-01…08 có entry gate + close; review độc lập |
| V0.4 | Freeze protocol v3 (kế thừa v2 §8) | R | 4 | V0.1 | `v3/protocol/freeze_v3.md` | JCS/salt/split theo cell; khác biệt v2 được nêu rõ |

**Gate V0:** định nghĩa + scope + register + protocol; nếu chưa có A thì vẫn Proposed.

---

## V1 — Ontology mở rộng (40h)

| ID | Task | Owner | h | Dep | Output | Acceptance |
|---|---|---|---:|---|---|---|
| V1.1 | Sửa stub pin EDO/BDO (A3/A5) hoặc khai báo ngoài phạm vi | R | 12 | V0.1 | `v3/tbox/onto_pins_v3.json`; subset v3 | term dùng thật có định nghĩa trong file pin (không stub), hash + slice |
| V1.2 | Mapping v3 cho term lão hóa (degradation, fade, knee, RPT) | R | 10 | V1.1 | `v3/tbox/mapping_v3.csv` | mỗi row có evidence OWL; không trộn stack |
| V1.3 | Audit mapping v3 | IR | 8 | V1.2 | `v3/reviews/mapping_review_v3.md` | IR người ký; 100% alias/bridge + ≥30% asserted |
| V1.4 | SHACL v3 (stage/evidence/trajectory) | R | 6 | V1.1–V1.2 | `v3/shapes/v3.ttl` | pySHACL valid/invalid; cấm SoC/SoH estimator trừ khi RQ3.2 mở |
| V1.5 | CQ v3 (6 CQ) | R | 4 | V1.2 | `v3/cq/cq_v3.csv` | mỗi CQ có rule/SPARQL + expected answer shape |

**Gate V1:** ontology + mapping + shapes + CQ; **chặn bởi** A3/A5 và IR người.

---

## V2 — Model trajectory/stage (36h)

| ID | Task | Owner | h | Dep | Output | Acceptance |
|---|---|---|---:|---|---|---|
| V2.1 | Trajectory model (cell × cycle × checkpoint) | R | 12 | V1 | `v3/model/trajectory.py`; `v3/schema/trajectory.v1.json` | reference cycle bắt buộc; ghi **SOC window + cơ sở tham chiếu SOC (D3-8)**; thiếu → invalid |
| V2.2 | Stage model (BOL/MOL/EOL, knee flag) | R | 8 | V2.1 | `v3/model/stage.py` | stage chỉ từ SoH đã freeze; không dùng `cycle_life` làm nhãn |
| V2.3 | Fixtures positive/negative | R | 8 | V2.1–V2.2 | `v3/fixtures/stage/` | có case "thiếu reference cycle", "đổi định nghĩa SoH", "knee không kết luận cơ chế" |
| V2.4 | Claim/evidence v3 (tham chiếu claimId v2) | R | 8 | V1.5 | `v3/schema/claim_trajectory_v3.json` | không sửa schema v2; backlink hợp lệ |

**Gate V2:** model + fixtures; không suy cell→pack.

---

## V3 — Rule engine v3 (44h)

| ID | Task | Owner | h | Dep | Output | Acceptance |
|---|---|---|---:|---|---|---|
| V3.1 | Comparability v3 (protocol/reference cycle/stage overlap) | R | 10 | V2 | `v3/rules/comparability_v3.py` | thiếu trục → `not_comparable`, không đoán |
| V3.2 | Fade/cycle-life rule | R | 8 | V3.1 | `v3/rules/fade_v3.py` | tolerance khai báo trước; D1/D2 ghi trong trace |
| V3.3 | Stage-aware conflict + uncertainty | R | 8 | V3.2 | `v3/rules/conflict_v3.py` | không chạy khi `not_comparable` |
| V3.4 | Abstention/coverage | R | 6 | V3.1–V3.3 | `v3/rules/abstain_v3.py` | lý do từ chối machine-readable |
| V3.5 | Trace/report v3 | R | 6 | V3.3 | `v3/report/trace_v3.py` | rule/policy/evidence/definition/missing |
| V3.6 | Regression (v2 tests vẫn pass + v3 tests) | R | 6 | V3.1–V3.5 | `v3/tests/` | 0 regression trên v2; v3 fixtures pass |

**Gate V3:** engine + regression; **đây là mốc có thể công bố phương pháp**, chưa có kết quả thực nghiệm.

---

## V4 — Benchmark, freeze, IAA (54h)

| ID | Task | Owner | h | Dep | Output | Acceptance |
|---|---|---|---:|---|---|---|
| V4.1 | Campaign 2 + metadata cell | R | 12 | G0.5b | `v3/data/campaign2/` | licence/hash; ≥20 cell có trajectory |
| V4.2 | Benchmark (provisional 12 bundle / 48 claim / 36 finding / 18 negative) | R | 16 | V3, V4.1 | `v3/cases/` | stratum theo policy; ≥8 bundle thật; ≥3 finding `source_native` |
| V4.3 | Human labels + IAA (24 opportunity: 12 finding/12 non-finding) | R+IR | 20 | V4.2 | `v3/labels/` | second rater người; agreement thô + weighted; κ nếu đủ n |
| V4.4 | Freeze/leakage audit | R | 2 | V4.3 | `v3/bench/freeze_v3.json` | split theo cell; freeze trước khi chạy outcome |
| V4.5 | Coverage/abstention evaluation | R | 4 | V4.4 | `v3/results/coverage/` | báo cả risk–coverage; không chọn ngưỡng sau khi xem test |

**Gate V4:** benchmark frozen + IAA người; **chặn bởi** G0.5b và dữ liệu BMS nếu RQ3.2 mở.

---

## V5 — External + viết (22h)

| ID | Task | Owner | h | Dep | Output | Acceptance |
|---|---|---|---:|---|---|---|
| V5.1 | So sánh/external (dataset khác hoặc baseline công bố) | R | 8 | V4 | `v3/results/external_v3.md` | cùng input access; nêu rõ khác biệt protocol |
| V5.2 | Error/ablation (stage-aware vs stage-blind, D1 vs D2) | R | 6 | V5.1 | `v3/analysis/ablation_v3.md` | mỗi kết luận gắn artefact |
| V5.3 | Draft (method + resource) | R+A | 8 | V5.2 | `v3/paper/draft.md` | claim khớp evidence; không gọi validated quá phạm vi |

**Gate V5:** external + draft.

---

## Critical path

```text
DEC-V3-001 → V0 → V1.1 (fix pin stub) → V1.2 → V1.3 (IR) → V2.1
           → V3.1 → V3.2 → V3.6 → [G0.5b + BMS?] → V4.2 → V4.3 → V4.4 → V5
```

## Descope

- Không có IR người cho V1.3 → dừng ở V2, gọi là "prototype", không benchmark.
- Không có campaign 2 → V4 chỉ còn case study 1 campaign; không gọi generalization.
- Không có BMS/charger → đóng RQ3.2, chỉ làm SoH từ dung lượng.
- Không pin được term lão hóa có nguồn → bỏ stage ontology, giữ trajectory + comparability.

## Không bắt đầu

- Estimator production/RUL, tích hợp BMS, chứng nhận.
- Gán LLI/LAM/SEI không evidence loại.
- Sửa trực tiếp `v2/` bất kỳ file nào (kể cả để "tiện").
