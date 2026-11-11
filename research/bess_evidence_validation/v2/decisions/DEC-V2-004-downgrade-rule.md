# DEC-V2-004 — Downgrade rule khi G0.5 fail

**Ngày:** 30/10/2026  
**Trạng thái:** Proposed — áp dụng tự động nếu điều kiện xảy ra  
**Liên quan:** `DEC-V2-002-benchmark-target.md`, `v2/protocol/benchmark_protocol_v2.md` §2.3/§12

---

## 1. Quyết định

Nếu một trong các điều kiện sau không đạt trước W6.4:

- G0.5a hoặc G0.5b fail;
- <15 real measured pair;
- <10 source_native real finding;
- <5 consistent pair;
- <4 real measured bundle;
- <2 campaign độc lập;

thì tự động chuyển sang **internal benchmark**:

| Hạng mục | Internal |
|---|---:|
| Bundle | 16 |
| Claim | 64 |
| Finding | 48 |
| Negative | 24 |
| Real measured pair | 0 |
| Synthetic bundle | 8 |
| Reconstructed bundle | 8 |
| Dev/Test | 8/8 |

Không cần decision mới để downgrade; chỉ ghi trigger + ngày trong `v2/TASK_STATUS.md` và report.

## 2. Hệ quả

- G6 fail.
- Không gọi “external validity”, “validated”, “real-data benchmark”.
- Target 20/80/60/30 không bị hạ; chỉ dùng internal contingency.
- Nếu sau đó có dữ liệu, phải tạo decision mới để quay lại target; không tự động.

## 3. Không áp dụng

- Không downgrade chỉ vì kết quả benchmark xấu.
- Không downgrade để tránh báo cáo negative result.
- Không dùng synthetic thay real pair.
