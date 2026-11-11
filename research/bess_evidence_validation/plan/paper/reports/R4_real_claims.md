# R4 – Claim thật, source-native, cho các cell đã có measurement

Ngày truy cập web: 11/11/2026. Mọi giá trị được paraphrase. "Accessed = yes" nghĩa là tôi đã đọc nội dung (PDF/trang) trong phiên này; "snippet" = chỉ thấy trong kết quả tìm kiếm, chưa kiểm chứng.

Ghi chú vận hành (minh bạch): công cụ WebFetch tự động lưu bản sao PDF vào thư mục tool-results của harness (C:\Users\ADMIN\.claude\projects\D--Project-3\5550f9a6-...\tool-results\) khi trang trả về PDF. Tôi không chủ động tải file; tôi chỉ đọc các bản đó bằng PyMuPDF để trích text. Không có file nào được tạo/sửa trong D:\Project_3. Thư mục đó còn chứa vài PDF không phải của tôi (IEC 62660-1, ISO 18300-4, Gering et al.).

## 1. Nhận diện cell theo chính tác giả dataset

| Dataset | Cell theo tác giả | Locator | Ghi chú |
|---|---|---|---|
| Oxford Degradation Dataset 1 | Kokam Co. Ltd, **SLPB533459H4**, 740 mAh, 8 cell, 40 °C | `external/data_src/oxford_v1/full/Oxford_Readme.txt`, mục "Test subjects"; xác nhận ở trang ORA (DOI 10.5287/bodleian:KO2kdmYGg, ODbL) https://ora.ox.ac.uk/objects/uuid:03ba4b01-cfed-46d3-9b1a-7d4a7bdf6fac (đã đọc) | Hóa học NMC/graphite theo McTurk 2015 (paper khác, cùng nhóm); một paper khác ghi LCO -> mâu thuẫn, không dùng. Readme không nêu cycle life/EOL. |
| Severson 2019 | A123 **APR18650M1A**, 1.1 Ah LFP/graphite | Không đọc được paper gốc trong phiên này. README Lecu (`lecu_batterykG/data__README.md` §1) ghi A123 APR18650M1A, 1.1 Ah, 30 °C, 4C discharge tới 2.0 V -> đây là lời Lecu, **chưa verify từ paper Severson** | Cần xác nhận locator trong Severson (Nature Energy 4, 383) trước khi ghi vào paper. |
| ISU-ILCC | "502030" Li-ion polymer, **Shenzhen Honghaosheng Electronics Co., Ltd.** (Shenzhen, China), NMC/graphite, rated 250 mAh, 3.0–4.2 V | `external/data_src/isu_ilcc/README_V2.0.pdf` §3.1 "Cell specification" (đã đọc) | Tác giả nêu nhà sản xuất nhưng KHÔNG nêu mã model đầy đủ ngoài "502030". |
| NASA PCoE | **Không nêu nhà sản xuất/model**: "Li-ion 18650", rated 2 Ah | README.txt trong `NASA_Battery_Data_Set.zip` -> `1. BatteryAgingARC-FY08Q4.zip` (đã đọc); web: không tìm thấy hãng. | Không đoán. (Randomized Battery Usage set của NASA là LG Chem — set khác, không áp dụng.) |

## 2. Bảng claim ứng viên

Quy ước comparability: C = comparable, P = partial, N = not_comparable (điều kiện khác), X = không kiểm được bằng dữ liệu cycling (nhiệt độ lưu trữ, khối lượng…).
Độc lập: "indep" = nguồn độc lập với measurement; "study" = do tác giả dataset nêu; "paper-2nd" = paper thứ ba, thứ cấp, nguồn gốc không rõ.

### 2a. A123 APR18650M1A (Severson; đo 30 °C, charge nhanh nhiều policy 0–80% SOC rồi 1C CC-CV, discharge 4C, cutoff 3.6/2.0 V — theo Lecu README, chưa verify)

Nguồn datasheet A: bản A123 hai trang, "18650 Cylindrical Cell – Nanophosphate", bản sao tại https://wamtechnik.pl/wp-content/uploads/2018/07/APR18650.pdf (trang 1; **distributor/secondary**; đã đọc; không in hậu tố "M1A" trong text trích -> cần xác nhận model). Nguồn B: A123 APR18650M1 bản 2007 (mirror) https://www.mikrocontroller.net/attachment/190292/APR18650M1_Datasheet.pdf (secondary; đã đọc; dòng M1, không phải M1A). Nguồn C: bản annotation của Lecu A2 (`lecu_batterykG/data__gold__second_annotator__a123_apr18650m1a_annotation.yaml`, doc MD100009, 1 trang; không có source_url).

