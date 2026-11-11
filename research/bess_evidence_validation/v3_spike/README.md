# v3.0 spike — mô tả SoH theo giai đoạn trên batch Severson 2018-02-20

**Ngày:** 31/10/2026  
**Trạng thái:** exploratory spike, **không phải benchmark, không phải validation, không tạo v3 claim**.  
**Mục đích:** trả lời câu hỏi "có thể mô tả theo giai đoạn được không, và cần mô hình dữ liệu gì" trước khi viết WBS v3.

## 0. Ranh giới

| Là | Không là |
|---|---|
| Phép mô tả trên 47 cell, 26.904 dòng summary + 12 trace V/I (4 cell × 3 giai đoạn) | Benchmark, tập claim, hay kết quả validation |
| Dùng để thiết kế data model + định nghĩa SoH/SoC cho v3 | Không thay thế 3 pair đã đăng ký ở v2 (`pair_register.csv`) |
| SoH theo **dung lượng**; SoC **tái tạo** từ coulomb count (§3.5) | Không có **SoC đo**/BMS, không dQ/dV, không EIS |

Không sửa gì trong `v2/`. Cell index 0 ở đây trùng cell của pilot W0.6 (channel 48, `cycle_life` 477, Q₁ 1.1000807 Ah) — dùng làm anchor đối chiếu, không sửa pair.

## 1. Dữ liệu và anchor

| Trường | Giá trị |
|---|---|
| File | `v2/data/severson/raw/2018-02-20_batchdata_updated_struct_errorcorrect.mat` (2.022.599.329 B) |
| SHA-256 | `3487db505ad08b6c805f41dd0560e73b54077c76aca04f706f06e2356ccf7845` |
| Licence | CC BY 4.0 (Severson et al. 2019, data.matr.io) |
| Cell / dòng | 47 cell, 26.904 dòng summary (min 101, max 1.252 chu kỳ/cell) |
| Policy label | 20 nhãn khác nhau (gồm biến thể `VarCharge-*`, `(SLOWCYCLE)`, `-newstructure`) |
| Anchor tự kiểm | `cycle_life`=477, Q₁=1.1000807, T̄₁=31.711, 496 dòng, channel=48 → **5/5 pass** (`out/meta.json`) |

`channel_id`/`barcode` trong file là uint32 đóng gói kiểu MATLAB; spike chỉ lấy thành phần số (channel 48, cell_seq 1), không giải mã chuỗi — ghi rõ để không ai đọc nhầm thành barcode thật.

## 2. Cách tính (hai định nghĩa SoH, cố ý để lộ độ nhạy)

- **D1 — ngưỡng danh định:** SoH_k = Q_k / 1.1 Ah; EOL khi SoH < 0.8 (đúng quy ước tạo ra `cycle_life` của dataset).
- **D2 — tỉ lệ tham chiếu:** SoH_k = Q_k / Q₁; EOL khi < 0.8; MOL khi < 0.9.
- Giai đoạn: BOL = chu kỳ 1–100; MOL = tới ngưỡng 90%; EOL = ngưỡng 80%.
- Tốc độ: hồi quy tuyến tính trên SoH theo chu kỳ, quy về **%/100 chu kỳ**; "tăng tốc" = |slope cuối| / max(|slope đầu|, 0.1%/100) — có sàn, ghi trong `out/stage_stats.json`.
- Charge time: trung bình 50 chu kỳ đầu vs 50 chu kỳ cuối, từ `chargetime` (phút).

## 3. Kết quả

### 3.1 Tổng quan

| Chỉ số | Giá trị |
|---|---|
| Cell có `cycle_life` xác định | 39/47 (8 cell không có: 4 `VarCharge-*`, 4 `(SLOWCYCLE)`) |
| `cycle_life` min / median / max | 392 / 472 / 1.186 chu kỳ |
| Cell đạt 80% trong dữ liệu | 39 (khớp đúng nhóm có `cycle_life`) |
| Chu kỳ đạt SoH 90% (D2) | n=44, median 400,5 |
| Chênh lệch EOL giữa D1 và D2 | median 2 chu kỳ, **max 35 chu kỳ** |

