# ACQUISITION LOG v3 — phương án C (lấy Tier A trước V1)

**Ngày mở:** 01/11/2026  
**Quyết định:** owner chọn **C** ngày 01/11/2026 — lấy dữ liệu Tier A (RPT/characterization) trước khi mở V1; **D3-7 giữ nguyên strict** cho đến khi có dữ liệu. `DEC-V3-004` (Tier A/B) **chưa có hiệu lực**, xem §5.  
**Nguyên tắc:** không tải gì khi licence chưa rõ; mỗi file phải có SHA-256 + locator + licence; không đưa file vào `v2/`.

## 1. Nguồn 1 — Oxford Battery Degradation Dataset 1 (đang tải)

| Trường | Giá trị |
|---|---|
| Landing | `https://ora.ox.ac.uk/objects/uuid:03ba4b01-cfed-46d3-9b1a-7d4a7bdf6fac` |
| File dữ liệu | `Oxford_Battery_Degradation_Dataset_1.mat` (~253,8 MB) |
| File kèm | `Readme.txt` |
| Licence | ODbL-1.0 (database) + DbCL-1.0 (contents) — theo register v2; **cần đọc Readme để xác nhận lại** |
| Có characterization | Theo mô tả study BatteryArchive: **mỗi 100 chu kỳ**, cell LCO pouch, buồng 40 °C, sạc CC‑CV + xả Artemis |
| Trạng thái | **Đã tải xong 01/11/2026** — `Oxford_Battery_Degradation_Dataset_1.mat`: 266.164.290 B, sha256 `a8f0b928f4ea77d7ba98b97194b78cc77336f2338fee8b57573d043f0cf26781`; `Readme.txt`: 5.643 B, sha256 `f04c8bdae97e98632b9daeaa7c71631990dbf5ecbf38711347fc470baefc0def` |
| Vị trí | `external/data_src/oxford_v1/full/` (đã chuyển 01/11/2026 sau khi có full-access; hash kiểm lại sau khi chuyển: khớp) |
| Việc phải làm sau khi tải | (1) SHA-256; (2) đọc Readme xác nhận licence + mô tả trường; (3) xác định định dạng MAT (v5 vs v7.3); (4) kiểm tra có segment characterization thật; (5) nếu v7.3 thì cần `h5py` |

**Tiêu chí đạt Tier A cho nguồn này:** tìm được ≥1 cell có ≥2 lần characterization, mỗi lần có dung lượng ở rate/T khai báo, tách khỏi chuỗi cycling; ghi được `cycle`, `capacity`, `rate`, `T`, `locator`.

### 1.1. Kết quả kiểm (01/11/2026) — **đạt Tier A**

Readme xác nhận: 8 cell Kokam SLPB533459H4 740 mAh, buồng 40 °C, characterization **mỗi 100 chu kỳ drive**: 1C charge/discharge (740 mA) + pseudo-OCV (40 mA), mỗi segment có `t, v, q, T`; licence ODbL-1.0 + DbCL-1.0; cite DOI dataset + Birkl 2017.

| Cell | n char | Cap 1C đầu (mAh) | Cap cuối (mAh) | EOL80 (chu kỳ drive) | Fade |
|---|---:|---:|---:|---:|---:|
| 1 | 78 | 739,1 | 560,6 | 5.800 | 24,1% |
| 2 | 73 | 734,8 | 544,9 | 5.000 | 25,8% |
| 3 | 76 | 735,1 | 565,9 | 6.300 | 23,0% |
| 4 | 47 | 734,1 | 581,2 | 4.800 | 20,8% |
| 5 | 46 | 735,3 | 456,1 | 5.000 | 38,0% |
| 6 | 46 | 732,8 | 579,0 | 4.600 | 21,0% |
| 7 | 77 | 728,7 | 582,8 | 8.000 | 20,0% |
| 8 | 76 | 727,5 | 559,0 | 6.400 | 23,2% |

- 519 dòng (cell × characterization) đã trích; script `v3/analysis/extract_oxford_rpt.py` (kiểm SHA-256 trước khi đọc) → CSV.
- Bảng đầy đủ `v3/data/oxford_rpt_capacity.csv` (519 dòng); bảng tổng hợp `v3/data/oxford_rpt_summary.csv`.
- **Cảnh báo dữ liệu:** Cell 1 có `T_min = 0,5 °C` bất thường (các cell khác 39,5–42,9 °C) — nghi lỗi cảm biến/khởi tạo, **không dùng T của Cell 1** cho claim nhiệt độ khi chưa kiểm.
- File là **MATLAB v5**, đọc bằng `scipy.io.loadmat` (không cần h5py, không cần MATLAB).

## 2. Nguồn 2 — SNL (qua BatteryArchive) — cần email

