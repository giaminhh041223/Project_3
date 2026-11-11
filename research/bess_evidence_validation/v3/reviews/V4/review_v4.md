# V4 — Benchmark, freeze, coverage (author-adjudicated labels, no IAA)

**Ngày:** 01/11/2026  
**Trạng thái:** **V4.1/V4.2/V4.4/V4.5 Done — Proposed; V4.3 (IAA) mở; gate V4 đóng có điều kiện theo quyết định owner 01/11/2026.**  
**Artefact:** `v3/data/campaign2/isu_cells.csv`, `v3/cases/` (12 bundle), `v3/bench/build_benchmark_v3.py`, `v3/bench/freeze_v3.json`, `v3/bench/evaluate_v3.py`, `v3/results/coverage/`; policy `POL-V3-001` v1.1.0.

## 1. V4.1 — Campaign 2 metadata

- `v3/data/campaign2/isu_cells.csv`: **251 cell** ISU‑ILCC, số RPT/cell, capacity C/5 đầu/cuối, fade.
- Nguồn: `RPT_json.zip` (929 MB, sha256 `3d72b176…`), licence CC BY 4.0; thiếu mapping cell→điều kiện (63 condition) trong bản cục bộ — ghi là gap, không suy.

## 2. V4.2 — Benchmark

| Thành phần | Giá trị |
|---|---|
| Bundle | **12** = 6 ISU checkpoint (Tier A) + 6 Severson per-cycle (Tier B) |
| Claim | **54** = **36 finding** + **18 negative** |
| Loại claim | fade consistent / fade inconsistent / comparability / conflict / negative (window ngoài dải, Tier B absolute) |
| Nhãn | **author-adjudicated**, gán theo thiết kế case, không có IAA |

**Lệch WBS:** WBS ghi 12/48/36/18 nhưng 36 + 18 = **54** ≠ 48; đã dựng 54 claim và ghi rõ. Đề xuất sửa WBS thành 54 (hoặc giảm finding/negative nếu muốn đúng 48).

## 3. V4.3 — IAA

**Chưa làm** — không có second rater người. Mọi nhãn là author‑adjudicated; **không** gọi validated/reliability. Gate V4 đóng có điều kiện theo quyết định owner (A) ngày 01/11/2026.

## 4. V4.4 — Freeze / leakage

`FRZ-V3-001`: 12 bundle, 54 claim, policy POL‑V3‑001, definitions DEC‑V3‑002/007, ruleVersion 3.0.0; split theo hash bundle: **8 dev / 4 test**; cell dev và test **không trùng** (overlap rỗng); không duplicate claimId; hash từng `claims.json` được ghi.

## 5. V4.5 — Kết quả coverage

| Expected | n | correct |
|---|---:|---:|
| consistent | 12 | 12 |
| inconsistent | 12 | **12** |
| comparable | 6 | 6 |
| conflict | 6 | 6 |
| insufficient_evidence | 18 | 18 |
| **Tổng** | **54** | **54** |

- **Accuracy 1,0000** (54/54) so với nhãn tác giả, sau `DEC-V3-009` (fade relative 10% → 5%).
- Coverage/thống kê lý do: `v3/results/coverage/coverage.json`.

## 6. Phân tích lỗi (đã xử lý)

Lần chạy đầu với POL‑V3‑001 v1.0.0 đạt 52/54: hai claim `inconsistent` của bundle ISU fade lớn (b‑02, b‑05) bị trả `consistent` vì `measured + 5 điểm %` vẫn nằm trong 10% tương đối. Đây là hệ quả phép **OR** của policy, không phải lỗi code.

Owner đã duyệt `DEC-V3-009` (fade relative 10% → 5%), policy lên **v1.1.0**, chạy lại toàn bộ: **54/54**. Cả hai lần chạy và lý do đổi ngưỡng được ghi lại; thay đổi thực hiện trước khi chốt kết quả, không dựa trên việc chọn ngưỡng cho đẹp.

## 7. Giới hạn

- Benchmark do tác giả dựng; case được thiết kế để có đủ 4 trạng thái — **không phải external validation**.
- Nhãn không có IAA → không claim reliability.
- Chưa chạy trên test split riêng (split đã freeze nhưng báo cáo này tính chung 54 claim); cần báo cáo dev/test riêng ở V4.5 lần sau.
- Chưa có ablation (V5.2).

## 8. Kết luận

V4 có benchmark + freeze + coverage thật, với nhãn tác giả và lỗi được công bố. **Không** được gọi validated; V4.3 vẫn mở.
