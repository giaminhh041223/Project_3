# C1 — Phản biện từ phía domain (Li-ion testing/degradation) cho ba phương án bài báo

Ngày: 2026-11-11. Vai: reviewer khó tính nhưng công bằng (Energy and AI / J. Energy Storage). Chỉ đọc R1–R4, pilot, code v3; đã chạy hai kiểm tra phụ (scratch, không ghi dưới D:\Project_3).

Nhãn từng luận điểm: **[M]** grounded-in-material (R1–R4/pilot), **[C file:dòng]** grounded-in-code, **[D]** domain knowledge của tôi (chưa kiểm nguồn, cần collaborator xác nhận), **[S]** speculation, **[K]** kiểm tra phụ của tôi (mô tả ở §7).

---

## 0. Kết luận một đoạn

- Phương án A như đề xuất (hybrid, abstention + coverage–risk): **major revision ở mức tốt nhất, thực tế nhiều khả năng reject** (phần claim/abstention không có dữ liệu đủ và có lỗi khái niệm: "risk" được định nghĩa bằng chính đại lượng dùng để gate).
- Phương án B (thuần định nghĩa): **major revision → khả thi accept ở J. Energy Storage / Batteries & Supercaps** nếu bổ sung bốn thứ: (i) phân rã tín hiệu vs nhiễu (replicate), (ii) EOL dạng khoảng (interval-censored) thay vì điểm, (iii) tách trục "định nghĩa" khỏi trục "điều kiện đo", (iv) trục energy vs capacity. Không có các thứ này: reject.
- Phương án C: **reject** (trùng Lecu, không nhãn độc lập, mapping 0 axiom).
- Khuyến nghị của tôi: **B+** = B cộng một mục "case study claim" nhỏ, trung thực (một datasheet, một vài claim kiểm được), KHÔNG có coverage–risk, KHÔNG gọi là "stability-gated abstention" như một phương pháp đã được đánh giá. Giữ A làm hướng mở rộng nếu collaborator + 2 rater + bộ claim lớn hơn xuất hiện.

---

## 1. Đánh giá từng phương án

### 1.1 Phương án A (hybrid) — đề xuất của tôi: major revision (rủi ro reject cao)

Objection (xếp theo độ nặng):

**A-1. "Risk" của abstention là vòng tròn — FATAL cho contribution (3) nếu giữ nguyên thiết kế. [M + D]**
Gate = "verdict bất biến trên tập admissible". Nếu risk trên đường coverage–risk = "tỷ lệ verdict bị đảo khi đổi định nghĩa", thì risk bằng 0 theo cấu trúc trên phần được giữ lại (đã gate bằng đúng đại lượng đó): đồ thị chỉ minh họa định nghĩa. Nếu risk = "sai so với ground truth", thì chưa có ground truth (R1 §5 phản biện 1; R2 §2 "ground truth của verdict là gì"; R3 §3.2 "pilot KHÔNG cho thấy: verdict flip trên tập claim độc lập"). Về domain: một claim của nhà sản xuất **có định nghĩa riêng** (ngầm hoặc tường minh: cơ sở dung lượng, ngưỡng, điều kiện). Verdict đúng là verdict theo định nghĩa của người phát ngôn claim; "bất ổn khi đổi định nghĩa" thực chất là chẩn đoán **claim thiếu đặc tả (under-specified)**, không phải "bằng chứng không đủ". Sửa được (fixable) nếu thiết kế lại: admissible set = các cách *hoàn thiện* các slot còn thiếu của chính claim (không phải mọi định nghĩa trong văn học), và đánh giá abstention bằng nhãn người (≥2 rater) theo câu hỏi "claim này có đủ đặc tả để kiểm không?". Đó là bài khác, cần nhiều claim hơn.

**A-2. Quần thể claim quá nhỏ, lệch và phần lớn không so sánh được — FATAL cho coverage–risk, fixable một phần bằng dữ liệu bổ sung. [M]**
R4: ~24 claim độc lập, ~70% A123, ước lượng ~60% not_comparable, chỉ ~5–9 claim có thể ra consistent/inconsistent; phần lớn cực kỳ nhạy phiên bản datasheet. Đường coverage–risk với n≈24 (và ~6–9 verdict thật) không có ý nghĩa thống kê; CI sẽ phủ toàn [0,1]. Thêm Samsung 25R/LG HG2/Panasonic NCR18650B (~100 claim) giúp cỡ mẫu nhưng (a) phải tự tìm dataset đủ điều kiện/licence (R4 §4: chưa xác minh licence Sandia), (b) cần nhãn người, mà team chưa có rater thứ hai.

**A-3. Claim "consistent" vô nghĩa khi cận lỏng: thiếu độ chặt (tightness). [M + D]**
Claim datasheet thật thường là cận một phía, ví dụ ">1000 chu kỳ @5C" hoặc "250 chu kỳ ở 60% retention" (R4, R1 §4). Dữ liệu cell chạy đến 1000 chu kỳ với ~80% retention sẽ "consistent" với cận 60%/250 chu kỳ một cách tầm thường. Battery engineer sẽ hỏi: margin bao nhiêu? Verdict nhị phân bỏ mất thông tin này. Cần báo cáo **margin** (khoảng cách tới cận, đã chuẩn hóa theo bất định) cạnh verdict. Fixable. Engine hiện hai phía, EOL cố định 80% **[C eol_v3.py:12, :34]** nên không biểu diễn được loại claim này (R1, R3).