- Hiện có: `v2/data/campaign2/snl_query26_summary.json` (3 cell LFP, summary dẫn xuất, licence chưa xác minh).
- Theo mô tả study: mỗi vòng cycling có **capacity check 3 chu kỳ 0–100% SOC tại 0,5C** → đây là Tier A nếu có raw.
- BatteryArchive FAQ: dữ liệu nhiều cell/CSV đầy đủ phải **liên hệ `info@batteryarchive.org`**; không có endpoint tải hàng loạt công khai.
- Yêu cầu gửi: xem `v3/data/SNL_REQUEST.md` (mẫu email, chưa gửi — cần owner gửi từ email của anh).
- **Không** đưa SNL vào benchmark trước khi có licence + raw + hash.

## 2b. Nguồn 2b — ISU‑ILCC (đã tải, thay thế SNL làm campaign 2 chính)

| Trường | Giá trị |
|---|---|
| DOI / licence | `10.25380/iastate.22582234.v2` — **CC BY 4.0** (xác nhận qua figshare API ngày 01/11/2026) |
| Nội dung | **251 cell** 502030 NMC/graphite 250 mAh, **63 điều kiện** (charge C-rate × discharge C-rate × DoD), 30 °C, 3,0–4,2 V |
| RPT | **Mỗi 7 ngày cycling**: 2 full cycle **C/5** và **C/2** (CC/CV + CC); nhóm 30–64 có thêm **pulse test (DCIR)**; capacity fade dùng **C/5** |
| File đã tải | `RPT_json.zip` 929.406.930 B, sha256 `3d72b176…`; `README_V2.0.pdf` `46fb9832…`; `Valid_cells.csv` `099876ba…`; `capacity_fade.zip` `2dada0f5…`; `process_data.py` `ce3e0e25…` |
| Chưa tải | `Cycling_json.zip` **10,2 GB** (raw cycling từng chu kỳ) — chỉ tải khi V2/V3 cần sóng V/I |
| Kết quả trích | [isu_rpt_summary.csv] 251 cell parse từ RPT JSON; **2–80 RPT/cell** (median 17); capacity C/5 đầu **0,276–0,292 Ah**; fade median **51%** |
| Tiêu chí Tier A | **Đạt** — capacity ở 2 rate chuẩn (C/5, C/2), 30 °C, tách khỏi cycling, có locator/hash/licence |
| Vai trò | **campaign 2 chính** (lab độc lập, cell khác hoàn toàn Severson/Oxford) + Tier A; SNL còn là ứng viên bổ sung, không còn là nguồn duy nhất |

**Ghi chú kỹ thuật:** mỗi JSON là một string JSON lồng (double-encoded), các khoá: `capacity_discharge_C_5`, `capacity_discharge_C_2`, `capacity_charge_*`, `QV_*`, `start_stop_time`; script trích `v3/analysis/summarize_isu_rpt.py` chỉ đọc 6 MB đầu mỗi member (tổng 7,13 GB uncompressed nên không giải nén toàn bộ).

## 3. Nguồn 3 — không có BMS (giữ nguyên kết luận)

Đã đối chiếu 8 nhóm study BatteryArchive (01/11/2026): CALCE, HNEI, ISU‑ILCC, ORNL, Oxford, SNL, UL‑PUR, MICH — tất cả lab cycling; không có log BMS/charger + ground truth. RQ3.2 vẫn đóng; C **không** giải quyết BMS.

## 4. Sau khi có Tier A — việc gì đổi

| Có | Thì |
|---|---|
| Oxford characterization parse được | 1 nguồn Tier A (LCO pouch, 40 °C); có thể đối chiếu SoH trajectory với Severson ở mức "khác cell/khác protocol → not_comparable", không gộp |
| SNL raw + licence | campaign 2 + Tier A (0,5C check) cho 3 cell LFP |
| Cả hai | vẫn **không** mở RQ3.2; vẫn không có pack/BESS đo |
| Không parse được (v7.3 thiếu h5py) | ghi là blocker kỹ thuật, xin full-access để cài `h5py` hoặc chuyển định dạng |

## 5. Liên hệ với D3-7 / DEC-V3-004

- `DEC-V3-004` (Tier A/B) đang **Proposed**, **không có hiệu lực**. Owner chọn C → tạm **withdraw** bản này; nếu sau khi có Tier A mà vẫn muốn dùng Severson cho claim trajectory thì mở lại và ký.
- Cho đến lúc đó, D3-7 strict: claim nào cần RPT mà chỉ có Severson → `insufficient_evidence`.

## 6. Rủi ro

| Rủi ro | Giảm thiểu |
|---|---|
| Tải hỏng/thiếu byte | so `Content-Length`, tính SHA-256, ghi vào register |
| File v7.3 không đọc được bằng scipy | cài `h5py` vào target trong workspace hoặc xin full-access |
| Licence thay đổi so với register v2 | đọc `Readme.txt`, ghi lại nguyên văn vào register |
| Characterization không đúng kỳ vọng | không suy; ghi "không đạt Tier A" và giữ C mở |
| File nằm ở gốc workspace | ghi rõ trong register + chuyển khi có full-access |
