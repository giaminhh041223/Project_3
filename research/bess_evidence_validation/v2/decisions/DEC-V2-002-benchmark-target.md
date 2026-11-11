# DEC-V2-002 — Benchmark target binding và điều kiện

**Ngày:** 30/10/2026  
**Trạng thái:** Proposed — conditional trên G0.5; chưa approved  
**Người đề xuất:** R  
**Liên quan:** `v2/protocol/benchmark_protocol_v2.md` rev.4; `v2/reviews/W0.4/`; `plan/v2/04_DATA_EVALUATION.md`

---

## 1. Quyết định

Áp dụng target binding cho benchmark v2:

| Hạng mục | Giá trị |
|---|---:|
| Bundle | 20 (8 dev / 12 test) |
| Claim | 80 (50 positive + 30 negative) |
| Expected finding | 60 |
| Real measured pair | ≥15 (10 Severson/Lecu + 5 campaign 2) |
| Real measured finding | ≥10, bắt buộc `source_native`, trải ≥3 error stratum |
| Real measured consistent pair | ≥5 |
| Real measured bundle | ≥4, ở valid/provenance/comparability/conflict |
| Independent campaign | ≥2 |
| Non-synthetic bundle | ≥10 |
| Synthetic bundle | ≤10 (target 9) |
| Real + reconstructed claim | ≥20 |

Không dùng 20–30/80–120/60–100 làm gate; đó chỉ là planning ceiling.

## 2. Lý do

- v1 chỉ có fixture verification; không có external validity.
- W0.3 register ghi 0 real measured pair; Oxford chỉ `source_recorded`.
- W0.4 qua hai vòng review MAJOR; rev.4 sửa opportunity universe, real measured pair, origin/stratum, IAA và freeze spec.
- Target 15 pair/10 source_native/5 consistent buộc benchmark phải có dữ liệu thật và cả negative thật, không chỉ lỗi cài.

## 3. Điều kiện

Target chỉ có hiệu lực khi:

1. G0: advisor chấp nhận scope và DEC này; trước đó chỉ là Proposed.
2. G0.5a: Lecu licence + 3 pair pilot đạt §2.2 + second rater tên + 30h (mục tiêu 14/11/2026).
3. G0.5b: campaign 2 + 3 pair pilot + de la Vega/Pylontech/CIRPASS check (mục tiêu 28/11/2026).
4. W6.1/W6.2 mở rộng lên 10+5 pair.
5. Freeze JCS/salt/hash trước test outcome; không chạy test/freeze trước G0.5.
6. Freeze sớm nhất 31/01/2027; working assumption 28/02/2027.

Nếu không đạt: internal contingency 16 bundle/64 claim/48 finding/24 negative, 0 real pair, 8 synthetic/8 reconstructed, 8 dev/8 test; không gọi target/external; G6 fail. Downgrade tự động theo `DEC-V2-004-downgrade-rule.md`.

## 4. Không quyết định

- Không phê duyệt v2 là validated/approved.
- Không đặt ngày freeze chính thức; working assumption 28/02/2027.
- Không mở W6.
- Không thay thế human second rater bằng AI.
- Không đưa SoH/SoC vào v2.

## 5. Hệ quả

- W0.4 đóng ở mức “Done — Proposed (spec), conditional”.
- W1 chỉ mở sau G0; W6 chỉ sau G0.5.
- Báo cáo phải ghi rõ target là binding conditional, không phải kết quả đã đạt.
- Mọi thay đổi target sau freeze phải có decision mới và deviation log.

## 6. Liên kết

- `v2/protocol/benchmark_protocol_v2.md`
- `v2/reviews/W0.4/review_resolution.md`
- `v2/decisions/RISK_REGISTER_V2.md`
- `plan/v2/03_WORK_PACKAGES.md`
- `plan/v2/05_GATES_RISKS_REPRO.md`