### 3.2 Ảnh chụp theo giai đoạn (SoH D2, phân vị trên các cell còn sống ở chu kỳ đó)

| Chu kỳ | n | p10 | median | p90 |
|---:|---:|---:|---:|---:|
| 100 (BOL) | 47 | 0,993 | **1,002** | 1,012 |
| 200 (BOL/MOL) | 45 | 0,983 | **0,998** | 1,012 |
| 400 (MOL/EOL) | 44 | 0,828 | **0,915** | 0,995 |

Đọc: trong 200 chu kỳ đầu, **mọi cell fast-charge đều còn ≥98% ở p10** — "giai đoạn bình thường" gần như phẳng và không phân biệt được protocol; khác biệt chỉ lộ ra quanh chu kỳ 400 (p10 0,83 so với p90 1,00).

### 3.3 Tốc độ suy giảm và độ cong

| Chỉ số | median | p10–p90 |
|---|---:|---|
| Fade sớm (chu kỳ 10–100) | **+0,003 %/100** (gần như 0) | — |
| Fade muộn (100 chu kỳ trước EOL) | **−0,127 %/100** | — |
| Hệ số tăng tốc | **20,8×** | 3,5×–111× |
| Charge time BOL → EOL | 10,18 → 17,45 phút (**+7,40**) | — |

Ba hệ quả trực tiếp: (a) một tốc độ fade tuyến tính duy nhất là không bảo vệ được; (b) charge time trôi mạnh theo tuổi cell dù protocol không đổi — tín hiệu quan sát được nhưng **bị nhiễu bởi chính dung lượng**, không dùng làm nhãn; (c) đuôi phân bố rất rộng (111×) nên mọi ngưỡng stage phải khai báo theo cell/stratum.

### 3.4 Ba cell đại diện

| Cell (channel) | Policy | `cycle_life` | Chu kỳ 90% | SoH@100 | SoH@200 | SoH@400 | Fade sớm → muộn (%/100) | Tăng tốc | Charge BOL→EOL (phút) |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| 19 (67) | 6C(60%)-3C | 392 | 354 | 1,002 | 1,001 | 0,787 | +0,001 → −0,155 | 137× | 10,18 → 17,10 |
| 16 (64) | 4.8C(80%)-4.8C | 472 | 413 | 0,999 | 0,996 | 0,912 | −0,002 → −0,127 | 62× | 10,17 → 18,36 |
| 34 (82) | 5.6C(26%)-4.5C-newstructure | 1.186 | 1.060 | 0,998 | 0,995 | 0,987 | −0,006 → −0,061 | 9,9× | 10,04 → 20,00 |

## 3.5 SoC tái tạo từ trace V/I (12 chu kỳ: 4 cell × BOL/MOL/EOL)

**Giả định (bắt buộc đọc trước khi dùng số):** SoC = Q(t)/Q_charge_của_chu_kỳ, với Q lấy từ cột `Qc` (Ah tích luỹ do chính dataset ghi), và giả định **mỗi lần sạc bắt đầu ở 0%**, mỗi lần xả bắt đầu ở 100% dung lượng *của chu kỳ đó*. Đây là SoC **tái tạo**, không phải SoC đo; dataset không có BMS/ground truth. Trace chỉ lấy 12 chu kỳ (không đọc toàn bộ curve).

### 3.5.1 Kiểm chứng nhãn protocol ở BOL — 4/4 khớp trong 0,65 điểm

| Cell | Policy | Nhãn | Cơ chế khớp | Đo được | Δ điểm |
|---|---|---:|---|---:|---:|
| 0 | 5.2C(58%)-4C | 58% | chuyển 5,2C→4,0C | 58,07% | +0,07 |
| 19 | 6C(60%)-3C | 60% | chuyển 6,0C→3,0C | 60,65% | +0,65 |
| 16 | 4.8C(80%)-4.8C | 80% | kết thúc pha nhanh (hai rate bằng nhau) | 80,54% | +0,54 |
| 34 | 5.6C(26%)-4.5C-newstructure | 26% | chuyển 5,6C→4,5C | 26,27% | +0,27 |

### 3.5.2 Cấu trúc một lần sạc (BOL) — và điểm mấu chốt về "58%"

