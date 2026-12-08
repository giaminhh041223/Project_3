# Project 3 — hướng dẫn cho Claude

Đọc trước khi làm bất cứ việc gì: `ke_hoach/MASTER_PLAN_2026-11-12.md` (kế hoạch tổng, quy tắc, checklist), rồi `STATUS.md`.

## Hai nhánh

- **Môn học (hạn 31/12/2026):** kiểm tra nhất quán hồ sơ kỹ thuật BESS. Code: `research/bto_reproduction/`, `research/bess_evidence_validation/` (v1 ở gốc nhánh, `v2/`).
- **Paper (2027):** độ nhạy định nghĩa cấp cell. Code: `research/bess_evidence_validation/v3/`, kế hoạch ở `research/bess_evidence_validation/plan/paper/`. Trước 31/12 không dùng quá 1/3 số giờ.

## Môi trường

- v2/v3/paper: `.venv-bev` (Python 3.13), lock `research/bess_evidence_validation/requirements.v3.lock.txt`.
- BTO và v1: `.venv-bto` (Python 3.12).
- `pip` cần `TMP=TEMP=TMPDIR=D:\Project_3\.tmp` và `--no-cache-dir --only-binary :all:`.
- Python của venv không ghi được ra ngoài `.tmp`; file kết quả ghi bằng `python` hệ thống hoặc chép bằng bash.
- Chạy test từ `research/bess_evidence_validation`: `python -m unittest discover -s {tests|v2/tests|v3/tests} -p "test_*.py"` (31 / 52 / 43).

## Quy tắc

- Không gửi hay nộp báo cáo cho giảng viên thay owner. Không đọc file API key.
- Chỉ đọc: `external/`, `research/bto_reproduction/`, dữ liệu thô.
- Sửa `v2/` thì chạy `v2/tools/hash_baseline.py --verify` trước và sau.
- Nhãn đánh giá không sinh từ output engine; không chỉnh ngưỡng sau khi xem kết quả test.
- Không viết "validated/approved/đã duyệt" khi chưa có người duyệt. Review của AI ghi rõ là của AI.
- Không trích các số đã rút (danh sách ở master plan mục 2).
- Không tạo thêm gate, phiên bản hay file quyết định mới; quyết định ghi một dòng có ngày vào `STATUS.md`.
- Commit chỉ khi owner yêu cầu.
- Các file trạng thái cũ hay ghi quá mức thực tế: chạy lại lệnh kiểm chứng trước khi tin một con số.
