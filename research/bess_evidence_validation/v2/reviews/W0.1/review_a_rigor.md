# W0.1 Review A — Rigor/scope

**Ngày:** 30/10/2026  
**Verdict:** Major / conditional go as proposal

## Major findings

1. Gate/effort không có một nguồn chuẩn: 00 G0–G5/220–260h, 03 G0–G8/272h, 05 G0–G8, 06 dùng G6; V2A 80h nhưng W1–W5 ~174h.
2. Đơn vị “case” xung đột: 60–100 case vs 20–30 bundle/80–120 claim; real/reconstructed vs synthetic ≤50% mâu thuẫn số học.
3. Success criteria không đo RQ2.2; #7 chỉ “có risk–coverage”, không yêu cầu cải thiện; CIRPASS gọi external baseline dù chưa map.
4. Non-goal SoH/SoC bị rò: 01 có “SoH/capacity claim”, 02 §5.5 mở numeric estimator trong v2.
5. Advisor gate chưa có time-box/fallback; 31/12/2026 xung đột với 6–9 tháng.

## Must-fix

1. Một bảng gate/effort/case unit chuẩn duy nhất.
2. Success criteria map 1-1 với RQ2.1–2.4, bỏ single-rater-as-validated.
3. Đóng lỗ hổng SoH/SoC bằng forbidden quantity list + test/SHACL.

## Quyết định xử lý

- Đã thống nhất 00/03/05 dùng G0–G8.
- Đã định nghĩa bundle/claim/finding; target 20–30 bundle, 80–120 claim, 60–100 finding opportunities.
- Đã đổi effort thành 290h core + buffer ~350h.
- Đã bỏ numeric estimator khỏi v2; thêm forbidden quantity list.
- 31/12 chỉ giao v1 final + W0; v2 sau 31/12.
