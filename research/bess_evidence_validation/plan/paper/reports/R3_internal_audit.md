# R3 — Audit kỹ thuật nội bộ nhánh v3 (bess_evidence_validation)

Ngày audit: 2026-11-11. Auditor: agent (đọc code + chạy lại phân tích). Phạm vi: `D:\Project_3\research\bess_evidence_validation` (v3/, v3_spike/), dữ liệu `D:\Project_3\external\data_src\`.

**Ràng buộc đã tuân thủ:** chỉ đọc trên `D:\Project_3`. Mọi script có ghi file (evaluate_v3, rev2_eol_stage, soc audit, extract_oxford, summarize_isu) KHÔNG chạy nguyên trạng: tôi chạy bản sao `v3/` trong scratchpad (`...\scratchpad\sbx\v3`) hoặc scratch script import hàm gốc rồi ghi vào `...\scratchpad\out\`. Unittest chạy trực tiếp trên nhánh với `PYTHONDONTWRITEBYTECODE=1`. Đã kiểm sau cùng: không file nào dưới `D:\Project_3\research\bess_evidence_validation` hoặc `external` có mtime trong 3 giờ qua; 5 thư mục `__pycache__` trong v3/ là cũ (01–02/11, 31/10), không do tôi tạo.

Quy ước nhãn: **[REPRODUCED]** = tôi chạy và ra cùng số; **[DIFFERENT]** = tôi chạy và ra số khác; **[CLAIMED, NOT REPRODUCED]** = chưa/không chạy lại được.

Môi trường: system `python` 3.13; numpy 2.4.6, scipy 1.14.1 (cảnh báo "NumPy >=1.23.5 và <2.3.0 required for this SciPy"), pandas 2.3.3, jsonschema 4.26.0, rdflib 7.6.0, pyshacl 0.40.1 import được. **h5py KHÔNG có** (xem §2, Severson).

Thư mục scratch: `C:\Users\ADMIN\AppData\Local\Temp\claude\c3016dc4d923b475\5550f9a6-ce93-4a46-a77d-2e7b22f86f00\scratchpad\` (viết tắt `SCR\`). Script của tôi: `SCR\r_soc_oxford.py`, `SCR\r_isu.py`, `SCR\r_pilot.py`, `SCR\r_checks.py`. Output: `SCR\out\pilot_table.csv`, `SCR\out\pilot_summary.json`, `SCR\out\isu_parse_audit.csv`, `SCR\out\isu_rpt_series.json`, `SCR\out\oxford_soc_audit_rerun.csv`, `SCR\out\oxford_capacity_rerun.csv`.

---

## 0. Tóm tắt trung thực

- Các con số "đo" thật sự tái lập được: D1↔D2 trên Severson (39 cell, median 2, max 35), SoC audit Oxford (24/24 dòng trùng), Oxford 8 cell/519 dòng, ISU 251 cell/2–80 RPT, conformance 48/48 và slot-baseline 0,875, 40 unit test pass.
- Các con số **sai hoặc gây hiểu lầm** phát hiện thêm: (i) `summarize_isu_rpt.py` cắt mảng tại dấu `]` đầu tiên → **40/251 cell ISU có n_rpt và fade sai**; median RPT đúng là **19** (không phải 17), fade median C/5 đúng **52,79%** (không phải 51,05%); (ii) "D1↔D2 đổi EOL ở 2/6 cell" là **artefact của trajectory benchmark bị lấy mẫu thưa (22 điểm, bước 25 chu kỳ)**: trên chuỗi đầy đủ cả 6/6 cell đều đổi (1–35 chu kỳ); (iii) "C/2 chưa chứng minh" nay **đã sai** (C/2 có trong cả 251 file), nhưng ánh xạ cell→điều kiện (C-rate/DoD) **vẫn thiếu**.
- Nghiên cứu "verdict-instability" khả thi nhưng KHÔNG chạy được qua rule engine hiện tại: ngưỡng EOL/stage, nominal D1 (1,1 Ah) và quy tắc reference là hằng số cứng; dung sai EOL "5" là đơn vị chỉ số bất kể chu kỳ/RPT-slot/drive-cycle. Ước tính 45–85 giờ (trung tâm ~60 h) để thành phân tích pre-registered tái lập được.

---

## 1. Tái lập các con số headline

### 1a. Độ nhạy định nghĩa SoH (D1 vs D2)

| Con số | Claimed | Obtained | Kết luận |
|---|---|---|---|
| Spike: D1 vs D2 đổi EOL "tới 35 chu kỳ (median 2) trên 39 cell" | max 35, median 2, n=39 | n=39, median \|Δ\|=2, max \|Δ\|=35 (D2 = Q/Q chu kỳ 1, đúng như spike). Với D2 = Q/mean(3 chu kỳ đầu) (định nghĩa freeze v3) cũng ra median 2, max 35. Phân phối Δ có dấu: [-35,-22,-8,-8,-7,-6,-6,-6,-5,-4,-4,-4,-4,-3,-3,-2×6,-1×7,0×4,+1×3,+2×4] | **[REPRODUCED]** với caveat dưới |
| D1 (Q/1,1 Ah <0,8) trùng `cycle_life` của dataset | "đúng quy ước" | 39/39 trùng tuyệt đối | [REPRODUCED] — nhờ đó D1 chính là quy ước của dataset |
| `rev2_eol_stage.py`: "D1↔D2 đổi EOL ở 2/6 cell" | 2/6 | Chạy bản sao: `eol=4/4 stage=6/6 d1d2_flips=2` | Số khớp **[REPRODUCED]** nhưng **không có ý nghĩa**, xem dưới |

**Caveat quan trọng 1 (nguồn Severson):** `.mat` v7.3 cần `h5py`; system python không có; thư mục `C:\Users\ADMIN\AppData\Local\Temp\h5py_pkgs` là bản cài hỏng (thiếu file biên dịch). Do đó tôi **không đọc lại raw Severson**; dùng `v3_spike/out/cells_summary.csv` (26.904 dòng, 47 cell; sha256 `7019a201…` khớp `SEV_SUMMARY_SHA` trong `build_benchmark_v3.py:38`). Nghĩa là Severson là "tái lập từ bảng dẫn xuất đã hash", không phải từ raw.

**Caveat quan trọng 2 (rev2 2/6 là artefact):** các bundle benchmark Severson là chuỗi thưa (`build_benchmark_v3.py:78-79`: chu kỳ 1,2,3 + bội số 25, cắt 24 điểm). Trên chuỗi thưa, EOL chỉ chạm ở 2 cell; "flip" là **censor flip** (D1 chạm ngưỡng, D2 chưa chạm), vd T3-sev-2: D1=425, D2=None. Trên chuỗi đầy đủ cùng 6 cell: D1 vs D2(mean3) = 477/476, 491/489, 424/430, 472/476, 392/396, 1186/1221 → **6/6 khác nhau** (|Δ| = 1…35). Ngoài ra "EOL 4/4" chỉ là 2 cell × 2 claim (do chỉ 2 cell chạm EOL trong chuỗi thưa); claim nhãn "good" được sinh bằng chính `observed_eol` nên mang tính tautology.

Lệnh: `SCR\r_checks.py` (phần 1, 2); `cd SCR\sbx; PYTHONPATH=SCR\sbx python v3/bench/rev2_eol_stage.py` (bản sao).

### 1b. SoC audit (OCV-lookup vs coulomb count, Oxford)

| Claimed | Obtained | Kết luận |
|---|---|---|
| median \|Δ\| 3,34–11,31 điểm %; 24 dòng; median-of-medians 6,12 | 24 dòng; min 3,34; median-of-medians 6,12; max 11,31; **24/24 dòng trùng `v3/data/oxford_soc_audit.csv`** (so cột median_abs_delta_pct); SHA dataset khớp | **[REPRODUCED]** |

Lệnh: `SCR\r_soc_oxford.py` (import `soc_reconstruction_audit` bằng importlib, gọi `row_for`, ghi vào `SCR\out\`; script gốc ghi `v3/data/...` mặc định nên không chạy nguyên trạng).
Giới hạn diễn giải (không phải lỗi tái lập): (a) "3,34–11,31" là **khoảng của 24 median**, không phải phân phối sai số; (b) OCV là pseudo-OCV 40 mA, còn so với xả 1C → phần lớn Δ là quá thế do dòng (hiệu ứng đã biết), không phải "sai số tra OCV" tổng quát; (c) xu hướng theo tuổi bị lẫn với chuẩn hoá theo dung lượng từng segment; (d) 8 cell cùng hóa học/cùng điều kiện, mỗi cell 3 điểm.

### 1c. ISU-ILCC

| Claimed | Obtained | Kết luận |
|---|---|---|
| 251 cell | 251 file trong `RPT_json.zip` (238 Release 1.0 + 13 Release 2.0), khớp `Valid_cells.csv` 251/251; 63 nhóm (G#), 3–4 cell/nhóm; SHA zip khớp | [REPRODUCED] |
| RPT 2–80, median 17 | Chạy lại logic gốc (`head_capacity`): 2 / 17 / 80 (khớp 251/251 `isu_cells.csv`). **Nhưng parse đúng (đếm cả slot, xử lý `[]` lồng nhau): 2 / 19 / 80** | số gốc tái lập, **nhưng SAI** do bug parse |
| fade median 51% | gốc 51,05%; đúng 52,79% (C/5); C/2: 60,64% | **[DIFFERENT]**; 40 cell có fade_pct sai >0,05 điểm |
| capacity C/5 đầu 0,276–0,292 Ah | 0,2762–0,2921 (median 0,2836) | [REPRODUCED] |
| "C/5 và C/2" | C/2 có trong **cả 251 file**, cùng số slot hợp lệ với C/5; tỉ số C/2÷C/5 đầu: 0,924–1,006 (median 0,977); README_V2.0.pdf (Fig.1) ghi RPT C-rate 0,2C và 0,5C, 100% DoD, 30 °C | review cũ "C/2 chưa chứng minh" **đã lỗi thời**: C/2 hiện diện. Nhưng repo **không có artefact nào chứa số C/2** (script chỉ đọc `capacity_discharge_C_5`, `summarize_isu_rpt.py:24`) |

**Bug (mới):** `summarize_isu_rpt.py:33-37` và bản sao trong `build_benchmark_v3.py:47-49` lấy `]` đầu tiên sau `[`. Trong mảng dung lượng, RPT thiếu được lưu là list rỗng `[]` (xem `process_data.py` của ISU: `if type(c)==list`). Với 40 cell (nhóm ≥20; 35 cell có slot trống ở vị trí 5, 5 cell ở 5/24/25) mảng bị cắt ở khoảng 5 phần tử: n_rpt, cap_last, cap_min, fade_pct sai. Bundle benchmark G1–G6 **không** bị ảnh hưởng (nhóm <20 không có slot trống), nhưng toàn bộ `v3/data/isu_rpt_summary.csv` và `v3/data/campaign2/isu_cells.csv` có 40 dòng sai. Output đúng: `SCR\out\isu_parse_audit.csv`.

**Ánh xạ cell→điều kiện (C-rate/DoD):** còn thiếu. Tìm thấy: nhóm suy ra được từ ID (`G10C3` → nhóm 10) và `isu_cells.csv` không có cột nhóm; README chỉ ghi khoảng (C-rate 0,5–3,0C, DoD 4–100%) trong hình, **không có bảng nhóm→(sạc, xả, DoD)**; `Cycling_json.zip` (10,2 GB, chưa tải) hoặc bài arXiv 2307.08382 mới chứa. Benchmark b-01…b-06 (G1–G6 C1) đặt `protocol` rỗng. Nghĩa là "63 điều kiện" hiện là nhãn mô tả, không phải biến phân tích. Ngoài ra trục thời gian của RPT là **slot hàng tuần** (nhóm 20–64 có thêm RPT 0,5 tuần), không phải chu kỳ.

### 1d. Oxford

| Claimed | Obtained | Kết luận |
|---|---|---|
| 8 cell, 519 dòng characterization 1C/40 °C | 8 cell, 519 dòng; 519/519 `capacity_mah_1c` trùng `oxford_rpt_capacity.csv`; SHA khớp; số char/cell: 78,73,76,47,46,46,77,76; T_chamber 39,5–42,99 °C | **[REPRODUCED]** |
| 1C | File chỉ có t,v,q,T mỗi segment; "1C=740 mA" là từ Readme, không kiểm trực tiếp (không có dòng) | [CLAIMED từ Readme] |
| Cảnh báo | Cell 1 T_min = 0,52 °C (bất thường), đã được repo ghi chú | xác nhận |

### 1e. Conformance 48/48 và slot-classifier 0,875 (`v3/bench/evaluate_v3.py`)

Chạy bản sao: `claims=48 conformance=1.0 slotBaseline=0.875 overlap=[] dup=False`; perStatus: consistent 12/12, inconsistent 12/12, comparable 6/6, insufficient_evidence 18/18; coverage 0,625; abstainReasons {MISSING_POINT:12, TIER_B_ABSOLUTE:6}. **[REPRODUCED]**.
Ý nghĩa: 48/48 là tự khớp với nhãn dựng từ cùng dữ liệu; slot baseline chỉ đọc đuôi claimId đã được 42/48. Không có claim `not_comparable` nào trong benchmark chính, không có `conflict`. Không được trích như accuracy. "52/54 với POL v1.0.0" và "54/54": **[CLAIMED, NOT REPRODUCED]** (bộ 54 claim đã bị thay bằng bộ 48).

### 1f. Số test

`python -m unittest discover -s v3/tests -p "test_*.py"` (từ gốc nhánh, `PYTHONDONTWRITEBYTECODE=1`): **Ran 40 tests, OK** (22 trong test_rules_v3.py, 18 trong test_trajectory_stage.py). Tài liệu ghi "17/17" (V2) và "35" (V3) — không khớp 40. Tổng "116 (29 v1 + 52 v2 + 35 v3)": **[CLAIMED, NOT REPRODUCED]** (không chạy v1/v2; v2/tbox đang sửa dở).

---

## 2. Kiểm kê dữ liệu cho bài báo

| Dataset | Cell load được hôm nay | Hóa học/định dạng | Chuỗi theo cell | Metadata điều kiện theo cell | Licence ghi trong register | Phân phối bảng/hình dẫn xuất | Blocker |
|---|---|---|---|---|---|---|---|
| **Severson 2018-02-20** | 47 (39 chạm 80%; 8 không có cycle_life: 4 VarCharge, 4 SLOWCYCLE). Raw: **không đọc được trong môi trường này** (cần h5py); bảng dẫn xuất `cells_summary.csv` đọc được | A123 APR18650M1A LFP/graphite 1,1 Ah; MAT v7.3 (HDF5) | Capacity xả/sạc **mỗi chu kỳ** (4C, 2,0 V), IR, Tavg/Tmin/Tmax, chargetime; không RPT, không dQ/dV | Nhãn policy sạc (20 nhãn khác nhau, vd `5.2C(58%)-4C`) trong `meta.json`; T 29–35 °C; rate xả 4C | CC BY 4.0 | Được (kèm ghi nguồn) | h5py không có trong môi trường/lock; raw 2 GB; không RPT → chỉ Tier B (trong-protocol); varcharge 2 cell cycle_life=NaN; `initialdata_all.mat` không đọc được |
| **Oxford v1** | 8 | Kokam SLPB533459H4 740 mAh LCO/graphite pouch; MAT v5 (scipy) | Characterization mỗi 100 chu kỳ drive: dung lượng 1C + pseudo-OCV 40 mA, có t/v/q/T; 46–78 điểm/cell; không có chuỗi từng chu kỳ trong file | Mọi cell cùng điều kiện (40 °C, Artemis) → không có tương phản điều kiện | ODbL-1.0 (DB) + DbCL-1.0 (nội dung) | Hình = "Produced Work" (ghi nguồn); bảng dẫn xuất là Derivative Database → **share-alike ODbL** (đọc từ điều khoản, không phải tư vấn pháp lý; cần xác nhận) | n=8, không tương phản điều kiện; Cell 1 T bất thường; 1C là từ Readme |
| **ISU-ILCC** | 251 (RPT) | 502030 NMC/graphite 250 mAh pouch; JSON lồng 2 lớp trong zip | RPT hàng tuần: capacity C/5 và C/2 (+QV); 2–80 RPT; không có chuỗi từng chu kỳ (Cycling_json 10,2 GB chưa tải) | Chỉ ID nhóm; **bảng nhóm→điều kiện không có**; 30 °C cố định | CC BY 4.0 (xác nhận qua figshare API theo log; tôi không kiểm lại) | Được (ghi nguồn) | Parse bug (§1c); thiếu mapping điều kiện; trục thời gian là slot tuần; trộn Release 1.0/2.0 |
| **NASA PCoE** | 4 (B0005/6/7/18) | 18650 2 Ah; MAT v5 | Capacity xả 1C **mỗi chu kỳ** (132–168), EIS định kỳ, có Temperature_measured, Current_measured trong từng chu kỳ | 4 cell, T ambient 24 °C | **Không ghi rõ** | **Không** cho đến khi rõ điều khoản | Licence; chỉ 4 cell; không phải RPT capacity |
| SNL query 26 | 0 file thô; 3 cell bản tóm tắt dẫn xuất | LFP 18650 | Tóm tắt (first cap, EOL80) | 25/15 °C | chưa xác minh | Không | Raw + licence chưa có |
| BatteryLife | 0 (chỉ README 3,9 KB) | — | — | — | MIT trên thẻ nhưng tải 401 (gated) | — | Gated |
| Lecu BatteryKG / Lecu 2026 | 0 cell | claim-side (YAML/JSON) | Không có measurement | — | MIT / CC BY | Được | Không phải dữ liệu đo |
| HUST, Attia | 0 | chưa tải | | | chưa xác minh | | |

Tổng cell có chuỗi capacity dùng được ngay: **310** (Severson 47 từ bảng dẫn xuất, Oxford 8, ISU 251, NASA 4); **306** nếu loại NASA (licence).

---

## 3. Khả thi nghiên cứu "verdict-instability"

### 3.1 Trục định nghĩa đã chuyển được bằng tham số/policy trong code

| Trục | Chuyển được? | Vị trí (file:dòng) | Số cell có thể chạy với dữ liệu hiện có |
|---|---|---|---|
| Định nghĩa SoH D1/D2 | **Một phần**: hàm `soh()` có tham số `definition` (`v3/model/trajectory.py:105-112`), `eol_v3.evaluate` đọc `claim["definitionUsed"]` (`eol_v3.py:25`). Nhưng nominal D1 là hằng toàn cục 1,1 Ah (`trajectory.py:21`) và `eol_v3.py:17` hard-code `/1.1` (không dùng hằng); `fade_v3.py` không hỗ trợ D1 (đọc `p["soh"]` đã đóng băng) | Severson 47 (39 chạm EOL); Oxford/ISU/NASA cần nominal theo cell (0,74/0,25/2,0 Ah) → phải sửa code |
| Quy tắc chu kỳ tham chiếu | **Không**: `KIND_METHOD` cố định (`trajectory.py:22`), `build_reference` cứng 3 chu kỳ đầu/checkpoint đầu (`:85-102`) và `validate_record` **từ chối** reference khác (`:64-67`, mã REFERENCE_NOT_FIRST). So sánh chỉ kiểm bằng nhau chuỗi `method` (`comparability_v3.py:36-41`) | 310 (sau khi refactor) |
| Ngưỡng EOL | **Không qua policy**: hằng `EOL_SOH = 0.80` (`eol_v3.py:12`) và `EOL_BELOW` (`stage.py:13`); `policy_v3.json` không có mục EOL/stage | 310 |
| Ngưỡng stage | Không: `BOL_ABOVE=0.90`, `EOL_BELOW=0.80` (`stage.py:12-13`), dùng cả trong `classify_stage` (`:24-29`) và rev2 (`rev2_eol_stage.py:43,45` hard-code 0,90/0,80) | 310 |
| Evidence tier | **Có**: trường `evidenceTier` của record; `fade_v3.py:35` (TIER_B_ABSOLUTE); `tierMismatchComparable` trong policy (`policy_v3.json`, dùng ở `comparability_v3.py:71-76`). Gán tier theo dataset là tĩnh (`v3/data/evidence_tiers.csv`) | Severson (B), Oxford/ISU (A), NASA (B) |
| Dung sai (tolerance policy) | **Có**: `load_policy()` (`policy.py:18-23`) và tham số `policy` ở `fade_v3.evaluate(…, policy)` (`:23-24`), `comparability.compare(…, policy)` (`:18-19`). Riêng EOL: chỉ `fade.relativeTolerance` + hằng `max(5, …)` (`eol_v3.py:34`) **không phải tham số và không có đơn vị** | 310 |
| Cơ sở/cửa sổ SOC | **Chỉ so sánh chuỗi bằng nhau** `socWindowAchieved` (`comparability_v3.py:49-53`); `socBasis` có trong record (`build_benchmark_v3.py:62,88`) nhưng **không rule nào đọc** (D3-8) | Chỉ benchmark 12 bundle có trường này |
| Rate RPT C/5 vs C/2 | **Không** trong pipeline: `KEY="capacity_discharge_C_5"` (`summarize_isu_rpt.py:24`); `build_benchmark_v3.py:43` có tham số `key` nhưng `isu_record` luôn dùng C_5 (`:53`); rule chỉ so `measurementRate` bằng chuỗi (`policy.py:48-55`) | ISU 251 (C/2 có trong dữ liệu) |

### 3.2 Pilot (đã chạy, chỉ đọc, đầu ra ở scratchpad)

Script: `SCR\r_pilot.py` → `SCR\out\pilot_table.csv` (một dòng/cell/trục/phương án) và `SCR\out\pilot_summary.json`.

Thiết kế: EOL (và MOL 0,90) = chỉ số đầu tiên có SoH < ngưỡng (không nội suy, đúng như `eol_v3`). Cơ sở = D2 với reference đóng băng (Severson/NASA: mean 3 chu kỳ đầu; Oxford/ISU: checkpoint đầu). Phương án: D1 (nominal: 1,1/0,74/0,25/2,0 Ah); reference = chu kỳ 1 hoặc max 10 chu kỳ đầu (per-cycle) / mean 2 checkpoint đầu hoặc max 3 checkpoint đầu (checkpoint); ngưỡng EOL 0,75/0,85; ISU C/5 vs C/2 (D2 và D1). "Flip" = |Δ| > dung sai, với claim = EOL cơ sở: (a) `coded` = `max(5, 5%·claim)` đúng như `eol_v3.py:34`; (b) `rel5` = chỉ 5% tương đối. "Censor flip" = một bên chạm EOL, bên kia chưa.

Đơn vị khác nhau: Severson/NASA = chu kỳ; Oxford = chu kỳ drive (bước 100); ISU = chỉ số RPT slot (0-based, 1 slot ≈ 1 tuần; nhóm ≥20 có RPT 0,5 tuần).

**Kết quả chính (EOL 0,80; n = số cell chạm EOL ở cả hai phía / tổng):**

| Dataset | Trục | n | khác 0 | median \|Δ\| | p90 | max | median tương đối | flip `coded` | flip `rel5` | censor flip |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Severson | D1 vs D2 | 39/47 | 35 | 2 | 7,2 | 35 | 0,4% | 0 | 0 | 0 |
| Severson | ref: cycle 1 / max10 vs mean3 | 39/47 | 10 / 27 | 0 / 1 | 1 / 2 | 2 / 2 | ≈0 | 0 / 0 | 0 / 0 | 0 |
| Severson | ngưỡng 0,85 vs 0,80 | 39/47 | 39 | 26 | 43,8 | 74 | 5,3% | 23 | 23 | 4 |
| Oxford | D1 vs D2 | 8/8 | 4 | 100 | 530 | 600 | 1,6% | 3 | 3 | 0 |
| Oxford | ref: mean2 vs first | 7/8 | 5 | 200 | 340 | 400 | 3,2% | 2 | 2 | 1 |
| Oxford | ngưỡng 0,85 | 8/8 | 8 | 1800 | 2240 | 2800 | 30,7% | 8 | 8 | 0 |
| ISU (C/5) | D1 vs D2 | 245/251 | 236 | 2 slot | 5 | 13 | 20% | 24 | 235 | 6 |
| ISU (C/5) | ref: mean2 vs first | 249/251 | 101 | 0 | 1 | 5 | 0% | 0 | 91 | 2 |
| ISU | ref: max3 vs first | 251/251 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ISU | **C/2 vs C/5 (D2)** | 251/251 | 79 | 0 | 1 | **50** | 0% | 8 | 61 | 0 |
| ISU | C/2 vs C/5 (D1) | 245/251 | 148 | 1 | 2 | 59 | 5,3% | 7 | 123 | 3 (+3 cả hai chưa chạm) |
| ISU | ngưỡng 0,85 | 251/251 | 233 | 2 | 5 | 10 | 16,7% | 18 | 232 | 0 |
| NASA (nội bộ, licence) | D1 vs D2 | 4/4 | 4 | 29,5 | 36,9 | 39 | 28,8% | 3 | 3 | 0 |
| NASA | ref (cycle1/max10) | 4/4 | 3 | 1 | 1,7 | 2 | 0,9% | 0 | 0 | 0 |

Ở ngưỡng MOL 0,90 xu hướng tương tự và lớn hơn (ISU D1 vs D2: 247/251 khác 0, median 6 slot, 134 flip `coded`; Severson ref=max10: 1 cell lệch 383 chu kỳ do một đỉnh dung lượng sớm). Chi tiết trong `pilot_summary.json`.

**Đọc kết quả (đúng mức):**
1. Trên Severson, D1↔D2 dịch EOL vài chu kỳ (median 2, max 35 = 2,9%) → dưới dung sai 5%: **0 verdict flip**. Độ nhạy thật nằm ở **ngưỡng EOL** (0,85 vs 0,80: median 26 chu kỳ, 23/39 flip) và ở **censoring** (0,75: chỉ 7/47 cell chạm).
2. Trên Oxford/ISU/NASA, "D1" = so với dung lượng danh định, vốn lệch xa dung lượng đầu thực (ISU 0,25 vs 0,28 Ah; NASA 2,0 vs 1,86 Ah) → dịch EOL lớn (ISU 20% median; NASA 29%). Đây là độ nhạy của **chọn mẫu số** chứ chưa chắc là một lựa chọn "admissible" cho các dataset này — phải pre-register tập admissible.
3. Số flip phụ thuộc mạnh vào **quy tắc dung sai**: ISU D1↔D2 flip = 24/245 (10%) theo `coded` nhưng 235/245 (96%) theo `rel5`. Lý do: `max(5, …)` tính theo đơn vị chỉ số, vô nghĩa khi đơn vị là RPT slot. Đây vừa là phát hiện vừa là lỗi đơn vị cần sửa trước khi nghiên cứu.
4. C/2 vs C/5 trên ISU: 79/251 cell (31%) đổi chỉ số EOL, thường 0–1 slot nhưng có cell lệch tới 50 slot (EOL gần ngưỡng, đường dung lượng phẳng) → đáng đưa vào nghiên cứu.

**Pilot KHÔNG cho thấy:** (i) verdict flip trên một tập claim độc lập (claim = EOL cơ sở nên là kiểm tra tự nhất quán); (ii) bất định thống kê (không bootstrap/CI; n=8 và n=4 rất nhỏ); (iii) hiệu ứng điều kiện (ISU thiếu mapping); (iv) EOL nội suy giữa checkpoint (ISU/Oxford lượng tử hóa theo slot/100 chu kỳ, tỉ lệ tương đối ISU bị thổi phồng khi EOL sớm); (v) tập admissible do tôi chọn ad hoc; (vi) Severson từ bảng dẫn xuất, không từ raw; (vii) ISU slot ≠ thời gian đều (nhóm ≥20 có slot 0,5 tuần, giả định theo README chưa kiểm bằng `start_stop_time`); (viii) NASA chỉ dùng nội bộ.

### 3.3 Ước tính công để biến pilot thành phân tích pre-registered, tái lập được

| Hạng mục | Giờ (khoảng) |
|---|---|
| Reader thô có SHA + env pin (h5py, numpy, scipy, jsonschema vào lock), sửa parse ISU (JSON đầy đủ hoặc bracket-depth), trục thời gian tuần từ `start_stop_time`, bỏ phụ thuộc bảng dẫn xuất Severson | 8–14 |
| Tham số hóa trục (SoH def với nominal theo cell, rule reference, ngưỡng EOL/stage, nội suy EOL, dung sai tương đối/tuyệt đối có đơn vị) + test | 10–18 |
| Lấy bảng nhóm→điều kiện ISU (từ bài arXiv hoặc tải Cycling_json 10,2 GB) và gắn vào cell | 4–10 |
| Thiết kế pre-registration: tập admissible từng trục có biện minh, định nghĩa "verdict", **quần thể claim độc lập** (không sinh từ cùng trajectory), kế hoạch thống kê (flip rate + CI, phân tầng theo dataset/điều kiện), tiêu chí dừng | 8–16 |
| Phân tích + bất định (bootstrap, xử lý censoring), bảng, hình | 10–16 |
| Đóng gói tái lập (freeze/hash, một lệnh chạy lại, README, kiểm licence dẫn xuất, tài liệu hóa), review nội bộ | 8–14 |
| **Tổng** | **~48–88 h (trung tâm ~60 h)** |

Rủi ro làm tăng giờ: quần thể claim độc lập (có thể cần Lecu/nhà sản xuất claim); mapping ISU nếu phải tải 10 GB; xác nhận licence Oxford/NASA.

---

## 4. Danh sách lỗi có thể bị reviewer bắt (xếp theo mức nghiêm trọng cho bài báo)

**Nghiêm trọng (chặn trích số / chặn kết luận)**
1. **Benchmark vòng tròn, không nhãn độc lập, không IAA.** Nhãn sinh từ cùng trajectory; slot-baseline 0,875; 48/48 chỉ là conformance; 0 claim `not_comparable`/conflict trong bộ chính. Không được báo accuracy.
2. **(Mới) Bug parse ISU** (`summarize_isu_rpt.py:33-37`, `build_benchmark_v3.py:47-49`): 40/251 dòng sai (n_rpt, last, fade); median RPT 17→19, fade median 51,05→52,79%. Draft, register (`register_v3.csv`, `ACQUISITION_LOG.md`) và `isu_cells.csv` đều mang số sai.
3. **Rule engine không thể chạy sensitivity**: D1 nominal 1,1 Ah hard-code toàn cục (`trajectory.py:21`, `eol_v3.py:17`), EOL/stage là hằng (`eol_v3.py:12`, `stage.py:12-13`), reference không chọn được và bị validator từ chối (`trajectory.py:64-67`), dung sai EOL `max(5,…)` không có đơn vị (`eol_v3.py:34`).
4. **(Mới) "D1↔D2 đổi EOL 2/6 cell" (rev2) là artefact của trajectory thưa/ censor**; sự thật trên chuỗi đầy đủ là 6/6 khác nhau (1–35 chu kỳ) nhưng vẫn dưới dung sai 5%. Ablation "D1/D2 0/24" là hệ quả toán học (scale triệt tiêu trong fade %), không phải kết quả thực nghiệm. "EOL 4/4" = 2 cell.
5. **Tái lập Severson phụ thuộc h5py không có trong môi trường/lock**; benchmark và spike đọc bảng dẫn xuất nhưng locator/sha trong record trỏ vào file `.mat` gốc (`build_benchmark_v3.py:93-94`) → chuỗi provenance không khớp nguồn thực dùng.
6. **Lock file thiếu**: `requirements.lock.txt` chỉ có rdflib/owlrl/pyshacl…; **không có jsonschema, numpy, scipy, h5py** dù v3 cần cả bốn. Cảnh báo tương thích SciPy 1.14.1/NumPy 2.4.6.
7. **ISU: thiếu mapping cell→điều kiện** (C-rate/DoD) → không phân tầng được, "63 điều kiện" chỉ là mô tả.

**Cao**
8. **Licence**: NASA không rõ (đã dùng làm external và gắn nhãn EIS); Oxford ODbL share-alike áp lên bảng dẫn xuất (`oxford_rpt_capacity.csv`, `oxford_soc_audit.csv`) nếu phát hành; register ghi "ISU CC BY" chỉ dựa trên log, chưa kiểm lại.
9. **Comparability thiếu trục**: protocol không khai báo → vẫn "comparable" (`comparability_v3.py:55-62`, `PROTOCOL_UNDECLARED` không thêm lý do); không có trục EOL; `tierMismatchComparable: true` cho phép so Tier A với Tier B; `socBasis` không được rule nào đọc.
10. **Mapping 0 axiom khẳng định**: CSV ghi "label+definition (no asserted axiom)" ×16, nhưng `mapping_v3_manifest.json` ghi `byBasis` đồng thời `"label+definition":16` và `"asserted-axiom":16` → manifest tự mâu thuẫn. Không được viết "mapping validated".
11. **Không có VCS** (không `.git` trong nhánh lẫn `D:\Project_3`); freeze dựa vào hash tự khai, không có attestation.
12. **Hard-code đường dẫn / kiểm SHA yếu**: `extract_oxford_rpt.py:42` vẫn hard-code `D:\Project_3` (không đọc `BEV_DATA_ROOT`, trái với tài liệu remediation); `soc_reconstruction_audit.py:28` dùng `r"D:\\Project_3"` (hai dấu gạch); `extract_nasa.py:35-40` lấy "SHA kỳ vọng" từ chính CSV nó sắp ghi đè (không kiểm ở lần chạy đầu) — trái với ghi chú "assert SHA".

**Trung bình**
13. **Tài liệu tự mâu thuẫn**: thân `TASK_STATUS.md` vẫn ghi "accuracy 1,0000 (54/54)", "12 bundle/54 claim", "116 test", dưới banner rút tuyên bố; test v3 thực tế 40 (tài liệu 17/35). `draft.md` còn "median 17", "63 điều kiện … dùng".
14. **SoC audit diễn giải quá**: Δ phần lớn là quá thế dòng 1C vs 40 mA; n=24 điểm; xu hướng theo tuổi lẫn chuẩn hoá. Dùng được như bằng chứng "không nên thay coulomb count bằng tra OCV ở tải 1C" ở mức mô tả, không hơn.
15. **ISU trong benchmark chỉ nhóm 1–6 (C1), 30 điểm đầu, Release 1.0**; Severson 24 điểm thưa cắt trước EOL (cell 34 dừng ở chu kỳ ~525/1252). Mọi "EOL claim" trên bộ này bị censor.
16. Script ghi đè kết quả ngay cạnh mã (`evaluate_v3.py:114-116`, `rev2_eol_stage.py:88-98`) và rev2 ghi `freeze_v3_rev2.json` mỗi lần chạy → "freeze" không bất biến.
17. `isu_cells.csv` không có script sinh riêng (khớp output bản cũ của parser lỗi); khác tên cột với `isu_rpt_summary.csv`.

---

## 5. Câu trả lời trung thực (một đoạn)

Hôm nay có thể làm điểm tựa cho một bài báo, sau khi sửa lỗi nhỏ: **(1)** phép đo độ nhạy định nghĩa trên Severson — D1 (Q/1,1 Ah) tái tạo `cycle_life` của dataset 39/39 và đổi EOL so với D2 từ 0 đến 35 chu kỳ (median 2; tôi tái lập từ bảng dẫn xuất, chưa từ raw), kèm phát hiện rằng độ nhạy thật nằm ở ngưỡng EOL và censoring chứ không ở D1/D2; **(2)** ISU-ILCC 251 cell với RPT C/5 và C/2 (C/2 nay đã chứng minh có mặt; 31% cell đổi chỉ số EOL giữa hai rate, có cell lệch 50 slot) — chỉ sau khi sửa parse và lấy được bảng nhóm→điều kiện; **(3)** SoC audit Oxford (tái lập chính xác 24/24 dòng) như kết quả giới hạn/âm tính ủng hộ abstention, nêu rõ đó là chênh lệch phương pháp (quá thế 1C vs pseudo-OCV) trên 8 cell cùng điều kiện. **Không được trích:** 54/54, 52/54 (chưa tái lập), 48/48 hoặc 0,875 như accuracy hay năng lực; "D1↔D2 đổi EOL 2/6", "EOL 4/4", ablation "0/24" và "0/66"; mọi con số ISU hiện lưu trong repo (median RPT 17, fade 51%, n_rpt từng cell của nhóm ≥20); "63 điều kiện" như biến phân tích; bất kỳ số nào từ NASA (licence); "mapping validated/asserted"; "116 test" (thực chạy 40 test v3).

---

**Xác nhận:** không tạo, sửa, di chuyển hay xóa file nào dưới `D:\Project_3`. Mọi file tôi tạo nằm trong `C:\Users\ADMIN\AppData\Local\Temp\claude\c3016dc4d923b475\5550f9a6-ce93-4a46-a77d-2e7b22f86f00\scratchpad\` (gồm bản sao `sbx\v3`, `out\`, và các script `r_*.py`).
