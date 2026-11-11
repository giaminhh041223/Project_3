# v3/bench — NGỪNG DÙNG làm bằng chứng (11/11/2026)

Thư mục này giữ lại để truy vết lịch sử. **Không chạy lại `build_benchmark_v3.py` và không trích bất kỳ con số nào sinh ra từ đây** trong báo cáo hoặc paper.

## Vì sao

- Nhãn được sinh từ chính trajectory bằng công thức của rule (`build_benchmark_v3.py`, phần dựng claim/expected). Bộ phân loại chỉ đọc `claimId` đạt 0,875.
- Trajectory Severson bị lấy mẫu thưa (3 chu kỳ đầu + mỗi 25 chu kỳ, tối đa 24 điểm), nên "D1↔D2 đổi EOL 2/6 cell" của `rev2_eol_stage.py` là sản phẩm phụ; trên chuỗi đầy đủ là 6/6.
- `rev2_eol_stage.py` so kết quả với chính nó (expected = got).
- `ablation_v3.py`: D1 triệt tiêu trong fade tương đối, nên 0/24 và 0/66 không nói lên điều gì.
- Split dev/test không tính nhóm điều kiện của ISU; kiểm tra leakage trong `evaluate_v3.py` rỗng nghĩa.

## Không được trích

54/54, 52/54, 48/48, 0,875 (như accuracy hay năng lực); "2/6 cell"; "EOL 4/4"; ablation 0/24 và 0/66.

## Còn dùng được

- `v3/cases/` làm fixture cho unit test của engine (không phải benchmark).
- Parser ISU đã chuyển về một chỗ duy nhất: `v3/analysis/summarize_isu_rpt.py::head_capacity` (đã sửa lỗi cắt mảng tại `[]`; test `v3/tests/test_isu_parse.py`).

Thiết kế đánh giá thay thế: `plan/paper/PAPER_PLAN_2026-11-11.md`. Danh sách dòng code phải bỏ: `plan/paper/reports/C2_method_review.md` §7.
