# V1.4 / V1.5 — Review kỹ thuật SHACL v3 và CQ register

**Ngày:** 01/11/2026  
**Trạng thái:** **Done — Proposed (technical)**; V1.3 vẫn chờ IR người (IR‑D3).  
**Artefact:** `v3/tbox/profile_v3.ttl`, `v3/shapes/v3.ttl`, `v3/shapes/fixtures/*.ttl`, `v3/shapes/verify_shapes_v3.py`, `v3/cq/cq_v3.csv`, `v3/cq/verify_cq_v3.py`.

## 1. SHACL v3 — 4 shape

| Shape | Ràng buộc chính | Nguồn |
|---|---|---|
| `TrajectoryClaimShape` | bắt buộc claimId/aboutCell/metric/referenceCycle/sohDefinition/evidenceTier/measurementRate/temperatureBasis/socBasis/socWindowAchieved/definitionId/evidence; `sohDefinition ∈ {D1,D2}`; `evidenceTier ∈ {A,B}`; **Tier B không được dùng cho claim tuyệt đối** (`sh:or`: Tier A hoặc claimClass=trajectory) | D3‑1, D3‑6, D3‑7, D3‑8 |
| `EvidenceRecordShape` | sourceId/locator/sha256 (64 hex)/tier/rate/temperature | D3‑7 |
| `StageLabelShape` | stage ∈ {BOL,MOL,EOL}; sohValue 0–1,2; atCycle ≥ 0; **cấm `derivedFromCycleLife`** | D3‑4, RK‑V3‑02 |
| `ForbiddenStateShape` | mọi instance `bev:EstimatedStateClaim` đều vi phạm | DEC‑V3‑005 (RQ3.2 đóng) |

Kết quả fixture: `valid_trajectory` conforms; 4 fixture âm đều violate đúng lý do (thiếu referenceCycle, Tier B cho absolute, stage từ cycle_life, SoC estimate) — **Failures: 0**.

## 2. CQ register — 6 CQ

| ID | Câu hỏi | Rule dự kiến | Phụ thuộc định nghĩa |
|---|---|---|---|
| CQ1 | So sánh fade giữa hai cell cùng protocol | comparability_v3 | D3‑1/2/6/8 |
| CQ2 | Claim capacity ở chu kỳ N là Tier A hay B | fade_v3 + evidence adequacy | D3‑7/8 |
| CQ3 | Cycle-life claim có khớp trajectory | fade_v3 | D3‑1/3 |
| CQ4 | Khác rate (1C vs 4C) có `not_comparable` | comparability_v3 | D3‑6 |
| CQ5 | Knee có gán cơ chế không | conflict_v3 + SHACL | D3‑5 |
| CQ6 | DCIR có evidence pulse không | fade_v3 + evidence adequacy | D3‑7 |

Verifier: 6/6, unique id, RQ3.1, data source có trong register, rule/definition hợp lệ — **Failures: 0**.

## 3. Giới hạn

- Đây là **shape/profile**, chưa có instance thật của v3 (V2 sẽ tạo trajectory claim/evidence fixtures).
- SHACL kiểm **cấu trúc**, không kiểm số học (tolerance, SoH tính đúng) — phần đó thuộc rule engine V3.
- Chưa có IR người; không gọi "approved".
- CQ implementation mới ở mức **planned** (`v3/cq/queries/*.rq` chưa viết) — đúng tiến độ V1.5.

## 4. Kết luận

V1.4 và V1.5 đạt acceptance kỹ thuật của WBS; V1 hoàn tất phần artefact (V1.1–V1.5). Bước tiếp: **V2 — trajectory/stage model + fixtures**.
