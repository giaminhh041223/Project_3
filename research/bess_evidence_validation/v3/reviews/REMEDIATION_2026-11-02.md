# Remediation sau review độc lập — 02/11/2026

**Phạm vi:** sửa các blocker B1–B4 + một phần B5–B6 và lỗi coverage/trace. Không sửa schema/claim, không sửa dữ liệu nguồn.

## 1. Đã sửa

| ID | Việc | Kết quả |
|---|---|---|
| B1 | Benchmark circular → đổi thành **conformance test**, bỏ chữ "accuracy"; thêm **slot-classifier baseline** (chỉ đọc claimId) | Conformance 48/48; **slot baseline 42/48 = 0,875** → benchmark vẫn gần như đoán được từ tên claim; không còn tuyên bố accuracy |
| B2 | 6 conflict claim so hai cell khác nhau → **bỏ khỏi benchmark**; `conflict_v3.resolve` nay nhận `same_cell` từ cellId trong evaluator | Conflict chỉ còn test unit; benchmark 48 claim = 30 finding + 18 negative |
| B3 | Split theo `sha256("b-01")` → **split theo clusterId = cellId + salt**; freeze hash cả trajectory/labels/claims; audit overlap | 6 dev / 6 test, **0 cell overlap**, 0 duplicate claimId; `FRZ-V3-003` |
| B4 | Policy bị tune sau outcome → ghi rõ **kết quả chính là 52/54 với POL-V3-001 v1.0.0**; 48/48 hiện tại là conformance, không phải accuracy | `INDEPENDENT_REVIEW_2026-11-01.md` + mục này |
| M5 | Coverage mất lý do abstain | `abstainReasons = {MISSING_POINT:12, TIER_B_ABSOLUTE:6}`; coverageRate 0,625 |
| M8 | Trace không sinh | Mỗi claim fade có `trace` trong `claims.jsonl` |
| B5 | Tier B/absolute chỉ là nhãn | SHACL thêm **SPARQL claim.evidenceTier = evidence.evidenceTier**, `sh:in claimClass`, cấm `bev:sohValue` trên claim/evidence |
| B6 | Stage chỉ kiểm cờ | `StageLabel` bắt buộc `referenceCycle` + `sohDefinition`; vẫn giữ cấm `derivedFromCycleLife` |
| — | Fixture đối kháng mới | `invalid_tier_mismatch`, `invalid_sohvalue_on_claim`, `invalid_stage_no_reference` — cả 3 fail đúng; 8/8 fixture pass kỳ vọng |
| F6/F7 | Mapping | Thêm `CapacityFade` (exact cho delta); `degradation` → `close`; RPT → `BatteryTest`; verifier **cấm duplicate target**; 16 dòng/13 exact/3 close, 0 fail |

## 2. Chưa sửa (còn nợ)

| ID | Việc |
|---|---|
| M9 | Claim benchmark không khớp `claim_trajectory_v3.json`; `validate_claim` ném KeyError |
| M7 | `validate_record` chưa bắt buộc "3 chu kỳ đầu" / "checkpoint đầu" (D3-2) |
| M10 | Checkpoint: `stage_at`/`knee_flag` KeyError; fade dùng lẫn cycle/checkpointIndex |
| M11 | Fade tolerance OR không cap: `max(1,0; 5%·claimed)` → 3,54 điểm % tại fade 70,89% |
| M6 | Comparability thiếu 4 trục (SOC window/basis, protocol, sohDefinition, EOL) và 0 negative `not_comparable` |
| F5 | CQ3/CQ5/CQ6 chưa có rule; không có `v3/cq/queries/` |
| F10 | Mapping chưa có chiều asserted/alias/bridge; `review_status` vẫn pending |
| F9 | Review V1.1/TASK_STATUS còn số cũ (9 term/157 triple) so với 15 term/226 triple |
| R3 | NASA licence chưa rõ nhưng đã gọi EIS "Tier A"; `LICENSES.md` stale; build chưa verify SHA; hardcode `D:\Project_3` |

## 3. Trạng thái đúng

