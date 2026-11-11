# W0.5 — Review A (decision consistency, vòng 1)

**Ngày:** 30/10/2026  
**Verdict:** **MAJOR**

## Major findings

**M1 — DEC-V2-002 thiếu ràng buộc đo lường.** Target 12/12 số khớp rev.4 nhưng thiếu “≥10 real finding trải ≥3 error stratum” và “4 real bundle ở valid/provenance/comparability/conflict”; theo DEC, 10 finding dồn một stratum vẫn đạt. §3 thiếu “không chạy test/freeze trước G0.5” và “freeze sớm nhất 31/01/2027”; DEC chỉ nói không đặt ngày chính thức.

**M2 — Hai risk register chồng lấn, ID trùng nghĩa khác.** `RISK_REGISTER_V2.md` R1 = Lecu licence, `05` R1 = import drift. Các risk 05 R1/R6/R7/R8/R11/R12/R13/R15 không có trong register, không owner/status; hai file không cross-reference.

**M3 — Lỗi logic/gate trong register.**
- R1 mitigation “fallback campaign khác” mâu thuẫn G0.5a yêu cầu Lecu licence; thay campaign mà vẫn đóng gate là bypass.
- R5 gate “W5/W6.7” trái protocol §1.3: enumerator độc lập ở W1/W4; đặt trong W5 tự phá independence.
- R3/R11 trùng trigger; gate G6 quá muộn — quyết định internal phải rơi ở G0.5a/b hoặc W6.3 trước W6.5/W6.6.
- R14 gate “W0/W6” trong khi trigger 14/11 và 28/11, tức G0.5a/b.

## Minor findings

- DEC internal 16/64/48/24 thiếu 0 real pair, 8 synthetic/8 reconstructed, split 8/8.
- DEC §3 không gồm “DEC được duyệt/G0”; một Proposed không thể tự có hiệu lực.
- DECISION_LOG thiếu pending “ngày freeze/earliest 31/01/2027”, placeholder `DEC-V2-00x`.
- Register §2 bỏ R4 dù rater là lý do W0.4 conditional.
- R6 “report limitation + review” tự tham chiếu; cần G8 độc lập.
- R12 gate G2 trong khi SoH/SoC reject ở W1.6/G1; R7 thiếu W7.1/E3; R13 chỉ G8.
- 03 W0.5 output `risk_v2.md`, thực tế `RISK_REGISTER_V2.md`.

## Điểm đã đúng

- 12/12 target khớp rev.4; 20–30/80–120/60–100 chỉ là ceiling.
- Trạng thái Proposed/conditional; không mở W6; human rater; internal fallback; G6 fail.
- 14 risk đủ L/I/trigger/mitigation/owner/gate/status; tất cả Open.
- Ngày 14/11, 28/11, 28/02/2027 và 328h nhất quán 03/04/05.

## Kết luận

Không đóng W0.5. Tối thiểu: (i) bổ sung ràng buộc target + điều kiện freeze vào DEC; (ii) namespace/crosswalk register với 05 và thêm risk thiếu; (iii) sửa R1 fallback, R5 gate, gộp R3/R11, sửa R14 gate; (iv) cập nhật pending freeze date. Sau đó có thể “Done — Proposed”, vẫn không approved.