| # | Claim | Giá trị | Điều kiện nêu | Nguồn (loại) | Locator | Accessed | Độc lập | Tag | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|
| A1 | Nominal capacity | 1.1 Ah | không nêu dòng xả | datasheet A (distributor) + C (Lecu-gold) | A tr.1; C tr.1 | yes | indep | P | So với dung lượng chu kỳ đầu (Severson xả 4C -> thấp hơn nominal; verdict phụ thuộc dung sai). |
| A2 | Nominal voltage | 3.3 V | — | A, C | như trên | yes | indep | X | Không kiểm được từ summary cycling. |
| A3 | Charge cutoff/recommended | 3.6 V | CCCV; 25 °C | A, C | A tr.1 | yes | indep | C | Khớp giới hạn 3.6 V của Severson (nếu đúng như Lecu README). |
| A4 | Discharge cutoff | 2.0 V | 25 °C | A, C | A tr.1 | yes | indep | C | Khớp 2.0 V. Nhiệt độ 25 vs 30 °C -> P. |
| A5 | Cycle life | >1000 cycle | xả 5C, 100% DOD; EOL không nêu | A, C | A tr.1 | yes | indep | N | Severson xả 4C, 30 °C; ngưỡng EOL không định nghĩa -> claim "không falsifiable" (Lecu omission). |
| A6 | Retention sau 1000 cycle | ~95% (đọc từ đồ thị) | 100% DOD, 1C/1C, nhiệt độ phòng | C (Lecu-gold, graph read) | C, plot "Projected Cycle Life" | yes | indep | N | Giá trị đọc đồ thị, sai số lớn; Severson không có 1C/1C. |
| A7 | Retention ~1700 cycle | ~94% (đồ thị) | như A6 | C | như A6 | yes | indep | N | Đồ thị "projected" -> có thể không phải đo. |
| A8 | Dung lượng xả tại 5 A | ~1.03 Ah (đồ thị) | 2.0 V, nhiệt độ phòng | C | plot Discharge Characteristics | yes | indep | N | 4C ≈ 4.4 A không trùng 5 A. |
| A9 | Dung lượng xả tại 10 A | ~1.03 Ah | như A8 | C | như A8 | yes | indep | N | |
| A10 | Dung lượng xả tại 20 A | ~1.01 Ah | như A8 | C | như A8 | yes | indep | N | |
| A11 | Std charge | 1.5 A tới 3.6 V CCCV, 45 phút | — | A, C | A tr.1 | yes | indep | N | Policy Severson khác. |
| A12 | Fast charge | 4 A tới 3.6 V CCCV, 15 phút (bản M1A); **5 A** ở bản 2007 M1 (B) | — | A, B, C | A tr.1; B tr.1 | yes | indep | N | Mâu thuẫn giữa phiên bản datasheet -> tag version. |
| A13 | Internal impedance | 12 mΩ (1 kHz AC, typ.) | — | A | tr.1 | yes | indep | N | Severson đo IR DC; khác phương pháp. Lecu A2 ghi "không có impedance" -> bản datasheet của Lecu thiếu dòng này (khác phiên bản). |
| A14 | Max continuous discharge | 30 A | — | A, C | tr.1 | yes | indep | X | |
| A15 | Operating temp | −30…60 °C | — | A, C | tr.1 | yes | indep | P | 30 °C nằm trong dải -> consistent trivial. |
| A16 | Storage temp | −50…60 °C | — | A, C | tr.1 | yes | indep | X | |
| A17 | Mass | 39 g | — | A, C | tr.1 | yes | indep | X | |
| A18 | Study-reported (Severson): dải cycle life, 30 °C, 1.1 Ah nominal | chưa đọc paper | — | dataset-authors | Nature Energy 4, 383 | **no** | study | — | Cần đọc paper trước khi tính. |

Tổng A123: 17 claim verified (12 từ datasheet đã đọc + 5 đọc-đồ-thị của Lecu), 1 chưa truy cập.

