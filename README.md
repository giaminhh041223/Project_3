# Project 3

Đề tài môn học: ontology tích hợp bằng chứng thử nghiệm để kiểm tra tính nhất quán của hồ sơ kỹ thuật BESS, lấy BTO làm bài nền và BattINFO/BDO làm nguồn bổ trợ. Hạn: **31/12/2026**.

Cập nhật 08/12/2026. Kế hoạch tổng và checklist: [MASTER_PLAN_2026-11-12.md](ke_hoach/MASTER_PLAN_2026-11-12.md). Hiện trạng: [STATUS.md](STATUS.md). Phạm vi gốc: [SCOPE 07/10](ke_hoach/SCOPE_VA_PLAN_PROJECT3_2026-10-07.md).

## Phạm vi môn học (chốt 12/11/2026, chờ giảng viên xác nhận)

- **Sản phẩm môn học = engine v1 + phần v2 đã xong.** Engine v1 kiểm một claim bundle có cấu trúc và trả finding `consistent_with_checked_rules` / `inconsistent` / `insufficient_evidence` / `not_comparable`, kèm rule ID, locator bằng chứng và lý do.
- **Bằng chứng:** đo cấp cell (Oxford, Severson, ISU-ILCC) + hồ sơ pack BYD HVS **chỉ ở mức thông số công bố**. Không có phép đo pack/BESS; không suy diễn cell → module/pack/BESS.
- **v3** (trajectory lão hóa cấp cell) là một chương "use case mở rộng cấp cell" trong báo cáo, không phải sản phẩm chính.
- **LLM** chỉ làm nếu giảng viên yêu cầu (mặc định bỏ, quyết định 24/11).
- Nhánh paper 2027 (độ nhạy định nghĩa EOL) tách riêng: `research/bess_evidence_validation/v3/`, `plan/paper/`.

## Sản phẩm cuối kỳ (scope 07/10 mục 8) → vị trí và trạng thái

| # | Sản phẩm | Ở đâu | Trạng thái |
|---|---|---|---|
| 1 | Baseline BTO + báo cáo sai khác | [research/bto_reproduction/](research/bto_reproduction/README.md), [GAPS](research/bto_reproduction/GAPS.md), [ghi chép](research/bto_reproduction/GHI_CHEP_GIAI_DOAN.md) | Xong ở mức đối chiếu chức năng (RDFS strict: Hình 9/10/11 khớp 3/3, 7/8, 6/6 expected). Không đào thêm. |
| 2 | Ontology/profile mở rộng + mapping | `research/bess_evidence_validation/profile/`, `schema/`, `v2/tbox/` | v1 profile + v2 subset/mapping (verifier 0 lỗi). Phân cấp Module/Pack/BESS (v2 W2.2) chưa làm. |
| 3 | Quy tắc/SHACL có ca thử | `src/bev/rules.py`, `protocol/rule_register.csv`, `protocol/cq_register.csv`, `shapes/` | 6 rule R01–R06 (phiên bản 1.1.1); 6 mẫu câu hỏi năng lực dạng SPARQL ở `protocol/cq/`. |
| 4 | Bộ đánh giá có oracle riêng | `cases/{dev,test}/` (R-, MD-, MT-), `protocol/benchmark_protocol.md`, `bench/freeze_2026-12-08_a3_r4.json`, `report/ERROR_ANALYSIS.md` | 42 bundle (10 nguồn thật + 32 đột biến), nhãn một người gán (AI, không mù), không có người chấm thứ hai. E1 đã chạy; câu hỏi năng lực đúng 21/22. Xem giới hạn trước khi trích số. |
| 5 | Demo xem hồ sơ và lý do | `demo.py`, `demo/alpha.md` | Một lệnh: `python demo.py` (A5). |
| 6 | Báo cáo + hướng dẫn tái lập | `report/FINAL_REPORT_DRAFT.md` (nguồn), `python report/build_docx.py` → `.docx` | Bản thảo 08/12, 15 trang (AI viết, chưa người đọc); nộp dạng docx. |

## Chạy lại

Môi trường: `.venv-bto` (Python 3.12) cho BTO và v1; `.venv-bev` (Python 3.13, lock `research/bess_evidence_validation/requirements.v3.lock.txt`) cho v2/v3. Trước khi chạy, đặt `TMP`, `TEMP`, `TMPDIR` = `D:\Project_3\.tmp` và `BEV_DATA_ROOT` = `D:\Project_3`.

Từ `research/bess_evidence_validation`:

```bash
python -m unittest discover -s tests -p "test_*.py"       # v1: 31 test
python -m unittest discover -s v2/tests -p "test_*.py"    # v2: 52 test
python -m unittest discover -s v3/tests -p "test_*.py"    # v3: 43 test
python run_all.py                                         # tái lập MVP v1
python tools/run_e1.py                                    # E1 trên bộ A3 (kiểm hash freeze trước)
python tools/run_cq.py                                    # câu hỏi năng lực và thời gian chạy
python demo.py                                            # demo: mở hồ sơ, kiểm tra, in finding
```

Danh sách verifier đầy đủ: master plan mục 3.3.

## Thư mục khác

- `bao_cao/BTO/`: báo cáo tuần (chưa báo cáo nào được ghi nhận đã nộp).
- `external/`: upstream BTO và dữ liệu thô, chỉ đọc, không được git theo dõi.
- Kế hoạch cũ trong `ke_hoach/` và `research/bess_evidence_validation/plan/` giữ làm lịch sử; master plan 12/11 thay thế ở chỗ mâu thuẫn.