- **V4:** benchmark rev1 **không dùng được làm bằng chứng năng lực**; `FRZ-V3-003` chỉ là conformance test với nhãn tự dựng, slot baseline 0,875.
- **V1:** blocker B5/B6 đã có kiểm soát kỹ thuật + fixture đối kháng; còn F5/F9/F10.
- **V3/V5.1:** vẫn mở; không gọi validated.

## 4. Cập nhật cuối ngày 02/11 — đã sửa thêm mục 1–7

| Mục | Trạng thái |
|---|---|
| 1. Claim schema / KeyError | **Sửa một phần**: thêm `validate_fade_claim` (TrajectoryError thay KeyError), evaluator validate claim; claim trajectory cũ vẫn theo schema riêng, chưa hợp nhất |
| 2. D3-2 strict | **Sửa**: `validate_record` bắt buộc reference = `build_reference` (đúng 3 chu kỳ đầu / checkpoint đầu); test `REFERENCE_NOT_FIRST` |
| 3. Checkpoint key | **Sửa**: `fade.soh_at` và `stage.stage_at(kind=...)` dùng đúng key; test checkpoint stage |
| 4. Fade cap | **Sửa**: dung sai = `min(max(abs, rel×claimed), 5×abs)`; policy v1.2.0; test tại fade 70,89% |
| 5. Comparability | **Sửa một phần**: thêm trục `sohDefinition`, `socWindowAchieved` + test; còn thiếu protocol/EOL |
| 6. CQ | **Sửa một phần**: CQ3 dùng `eol_v3`; CQ5 dùng shape cấm `bev:mechanism`; CQ6 dùng `resistance_v3`; CQ1 có trục SOC window; CQ2/CQ4 giữ nguyên |
| 7. Mapping/status | **Sửa**: thêm cột `mapping_basis`, `review_status` = technical-audit-passed (no IR); verifier bắt buộc basis; cập nhật 16 term/240 triple; **vẫn chưa có asserted axiom** (V1.3 acceptance chưa đạt) |

## 5. Còn nợ thật (chưa sửa)

- Build chưa assert SHA cho ISU/NASA/cells_summary; 2 script còn hardcode `D:\Project_3` (`summarize_isu_rpt.py`, `extract_nasa.py`).
- NASA chưa có dòng `evidence_tiers` riêng; register vẫn `has_reference_performance_test=yes` (EIS ≠ RPT capacity).
- `LICENSES.md` mới sửa 2 dòng, chưa sinh từ register; corpus Lecu KG chưa copy LICENSE.
- Mapping chưa có chiều asserted/alias/bridge thực; CQ1 protocol/EOL chưa có trục; CQ register chưa có file `.rq`.
- Benchmark vẫn **conformance** (nhãn tự dựng, slot baseline 0,875) — không phải accuracy.

## 6. Cập nhật lần 2 (02/11) — xử lý nhóm còn nợ 1–4

| Mục | Trạng thái |
|---|---|
| 1. SHA assert + hardcode | **Xong**: `extract_nasa.py`, `summarize_isu_rpt.py`, `build_benchmark_v3.py` assert SHA; cả 3 dùng `BEV_DATA_ROOT`; `soc_reconstruction_audit.py` cũng env-ized; `extract_oxford_rpt.py` default đã đúng |
| 2. NASA tier | **Xong**: register NASA → `has_reference_performance_test=eis-only`, status `external-eis-local`; `evidence_tiers.csv` thêm dòng NASA "B cho capacity; resistance-evidence (EIS) — không phải Tier A" |
| 3. LICENSES | **Xong một phần**: LICENSES.md có section sinh từ register (12 nguồn); LICENSE MIT của Lecu đã copy vào corpus; chưa tự động regenerate toàn bộ |
| 4. Mapping/CQ | **Xong một phần**: `mapping_basis` + `byBasis` (16 dòng label+definition, **0 asserted-axiom**); 6 file `v3/cq/queries/CQ*.rq` đã tạo, verifier parse SPARQL pass; CQ1 protocol/EOL axis vẫn thiếu |

**Còn lại thật:** (a) mapping chưa có asserted/alias/bridge thực (V1.3 acceptance chưa đạt); (b) CQ1 thiếu trục protocol/EOL; (c) benchmark vẫn conformance, không phải accuracy; (d) NASA licence unresolved.
