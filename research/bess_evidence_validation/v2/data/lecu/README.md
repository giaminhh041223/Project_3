# Lecu 2026 — claim-side evidence

**Ngày kiểm:** 31/10/2026  
**Bài:** Lecu, Hawizy, Groza (2026), *Reconciling Manufacturer Claims with Measured Degradation in Commercial Lithium-Ion Cells*, Batteries 12, 314. DOI: https://doi.org/10.3390/batteries12080314  
**Paper licence:** CC BY 4.0 (header bài báo).  
**Code/claim repo:** https://github.com/AlexLecu/BatteryKG — MIT License (đã tải `LICENSE`).

## File trong package

| File | Vai trò | SHA-256 |
|---|---|---|
| `LICENSE` | MIT license của repo | `62fc8ff003195323f8a9e5fcca34e8ad4278e2a1d451177d8e820693381d1f04` |
| `claims/a123_apr18650m1a.yaml` | 11 claim A123, có page/conditions | `134a5c2beeafa8c8c9de080b760aa9662985b7032b1ec374cb33265294d09e9d` |
| `claims/lg_18650hg2.yaml` | claim LG 18650HG2 | `823881d1fc5ece1c0af27bfd3814cdf8e341259f8e7535b8213afadf667631fb` |
| `claims/panasonic_ncr18650b.yaml` | claim Panasonic NCR18650B | `b54521a24fdb4057b2063de14ec0b7f7964794994b1ca84d9b55a8b320b73446` |

Nguồn raw:
- `https://raw.githubusercontent.com/AlexLecu/BatteryKG/main/data/claims/a123_apr18650m1a.yaml`
- `https://raw.githubusercontent.com/AlexLecu/BatteryKG/main/data/claims/lg_18650hg2.yaml`
- `https://raw.githubusercontent.com/AlexLecu/BatteryKG/main/data/claims/panasonic_ncr18650b.yaml`
- `https://raw.githubusercontent.com/AlexLecu/BatteryKG/main/LICENSE`

Paper local (không đưa vào package):
- `tmp/lecu2026/paper.txt` — SHA-256 `02c2996075715fc50e5c940551bb237321e14437eb7b08e6a01cb602077aef00`
- `tmp/lecu2026/paper.pdf` — SHA-256 `ddd514dfebed0ce386e2f16c3ac27abfa194d1e66e0b6e9fdc82e1811702fe8e`

## Giới hạn

- Đây là **claim side** (datasheet claims), không phải measurement side.
- Severson 124-cell raw data chưa tải; licence/terms chưa xác minh.
- Chưa có 3 claim-vs-measurement pair; chưa được ghi vào `pair_register.csv`.
- MIT license của repo áp dụng cho code/claim annotations; không tự động áp dụng cho dữ liệu Severson/HUST/Attia/SNL.
