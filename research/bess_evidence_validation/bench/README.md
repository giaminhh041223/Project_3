# Bench — freeze artifacts

- `freeze_2026-12-08_a3_r4.json`: **hiện hành**, bộ 42 bundle A3 với rules 1.1.1; `tools/run_e1.py` kiểm theo file này. Các bản `freeze_2026-11-12_a3*.json` là bản trước (xem `report/ERROR_ANALYSIS.md` mục A).
- `cq_freeze.json`: khóa câu hỏi năng lực, đáp án và truy vấn; `tools/run_cq.py` kiểm theo file này.
- `freeze_2026-10-28.json`: v1 freeze (profile 1.0.0), giữ cho lịch sử/P5.5. Không phải v2 freeze.
- `archive/freeze_v1_2026-10-28.json`: bản copy archive cùng nội dung.
- v2 freeze sẽ do `tools/freeze.py` (W5.8) tạo, theo `v2/schema/freeze_manifest.schema.json` và protocol rev.4.
- `plannedFinalFreeze: 2026-12-01` trong v1 là kế hoạch cũ; v2 chưa có ngày freeze chính thức (working 28/02/2027).
