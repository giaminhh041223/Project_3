# BEV-BESS v2 — Kế hoạch nâng cấp sau MVP

**Trạng thái:** Proposal, chưa triển khai  
**Ngày:** 28/10/2026  
**Nền tảng:** BEV-BESS v1.0 pre-gate implementation snapshot  
**Mục tiêu:** kế thừa có kiểm soát BTO, BattINFO và Lecu; nâng từ fixture validator thành evidence-aware battery claim validation có dữ liệu thật, ontology pin và benchmark tái dùng.

## Cấu trúc

| File | Nội dung |
|---|---|
| `00_UPGRADE_MASTER_PLAN.md` | mục tiêu, RQ, horizon, gate, phạm vi |
| `01_INHERITANCE_MATRIX.md` | học gì / không copy gì từ BTO, BattINFO, Lecu |
| `02_TARGET_ARCHITECTURE.md` | kiến trúc đích, layers, entity/claim/evidence/validation |
| `03_WORK_PACKAGES.md` | WBS chi tiết, dependency, effort, acceptance |
| `04_DATA_EVALUATION.md` | data, benchmark, metric, abstention, IAA |
| `05_GATES_RISKS_REPRO.md` | gate, risk, fallback, reproducibility |
| `06_V3_FASTCHARGE_TRACK.md` | track riêng SoH/SoC fast-charge EV, không thuộc v2 |

## Nguyên tắc

1. Không viết lại BTO/BattINFO; dùng **pinned subset** và mapping có kiểm chứng.
2. Không copy yếu điểm của bài gốc: separator-as-battery, pack hierarchy yếu, property graph không trace.
3. Tách **TBox / ABox / claim graph / validation**; estimator chỉ thuộc v3.
4. `Claim` và `Measurement` là hai thực thể khác nhau.
5. `Cell` (model) và `CellInstance` (specimen) là hai thực thể khác nhau.
6. Unknown condition không bao giờ được coi là khớp.
7. Reasoning v2: OWL/SHACL/rule tất định; numeric estimator không thuộc v2.
8. Không đưa SoH/SoC estimator vào v2; đó là track riêng.
9. Mọi external data phải có licence/hash/manifest.
10. Không gọi kết quả fixture là external validation.

## Quan hệ với v1.0

- v1.0 là **baseline regression**; không xóa.
- v2.0 thay thế dần profile/benchmark, nhưng phải giữ test cũ chạy.
- SoH/SoC fast-charge là `v3` độc lập, chỉ bắt đầu sau v2 gate.
