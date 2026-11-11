# EVIDENCE_DEPTH v3 — đào sâu register "0 nguồn RPT / 0 nguồn BMS"

**Ngày:** 01/11/2026  
**Phạm vi:** V0.2 (data register) + D3-7 (evidence tối thiểu) — **không** mở V1, không tạo claim.  
**Câu hỏi:** register v3 khai **0 nguồn RPT** và **0 nguồn BMS/ground truth**. Đây là thiếu dữ liệu thật, hay là lệch định nghĩa? Và có thể giải bằng artefact nào?

## 0. Cách kiểm (tái lập được)

| Việc | Lệnh / file |
|---|---|
| Cấu trúc & rate của Severson | `v3_spike/out/traces/*.csv` (12 trace) + `out/cells_summary.csv` |
| Cấu trúc Oxford cục bộ | `scipy.io.loadmat` trên `external/data_src/oxford_v1/exampledc_c1/ExampleDC_C1.mat` |
| SNL candidate | `v2/data/campaign2/snl_query26_summary.json` |
| Mô tả study & điều kiện test | BatteryArchive, trang Studies (truy cập 01/11/2026) |

## 1. Severson 2018-02-20 — có capacity check mỗi chu kỳ, **không có RPT**

Đo trực tiếp từ 12 trace (4 cell × BOL/MOL/EOL), không suy từ README:

| Đại lượng | Giá trị đo |
|---|---|
| Dòng xả (plateau) | **4,0 A** ở **12/12 trace** (cell ~1,07–1,11 Ah ⇒ ~3,6–3,7C trên dung lượng đo; ~4C trên 1,0 Ah) |
| Cut-off xả | 2,0 V |
| Dòng sạc | 5,2 A (bước 1) → 4,0 A/3,0 A/4,5 A (bước 2) → 1C + CV |
| Nhiệt độ cell trong trace | 29,0–34,6 °C (buồng điều khiển) |
| Dung lượng xả cuối đời trong trace | 0,8817 / 0,8846 / 0,8876 / 0,8810 Ah (4 cell ở chu kỳ EOL) |

Trường summary của dataset chỉ có `QDischarge, QCharge, IR, Tavg, Tmin, Tmax, chargetime, cycle` — **không có trường loại test/checkpoint**, tức không có chu kỳ nào được đánh dấu là reference/characterization.

**Kết luận:** Severson có phép đo dung lượng **lặp lại mỗi chu kỳ ở 4C, cùng cut-off 2,0 V, trong buồng điều nhiệt** — đây là điều kiện **lặp lại được trong nội bộ protocol**, nhưng **không phải RPT** (không có phép đo tham chiếu độc lập ở rate chuẩn 1C/C‑rate, không có pulse resistance/EIS định kỳ). Vì vậy:
- Dùng được cho **trajectory/fade/stage/cycle-life trong cùng protocol** (so sánh tương đối).
- **Không** dùng được cho claim dung lượng tuyệt đối, so sánh datasheet 1C, hay so sánh khác protocol — trừ khi khai báo và hiệu chỉnh rate (hiện không có phép đo 1C để hiệu chỉnh).

## 2. Oxford — RPT **đã có trong workspace** (tải 01/11/2026)

File cục bộ `ExampleDC_C1.mat` chỉ có 2 segment: `ch` (840 điểm, q max **345,19 mAh**) và `dc` (3.145 điểm, dòng tới **−4.998,73 mA**, T **39,9–41,1 °C**). Đây là **một duty-cycle Artemis**, không phải chuỗi lão hóa, không có characterization.

**Cập nhật 01/11/2026:** đã tải dataset gốc `Oxford_Battery_Degradation_Dataset_1.mat` (266.164.290 B, sha256 `a8f0b928…`; Readme `f04c8bda…`) và kiểm: 8 cell Kokam 740 mAh, characterization **mỗi 100 chu kỳ** (1C 740 mA + pseudo-OCV 40 mA) ở 40 °C, 46–78 lần characterization/cell, 519 dòng dữ liệu, EOL80 4.600–8.000 chu kỳ drive, fade cuối 20,0–38,0%. Chi tiết ở `v3/data/ACQUISITION_LOG.md` §1.1 và `v3/data/oxford_rpt_summary.csv`.

Hệ quả: Oxford **đã là Tier A** (dung lượng 1C/40 °C, tách khỏi cycling), không còn là "chưa tải". Vẫn **không** dùng để so trực tiếp với Severson (khác cell, khác rate, khác protocol) — chỉ dùng cho claim Tier A trong chính nó, hoặc làm mốc "reference measurement" khi so sánh có khai báo.

## 3. SNL (campaign 2) — có capacity check 0,5C, nhưng mới có summary dẫn xuất