### 2b. Kokam SLPB533459H4 (Oxford)

Datasheet gốc: URL trong McTurk 2015 (kokam.com/product/product_pdf/rc_070226/SLPB533459H4_740mAh_Grade.pdf) hiện **redirect (301) sang trang SolarEdge, không còn PDF** -> **không truy cập được datasheet chính hãng**. Không tìm thấy bản sao distributor đọc được.

| # | Claim | Giá trị | Điều kiện nêu | Nguồn | Locator | Accessed | Độc lập | Tag | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|
| K1 | Nominal capacity | 740 mAh | — | Herle et al. (arXiv 2111.15348) Table 1, trích "Kokam datasheet" qua ref 30 (chính là Oxford dataset) | https://arxiv.org/pdf/2111.15348, Table 1 | yes | paper-2nd (nguồn gốc không rõ; có thể sao từ dataset) | C | Oxford 1C capacity đầu 727.5–739.1 mAh (register). |
| K2 | Nominal voltage | 3.7 V | — | như K1 | Table 1 | yes | paper-2nd | X | |
| K3 | Max charge voltage | 4.2 V | — | như K1 | Table 1 | yes | paper-2nd | P | Oxford CCCV: cần kiểm readme/`.mat` về Vmax. |
| K4 | Discharge cutoff | 2.7 V | — | như K1 | Table 1 | yes | paper-2nd | P | Oxford xả drive cycle, cutoff chưa kiểm. |
| K5 | Cycle life | 500 cycle | không nêu điều kiện/EOL | như K1 | Table 1 | yes | paper-2nd | N | Oxford: drive-cycle Artemis ở 40 °C, EOL80 ở số chu kỳ lớn (theo register). Điều kiện khác -> N. |
| K6 | Charge temp | 0…40 °C | — | như K1 | Table 1 | yes | paper-2nd | P | Oxford ở đúng 40 °C (biên). |
| K7 | Discharge temp | −20…60 °C | — | như K1 | Table 1 | yes | paper-2nd | P | |
| K8 | Cell 740 mAh, NMC/graphite; xả theo "data sheet" | — | — | McTurk et al., ECS Electrochem. Lett. 4(12) A145 (2015), mục Experimental (https://research-repository.st-andrews.ac.uk/bitstream/handle/10023/9384/ECS_Electrochem._Lett._2015_McTurk_A145_7.pdf) | Experimental | yes | indep (peer-reviewed, cùng nhóm Oxford -> **không hoàn toàn độc lập**) | X | Chỉ xác nhận hóa học. |
| K9 | Study-reported: 740 mAh, 1C = 740 mA, pseudo-OCV 40 mA, 40 °C | — | — | Oxford_Readme.txt | "Test subjects", "Data type" | yes | study | P | Không phải claim kiểm chứng; chỉ là protocol. |
| K10 | Patent: 58.5×33.5×5 mm, 19.5 g, dòng liên tục 14.8 A | — | — | snippet, unverified (Justia patent 12,263,296) | — | no (snippet) | — | X | Không dùng. |

Tổng Oxford: 7 claim thứ cấp đã đọc (K1–K7), 1 chứng thực hóa học, 0 claim primary. "500 cycles" cần cảnh giác: provenance không rõ.

### 2c. Honghaosheng 502030 (ISU-ILCC)

| # | Claim | Giá trị | Nguồn | Locator | Accessed | Độc lập | Tag | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| I1 | Rated capacity | 250 mAh | ISU README_V2.0.pdf | §3.1 | yes | study | C | Đo C/5 đầu 0.276–0.292 Ah (register) -> vượt rated ~10–17% -> có thể "inconsistent" nếu coi là rated tối thiểu; ghi rõ. |
| I2 | Voltage window | 3.0–4.2 V | như I1 | §3.1 | yes | study | C | Trùng protocol. |
| I3 | Chemistry NMC/graphite | — | như I1 | §3.1 | yes | study | X | |
| I4 | Datasheet Honghaosheng 502030 | — | **không tìm thấy**; tìm kiếm chỉ ra cell 502030 của hãng khác (cycle life ~500 ở 0.5C/0.5C, >70%) -> **không cùng hãng, không dùng**; trang listing "HWE" trên Alibaba không đọc được (trang rỗng) | — | no | — | — | Cần liên hệ hãng/distributor; không có claim độc lập. |

Tổng ISU: 0 claim độc lập; 3 claim study-reported.

### 2d. NASA PCoE (B0005/6/7/18)

| # | Claim | Giá trị | Nguồn | Locator | Accessed | Độc lập | Tag | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| N1 | Rated capacity | 2 Ah | README.txt | đoạn Data Description | yes | study | C | |
| N2 | EOL criterion | 30% fade (2 -> 1.4 Ah) | README.txt | như N1 | yes | study | C | Là định nghĩa EOL, không phải spec nhà sản xuất. |
| N3 | Charge 1.5 A CC tới 4.2 V, CV tới 20 mA | README.txt | yes | study | C | Protocol. |
| N4 | Discharge 2 A tới 2.7/2.5/2.2/2.5 V (B5/6/7/18) | README.txt | yes | study | C | Protocol. |
| N5 | Hãng/model | không nêu | — | yes | — | — | Không có datasheet nào để tìm. |

Tổng NASA: 0 claim độc lập; ~4 study-reported (protocol, không phải claim cần kiểm chứng).

## 3. Repo Lecu (batterykG)

- Số claim: Samsung INR18650-25R **41**, A123 APR18650M1A **18**, LG INR18650HG2 **35**, Panasonic NCR18650B **31** = **125** claim; omissions rõ ràng (5/7/5/7). Ngoài ra `data__eval__questions.jsonl` có 62 câu hỏi (Panasonic 28, LG 22, A123 12) kèm gold.
- Schema (YAML): `property, value, unit, page (trang PDF vật lý), stated_conditions{text, ...tham số}, notes`; header có `cell_model, manufacturer, source_document, source_url (chỉ Samsung), retrieved, annotator`. Samsung = bản A1 (đầy đủ locator + URL dnkpower.com); A123/LG/Panasonic = bản A2 "second annotator" (có `annotated_date` 2026-08-14, không có source_url). Bản A1 của 3 cell này **không có** trong bản repo ta giữ (chỉ còn trong eval questions).
- Licence: repo MIT (©2026 Lecu); paper CC-BY-4.0. Nội dung claim là fact trích từ datasheet nhà sản xuất (bản quyền datasheet của Samsung/A123 thuộc hãng; chỉ nên tái dùng fact + locator, không phân phối PDF).
- Cell trùng measurement ta có: chỉ **A123 APR18650M1A (18 claim)**. Samsung/LG/Panasonic chưa có measurement (register ghi SNL query 26 chỉ 3 cell LFP, licence chưa xác minh).
- Reuse? **Có điều kiện.** Dùng được như claim do bên thứ ba trích xuất (độc lập với measurement). Nhưng: (i) không có nhãn verdict (gold = trích xuất giá trị, không phải consistent/inconsistent); (ii) A2 đọc từ datasheet phiên bản MD100009 có thể khác phiên bản distributor (ví dụ không có impedance 12 mΩ; fast charge 4 A vs 5 A bản 2007); (iii) 5/18 giá trị A123 là đọc đồ thị, sai số lớn; (iv) Lecu là nhóm đối thủ và paper của họ đã so claim với Severson -> cần tránh để rule engine của ta "học" nhãn từ output Lecu (v3 register đã ghi: không dùng output Lecu làm label). Kết luận: dùng như nguồn claim + locator, tự gán nhãn bằng 2 rater.

## 4. Đếm & kết luận

Số claim dùng được (đã đọc nguồn):

| Dataset | Primary datasheet/distributor | Lecu-gold | Paper thứ cấp | Study-reported | Tổng verified | Chưa verify |
|---|---|---|---|---|---|---|
| Severson (A123) | 12 | +5 (đồ thị) | 0 | 0 | 17 | 1 (paper Severson) |
| Oxford (Kokam) | 0 (datasheet mất link) | 0 | 7 | 1–2 | 7 (+2) | datasheet Kokam |
| ISU | 0 | 0 | 0 | 3 | 0 (+3) | datasheet Honghaosheng |
| NASA | 0 | 0 | 0 | ~4 | 0 (+4) | — |
| **Tổng** | 12 | 5 | 7 | ~10 | **24 độc lập/thứ cấp**, +10 study-reported | |

Ước lượng verdict (ƯỚC LƯỢNG của tôi, chưa tính):
- consistent: ~4–6 (cutoff 3.6/2.0 V, nominal 740 mAh, rated 2 Ah, vùng nhiệt độ).
- inconsistent: ~1–3 (ISU 250 mAh vs đo ~280 mAh; có thể nominal A123 nếu đo <1.1 Ah).
- not_comparable: ~14–16 (cycle life >1000 @5C, retention đồ thị @1C/1C, 500 cycle Kokam, rate capacity, charge policy, impedance AC vs DC).
- insufficient_evidence: ~3–5 (mass, storage, voltage nominal, max discharge).

**Bộ 30–60 claim thật có khả thi với cell hiện có?** Không, nếu yêu cầu độc lập thật sự: tối đa ~24 claim (12 primary + 5 Lecu + 7 thứ cấp), tương đối mất cân bằng (A123 chiếm 70%) và ~60% là not_comparable. Gộp cả study-reported mới chạm ~34, nhưng khi đó không còn độc lập. ISU và NASA gần như không đóng góp được.

**Dataset bổ sung (tối đa 3), ưu tiên công sức/giá trị:**
1. **Sandia/Preger 2020 (BatteryArchive, cell A123 APR18650M1A / Panasonic NCR18650B / LG INR18650HG2)** — https://www.batteryarchive.org/study_summaries.html (đã đọc: trang không nêu licence; chỉ yêu cầu trích dẫn; paper Preger JES 167, 120532; OSTI 1650174). Lợi thế lớn nhất: Lecu đã có 84 claim đã trích cho đúng 3 cell này (18+31+35); cần đo dài hạn từ query BatteryArchive thay vì zip ngắn (zip ngắn là dữ liệu đặc trưng, không phải EOL — theo Lecu README). Licence cần xác minh bằng văn bản với Sandia/OSTI.
2. **Mendeley "unified deep learning framework for RUL"** — https://data.mendeley.com/datasets/npjy7vdgky/1 , CC BY 4.0 (đã đọc), DOI 10.17632/npjy7vdgky.1. Chỉ Dataset 3 (28 cell) là **Samsung INR18650-25R**, 25 °C, 3C/0.5C charge, 1C discharge, check-up 0.2C mỗi 30 chu kỳ, ≤1000 chu kỳ; Lecu-gold Samsung có 41 claim (datasheet: 250 cycle ở 60% retention). Chu kỳ ≤1000 nên cycle-life claim 250 cycle/60% có thể kiểm; các dataset 1–2 là cell Sony VTC6 (không dùng).
3. **Samsung INR21700-50E aging dataset (Scientific Data 2024)** — figshare DOI 10.6084/m9.figshare.25975315, CC-BY-4.0 (đã đọc; paper chỉ trích spec Samsung cho rated 4.9 Ah và dòng tối đa, không có cycle-life claim; lưu ý bài báo ghi hai số điều kiện không khớp 71/93 và DOI figshare trùng ở ref khác). Datasheet Samsung 50E công khai nhưng tôi chưa mở -> chưa có claim verified. Hạng 3 vì cần tự trích claim.

## 5. Quy trình annotation tối thiểu (<200 từ)

Rater nhìn: (a) nguyên văn đoạn claim + trang/locator từ datasheet/paper (không thấy kết quả rule engine, không thấy nhãn của rater kia); (b) bảng protocol của dataset (C-rate, nhiệt độ, DoD, cutoff, ngưỡng EOL) và tóm tắt số đo của đúng cell (dung lượng đầu, cycle tới 80%, IR) — không kèm verdict.
Nhãn: consistent / inconsistent / not_comparable / insufficient_evidence, kèm một dòng lý do và danh sách điều kiện lệch (rate/temp/DoD/cutoff/EOL).
Quy tắc: not_comparable nếu bất kỳ điều kiện chính của claim khác protocol ngoài dung sai đã nêu trước (ví dụ ±5 °C, ±0.1C); insufficient_evidence nếu claim không nêu đủ điều kiện hoặc dữ liệu không có đại lượng đó; inconsistent chỉ khi điều kiện khớp và số đo vi phạm claim với dung sai khai báo trước.
Tie-break: hai rater làm độc lập, đo Cohen's kappa; bất đồng -> rater thứ ba (không thấy nhãn hai người) hoặc thảo luận có ghi log; giữ cả nhãn gốc và nhãn cuối. Thử trên 10 claim để chốt dung sai trước khi gán chính thức.