`5.2C → 58%` · `4C → ~80%` · nghỉ · `1C → 3,6 V` · CV đến 100%. Vậy **pha nhanh chỉ phủ 0→~80% SoC; 20% cuối là đuôi 1C+CV chung cho mọi protocol**. Điểm chuyển rate nằm ở **cùng một lượng điện tích tuyệt đối** qua các giai đoạn:

| Cell | Ah tại điểm chuyển (BOL → MOL → EOL) | Độ lệch |
|---|---|---:|
| 0 | 0,6361 → 0,6361 → (không còn chuyển) | 0,0000 Ah |
| 19 | 0,6601 → 0,6601 → (không còn chuyển) | 0,0000 Ah |
| 34 | 0,2801 → 0,2801 → 0,2801 | 0,0000 Ah |

Hệ quả: con số % trong tên protocol được tham chiếu về **một dung lượng cố định (BOL)**, không phải % dung lượng còn lại. Vì thế cùng một điểm chuyển, khi cell già đi, lại ứng với % cao hơn trên dung lượng hiện tại (cell 34: 26,3% → 31,7% ở EOL). Đây là lý do phải khai báo **cơ sở tham chiếu SOC** trước khi so sánh claim fast-charge.

Một điểm định nghĩa nữa: dòng đặt đo được là 5,2 / 6,0 / 4,8 / 5,6 A và 4,0 / 3,0 / 4,5 A — khớp đúng C-rate **nếu lấy 1,0 Ah làm chuẩn**, trong khi Q₁ đo được là 1,06–1,10 Ah. Nghĩa là "5.2C" trong tên protocol tương đương ~4,7–4,9C trên dung lượng đo (sai lệch 5–10%). Claim fast-charge phải khai báo cả **đơn vị C-rate**, không chỉ con số.

### 3.5.3 Giai đoạn lão hóa: pha nhanh sụp thành CV

| Cell | SoC khi chạm 3,6 V (BOL → MOL → EOL) | Thời gian từ đầu sạc đến 3,6 V (phút) | CV (phút) |
|---|---|---|---:|
| 0 | 95,99 → 95,45 → **32,47** | 24,4 → 23,6 → **3,1** | 18,2 → 17,4 → 30,1 |
| 19 | 96,36 → 95,79 → **18,75** | 24,2 → 23,3 → **1,5** | 17,7 → 17,0 → 32,6 |
| 16 | 96,23 → 73,48 → **45,61** | 24,4 → 9,0 → **4,7** | 20,0 → 31,0 → 25,8 |
| 34 | 97,73 → 98,21 → **76,19** | 19,0 → 17,9 → **7,5** | 7,7 → 5,4 → 8,9 |

BOL: cell nhận dòng cao đến ~96% SoC rồi mới chuyển CV. EOL: 3/4 cell **mất hẳn bước chuyển rate** và chạm 3,6 V khi mới 19–46% SoC — từ đó trở đi chỉ còn CV. Nói cách khác, ở EOL **"fast charge" không còn được thực thi như thiết kế**; so sánh "hành vi fast-charge" giữa BOL và EOL là so sánh hai chế độ sạc khác nhau, trừ khi claim khai báo đúng cửa sổ SOC đạt được.

Độ nhạy của mẫu số: ở BOL, đổi mẫu số (Qc / Qd / 1,1 Ah) lệch 0,45–0,81 điểm; ở EOL cell 34 lệch **6,33 điểm** — mẫu số càng quan trọng khi cell đã suy giảm.

## 4. Điều này nói gì về v3 (và không nói gì)

