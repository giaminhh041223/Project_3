# DEC-004 — Code freeze

**Ngày:** 28/10/2026  
**Trạng thái:** Accepted cho MVP snapshot  
**Code version:** `bev-1.0.0`

## Quyết định

- Freeze code tại package `BEV-BESS_MVP_2026-10-28.zip`.
- Chỉ sửa blocker nếu clean replay fail.
- Không thêm target rule/bundle trước khi external validation.

## Bằng chứng

- 15/15 unittest pass.
- Clean replay từ ZIP: B3 20/20 finding, F1 1.0000.
- Manifest SHA-256 và ZIP hash được ghi trong `results/`.
