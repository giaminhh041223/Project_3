# W0.5 — Review B (risk coverage, vòng 1)

**Ngày:** 30/10/2026  
**Verdict:** **MAJOR**

## Major findings

**M1 — Xung đột namespace với 05.** Register dùng R1–R14 nhưng nội dung khác 05 §2 (15 risk); bỏ coverage confound, tolerance, unit conversion, provenance, reproducibility. Cùng ID có thể “đóng” theo 05 nhưng mở theo register.

**M2 — Thiếu risk campaign 2 không độc lập.** Data register ghi HUST/Attia/SNL “per Lecu”, không URL gốc/hash; Attia có thể trùng Severson. R2 chỉ bắt “không tải được”, R10 chỉ overlap trong split. Nếu measurement lấy từ bảng harmonized Lecu, §2.2(3) bị vi phạm.

**M3 — Thiếu risk origin inflation và source_native do tolerance.** R3/R11 chỉ đếm, không kiểm pair đạt §2.2(1)–(4), không chặn nâng reconstructed/published thành `real_measured_pair`, không chặn chọn tolerance/context sau khi xem data.

**M4 — R5/R8 mitigation không owner/giờ.** 03 không có task enumerator độc lập; R5 owner R mâu thuẫn “độc lập”; không có task/giờ B3-S2; R8 close phụ thuộc deliverable không tồn tại.

**M5 — Gate/close mismatch.** R4 gate G0.5a nhưng close cần IAA report; R7 gate G0.5a nhưng close cần hold-out audit; R3 close thiếu ≥4 bundle/≥2 campaign/synthetic cap; R14 close “gate dates hoặc descope” không phải điều kiện; R5/R8 ghi W5/W6 là package; salt là decision pending nhưng nằm ở R9; R3/R11 khẳng định internal fallback trong khi log ghi downgrade chưa quyết định.

**M6 — R1/R7 licence chain và circularity nhãn.** R1 gộp licence paper CC BY với licence measurement; 10/15 pair phụ thuộc Severson license blank. R7 chỉ chặn baseline/cell, không chặn dùng phân tích discrepancy của Lecu làm nhãn source_native.

**M7 — R6/R13 chỉ “ghi rõ”.** “Report limitation” và “review” không có artifact/gate fail.

## Minor findings

- R10 gộp campaign overlap (không tránh được) với cell/record trùng (fatal); tách.
- Tất cả status “Open” dù R1–R4/R11 đã materialized; thêm Materialized/Blocking.
- L/I thấp: R5, R9, R8, R14.
- 03 W0.5 acceptance “10 risk”, path `risk_v2.md`, không khớp 14 risk/`RISK_REGISTER_V2.md`; không có review artifact.
- R2 close 3 pair nhưng W6.2 cần 5; R1 fallback không re-base 10+5; R4 không nêu COI advisor-rater.

## Điểm đã đúng

- Phủ đúng trục chính: licence, campaign, scarcity, rater, enumerator, circular, rule-count, freeze, leakage, overclaim, scope, package, effort.
- §4 và nguyên tắc “risk không phải bằng chứng” tốt; không biến conditional thành approved; nêu 0 pair.
- G0.5a/b, internal contingency, stop rules khớp protocol.

## Kết luận

Không đóng W0.5. Tối thiểu: hợp nhất register với 05; thêm risk campaign independence/origin inflation/tolerance; sửa gate/close; tách decision salt/downgrade; gán task/giờ enumerator và B3-S2; G0.5a bổ sung pilot đạt §2.2 + ≥1 source_native; có review resolution; cập nhật 03.
