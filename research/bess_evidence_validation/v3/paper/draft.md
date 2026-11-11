# DRAFT v3 — Evidence-aware validation of battery degradation claims (RQ3.1)

> ⚠️ **BẢN NHÁP ĐÃ LỖI THỜI (11/11/2026).** Hướng paper đã đổi sang nghiên cứu độ nhạy định nghĩa: `plan/paper/PAPER_PLAN_2026-11-11.md`. Các số ở §4 mục 1–4 không được trích (`v3/bench/README.md`); số ISU ở §3 là số trước khi sửa lỗi parse (`v3/TASK_STATUS.md`, mục Cải chính).

**Trạng thái:** **DRAFT — KHÔNG nộp/công bố cho đến khi có IR người.** Không có tuyên bố validated/external validity/IAA.
**Ngày:** 02/11/2026. **Phạm vi:** v3.0, RQ3.1 (RQ3.2 đóng bởi `DEC-V3-005`).

## 1. Câu hỏi

Làm thế nào kiểm chứng một claim về **suy giảm** (fade, cycle life, SoH@N, knee) từ **evidence chuỗi** với 4 trạng thái `consistent / inconsistent / not_comparable / insufficient_evidence`, không suy cell→pack, và không gán cơ chế lão hóa khi thiếu evidence loại?

## 2. Đối tượng và định nghĩa đã freeze

- Claim là **trajectory claim** (cell-level), không phải claim một điểm.
- Định nghĩa (DEC-V3-002): D2 `SoH = Q/Q_ref` mặc định; EOL 80%; stage BOL/MOL/EOL theo %SoH; Q_ref = mean 3 chu kỳ đầu (per-cycle) hoặc checkpoint đầu (DEC-V3-007); evidence Tier A (reference measurement) / Tier B (in-protocol check).
- Policy (POL-V3-001 v1.2.0, DEC-V3-008/009): rate ≤10%, T ±2 °C, fade dung sai `min(max(1,0; 5%·claimed), 5,0)`; conflict 1,0 điểm %; comparability buộc cùng reference method, cùng `sohDefinition`, `socWindowAchieved`, protocol nếu khai báo, stage giao.

## 3. Dữ liệu

| Nguồn | Vai trò | Licence | Mức |
|---|---|---|---|
| Oxford (8 cell Kokam 740 mAh, characterization 1C/40 °C mỗi 100 chu kỳ) | Tier A, 78 checkpoint/cell | ODbL/DbCL | dùng |
| ISU‑ILCC (251 cell 502030, 63 điều kiện, RPT C/5 & C/2 mỗi 7 ngày, 30 °C) | Tier A + campaign 2 | CC BY 4.0 | dùng |
| Severson (47 cell A123 1,1 Ah, 4C, 29–35 °C) | Tier B | CC BY 4.0 | dùng |
| NASA PCoE (4 cell, 1C + EIS) | external **mô tả** | chưa rõ | chỉ nội bộ |
| Lecu BatteryKG (gold claims + second annotator) | external claim‑side | MIT/CC BY | tham chiếu |

## 4. Kết quả (đúng phạm vi)

1. **Conformance test 48/48** trên benchmark tự dựng (12 bundle; 30 finding/18 negative), freeze `FRZ-V3-003`. **Không phải accuracy**: slot‑classifier chỉ đọc `claimId` đạt **0,875**, nên con số này chứng minh code tái tạo quy ước, không chứng minh năng lực.
2. **Kết quả lịch sử:** 52/54 với POL‑V3‑001 v1.0.0 (trước khi siết ngưỡng); 54/54 là **post‑hoc** sau `DEC‑V3‑009`.
3. **Benchmark rev.2 (addendum):** EOL 4/4, cặp stage‑disjoint 6/6 `not_comparable`; D1↔D2 đổi EOL **2/6 cell** → D1/D2 chỉ tác động qua ngưỡng EOL, không qua fade %.
4. **Ablation rev.1:** D1/D2 **0/24**, stage‑aware vs blind **0/66** — kết quả **âm tính** do benchmark cũ không có claim EOL và mọi trajectory đều phủ BOL–MOL; đã sửa bằng rev.2.
5. **SoC reconstruction audit (DEC‑V3‑006):** OCV‑lookup vs coulomb count lệch median **3,34–11,31 điểm %**, tăng theo tuổi cell (khe điện áp 50% SoC: −32 → −75 mV) → **không** thay coulomb count bằng OCV‑lookup; không mở RQ3.2.

## 5. Giới hạn (bắt buộc ghi khi công bố)

- Benchmark **do tác giả dựng**, nhãn sinh từ cùng trajectory; **không có IAA**, **không có external labelled set** (BatteryLife gated; Lecu không có measurement).
- Chưa có **external validation**; NASA chỉ mô tả nội bộ, licence chưa rõ.
- Mapping v3 **chưa có asserted axiom** (label+definition), V1.3 chưa đạt acceptance.
- WBS ghi 12/48/36/18 nhưng 36+18 = 54 ≠ 48; benchmark hiện 48 claim = 30 finding + 18 negative.
- Chưa có ablation đầy đủ protocol/rate; comparability chưa có trục EOL.

## 6. Điều KHÔNG được claim

- Không "validated", không "external validity", không "SOTA", không "IAA/reliability".
- Không suy cell→pack/BESS; không gán LLI/LAM/SEI; không dùng SoC tái tạo như SoC đo.
- Không dùng NASA/Lecu làm bằng chứng finding‑level.

## 7. Việc tiếp trước khi nộp

1. IR người review V1.3 (mapping) + V0.3 (risk) + benchmark.
2. Nhãn độc lập cho benchmark (IAA) hoặc nguồn ngoài có nhãn (BatteryLife nếu mở).
3. Freeze có attestation; báo dev/test riêng.
4. Sửa nốt: mapping asserted, CQ protocol/EOL, claim schema thống nhất.

## 8. Phụ lục — artefact & lệnh kiểm

- `v3/tbox/` (pin/subset/mapping), `v3/shapes/` (SHACL + fixture), `v3/rules/` (4 rule + eol + resistance), `v3/model/`, `v3/bench/`, `v3/cases/`, `v3/results/`.
- Kiểm: `python -m unittest discover -s v3/tests`, `verify_v3_subset.py`, `verify_mapping_v3.py`, `verify_shapes_v3.py`, `verify_cq_v3.py`, `bench/evaluate_v3.py`, `bench/rev2_eol_stage.py`, `v2/tools/hash_baseline.py --verify`.