- `snl_query26_summary.json`: 3 cell LFP 18650; xả cycling 1C/2C; 25 °C và 15 °C; `eol80_cycle` 2.186–2.344; 14.140–18.162 dòng; **licence chưa xác minh**, **raw chưa có**.
- Theo mô tả study trên BatteryArchive: mỗi vòng cycling gồm **capacity check 3 chu kỳ 0–100% SOC tại 0,5C** → SNL **có RPT-like ở 0,5C** trong raw, nhưng query 26 chỉ trả chuỗi cycling, **không trả các dòng capacity check**.

Hệ quả: SNL là **ứng viên Tier A số 2** cho campaign 2; muốn dùng phải có raw + licence (BatteryArchive yêu cầu email để lấy CSV đầy đủ).

## 4. BMS / SoC ground truth — không phải "chưa tìm", mà là **không có trong lớp dữ liệu này**

Đã đối chiếu 9 nguồn register + danh sách study của BatteryArchive (CALCE, HNEI, ISU‑ILCC, ORNL, Oxford, SNL, UL‑PUR, MICH):

- Tất cả là **lab cycling** (cycler + buồng nhiệt), không có log BMS/charger từ xe hay hệ thống thực.
- HNEI trên BatteryArchive là **18650 lab, 1,5C, 100% DOD**, không phải dữ liệu EV/BMS (giả thuyết "HNEI có BMS" không đúng với mô tả study).
- Không nguồn nào có **SoC đo** kèm ground truth; mọi thứ hiện có là **điện lượng tích lũy** (coulomb count) do cycler ghi.

**Kết luận:** RQ3.2 (SoH/SoC ước lượng) **không thể mở** bằng dữ liệu công khai trong phạm vi đã kiểm. Đây là kết luận dữ liệu, không phải thiếu nỗ lực tìm. Muốn mở phải có đối tác cho log BMS + phép đo capacity độc lập — nằm ngoài 31/12/2026.

## 5. Vậy "0 nguồn RPT" nghĩa là gì?

Không phải "không có phép đo tham chiếu nào trên đời", mà là:

1. **Nguồn duy nhất đang dùng được ngay (Severson) không có RPT** — chỉ có capacity check 4C mỗi chu kỳ.
2. **Oxford đã có RPT trong workspace** (tải 01/11/2026); **SNL có RPT-like (0,5C) nhưng chưa có raw/licence**.
3. **Không nguồn nào có BMS** — khác bản chất với (1)/(2).

Vì D3-7 viết "summary + RPT" như một điều kiện duy nhất, nó biến (1) thành `insufficient_evidence` cho **mọi** claim trajectory — dù dữ liệu Severson thừa sức trả lời câu hỏi trajectory. Đó là **lệch định nghĩa**, không phải thiếu dữ liệu.

## 6. Ba phương án (chờ owner chọn; chưa phương án nào được áp dụng)

### Phương án A — tách 2 mức evidence (khuyến nghị)

- **Tier A — reference measurement:** capacity ở rate/T/cut-off chuẩn khai báo (RPT 0,5C/1C, characterization định kỳ), tách khỏi cycling.
- **Tier B — in-protocol capacity check:** capacity mỗi chu kỳ ở đúng rate/T/cut-off của protocol đang chạy (Severson 4C/2,0 V/29–35 °C).
- Map theo loại claim: trajectory/fade/stage/knee/cycle-life **trong cùng protocol** → Tier B đủ, nhãn `evidenceTier: B`; dung lượng tuyệt đối / so datasheet 1C / so khác protocol → **Tier A bắt buộc**; claim về điện trở → cần EIS/pulse (không có).
- Hệ quả: RQ3.1 chạy được trên Severson ngay; mọi claim Tier B bị gắn nhãn và không được gọi "capacity at 1C"; số claim Tier A hiện = **0** (đúng sự thật).
- Cần: `DEC-V3-004` sửa D3-7 (bản dự thảo đã soạn, chưa ký).

### Phương án B — giữ nguyên D3-7 strict

- Mọi claim trajectory trên Severson → `insufficient_evidence` (**100%** claim RQ3.1 hiện có thể tạo ra).
- Chỉ còn Oxford/SNL nếu tải được raw → nhưng khi đó vẫn không có BMS, nên RQ3.1 thu hẹp còn 1 cell Oxford hoặc 3 cell SNL, cỡ mẫu không đủ stratum.
- Không sai về kỷ luật, nhưng v3 gần như không có kết quả dương; benchmark sẽ toàn `insufficient`.

### Phương án C — mua dữ liệu Tier A trước khi làm V1 (**owner chọn 01/11/2026**)

