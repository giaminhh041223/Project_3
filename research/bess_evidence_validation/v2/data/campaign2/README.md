# Campaign 2 — SNL LFP candidate

**Ngày:** 31/10/2026  
**Nguồn:** BatteryArchive SNL study (Preger et al. 2020 candidate), LFP 18650 1.1 Ah.  
**Landing:** https://www.batteryarchive.org/snl_study.html  
**Truy vấn:** `https://database.batteryarchive.org/api/queries/26/results` (Energy and Capacity Decay).  
**Licence:** **chưa xác minh**; trang study không nêu licence; cần DOI gốc/terms trước khi dùng làm gate.

## Cell và giá trị

| Cell ID | T | SOC | C-rate | First cap (Ah) | First V (V) | EOL80 (cycle) |
|---|---:|---|---:|---:|---:|---:|
| SNL_18650_LFP_25C_0-100_0.5/1C_a | 25 | 0–100 | 0.5/1C | 1.032696 | 3.216867 | 2344 |
| SNL_18650_LFP_25C_0-100_0.5/2C_a | 25 | 0–100 | 0.5/2C | 1.036584 | 3.220295 | 2197 |
| SNL_18650_LFP_15C_0-100_0.5/1C_a | 15 | 0–100 | 0.5/1C | 1.030089 | 3.178430 | 2186 |

Nguồn giá trị: `snl_query26_summary.json` (hash `6d3373bf99176222031e6fecb935185ea48bbe09f7f044265acd9e66ddc2497b`), lấy từ query 26; **không phải raw file**.

## Trạng thái

- 3 pair candidate: `pair_candidates.csv`.
- 0 exact overlap với Severson cell đã biết (`2018-02-20:c48`), nhưng chỉ audit 3 cell; chưa audit toàn bộ 86 SNL/124 Severson.
- `real_measured_finding=no` vì chưa có raw file + licence/hash.
- G0.5b vẫn **NO-GO**; chỉ là candidate, không được tính vào target.

## Điều kiện để thành pair thật

1. Xác minh licence/DOI gốc của SNL.
2. Tải raw time-series/cycle file hoặc file gốc có hash.
3. Audit đủ 86 SNL vs 124 Severson: 0 cell trùng.
4. Ghi locator raw + hash; review theo §2.2.
