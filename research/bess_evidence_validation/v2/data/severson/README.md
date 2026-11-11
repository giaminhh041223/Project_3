# Severson 2019 — measurement-side evidence

**Ngày kiểm:** 31/10/2026  
**Dataset:** Severson et al., *Data-driven prediction of battery cycle life before capacity degradation*, Nature Energy 4, 383–391 (2019).  
**Landing/project:** https://data.matr.io/1/projects/5c48dd2bc625d700019f3204  
**Licence:** **CC BY 4.0** — công bố trên trang project: “All data is released under CC BY 4.0” (https://creativecommons.org/licenses/by/4.0/).  
**Citation:** Severson et al. 2019; dataset via TRI / data.matr.io.

## File đã tải

| File | Kích thước | SHA-256 | Ghi chú |
|---|---:|---|---|
| `raw/2018-02-20_batchdata_updated_struct_errorcorrect.mat` | 2.022.599.329 B | `3487db505ad08b6c805f41dd0560e73b54077c76aca04f706f06e2356ccf7845` | Batch 47 cell; dùng cho pilot |
| `raw/2018-04-03_varcharge_batchdata_updated_struct_errorcorrect.mat` | 89.125.795 B | `348626d881c273847405f6cf87de4f3a998f181322d8aae2b62c3c38f0d76995` | 2 cell; `cycle_life=NaN`; không dùng cho cycle-life |
| `raw/initialdata_all.mat` | 12.611.247 B | `6749aee75bee6f6efc0218ecf7dfa58515350ded91e4dd7f6d2c447049c6680d` | MATLAB 5 opaque; chưa đọc được bằng scipy; không dùng |

**Không tải:** `FastCharge.zip` 27,9 GB (toàn bộ structured dataset). Chỉ tải file cần cho pilot; ghi rõ phạm vi.

## Cell dùng cho 3 pair

- Batch: `2018-02-20_batchdata_updated_struct_errorcorrect.mat`
- Cell index: `0` (0-based)
- Channel ID: `48`
- Policy: `5.2C(58%)-4C`
- Cycle life field: `477` cycles (80% nominal 0.88 Ah theo mô tả Lecu/Severson)
- QDischarge cycle 1: `1.1000807 Ah`
- Mean discharge voltage cycle 1 (I < −0.1 A): `2.8113698 V`
- Average temperature cycle 1: `31.711 °C`
- Discharge: 4C; chamber 30 °C; charge: fast-charge 5.2C(58%)-4C.

## Giới hạn

- Đây là measurement side; claim side ở `v2/data/lecu/claims/`.
- 3 pair chỉ từ **một cell**, một campaign; không đủ target 15 pair/10 source_native.
- `cycle_life` threshold cần đối chiếu policy trước khi dùng làm EOL chính thức; pilot dùng 80% nominal theo mô tả Lecu.
- Không suy cell→pack/BESS.
