# W0.1 — Review resolution

**Ngày:** 30/10/2026  
**Trạng thái:** Proposed (chưa approved)  
**Kết quả review:** 2 reviewer major/conditional → đã sửa các must-fix.

## Các sửa chính

| Vấn đề | Sửa |
|---|---|
| Gate/effort lệch | Thống nhất G0–G8; G0.5a/G0.5b; 300h core + ~360h buffer; W0 16h; W1 44h; W6 66h; V2A ~194h |
| “Case” mơ hồ | Bundle/claim/finding định nghĩa; 20–30 bundle, 80–120 claim, 60–100 finding |
| Real-data overclaim | ≥20 real/reconstructed claim, trong đó ≥10 real measured; single-rater chỉ exploratory |
| CIRPASS/Single-rater | CIRPASS chỉ structural mapping; single-rater không validated |
| SoH/SoC leakage | Forbidden quantity list; v2 reject SoC/SoH; numeric estimator chỉ v3; `SOC window` là context, không phải state |
| G0 rỗng | G0 fail-closed: advisor approval bắt buộc; nếu không, chỉ W0.1–W0.5 |
| 31/12 | Chỉ giao v1 final + W0.1–W0.5 + pins/data register; W0.6/G0.5 có thể sang 01/2027 |
| IAA | 20–30% double annotation; raw agreement; κ nếu đủ n; κ<0.6 adjudicate |

## Open items (không chặn W0.1 Proposed)

- Advisor chưa xác nhận G0.
- Lecu/de la Vega/Pylontech/CIRPASS chưa verify (G0.5a/b).
- IR hours commitment chưa có.
- W0.1 không được gọi approved.

## Verdict

W0.1 có thể đóng ở trạng thái **Proposed**; W0.2/W0.3 được làm; W1 chờ G0/G0.5.
