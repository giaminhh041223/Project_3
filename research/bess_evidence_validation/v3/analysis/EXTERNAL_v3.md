# V5.1 — Dữ liệu ngoài: tìm, tải, và giới hạn của so sánh ngoài

**Ngày:** 01/11/2026  
**Trạng thái:** **V5.1 Done — Proposed (mô tả ngoài, KHÔNG phải validation).**  
**Artefact:** `external/data_src/nasa_pcoe/`, `external/data_src/lecu_batterykG/`, `v3/data/nasa_cells.csv`, `v3/analysis/extract_nasa.py`; register thêm `NASA_PCOE`, `LECU_KG_EXTERNAL`.

## 1. Đã tìm và tải được

| Nguồn | Nội dung | Licence | Dùng được cho |
|---|---|---|---|
| **NASA PCoE** (Battery Aging ARC, FY08Q4) | **4 cell** 18650 2 Ah: B0005/B0006/B0007/B0018; **132–168** chu kỳ xả; **EIS 53–278 lần** (Re/Rct) | NASA public data; **điều khoản không ghi rõ trên archive** → chỉ dùng nội bộ, không tái phân phối | dataset ngoài, khác lab/khác cell/khác protocol; EIS cho claim điện trở |
| **Lecu BatteryKG** (repo MIT, paper CC BY) | gold claims Samsung INR18650‑25R; **second annotator** cho a123/lg/panasonic; snapshot Severson edges; exp11 results | repo MIT; paper CC BY; **measurement raw bị gitignore** | corpus claim‑side + tham chiếu IAA của họ; **không** có measurement đi kèm |

## 2. NASA — kết quả mô tả (external, không nhãn)

| Cell | n xả | Capacity đầu → cuối (Ah) | Fade | EOL80 (chu kỳ) | EIS |
|---|---:|---:|---:|---:|---:|
| B0005 | 168 | 1,8565 → 1,3251 | 28,62% | 101 | 278 |
| B0006 | 168 | 2,0353 → 1,1857 | 41,75% | 61 | 278 |
| B0007 | 168 | 1,8911 → 1,4325 | 24,25% | 124 | 278 |
| B0018 | 132 | 1,8550 → 1,3411 | 27,71% | 75 | 53 |

- Nguồn: `NASA_Battery_Data_Set.zip` 209.708.670 B, sha256 `82302a7d…`; giải nén FY08Q4 → 4 `.mat` (MATLAB v5, đọc bằng scipy), script `v3/analysis/extract_nasa.py`, bảng `v3/data/nasa_cells.csv`.

## 3. So sánh protocol (quan trọng hơn con số)

| Nguồn | Cell | Rate xả | Nhiệt độ | Chuỗi | Tier theo D3‑7 |
|---|---|---|---|---|---|
| Severson | 1,1 Ah A123 | **4C** | 29–35 °C | per‑cycle 4C | **B** (in‑protocol) |
| Oxford | 0,74 Ah Kokam | 1C (characterization) | 40 °C | checkpoint 100 chu kỳ | **A** |
| ISU‑ILCC | 0,25 Ah pouch | C/5, C/2 (RPT) | 30 °C | checkpoint 7 ngày | **A** |
| NASA | 2 Ah 18650 | 1C mỗi chu kỳ | ~24 °C | per‑cycle 1C + EIS định kỳ | **B** cho capacity, **resistance-evidence** cho điện trở (EIS), KHÔNG phải Tier A |

## 4. V5.1 nói được gì / không nói được gì

**Nói được:** engine mô tả được một dataset ngoài hoàn toàn (NASA) — EOL80 61–124 chu kỳ, fade 24–42% — và có nguồn cho claim điện trở (EIS). Đây là **external dataset comparison**, không phải external validation.

**Không nói được:** NASA **không có nhãn claim**, Lecu **không có measurement** → **không thể** tính accuracy/F1 ngoài benchmark V4; không được gọi "external validity" hay "validated".

**Việc còn thiếu để V5.1 thành so sánh finding‑level:** một bộ claim ngoài có nhãn (hoặc SNL 86‑cell raw + licence để tự tạo claim). Đã có mẫu email SNL (`v3/data/SNL_REQUEST.md`), chưa gửi.

## 5. Đề xuất

1. Giữ V5.1 ở mức mô tả; ghi rõ trong báo cáo là **chưa có external validation**.
2. Nếu muốn finding‑level: gửi email SNL (BatteryArchive) xin 86‑cell raw + licence; hoặc dùng NASA để kiểm **resistance claim** (EIS) như một case ngoài.
3. Không trộn NASA/Lecu vào benchmark V4 đã freeze; nếu thêm, phải `FRZ-V3-002`.

## 6. Tìm nguồn mở không cần xin (01/11/2026)

| Nền tảng | Kết quả | Dùng được? |
|---|---|---|
| **Hugging Face** | `Battery-Life/BatteryLife_Processed` (MIT, **~92 GB**, 1455 pkl + `Life labels/*.json` cho 19 bộ: CALCE, SNL, HNEI, Stanford, ISU‑ILCC…). **Tải file labels bị 401 Unauthorized** dù card MIT → coi là gated, cần tài khoản/đồng ý trên HF (không phải email) | **Gần nhất** cho nhãn cycle‑life, nhưng chưa tải được |
| **GitHub** | `Ruifeng-Tan/BatteryLife` chỉ có `dataset/seen_unseen_labels/cal_for_test*.json` (chia split), **không** có life labels | Không đủ |
| **figshare (CC BY 4.0)** | `33968602` BESS degradation matrix (CSV 1,7 KB); `32101523` SIT_Battery_Data (Data.zip **4,3 GB** + README); `32787192` EIS lithium‑ion capacitor (MAT 6,2 MB + manual) | **Mở, tải được**, nhưng không phải bộ claim có nhãn |
| **Kaggle** | cần API token/đăng nhập | Chưa kiểm |
| **Zenodo API** | 403 với request không token | Chưa kiểm |

**Kết luận:** không tìm được bộ **claim + measurement + nhãn** mở hoàn toàn. Gần nhất là BatteryLife (gated HF) — nếu anh chấp nhận đăng nhập HF và đồng ý điều khoản, có thể tải `Life labels` + pkl cell (300–450 MB/cell) để làm external EOL check mà **không cần email**.