**A-4. Tập admissible trộn ba loại trục khác bản chất — FIXABLE nhưng phải làm trước mọi con số. [D + M]**
(a) *Định nghĩa* (mẫu số SoH, quy tắc cycle tham chiếu, ngưỡng EOL, cơ sở capacity/energy); (b) *điều kiện đo* (RPT C/5 vs C/2, nhiệt độ, SOC window) — khác nhau vì **vật lý** (động học, quá thế tăng theo tuổi), không phải do ai chọn; (c) *ước lượng* (crossing đầu tiên vs bền vững, nội suy, làm mịn). Gộp tất cả thành "admissible definitional choices" khiến reviewer domain nói "C/2 vs C/5 không phải lựa chọn định nghĩa, đó là hai phép đo khác nhau". Xem §2.2.

**A-5. Claim cấp cell vs quần thể; datasheet "typical" vs "minimum"; phiên bản datasheet — FATAL cho phần lớn claim cycle-life, FIXABLE nếu thu hẹp loại claim. [M + D]**
Xem §2.3.

**A-6. Pseudo-replication khi pool "~300 cell". [M + D]**
ISU = 251/306 cell (82%) nhưng chỉ 63 nhóm điều kiện, 3–4 cell/nhóm (R3 §1c): mẫu hiệu dụng ≈ 63, cell trong nhóm tương quan. Mọi "flip rate" pool qua dataset sẽ bị ISU chi phối. Phải cluster-bootstrap theo nhóm và báo cáo phân tầng theo dataset. Fixable, nhưng cần bảng nhóm→điều kiện (hiện thiếu; R3 #7).

### 1.2 Phương án B (thuần định nghĩa) — major revision, accept được nếu thực hiện tốt

**B-1. Hiệu ứng D1↔D2 trên Severson là gần như tầm thường; trục ngưỡng EOL là hệ quả toán học. [M + D + K]**
D1↔D2: median 2 chu kỳ (0,4%), max 35, 0 flip (R3). Lý do vật lý đơn giản: Q0 của Severson 1,066–1,108 Ah [K] so với danh định 1,1 Ah (lệch ≤3%), và D1 trùng định nghĩa `cycle_life` gốc của dataset (39/39, R3) nên đây là kiểm tra nhất quán chứ không phát hiện. Với đường suy giảm đơn điệu, dịch EOL ≈ ΔSoH / (tốc độ suy giảm cục bộ): đổi ngưỡng 0,85→0,80 dịch median 26 chu kỳ là *hiển nhiên*. Một reviewer sẽ gọi đây là non-result nếu bài chỉ trình bày "EOL dịch X chu kỳ". Cái có thể thành kết quả: (i) bảng phân rã ΔN = ΔSoH/slope cho thấy bất định **do độ phẳng của đường cong** (ISU C/2 vs C/5: 50 slot ở cell gần ngưỡng với đường phẳng, R3); (ii) **ổn định thứ hạng** (Kendall τ của cycle life giữa các định nghĩa) — liên quan trực tiếp đến label ML; (iii) so sánh với nhiễu replicate (§2.1). Fixable.

**B-2. Tính mới so với Preger/Dubarry 2026 và BatteryLife. [M]**
Preger 2026 (JEECS): đổi 80% capacity → 80% energy làm giảm tới 15% số chu kỳ; BatteryLife đã nêu Q0 vs Q1 và ngưỡng 90% của CALB nhưng không ablation (R2 §1A; chỉ abstract/trích). Nếu B không có trục energy và chỉ có ngưỡng/reference thì khoảng trống mỏng. Phải đọc full-text Preger (chưa đọc) trước khi viết "đầu tiên". Fixable bằng cách đưa energy vào (cần V–Q: Oxford RPT có v,q; ISU có QV; Severson cần raw — h5py hiện không chạy, R3 §2).

**B-3. Confound điều kiện/vật lý. [D]**
Dung lượng ở C/2 thấp hơn C/5 và khoảng cách này **tăng theo tuổi** vì điện trở tăng; nhiệt độ lệch vài °C đổi dung lượng (độ lớn phụ thuộc hóa học; cần collaborator xác nhận số). Hệ quả: "EOL dịch khi đổi rate" là đúng nhưng không là "mơ hồ định nghĩa" mà là "claim thiếu khai điều kiện". Phải trình bày như trục *điều kiện* (§2.2), không như trục định nghĩa. Fixable.

**B-4. Đơn vị và độ phân giải của chỉ số EOL không chung giữa dataset. [M + C + D]**
Xem §2.4 và §5. Fixable bằng EOL dạng khoảng + đơn vị quy đổi.

**B-5. "Mô tả không giải pháp"; không có khuyến nghị có cơ sở. [M]**
R2: hạng 2 "khó lên cấp cao nếu không có đề xuất chuẩn hoặc kiểm chứng". Checklist chỉ có giá trị nếu mỗi mục được *chứng minh* bằng một hiệu ứng đo được (mục nào bỏ ra thì sai bao nhiêu). Fixable: checklist rút trực tiếp từ bảng độ nhạy (§3).

### 1.3 Phương án C (framework/ontology) — reject

- **C-1 Trùng Lecu và không đo được lợi thế (FATAL). [M]** R1 §5: benchmark circular (48 claim sinh từ chính trajectory, slot-baseline 0,875 chỉ đọc đuôi claimId, 0 claim not_comparable trong bộ chính), Lecu có gold 103 claim thật, 2 annotator, abstention trên study ngoài (chỉ qua abstract; chưa đọc toàn văn).
- **C-2 Không nhãn độc lập/IAA (FATAL). [M]**
- **C-3 Mapping ontology mỏng: 16/16 label+definition, 0 asserted axiom; manifest tự mâu thuẫn. [M]** (R3 #10)
- **C-4 Trace/evidence-carrying đã bị Fierro 2026 chiếm ở mức SHACL (chỉ abstract). [M]**
- **C-5 Với domain reviewer: không có phát hiện về pin nào. [D]** Đây là bài engineering, không rơi vào scope Energy and AI/JES nếu không có insight về suy giảm.

---

## 2. Soi kỹ các điểm bạn yêu cầu

### 2.1 D1↔D2 median 2 chu kỳ có thú vị không? Trục nào thật sự có thông tin?

Thẳng thắn: **trên Severson, D1 vs D2 là non-result** (xem B-1). Con số 35 chu kỳ max (2,9% vs EOL) thấp hơn nhiễu replicate. Kiểm tra phụ của tôi [K] trên 63 nhóm ISU (3–4 cell cùng điều kiện): khoảng EOL trong cùng nhóm có median **4 slot** (p90 10) so với median EOL ~11,5 slot; SoH ở slot 8 có độ lệch chuẩn trong nhóm median **2,1 điểm %** (p90 8,3). Vậy dịch EOL do D1↔D2 trên ISU (median 2 slot) **nhỏ hơn** phân tán cell-to-cell trong cùng điều kiện; dung sai fade 1 điểm % (`policy_v3.json`, `fade.absoluteTolerancePctPoints`) **nhỏ hơn** độ lệch chuẩn cell-to-cell → hai cell cùng nhóm có thể nhận hai verdict khác nhau trên cùng claim. Đây là phát hiện quan trọng cho thiết kế (xem §3 và §5), nhưng nó cũng nói rằng "verdict flip" ở mức cell phần lớn do nhiễu cell, không do định nghĩa.

Xếp hạng trục theo khả năng chứa thông tin thật (ý kiến domain, [D]):

| Trục | Đánh giá | Ghi chú |
|---|---|---|
| Ngưỡng EOL (70/75/80/85) | Thông tin thấp *dưới dạng dịch chu kỳ* (hiển nhiên); có thông tin *dưới dạng thứ hạng cell* và *censoring* (0,75 chỉ 7/47 cell Severson chạm EOL, R3) | Trình bày như đường cong EOL(ngưỡng) và ổn định thứ hạng |
| Energy vs capacity | **Cao** (Preger 2026 cho tới 15%), nhưng gắn với điện trở: năng lượng suy giảm nhanh hơn vì quá thế tăng. Đây là **đại lượng khác**, claim nói "capacity retention" thì không được kiểm bằng energy | Chỉ admissible khi claim không nêu đại lượng. Cần V–Q; Oxford/ISU có sẵn |
| Mẫu số SoH (nominal vs Q_ref đo) | Trung bình, **chỉ khi Q0 lệch xa nominal** (ISU 0,25 vs 0,28 Ah; NASA 2,0 vs 1,86; R3). Khi Q0>nominal, SoH khởi đầu >100%: D1 *không admissible* theo thông lệ. Hiệu ứng lớn trong pilot (ISU median 20%) là **sai khác Q0/Qnom** quy đổi ra chu kỳ, dự đoán được bằng công thức | Phải tiền đăng ký điều kiện admissible: |Q0/Qnom−1| ≤ ngưỡng, ngoài đó ghi cờ "nominal-based SoH không áp dụng" thay vì tính như một lần "flip" |
| Quy tắc cycle tham chiếu | Thấp ở Severson (median 0–1 chu kỳ), nhưng có ca đáng chú ý: tham chiếu max-10 cho một cell lệch 383 chu kỳ ở ngưỡng 0,90 do đỉnh dung lượng sớm (R3) — LFP/graphite thường có dung lượng nhích lên sớm/điều hòa (formation/conditioning) [D]. Ở NMC/ISU: tham chiếu RPT đầu tiên chạm giai đoạn conditioning | Có giá trị khi chỉ ra *khi nào* (chemistry, độ phẳng) tham chiếu quan trọng |
| RPT rate C/5 vs C/2 | Có thông tin nhưng là trục **điều kiện** (vật lý), không định nghĩa. 79/251 cell đổi EOL, max 50 slot | Dùng làm ví dụ "claim thiếu khai rate", không đưa vào admissible set định nghĩa |
| Hiệu chỉnh nhiệt độ/rate | Hợp lệ về vật lý nhưng cần mô hình theo hóa học; không làm được độc lập trên dữ liệu hiện có (Oxford đồng nhất 40 °C, ISU 30 °C cố định, Severson 29–35 °C) | Chỉ làm như covariate/giới hạn, không như trục |
| Chiến lược crossing (đầu tiên/bền vững/nội suy) | Thấp ở Severson [K]: crossing đầu vs 5 điểm liên tiếp lệch median 0, max 2 chu kỳ (1/39 cell lệch). Có thể lớn ở ISU/Oxford vì RPT thưa và có hiện tượng hồi dung lượng | Báo cáo như trục ước lượng |

Gọi C/5 vs C/2 là "lựa chọn định nghĩa" **không hợp lệ**; gọi nó là "claim/phép đo không khai rate" thì hợp lệ.

### 2.2 Phân loại trục (đề xuất bắt buộc)

1. *Định nghĩa* (convention): mẫu số SoH, quy tắc ref, ngưỡng, capacity/energy.
2. *Điều kiện* (physics): rate RPT, nhiệt độ, cutoff V, SOC window achieved (xem `socWindow` chỉ so chuỗi bằng nhau, R3 §3.1).
3. *Ước lượng* (estimator): crossing, nội suy, làm mịn, xử lý censoring.
Báo cáo độ nhạy **tách ba nhóm**, không gộp thành một flip-rate.

### 2.3 Có bảo vệ được việc kiểm claim cell-level của datasheet với các dataset này không?

Chỉ cho một tập con rất hẹp; phần lớn claim cycle-life là **không kiểm được** và phải là `not_comparable` (đúng, nhưng vô giá trị về khoa học nếu đó là kết quả chính).

Lý do domain:
- **Điều kiện lệch cấu trúc.** A123: datasheet ">1000 chu kỳ @ xả 5C, 100% DOD" (retention đọc đồ thị ở 1C/1C), còn Severson sạc nhanh nhiều policy (đa số khắc nghiệt hơn sạc chuẩn 1,5 A) và xả 4C, 30 °C [M R4]. Suy giảm của Severson bị **chi phối bởi điều kiện sạc** (sạc nhanh là biến thí nghiệm); engine chỉ so rate xả ±10% (`policy_v3.json`: 4C vs 5C lệch 20% ⇒ not_comparable) mà bỏ qua rằng trục chính là sạc [D]. So sánh theo "rate xả" là không đủ; phải so toàn bộ envelope (sạc, xả, T, DOD, cutoff, ngưỡng EOL).
- **Cell vs quần thể.** Datasheet "typical" thường là trung bình/trung vị của lô, "min" là cận quy cách. Một bộ 39 cell cùng lô/cùng lab có phân tán lớn (Severson cycle life 150–2300, theo mô tả dataset; và pilot ISU: SoH sd 2 điểm % trong nhóm [K]). Verdict cấp cell cho claim cấp quần thể là category error; phải test **phân phối** (tỷ lệ cell đạt cận, khoảng tin cậy), và nói rõ "claim typical" thì so với trung vị với CI.
- **Phiên bản datasheet.** R4 A12: fast charge 4 A (bản M1A) vs 5 A (bản 2007 M1); Lecu dùng doc MD100009 không có dòng impedance 12 mΩ mà bản distributor có. Verdict phải gắn với hash + ngày + nguồn của đúng bản; đổi bản đổi verdict.
- **Đọc đồ thị.** 5/18 claim A123 của Lecu là đọc đồ thị (R1/R4): sai số lớn; không dùng làm claim kiểm định chặt.
- **Dùng dataset để kiểm claim của chính dataset** (study-reported) là vòng tròn.

Loại claim mà một battery engineer sẽ chấp nhận được:
1. **Dung lượng định mức/tối thiểu** tại điều kiện khai báo (rate, T, cutoff) so với dung lượng chu kỳ đầu *tại đúng điều kiện đó*: kiểm phân phối (n cell ≥ cận?). Ở ISU: rated 250 mAh vs đo C/5 đầu 0,276–0,292 Ah (R3/R4): vượt rated 10–17% — kết quả có thật nhưng phải đọc đúng: cận dưới "minimum" thì consistent, "typical" thì cell đo cao hơn 10–17% đáng lưu ý (có thể do mẫu/lô hoặc điều kiện đo).
2. **Khớp envelope** (cutoff V, dải nhiệt độ vận hành, dòng liên tục tối đa): đây là kiểm *tính hợp lệ của claim cho protocol* (applicability), không phải verdict suy giảm.
3. **Cycle-life/retention** chỉ khi dataset được chọn *vì* khớp envelope của claim (ví dụ Samsung 25R/Mendeley 25 °C, 1C xả, check-up C/5 mỗi 30 chu kỳ — nếu protocol sạc khớp; R4 §4) và claim có đủ đặc tả (ngưỡng, base, điều kiện). Verdict phải kèm margin (A-3).

### 2.4 "RPT slot" (ISU) và "drive cycle" (Oxford) có phải đơn vị có nghĩa?

- **ISU:** slot RPT là *tuần lịch* (nhóm ≥20 còn có slot 0,5 tuần, giả định theo README chưa kiểm bằng `start_stop_time`, R3 §3.2). Số chu kỳ/ngày/tuần khác nhau theo C-rate và DoD của nhóm; cell DoD thấp lão hóa lịch + chu kỳ lẫn nhau [D]. Vậy 1 slot ≠ cùng một lượng lão hóa giữa các nhóm; dịch "2 slot" ở nhóm EOL sớm (EOL ở slot 5) là 40%, ở nhóm EOL slot 30 là 7% (R3 đã cảnh báo tỷ lệ tương đối bị thổi phồng khi EOL sớm). Tốt nhất: quy đổi sang thời gian (tuần) và, khi có Cycling_json, sang Ah-throughput/EFC; trước khi có mapping điều kiện thì chỉ báo cáo *trong nhóm* hoặc dạng tỉ lệ SoH tại slot cố định (ΔSoH), không tổng hợp xuyên nhóm theo đơn vị slot. Ngoài ra RPT tự nó tiêu tốn chu kỳ và thứ tự C/5→C/2 trong một RPT có thể ảnh hưởng (nhiệt, nghỉ) — cần xác nhận trong README (chưa kiểm) [D/S].
- **Oxford:** characterization mỗi 100 "drive cycle". Cần đọc Readme xem một "cycle" là một lần lặp profile Artemis (xả bán phần) hay một chu kỳ sạc–xả đầy; nếu là bán phần thì không so được với chu kỳ đầy của Severson. 3/8 flip với max 600 chu kỳ là số nhỏ-n, bước lấy mẫu 100 ≈ độ phân giải; đồng nhất 40 °C, 8 cell cùng điều kiện nên *có* thể ước lượng nhiễu replicate (tốt) nhưng n=8. Pilot chuyển checkpointIndex ↔ chu kỳ: ở engine, `observed_eol` trả `cycle` hoặc `checkpointIndex` tùy bản ghi **[C eol_v3.py:19]**, nên tolerance `max(5, ...)` **[C eol_v3.py:34]** có nghĩa 5 chỉ số checkpoint (=500 drive cycle) trong trường hợp này — đơn vị trộn.
- **Cách xử lý giới hạn độ phân giải:** (i) EOL là **khoảng** [lần cuối ≥ ngưỡng, lần đầu < ngưỡng] (interval-censored), nội suy tuyến tính chỉ là điểm đại diện kèm khoảng; (ii) verdict "flip" chỉ khi hai khoảng EOL **rời nhau** (không chỉ khác điểm); (iii) báo cáo độ rộng khoảng (=bước RPT) cạnh mọi dịch; dịch < độ rộng khoảng ⇒ "không phân giải được", không đếm là flip hay không-flip; (iv) cell chưa chạm ngưỡng: censor phải; (v) ưu tiên báo cáo ΔSoH tại N cố định (không bị lượng tử hóa) song song với ΔN.

### 2.5 Bất định đo và căn cứ dung sai khi tiêu chuẩn bị paywall

Reviewer domain sẽ đòi:
1. **Ba nguồn nhiễu tách riêng:** (a) thiết bị (độ chính xác dòng/điện áp; Gering 2023, ±0,025% ở đúng dải dòng, chỉ abstract; R2 §3 — dùng được nhưng nhỏ so với nguồn khác), (b) điều kiện (nhiệt độ cell thực: Severson cell nóng lên tới 35 °C khi xả 4C; ISU 30 °C chamber), (c) **cell-to-cell** (thường nguồn lớn nhất [D]; đo được ngay từ dữ liệu replicate: ISU 3–4 cell/nhóm, Oxford 8 cell). Dùng (c) làm *nền tảng dung sai dựa dữ liệu*; không cần chuẩn paywall.
2. **Tolerance quét như tham số, không "đóng băng" 5% hay 1 điểm %** (R2 §3 đã đề xuất). Căn cứ chuẩn: không được viết IEC 62660-1/61960 "quy định dung sai X" khi chỉ có tóm tắt thứ cấp (R2 đã ghi: IEC 61960-3 ngưỡng 60% vs 80% mâu thuẫn). Ghi: "thực hành điển hình, văn bản gốc chưa kiểm". Nên mua/mượn qua thư viện IEC 62660-1 và 61960-3, hoặc nhờ collaborator có bản. Thiếu bản chuẩn là rủi ro nhưng không fatal nếu bài không *dựa* vào chuẩn mà chỉ dẫn chiếu.
3. **Tolerance trong không gian SoH (điểm %), không trong không gian chu kỳ.** Claim datasheet dạng "≥X% sau N chu kỳ" ⇒ dung sai tự nhiên là điểm % dung lượng; dung sai chu kỳ phụ thuộc độ dốc.
4. **Propagation:** bootstrap/Monte Carlo trên nhiễu cell (residual quanh đường làm mịn) → phân phối EOL → verdict xác suất; hoặc khoảng. CI cluster theo nhóm.
5. **Tiêu chí "đủ lớn để quan tâm":** hiệu ứng định nghĩa phải so với nhiễu replicate; nếu < nhiễu thì không phải "verdict flip có ý nghĩa". (Pilot hiện không có phép so này.)

### 2.6 Lỗi/giả định ngây thơ trong code và pilot

| # | Vấn đề | Nhãn | Mức |
|---|---|---|---|
| 1 | D1 hard-code 1,1 Ah trong rule EOL; dùng cho mọi dataset là sai về domain (nominal mỗi cell khác; trên cell có Q0>nominal SoH>100%) | [C eol_v3.py:17; trajectory.py:21] | Nặng |
| 2 | EOL cố định 0,80, so `<`, **crossing đầu tiên, không nội suy, không bền vững** | [C eol_v3.py:12,18] | Trung bình: ở Severson tác động nhỏ [K] (đỉnh lệch median 0, max 2); lớn hơn ở dữ liệu thưa/có hồi dung lượng [D] |
| 3 | Chỉ số EOL trả `cycle` hoặc `checkpointIndex` dưới một tên; tolerance `max(5, 5%·claim)` tính theo đơn vị chỉ số, không có đơn vị; 24 vs 235 flip trên ISU phụ thuộc đúng quy ước này (R3) | [C eol_v3.py:19,34] | Nặng |
| 4 | Fade rule tính fade **tương đối so s0** tại đầu cửa sổ ⇒ D1/D2 triệt tiêu (ablation "0/24" là hệ quả toán học, R3 #4); claim datasheet thật thường là retention tuyệt đối theo base nêu rõ (rated/initial) mà engine không phân tích | [C fade_v3.py:48] | Nặng cho phần claim |
| 5 | Dung sai fade: `min(max(1pp, 5%·claim), 5pp)` ⇒ với claim fade ≤20 điểm % tolerance = đúng 1 điểm %, nhỏ hơn sd cell-to-cell ~2 điểm % tại slot 8 ISU [K]; không có cơ sở bất định đo | [C fade_v3.py:52; policy_v3.json] | Nặng: verdict cùng claim khác nhau giữa các cell cùng nhóm |
| 6 | Tham chiếu: chỉ "mean 3 chu kỳ đầu" hoặc "checkpoint đầu"; validator **từ chối** mọi ref khác ⇒ không chạy sensitivity qua engine (R3) | [C trajectory.py:64-67,85-102] | Cấu trúc |
| 7 | `knee_flag(early_cycles=100, late_cycles=100)` cắt **100 điểm** (`ordered[:early_cycles]`), không phải 100 chu kỳ; với chuỗi thưa (bước 25) cửa sổ là 2500 chu kỳ; hai cửa sổ chồng lên nhau khi <200 điểm; "knee" bằng tỷ số dốc >3 là thô so với Attia 2022 (các phương pháp knee cho kết quả khác nhau) | [C stage.py:56-68] | Trung bình (nếu dùng knee) |
| 8 | Comparability: `tierMismatchComparable: true` cho so Tier A (RPT) với Tier B (trong-protocol); khác biệt này về domain là lớn (dung lượng trong-protocol đo ở rate cao/nhiệt độ cell không chuẩn so với RPT tại điều kiện chuẩn) | [C policy_v3.json; comparability_v3.py:71-76] | Trung bình |
| 9 | `protocol` không khai ⇒ vẫn "comparable"; `socBasis` không rule nào đọc; chỉ so chuỗi bằng nhau trên rate/SOC | [C comparability_v3.py:49-62] | Trung bình |
| 10 | Pilot: "claim" = chính EOL cơ sở ⇒ flip rate là phép tự nhất quán, không phải bằng chứng verdict thật (R3 §3.2) | [M] | Phải nói thẳng trong bài |
| 11 | Pilot: tập admissible tự chọn ad hoc (max-10-cycle, mean-2-checkpoint…); D1 cho ISU/NASA dùng nominal lệch Q0 xa (R3) ⇒ số "ISU D1↔D2 20%" không đại diện cho một lựa chọn thật | [M] | Phải tiền đăng ký |
| 12 | Severson từ bảng dẫn xuất chứ không từ raw; locator trỏ .mat gốc (R3 #5); và Lecu README ghi "cycle 1 vắng ở mọi cell" trong khi `cells_summary.csv` có cycle 1 [K] — cần kiểm xem chỉ số đã lệch 1 (0-based/1-based) trước khi nói "reference = cycle 1" | [M + K] | Phải kiểm bằng raw |
| 13 | Bug parse ISU 40/251 (R3) | [M] | Phải sửa trước mọi con số ISU |

---

## 3. Phiên bản tối thiểu tôi sẽ chấp nhận (B+)

**Tiêu đề kiểu:** "Sensitivity of lifetime labels and capacity-retention claims to SoH/EOL conventions across public Li-ion cycling datasets" (không có chữ "abstention").

**Dữ liệu (đã nằm trong tay, có hash):**
- Severson **từ raw** (sửa môi trường h5py + lock; hoặc ghi rõ nếu chỉ dùng bảng dẫn xuất) — 47 cell, 39 chạm 80%.
- ISU-ILCC 251 cell (đã sửa parse) **kèm bảng nhóm→điều kiện** (tải từ bài arXiv 2307.08382 hoặc Cycling_json 10,2 GB).
- Oxford 8 cell (ODbL: chú ý share-alike cho bảng phát hành).
- NASA: bỏ khỏi bài (licence không rõ, 4 cell, R3 §2) hoặc chỉ dùng nội bộ không phát hành.
- Tùy chọn có giá trị: một dataset NMC/NCA 18650 khác có V–Q (Samsung 25R Mendeley, CC BY 4.0, R4) để có một hóa học thứ ba và hỗ trợ energy basis.

**Thí nghiệm bắt buộc:**
1. **Tiền đăng ký tập admissible** theo ba nhóm (§2.2), mỗi lựa chọn có lý do domain và điều kiện áp dụng (ví dụ nominal-based SoH chỉ khi |Q0/Qnom−1| ≤ ngưỡng khai trước).
2. **EOL dạng khoảng** + nội suy + crossing bền vững; ngưỡng 70/75/80/85/90 làm đường cong.
3. **Capacity vs energy** trên cell có V–Q (Oxford RPT, ISU QV, Severson raw/Samsung). Đối chiếu độ lớn với Preger 2026 (sau khi đọc full text) và nêu phần khác biệt.
4. **Phân rã tín hiệu/nhiễu:** dịch định nghĩa so với phân tán replicate (ISU 63 nhóm, Oxford 8 cell, Severson các policy trùng nếu có) — chỉ số `|ΔEOL_def| / range_replicate`.
5. **Phân rã độ dốc:** ΔN ≈ ΔSoH/slope, chỉ ra cell/giai đoạn nào khuếch đại (đường phẳng gần ngưỡng).
6. **Ổn định thứ hạng** (Kendall τ, Spearman) của cycle life giữa các định nghĩa, theo dataset — liên hệ nhãn ML (BatteryLife/BatteryLake chỉ dùng một định nghĩa).
7. **Điều kiện RPT** (ISU C/5 vs C/2) trình bày như trục điều kiện riêng.
8. **Cluster-bootstrap theo nhóm** cho mọi CI; báo cáo phân tầng theo dataset, không pool một con số.
9. **Case study claim (nhỏ, trung thực):** một datasheet A123 (đúng phiên bản + hash), vài claim kiểm được (dung lượng định mức/minimum ở điều kiện khớp; envelope V/T) và minh họa claim cycle-life ⇒ `not_comparable` kèm **danh sách điều kiện lệch**; kèm một claim cận lỏng để minh họa vấn đề margin (A-3). Không tính accuracy, không coverage–risk.

**Hình/bảng:**
- T1: ma trận trục × dataset (n cell, đơn vị EOL, độ phân giải, censoring).
- F1: EOL(ngưỡng) cho cell tiêu biểu (khoảng, không điểm).
- F2: ΔEOL_def vs phân tán replicate (hình chính của bài).
- F3: phân rã ΔSoH/slope.
- F4: ổn định thứ hạng theo định nghĩa.
- F5: energy vs capacity (nếu đủ dữ liệu).
- T2: checklist báo cáo tối thiểu, mỗi mục kèm độ lớn hiệu ứng đo được; phát hành bảng nhãn biến thể (kiểm licence derivative: Oxford ODbL, ISU/Severson CC BY).

**Được phép nói:**
- "Trên N cell/ M dataset, X% (CI cluster) tổ hợp (cell, trục) có dịch định nghĩa lớn hơn nhiễu replicate; trục Y chiếm phần lớn."
- "Ngưỡng EOL và [energy basis nếu đo] là hai trục có tác động vượt nhiễu; mẫu số nominal chỉ quan trọng khi Q0 lệch nominal > Z%."
- "Một tập claim datasheet nhỏ cho thấy ... điều kiện lệch cấu trúc khiến phần lớn claim cycle-life không kiểm được bằng dữ liệu công khai."
- Khuyến nghị báo cáo tối thiểu (là đề xuất, không là chuẩn).

**KHÔNG được nói:**
- Bất kỳ accuracy/F1 cho verdict (48/48 là conformance; 0,875 là baseline đọc đuôi claimId; 54/54, 52/54 chưa tái lập — R3 §1e).
- "Stability-gated abstention giảm rủi ro" hay đường coverage–risk với ~24 claim.
- "Định nghĩa X sai/Y đúng"; chỉ "báo cáo X vì kết quả khác Y bao nhiêu".
- Số ISU hiện lưu trong repo (median RPT 17, fade 51%), "63 điều kiện" như biến phân tích khi chưa có mapping; mọi số NASA nếu chưa rõ licence.
- Tuyên bố "đầu tiên/không ai làm" khi chưa đọc full text Preger, Attia, Lecu, BatteryLake (R2/R1: chỉ abstract).
- Dung sai "theo IEC 62660-1/61960" khi chưa có văn bản chuẩn.
- Rằng C/5↔C/2 là "mơ hồ định nghĩa"; rằng SoC reconstruction OCV là "sai số tra OCV" (R3 §1b: chủ yếu quá thế 1C vs pseudo-OCV 40 mA).
- Kết luận về cơ chế lão hóa (D3-5 của chính repo cũng cấm).

---

## 4. Đóng góp của collaborator: cái gì không thể làm đáng tin một mình

**Không thể quyết định đáng tin bởi sinh viên không có domain (cần collaborator):**
1. Tập admissible theo hóa học/format: khi nào SoH theo nominal là hợp lệ; khi nào chu kỳ đầu/RPT đầu là tham chiếu hợp lý (formation, conditioning, capacity rise ở LFP).
2. Phân loại định nghĩa vs điều kiện vs ước lượng, và độ lớn hiệu ứng vật lý của rate/nhiệt độ lên dung lượng (cần số của hóa học cụ thể, tôi không tự đưa số).
3. Ngưỡng nhiễu/dung sai: nguồn nhiễu nào đáng tính; cách phân biệt nhiễu cell vs hồi dung lượng/artifact đo.
4. Đọc protocol từng dataset: "drive cycle" Oxford là gì; thứ tự C/5–C/2, nghỉ, tiền điều kiện trong RPT ISU; nhiệt cell thực khi xả 4C Severson; chu kỳ nào là conditioning.
5. Đọc datasheet: typical vs minimum, điều kiện "chuẩn" của từng hãng, phiên bản; claim nào có ý nghĩa kiểm thực nghiệm.
6. Tính energy đúng (tích phân V–Q, cutoff, rate) và diễn giải energy vs capacity.
7. Duyệt checklist cuối (reviewer domain sẽ nhìn vào đây trước).
8. Truy cập chuẩn IEC 62660-1/61960 hoặc xác nhận thực hành phòng thí nghiệm.

**Có thể làm một mình:** sửa parse ISU, reader raw có hash, tham số hóa engine, EOL khoảng/bootstrap/cluster CI, phân rã slope, ổn định thứ hạng, hình/bảng, đóng gói tái lập, kiểm licence, đọc paper (Preger, Attia, BatteryLife full text), soạn bản nháp checklist.

**Rater thứ hai:** cần ngay khi có nhãn claim (≥2 rater độc lập, kappa). Nếu không có, không đưa bất kỳ phần "nhãn verdict" nào vào bài.

Ước lượng công (R3): ~60 h (48–88) chỉ để có phân tích tiền đăng ký tái lập; với 10–15 h/tuần ≈ 4–6 tuần; case study claim + collaborator trao đổi thêm ~2–3 tuần. A đầy đủ (claim độc lập ~100 + nhãn 2 rater + dataset bổ sung) không khả thi trong thời gian ngắn.

---

## 5. Kill criteria (tìm thấy sau 2–4 tuần tới thì hạ/dừng)

Cho B/B+:
1. **Sau khi sửa parse + có mapping + EOL dạng khoảng:** với mọi trục *định nghĩa* trừ ngưỡng EOL, dịch EOL nhỏ hơn phân tán replicate (ví dụ <1× range nhóm) ở >80–90% nhóm ⇒ kết quả = "chỉ ngưỡng (và có thể energy) quan trọng", bài giảm xuống Data in Brief/short communication; không đưa lên Energy and AI.
2. **Preger 2026 (full text)** đã bao quát capacity/energy + reference/threshold nhiều dataset ⇒ hạ B xuống mở rộng phụ; dừng tuyên bố novelty.
3. **Không đọc được Severson raw trong 2 tuần** ⇒ bỏ Severson khỏi phân tích chính (provenance không khớp, R3 #5) hoặc ghi rõ "bảng dẫn xuất"; nếu bỏ thì còn ISU+Oxford (mất hóa học LFP) — cân nhắc lại.
4. **Không lấy được bảng nhóm→điều kiện ISU** ⇒ không phân tầng được 82% mẫu; chỉ báo cáo trong-nhóm; xem lại giá trị bài.
5. **Flip-rate phụ thuộc quy ước tolerance** (ISU 24/245 vs 235/245 giữ nguyên khi chuyển dung sai sang không gian SoH có cơ sở replicate) ⇒ "flip rate" không là metric ổn định; bỏ khỏi headline, dùng dịch/khoảng.
6. Collaborator domain xác nhận: các hiệu ứng chính (đặc biệt ISU 20%/NASA 29% từ mẫu số nominal) là *hiển nhiên/đã là thực hành chuẩn* (ai cũng dùng Q0 đo) ⇒ trục mẫu số rút khỏi đóng góp.

Cho phần claim (A/B+):
7. Sau bổ sung dataset và rà claim: <15 claim thuộc loại có thể ra consistent/inconsistent (không phải not_comparable/insufficient) ⇒ bỏ coverage–risk, chỉ giữ case study.
8. Kappa hai rater <0,6 trên 30 claim thử (R4 §5 đề xuất quy trình) ⇒ nhãn không đáng tin; bỏ mọi tuyên bố verdict.
9. Đọc toàn văn Lecu (cần PDF từ ai có quyền) cho thấy họ đã làm comparability theo điều kiện + abstention cho verdict claim–measurement ⇒ bỏ contribution (3) khỏi A hoàn toàn.
10. Datasheet bổ sung (Samsung/LG/Panasonic) có licence/cấu trúc không cho phép kiểm cycle-life (điều kiện sạc khác, EOL không định nghĩa) ⇒ A chết, còn B+.

Cho C: không có điều kiện cứu; dừng.

---

## 6. Giới hạn của chính bản phản biện này

- Không đọc full text Preger, Attia, Lecu, BatteryLake, BatteryLife (chỉ qua R1/R2); không đọc chuẩn IEC/ISO.
- Các số "domain [D]" (độ nhạy nhiệt độ, vật lý rate, hồi dung lượng, hành vi LFP) là kiến thức chung chưa kiểm nguồn trong phiên này; collaborator cần xác nhận trước khi đưa vào bài. Tôi chưa dùng web.
- Kiểm tra phụ [K] ở §7 là thô; số dùng để định hướng, không để trích.

## 7. Kiểm tra phụ của tôi (read-only; scratch trong bộ nhớ, không ghi file ngoài báo cáo này)

- **Severson** (`D:\Project_3\research\bess_evidence_validation\v3_spike\out\cells_summary.csv`, 39 cell có EOL): Q0 (chu kỳ 1) từ 1,066 đến 1,108 Ah, median 1,096; crossing D2(mean-3) 0,80 lần đầu vs 5 điểm liên tiếp: lệch median 0, max 2 chu kỳ, 1/39 cell lệch. Bảng bắt đầu ở cycle 1 (Lecu README nói cycle 1 vắng — cần kiểm lệch chỉ số).
- **ISU** (`scratchpad\out\isu_rpt_series.json`, C/5, 63 nhóm, nhóm = trường `group`): dùng chỉ số slot theo danh sách đã loại None (xấp xỉ; không đồng nhất slot thực): sd SoH tại slot 8 trong nhóm — median 2,06 điểm %, p90 8,29 (58 nhóm có đủ độ dài); range EOL trong nhóm (≥2 cell chạm) — median 4 slot, p90 10 (63 nhóm); median EOL slot 11,5. Ghi chú: giả định "cùng nhóm = cùng điều kiện" theo ID `G#C#` (R3).

**Xác nhận:** không tạo/sửa/xóa gì dưới `D:\Project_3`. File duy nhất tôi viết: báo cáo này, trong scratchpad.