- Tải Oxford full (đã xong: 266.164.290 B, 8 cell, characterization mỗi 100 chu kỳ) → có Tier A thật.
- Xin SNL raw qua BatteryArchive + xác minh licence (email, không tự động) — mẫu ở `v3/data/SNL_REQUEST.md`.
- Hệ quả: có Tier A cho Oxford; **vẫn không giải quyết BMS**; chưa có campaign 2 cho đến khi SNL trả lời.
- Trạng thái C: **Oxford xong — SNL chờ email**. D3-7 giữ strict; `DEC-V3-004` chưa có hiệu lực.

## 7. Khuyến nghị

**A + C song song:** áp dụng Tier A/B ngay để V1 không bị chặn (A), đồng thời mở một việc dữ liệu riêng để tải Oxford/xin SNL (C) — nhưng C **không** là điều kiện của V1. RQ3.2 đóng đến khi có BMS.

Lý do: A là thay đổi **định nghĩa evidence**, thực hiện trước khi có bất kỳ outcome nào, nên không phải chọn định nghĩa theo kết quả; B trung thực nhưng làm mất chính câu hỏi RQ3.1; C một mình không giải quyết được vấn đề Tier B (vẫn cần định nghĩa) và phụ thuộc bên ngoài.

## 8. Điều gì sẽ đổi kết luận

| Nếu | Thì |
|---|---|
| Tải được Oxford + xác nhận characterization | Có Tier A cho 1 nguồn; vẫn cần A để phân biệt Tier A/B trong cùng benchmark |
| SNL raw + licence xác nhận | Campaign 2 + Tier A (0,5C check) khả dụng |
| Có đối tác cho log BMS + capacity check độc lập | Mở RQ3.2; khi đó cần DEC riêng, không tự mở |
| Severson có chu kỳ RPT ẩn (kiểm lại toàn bộ 47 cell) | Phải sửa kết luận §1; hiện chỉ kiểm 12 trace + cấu trúc summary |

## 9. Giới hạn

- Kết luận "4C" dựa trên **12/12 trace có sẵn** và cấu trúc summary; chưa đọc toàn bộ 47 × ~500–2.300 chu kỳ (file 2,02 GB).
- Oxford: đã đọc **characterization** (519 dòng), **chưa** đọc chuỗi drive-cycle từng chu kỳ (dataset không có trong file này; chỉ có characterization).
- SNL: mô tả lấy từ trang Studies của BatteryArchive ngày 01/11/2026; **chưa** có raw để đối chiếu.

## 10. Cập nhật 01/11/2026 — owner chọn C, đã tải Oxford

- Oxford **đã tải và kiểm**: 266.164.290 B, sha256 `a8f0b928f4ea77d7ba98b97194b78cc77336f2338fee8b57573d043f0cf26781`; 8 cell; 519 dòng characterization; script `v3/analysis/extract_oxford_rpt.py` kiểm hash trước khi đọc; bảng `v3/data/oxford_rpt_summary.csv`; log `v3/data/ACQUISITION_LOG.md`. File đã chuyển vào `external/data_src/oxford_v1/full/`, hash sau khi chuyển khớp.
- Hệ quả cho §5: "0 nguồn RPT" **không còn đúng cho Oxford** — register đã đổi `OXFORD_V1` sang `rpt-local-verified`, `evidence_tiers.csv` sang Tier A (local). Severson vẫn Tier B.
- D3-7 **giữ strict**; `DEC-V3-004` (Tier A/B) **withdrawn**. BMS vẫn đóng.

## 11. Cập nhật 01/11/2026 (chiều) — campaign 2 đã có: ISU‑ILCC

- Tải và kiểm **ISU‑ILCC**: DOI `10.25380/iastate.22582234.v2`, **CC BY 4.0** (figshare API), 251 cell 502030 NMC/graphite 250 mAh, 63 điều kiện, 30 °C; RPT **mỗi 7 ngày** ở **C/5 và C/2**; nhóm 30–64 có pulse test (DCIR).
- `RPT_json.zip` 929.406.930 B, sha256 `3d72b176…`; 2–80 RPT/cell (median 17); capacity C/5 đầu 0,276–0,292 Ah; fade median 51%; bảng `v3/data/isu_rpt_summary.csv`; script `v3/analysis/summarize_isu_rpt.py`.
- Ý nghĩa: §3 (SNL là ứng viên campaign 2 duy nhất) **không còn đúng** — ISU là campaign 2 chính; SNL thành nguồn bổ sung. §4 (BMS) **không đổi**: ISU là lab cycling, không có BMS/SoC đo.
- Chưa tải `Cycling_json.zip` (10,2 GB) vì V2/V3 hiện chỉ cần RPT; sẽ tải khi cần sóng V/I từng chu kỳ.