**Nói được:**
1. Dữ liệu lão hóa **đủ để dựng trajectory** (47 cell, ~400–1.250 chu kỳ/cell) và **phân tầng được** BOL/MOL/EOL nếu định nghĩa SoH được freeze trước.
2. Định nghĩa SoH **không trung tính**: đổi từ ngưỡng danh định sang tỉ lệ Q₁ lệch tới 35 chu kỳ ở EOL → v3 phải chốt D1/D2 trong scope, không để mỗi rule tự chọn.
3. "Giai đoạn bình thường" chỉ phẳng trong ~200 chu kỳ đầu; muốn so sánh fast-charge ở giai đoạn đó thì **cần cỡ mẫu lớn**, vì khác biệt nằm trong nhiễu giữa cell.
4. 8/47 cell không có `cycle_life` và 20 nhãn policy → nếu gộp tất cả để tính "tuổi thọ trung bình" là **trộn stratum life-test với protocol-test**; benchmark v3 phải khai báo stratum như v2 đã làm.
5. **SoC tái tạo kiểm được protocol**: nhãn % khớp điểm chuyển rate (4/4, Δ ≤ 0,65 điểm) và điểm chuyển nằm ở **Ah tuyệt đối không đổi** qua các giai đoạn → "58%" là % của dung lượng tham chiếu, không phải % dung lượng còn lại. Đồng thời pha nhanh co lại theo tuổi (SoC tại 3,6 V: median 96,3% → 39,0%), nên stage-aware comparison bắt buộc khai báo cửa sổ SOC đạt được.

**Không nói được:**
- **SoC đo**: §3.5 tái tạo SoC từ coulomb count với giả định SoC đầu = 0 và mẫu số = dung lượng chu kỳ; không có BMS/ground truth để kiểm chứng sai số tích luỹ, không có nghỉ dài để tái cân bằng, và chỉ 12 chu kỳ được đọc. Vì vậy không được trích như SoC của cell, càng không được dùng để suy SoC của module/pack. DEC-V2-001 vẫn đúng: track SoC cần BMS/charger + ground truth.
- **Loại lão hóa** (LLI/LAM/SEI...): không thể từ summary hoặc từ 12 trace; cần half-cell, dQ/dV, EIS, post-mortem — và term ontology tương ứng hiện **chưa pin được** (EDO là stub, A3/A5 của W1.4).
- **Nhân quả theo protocol**: 20 policy khác nhau, mỗi policy 1–vài cell, không có replicate đủ để tách protocol khỏi cell-to-cell variance.

## 5. Tái lập

```bash
# h5py cài ngoài workspace (không đụng v2); nếu đã có h5py thì bỏ PYTHONPATH
PYTHONPATH="C:\Users\ADMIN\AppData\Local\Temp\h5py_pkgs" python v3_spike/extract_summary.py
PYTHONPATH="C:\Users\ADMIN\AppData\Local\Temp\h5py_pkgs" python v3_spike/analyze_stages.py
PYTHONPATH="C:\Users\ADMIN\AppData\Local\Temp\h5py_pkgs" python v3_spike/extract_traces.py
python v3_spike/soc_stage.py
```

`extract_summary.py` và `extract_traces.py` từ chối chạy nếu SHA-256 sai; `extract_traces.py` còn đối chiếu `Qc/Qd` của từng trace với summary (12/12 pass) nên không thể đọc lệch chu kỳ.

## 6. File

| File | Nội dung |
|---|---|
| `extract_summary.py` | Đọc 47 summary qua object-ref, assert anchor, xuất CSV |
| `analyze_stages.py` | SoH D1/D2, stage, fade, charge-time; xuất bảng + stats |
| `extract_traces.py` | Chọn 12 chu kỳ (4 cell × BOL/MOL/EOL), xuất trace + cross-check Qc/Qd |
| `soc_stage.py` | SoC tái tạo, phát hiện chuyển rate/CV, kiểm nhãn protocol |
| `out/cells_summary.csv` | 26.904 dòng (cell × chu kỳ) |
| `out/stage_table.csv` | 47 dòng, một dòng/cell |
| `out/stage_stats.json` | Số liệu tổng hợp + định nghĩa metric |
| `out/trace_manifest.json` | Provenance + cross-check 12 trace |
| `out/traces/*.csv` | 12 trace (t, I, V, T, Qc, Qd, SoC tái tạo) |
| `out/soc_stage_table.csv` | 12 dòng: điểm chuyển rate, ngưỡng 3,6 V, CV, cơ sở SoC |
| `out/soc_stats.json` | Kiểm nhãn BOL, hằng số Ah, sụp pha nhanh, độ nhạy mẫu số |
| `out/meta.json` | Provenance, anchor, caveat |
