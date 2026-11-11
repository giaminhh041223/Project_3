# W0.5 — Review resolution

**Ngày:** 30/10/2026  
**Bản:** `RISK_REGISTER_V2.md`, `DEC-V2-002`, `DEC-V2-003`, `DEC-V2-004`, `DECISION_LOG.md`  
**Trạng thái:** Done — Proposed; G0/G0.5 vẫn mở.

## 1. Đối chiếu review

| Vấn đề | Cách sửa | Trạng thái |
|---|---|---|
| DEC thiếu ≥3 error stratum, 4 real bundle placement | DEC-V2-002 §1 thêm hai ràng buộc; §3 thêm G0 approval, freeze condition, earliest date, internal detail | Đã sửa |
| Namespace R1–R15 trùng 05 | Register dùng `RK-V2-01..18`; 05 §2 đổi thành bảng crosswalk; register-of-record ghi rõ | Đã sửa |
| Thiếu risk campaign independence/origin inflation/tolerance | Thêm RK-V2-02, 04, 18; pair_register có `source_origin`, `independence_statement`, `tolerance_preregistered` | Đã sửa spec/data schema |
| R5/R8 không owner/giờ | Thêm W4.7 enumerator 6h (IR), W6.9 B3-S2 4h (R); tổng 338h | Đã sửa WBS |
| Gate/close mismatch | Register tách Entry gate / Final close; RK-V2-07 close W6.6; RK-V2-09 W7.1; RK-V2-06 W6.3; RK-V2-17 G0.5a/b + effort log | Đã sửa |
| Salt/downgrade là decision pending | DEC-V2-003 freeze procedure; DEC-V2-004 downgrade tự động; DECISION_LOG cập nhật | Đã sửa |
| Licence chain/circular labels | RK-V2-01 tách paper/data; RK-V2-09 cấm output Lecu làm label; G0.5a pilot §2.2 + source_native | Đã sửa |
| R6/R13 chỉ “ghi rõ” | RK-V2-14 gắn G8 checklist; RK-V2-16 gắn E6 clean replay + licence review | Đã sửa |
| 03 W0.5 path/acceptance | W0.5 output `RISK_REGISTER_V2.md`; 18 risk; review 2 agent | Đã sửa |
| Internal chi tiết thiếu | DEC-V2-002 §3 ghi 16/64/48/24, 0 pair, 8/8, 8 synthetic/8 reconstructed | Đã sửa |
| Rater COI | G0.5a second rater độc lập, không advisor COI | Đã sửa |

## 2. Điều vẫn mở

- G0 advisor chưa duyệt.
- G0.5a/b chưa đóng; 0 pair; chưa có rater tên.
- Enumerator/B3-S2/freeze.py chưa implement; mới có task.
- Salt/freeze date chưa tạo; DEC-V2-003 ghi rõ.

## 3. Trạng thái đóng

W0.5 đóng ở mức **Done — Proposed**: risk register/decision log có, review 2 vòng, crosswalk 05; không phải approval, không đóng G0/G0.5.

## 4. Việc tiếp theo

- W1 chỉ mở sau G0.
- G0.5a: 3 pair pilot + rater + 30h (14/11/2026).
- G0.5b: campaign 2 + 3 pair + external checks (28/11/2026).
