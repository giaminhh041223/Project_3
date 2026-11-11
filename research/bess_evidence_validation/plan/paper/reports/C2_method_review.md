# C2 — Phản biện phương pháp luận và tính khả thi: Option A / B / C

Ngày: 2026-11-11. Vai trò: reviewer về evaluation methodology. Phạm vi đọc: R1–R4, `out/pilot_*`, `v3/bench/*.py`, `v3/rules/eol_v3.py`, `policy_v3.json`, `requirements.lock.txt`. Không dùng web (không cần spot-check; mọi trích dẫn phương pháp dưới đây là kiến thức nền của tôi, ghi rõ "chưa kiểm trong phiên này"). Không ghi gì dưới `D:\Project_3`.

Nhãn căn cứ cho mỗi phản biện: **[M]** = grounded-in-material (R1–R4/pilot); **[C]** = grounded-in-code (file:dòng); **[P]** = nguyên tắc phương pháp luận; **[S]** = suy đoán (ghi rõ). Mức: **FATAL** (không sửa được trong phạm vi hiện tại thì không nên nộp theo khung đó) / **FIXABLE** (kèm cách sửa).

Số liệu tính của riêng tôi (Clopper–Pearson chính xác, SE kappa xấp xỉ, Hanley–McNeil): ghi rõ là phép tính của tôi, đã chạy bằng scipy/python trong scratchpad, không lấy từ nguồn nào.

---

## 0. Kết luận ngắn

| Option | Khuyến nghị reviewer (thực thi tốt nhất, thực tế) | Lý do một dòng |
|---|---|---|
| A (hybrid) như đang phát biểu | **Major revision, nghiêng reject** nếu đóng góp (3) được trình bày như kết quả coverage–risk trên claim thật | (3) vòng tròn/rỗng về mặt toán và không có ground truth; n claim thật ≤ 24 |
| A-lite (B + phần (3) hạ cấp thành minh họa giải tích + case study mô tả) | **Major → minor** sau 1 vòng | Giữ được "so what" mà không tuyên bố điều dữ liệu không chống được |
| B (thuần độ nhạy định nghĩa) | **Major** (khả năng cao thành minor sau sửa) | Kết quả có thể bị coi là "hiển nhiên" nhưng đo được, tái lập được, ít phụ thuộc nhãn |
| C (framework/ontology) | **Reject** | Chồng lấn Lecu/Fierro, không có đánh giá độc lập, mapping 0 axiom |

Khuyến nghị của tôi: **làm B làm xương sống, thêm (3) ở dạng "A-lite"**, hoãn A đầy đủ (≥100 claim, 2 rater) sang bài thứ hai chỉ khi có người chấm thứ hai và đồng tác giả chuyên ngành. Lý do chính: một phát hiện mà tôi tin được từ pilot không phải "D1 vs D2 đổi 35 chu kỳ" mà là **độ nhạy lớn nằm ở ngưỡng EOL và ở lượng tử hóa/censoring**, còn các trục reference/D1–D2 trên Severson là nhỏ (median 2 chu kỳ, 0 flip) [M R3 §3.2]. Bài báo trung thực phải xây quanh việc phân rã độ nhạy theo trục, không xây quanh "flip rate" một con số.

---

## 1. Phản biện theo từng option

### 1.1 Option A (hybrid) — như phát biểu

1. **(3) "stability-gated abstention" đánh giá bằng coverage–risk là vòng tròn/rỗng — FATAL nếu giữ nguyên.** [P + M]
   Nếu "risk" = tỷ lệ verdict đổi khi đổi định nghĩa, và gate = "chỉ phát verdict khi bất biến trên tập admissible", thì risk trên tập đã phát verdict bằng 0 *theo định nghĩa*; đường coverage–risk chỉ đo độ lớn của tập bị loại chứ không đo "đúng/sai". Nếu "risk" = sai so với nhãn, thì nhãn nào? Không có verdict ground truth ở đâu cả [M R4 §4, R3 §0]. Nhãn sinh từ cùng trajectory bằng công thức của rule (conformance 48/48; slot baseline 0,875) [C `build_benchmark_v3.py:150-159, 167-175`; `evaluate_v3.py:55-63`] là chính vòng tròn đã bị review nội bộ chỉ ra. Nếu rater người gán nhãn nhưng nhìn thấy một EOL cụ thể thì nhãn nhúng đúng một định nghĩa. Sửa: xem §3 (thiết kế không vòng tròn) — hạ (3) thành (i) quy tắc giải tích dạng khoảng, (ii) kiểm tra leave-one-definition-out và (iii) hội tụ với bất đồng của người chấm; bỏ tuyên bố "risk giảm".
2. **Gate thực chất là số học khoảng — reviewer sẽ nói "tầm thường" — FIXABLE bằng cách nói thẳng.** [P] Verdict bất biến ⇔ claim nằm ngoài hợp các dải [EOL_min−tol, EOL_max+tol] trên tập admissible. Đây là sensitivity analysis / robust decision (partial identification). Hãy trình bày như vậy; đóng góp là *đại lượng khoảng EOL theo từng cell và phân rã theo trục*, không phải thuật toán abstention mới.
3. **Tập admissible tùy tiện (garden of forking paths) — FIXABLE**, xem §2.1.
4. **Headline "flip rate" là sản phẩm của dung sai và của phân phối claim — FIXABLE**, xem §2.2. Bằng chứng nội bộ: ISU D1↔D2 flip 24/245 theo `coded` nhưng 235/245 theo `rel5` [M pilot_summary]; và pilot đặt claim = EOL cơ sở nên flip chỉ là |Δ|>tol, không phản ánh claim thật (pilot tự thừa nhận "kiểm tra tự nhất quán") [M R3 §3.2 "KHÔNG cho thấy (i)"].
5. **Quần thể claim thật không đủ để đánh giá — FATAL cho phần "evaluated on real claims", FIXABLE bằng cách hạ tuyên bố.** [M R4 §4] ≤ 24 claim độc lập, ~70% một cell model (A123), ước tính ~60% not_comparable, chỉ ~4–6 consistent / 1–3 inconsistent. Số claim thực sự đi qua gate (có thể quyết định) ≈ 8–10. Clopper–Pearson (tôi tính): 2/24 → [0,01; 0,27]; 5/24 → [0,07; 0,42]; 12/24 → [0,29; 0,71]; 0/24 → [0; 0,14]. Không có phát biểu coverage–risk nào có nghĩa ở n này.
6. **Khả thi: bốn việc lớn trong một bài (định nghĩa, 300 cell, claim thật + 2 rater, checklist) với một người 10–15 h/tuần, chưa có rater 2 và chưa có đồng tác giả — FIXABLE bằng phân tầng/cổng quyết định** (§5, §6).
7. **Rủi ro "hiển nhiên"/novelty — FIXABLE một phần.** [M R2 §1A, §6] Preger 2026 (capacity vs energy, tới 15% chu kỳ), BatteryLife (80%, Q0 vs Q1), Attia 2022 đã ghi nhận "đổi định nghĩa ⇒ đổi số chu kỳ". Chỉ "mức độ" thì chưa đủ; cần phân rã theo trục có CI, đa dataset, khoảng EOL tự do dung sai và khuyến nghị báo cáo có đo được tác dụng. Độ tin của "gap" chỉ TRUNG BÌNH [M R2] nên không dùng chữ "first".

### 1.2 Option B (thuần độ nhạy định nghĩa; phần 1, 2, 4)

1. **"Obvious result" — FIXABLE.** Sửa: báo cáo (a) phân rã phương sai/Shapley theo trục (pilot gợi ý ngưỡng chi phối: Severson 0,85 vs 0,80 median 26 chu kỳ so với D1–D2 median 2) [M]; (b) dạng tolerance-free (§2.2); (c) cho thấy mục nào của checklist loại bỏ bao nhiêu phần bất định (tác dụng của khuyến nghị là đo được, không phải lời khuyên suông).
2. **Phạm vi tổng quát hóa — FIXABLE bằng hạ tuyên bố; FATAL nếu viết "battery cells in general".** [M R3 §2] Chỉ 3 hóa học (LFP, LCO/NMC pouch, NMC pouch nhỏ 250 mAh), Oxford n=8 một điều kiện, ISU không có mapping điều kiện, Severson từ bảng dẫn xuất chứ không phải raw. Phát biểu theo dataset, không gộp.
3. **Đơn vị/độ phân giải không đồng nhất — FIXABLE.** [M R3 §3.2] Chu kỳ vs chu kỳ drive bước 100 vs RPT slot tuần (nhóm ≥20 có slot 0,5 tuần). Sửa: EOL interval-censored (§2.4), tự khai đơn vị, không so "chu kỳ" giữa các dataset.
4. **Lỗi dữ liệu đã biết — FIXABLE nhưng bắt buộc trước mọi con số.** [M R3 §1c; C `summarize_isu_rpt.py:33-37`, `build_benchmark_v3.py:47-49`] 40/251 cell ISU sai do cắt tại `]` đầu tiên.
5. **Tập admissible và tolerance — như A.** FIXABLE.
6. **"Mô tả không giải pháp" — FIXABLE** bằng checklist có ước lượng tác dụng.

### 1.3 Option C (framework/ontology)

1. **Novelty chồng Lecu — FATAL** [M R1 §3: item 6–8 SUBSUMED/PARTIAL; chưa đọc toàn văn Lecu nên mọi tuyên bố "chưa có" không an toàn]. Fierro 2026 đã chiếm "evidence-carrying trace" ở mức SHACL.
2. **Không có đánh giá độc lập — FATAL cho bài framework có tuyên bố hiệu quả.** [M R1 §5.1]
3. **Mapping ontology chỉ label+definition, 0 axiom; manifest tự mâu thuẫn** [M R3 §4 #10] — FIXABLE nhưng tốn công, không đổi được ba điểm trên.
4. **Không biểu diễn được claim thật** (cận một phía, EOL 60% Cnom; `EOL_SOH=0.80` hard-code) [M R1 §5.2; C `eol_v3.py:12`] — FIXABLE (mở rộng engine) nhưng khi đó chính là đi vào A/B.
5. **Lecu cùng venue MDPI Batteries** [M R2 §4] — nhiễu thêm.

---

## 2. Kiểm tra kỹ theo yêu cầu

### 2.1 Tập admissible: ai quyết định, chống forking paths thế nào

Vấn đề [P + M]: pilot do một agent chọn "ad hoc" [M R3 §3.2 "KHÔNG cho thấy (v)"]; người vừa chọn tập vừa phân tích có động cơ vô thức chọn tập cho ra flip. Thêm vào đó có hai lỗi khái niệm trong pilot:

- **Ngưỡng EOL không phải lựa chọn của người đánh giá khi claim đã nêu ngưỡng.** Claim datasheet nêu EOL 60% [M R4]; claim NASA nêu 30% fade (N2). Quét 70/80/85 cho một claim đã khai ngưỡng là đánh giá sai câu hỏi. Ngưỡng chỉ quét cho claim *không khai* ngưỡng (">1000 cycles", không EOL). Tách thành hai lớp: *claim tự xác định* (ngưỡng/mẫu số/đơn vị khai trong claim; không quét) và *claim thiếu đặc tả* (quét tập admissible).
- **"D1 = Q/danh định" không đương nhiên admissible ở mọi dataset.** ISU danh định 0,25 vs đo C/5 đầu 0,276–0,292 Ah; NASA 2,0 vs 1,86 [M R3 §3.2 mục 2]. Dịch EOL ISU median 20% là độ nhạy của *mẫu số*, không phải của một định nghĩa đã được ai dùng hợp lệ trên dataset này. Admissibility phải xét theo (dataset × trục), không toàn cục.

Quy trình làm tập có nguyên tắc:
1. **Tiêu chí nhập cuộc viết trước bằng văn bản** (hash/commit trước khi mở analysis): một mức của một trục là admissible nếu (a) được dùng/khuyến nghị trong ≥2 nguồn độc lập thuộc nhóm {bài dataset gốc, tiêu chuẩn, hướng dẫn thực hành, ≥k bài trong một mẫu văn liệu xác định bằng truy vấn ghi lại}; hoặc (b) là định nghĩa công bố của chính dataset (vd D1 trùng `cycle_life` Severson 39/39 [M R3 §1a]). Bảng nguồn có locator. Tiêu chuẩn IEC/ISO paywalled, không đọc được [M R2 §0, §3] → chỉ cite như "thực hành điển hình", không dùng làm căn cứ ngưỡng.
2. **Hai người phân loại độc lập, mù với kết quả**: sinh viên + một chuyên gia (đồng tác giả hoặc cố vấn) bỏ phiếu admissible/inadmissible cho từng mức *trước khi* chạy phân tích trên dữ liệu confirmatory; bất đồng ghi lại và báo cả hai tập (core = đồng thuận; extended = hợp).
3. **Negative-control (định nghĩa chắc chắn không admissible)**: vd tham chiếu = chu kỳ cuối, EOL 50%, mẫu số = dung lượng ngẫu nhiên. Nếu gate cũng "abstain" tương tự trên chúng thì phương pháp không phân biệt được; nếu không, đó là bằng chứng hiệu lực. Chi phí thấp, reviewer thích.
4. **Ghi thẳng số lượng định nghĩa đã xét kể cả bị loại** (không chỉ tập cuối), và báo kết quả theo **specification curve / multiverse** trên toàn bộ tập, đánh dấu mức core. [P] (Steegen et al. 2016 "multiverse analysis"; Simonsohn et al. 2020 "specification curve analysis" — trích từ trí nhớ, chưa kiểm trong phiên này.)
5. **Một trục mỗi lần (OAT) và full-factorial** đều được báo, vì flip có thể do tương tác; tập lớn nhất factorial hiện là 2 (SoH ref) × ~3 (reference rule) × 3 (ngưỡng) × 2 (rate) × 2 (cap/energy) = 72 — chấp nhận được về tính toán.
6. **Trục capacity vs energy**: dữ liệu hiện có không chứa energy theo chu kỳ cho mọi dataset [S: chưa kiểm]; nếu không tính được cho ≥2 dataset thì bỏ khỏi tập, đừng nêu trong contribution. Trục "RPT rate C/5 vs C/2": chỉ ISU có (251 cell) [M R3 §1c].

### 2.2 "Verdict flip" và dung sai tùy ý

Gốc rễ [C `eol_v3.py:34`]: `tol = max(5, claimed × relativeTolerance)`; "5" không có đơn vị, vô nghĩa khi đơn vị là RPT slot (nên 24/245 vs 235/245). Hai lỗi hệ thống: (i) đơn vị; (ii) tolerance cố định "một con số" cho mọi claim/dataset. Cách báo cáo để headline không là artefact:

1. **Đại lượng chính là tolerance-free và claim-free**: với mỗi cell, *khoảng EOL* [EOL_min, EOL_max] trên tập admissible (cùng đơn vị tự nhiên, kèm khoảng censor của chính phép đo — §2.4) và độ rộng tương đối w = (max−min)/median. Báo phân phối của w theo dataset × trục (median, p90, max; CI cluster bootstrap). Đây là điều pilot đã có (median |ΔEOL|, p90, max) nhưng cần đồng bộ đơn vị và phân tầng.
2. **Flip là hàm của (tolerance, vị trí claim)**: vẽ *đường flip–tolerance* (tol từ 0 đến 20% hoặc theo đơn vị vật lý) và *dải bất định theo tỉ lệ claim/EOL* (flip xảy ra khi |claim−EOL_k| nằm quanh tol; claim cách xa EOL thì verdict ổn định). Nêu rõ: tỷ lệ flip trên claim thật phụ thuộc vào phân phối claim — không phải thuộc tính của dữ liệu.
3. **Tolerance có nguồn**: lấy từ độ chính xác thiết bị (Gering et al. 2023: ±0,025% ở dải dòng đúng; dQ/dcycle <0,005%/chu kỳ [M R2 §3, trạng thái abstract/partial]) làm *sàn*; vài mức tham số quét; không tự đặt 5% rồi coi như chuẩn.
4. **Phân biệt flip "chắc chắn" và "có thể"** khi khoảng EOL bị censor theo checkpoint: chỉ gọi là *definite flip* khi hai khoảng EOL không giao nhau.
5. **Specification curve** cho một vài claim minh họa (vị trí claim khác nhau), và *bảng đơn vị* tự khai.
6. Không báo "X% verdict đảo" ở abstract mà không kèm điều kiện (tol, tập, phân phối claim).

### 2.3 Thiết kế đánh giá không vòng tròn (coverage–risk)

**Trước hết: câu trả lời trung thực.** Với ~24 claim độc lập (hoặc ~100 claim chưa có nhãn, hai rater, chưa có rater thứ hai), **không khả thi** để đưa ra một đường coverage–risk có nghĩa thống kê về "risk = sai so với sự thật". Ước tính của tôi: chỉ khoảng 25–40% claim thật ở trạng thái "quyết định được" [S, ngoại suy từ R4: ~60% not_comparable] ⇒ với 100 claim còn 25–40 claim đi qua gate; Clopper–Pearson cho 10/120 là [0,04; 0,15], cho 3/60 là [0,01; 0,14] — không đủ so sánh hai gate khác nhau vài điểm %. Phát biểu yếu hơn nhưng bảo vệ được: **(W1)** trên một tập claim được trích độc lập, mỗi claim được phân loại là *tự xác định / thiếu đặc tả / ngoài phạm vi dữ liệu*, tỷ lệ claim mà verdict phụ thuộc vào lựa chọn định nghĩa nằm trong khoảng [a,b] (CI chính xác); **(W2)** quy tắc gate khoảng *tổng quát hóa* sang một định nghĩa chưa thấy (leave-one-definition-out) trên 300 cell và lưới claim tổng hợp.

Ba nguyên tắc để không vòng tròn:
- Nhãn không được tính bằng cùng hàm/cùng trajectory dùng cho engine; người gán không thấy output engine.
- "Risk" không được định nghĩa bằng chính đại lượng mà gate dùng để loại (bất biến ⇒ risk=0 tầm thường).
- Mục tiêu đánh giá phải nằm *ngoài* tập admissible đã dùng để xây gate: một định nghĩa/phép đo/dữ liệu bị giữ lại.

**Thiết kế đề xuất (ba lớp, tăng dần chi phí):**

**Lớp 1 — Không người, đủ power: leave-one-definition-out trên lưới claim tổng hợp.**
- Dữ liệu: 300 cell (Severson 47, ISU 251, Oxford 8) với ISU phân tầng theo nhóm.
- Thủ tục: với mỗi cell và mỗi vị trí claim trong một lưới (claim/EOL cơ sở = 0,5…1,5, bước đều), với mỗi định nghĩa k trong tập: xây gate chỉ từ S∖{k} (verdict bất biến trên S∖{k} ⇒ phát verdict; ngược lại abstain); *risk* = verdict dưới k khác verdict gate đã phát. So với (i) gate ngẫu nhiên cùng coverage, (ii) không gate (verdict của định nghĩa mặc định), (iii) oracle (biết k).
- Đo: AURC/AUGRC [M R2 §1C: Geifman & El-Yaniv; Traub 2024] với cluster bootstrap theo nhóm/policy; báo riêng từng dataset.
- Giá trị: kiểm tra gate có *dự đoán* được tính bất biến dưới định nghĩa chưa thấy hay không — mệnh đề có thể sai. Lưu ý: kết quả phần lớn suy ra được giải tích (số học khoảng); nên báo cả công thức, thí nghiệm chỉ xác nhận tính xấp xỉ dưới censoring/nhiễu. Giới hạn trung thực: claim là *tổng hợp*, không phải claim nhà sản xuất.

**Lớp 2 — Có người (cần rater 2): hội tụ giữa gate và bất đồng của con người, không dùng "verdict đúng".**
- Dữ liệu: ≤24 claim độc lập hiện có (+ tới ~100 nếu thêm dataset ngoài). Cho cả claim "comparable" và "not comparable" theo gate.
- Rater thấy: nguyên văn claim + locator + bảng protocol của dataset (C-rate, nhiệt độ, DoD, cutoff, ngưỡng EOL đã khai) + tóm tắt đo ở dạng *không suy ra được EOL dưới nhiều định nghĩa* (vd dung lượng đầu, dung lượng cuối, số chu kỳ tối đa); **không** thấy output engine, **không** thấy EOL tính sẵn, **không** thấy nhãn của rater kia. Giai đoạn 1: chỉ claim + protocol, gán *quyết định được trong nguyên tắc?* (có/không/không biết) và liệt kê điều kiện thiếu. Giai đoạn 2: sau khi khóa giai đoạn 1, thêm tóm tắt đo và gán verdict 4 trạng thái + danh sách giả định định nghĩa đã dùng.
- Bất đồng không bị "adjudicate đi": **bất đồng chính là dữ liệu**. Đo (a) kappa có trọng số hoặc Gwet AC1 (prevalence lệch vì ~60% not_comparable — kappa nhạy với prevalence [P]); (b) liệu *claim mà gate abstain* có tỷ lệ bất đồng giữa hai rater cao hơn claim mà gate phát verdict hay không (AUROC hoặc risk difference). Đây là validity hội tụ: hai quy trình độc lập (số học khoảng vs phán đoán con người) cùng nhận ra mơ hồ.
- Cỡ mẫu tối thiểu (tôi tính): kappa kỳ vọng 0,75 (giả định p_o=0,85, p_e=0,40 — giả định của tôi): SE≈0,12/0,08/0,05 cho n=24/60/120; cận dưới 95% ≈ 0,51/0,60/0,64. AUROC 0,8 (Hanley–McNeil): SE ≈ 0,15 (5+5), 0,10 (10+10), 0,08 (15+15), 0,06 (30+30). Vậy với ≤24 claim, chỉ kết luận được ở mức "có xu hướng, CI rộng"; muốn AUROC có SE ≤0,08 cần ≥15 claim mỗi lớp (bất ổn/ổn) = ≥30 claim *thuộc lớp quyết định được*, tức ~80–120 claim thô nếu 25–40% quyết định được [S]. Với 24 claim: **chỉ báo cáo mô tả + CI, không kiểm định**.
- Hiện thực: chưa có rater thứ hai [giả thiết đề bài]. Nếu đến 1/3/2027 vẫn chưa có người thứ hai, bỏ Lớp 2.
- Lecu A2 có thể làm *nguồn claim* độc lập, không phải nhãn verdict [M R1 §4]; không cho engine học nhãn từ output Lecu [M R4 §3 (iv)]; gold Samsung của họ bị sửa sau blind.

**Lớp 3 — Kiểm chứng thời gian/trực giao (nếu muốn nhãn thật mà không cần người): truncation oracle.**
- Cắt trajectory ở một phần f của đời sống (vd 60%, 80%), phát verdict hoặc abstain (insufficient_evidence) cho claim EOL, so với verdict từ chuỗi đầy đủ **dưới cùng định nghĩa cố định**. Cái đo là abstention do thiếu bằng chứng (censoring), một mặt khác của abstention, tránh nhầm với bất ổn định nghĩa. Không thay thế cho Lớp 1–2 nhưng tạo ground truth hợp lệ ở Severson (39 cell chạm EOL) [M R3 §2]. Chi phí thấp nếu engine độc lập.

**Điều không được phép nói:** "stability-gated abstention giảm risk X%" khi risk được định nghĩa bằng độ bất biến; "accuracy"/"F1" khi nhãn do engine/tác giả sinh; so sánh với Lecu (F1 0,78; −40% sai số @60% là từ abstract, mục tiêu khác: gate theo coverage của dự đoán cycle-life) [M R1 §1].

### 2.4 Đơn vị thống kê và độ bất định

1. **Đơn vị phân tích:** cell nhúng trong (dataset > nhóm điều kiện > batch). ISU: 63 nhóm, 3–4 cell/nhóm [M R3 §1c] ⇒ số mẫu độc lập hiệu dụng gần 63, không phải 251; cluster theo nhóm. Severson: cluster theo policy sạc (20 nhãn) và/hoặc batch [M R3 §2]. Oxford: n=8 một điều kiện ⇒ chỉ mô tả, không có CI suy diễn. NASA: n=4, licence không rõ ⇒ chỉ nội bộ, **loại khỏi con số công bố** [M R3 §2, §4 #8].
2. **Không gộp (pool) giữa dataset.** Ba dataset khác hóa học, đơn vị trục, độ phân giải; k=3 không đủ cho meta-analysis ngẫu nhiên (ước lượng phương sai giữa dataset vô nghĩa) [P]. Báo per-dataset; có thể thêm bảng tóm tắt không có "pooled estimate".
3. **EOL interval-censored:** với mỗi cell và định nghĩa, EOL ∈ (t_last_above, t_first_below]; ISU là slot, Oxford bước 100 chu kỳ. Dùng khoảng thay vì chỉ số đầu tiên (như `eol_v3.py:15-20` hiện tại, không nội suy) [C]; báo cả điểm giữa/nội suy tuyến tính nhưng đánh dấu đó là mô hình. Cell không chạm ngưỡng = **right-censored**, không phải "None"/loại bỏ; pilot cho thấy censor flip tồn tại (Severson 0,85: 4; ISU C/5 D1: 6) [M]. Phân tích sống còn tương ứng (Turnbull/ước lượng interval-censored — trích từ trí nhớ, chưa kiểm) chỉ cần cho phân phối EOL, không bắt buộc cho w.
4. **Phương pháp khoảng tin cậy:** cluster (nhóm) bootstrap bách phân vị, B≥2000, cho median/p90 của w và cho đường flip–tolerance; Clopper–Pearson cho tỉ lệ nhỏ; nếu cần mô hình, GEE hoặc mixed-effects với nhóm làm hiệu ứng ngẫu nhiên (trích từ trí nhớ). Báo effect size trước p-value.
5. **Pre-register (OSF hoặc commit gắn thời gian/hash trước khi chạy confirmatory):** tập admissible và tiêu chí; lưới tolerance; *outcome chính* (median và p90 của w theo dataset × trục, CI cluster bootstrap) và outcome phụ (đường flip); phân phối claim tổng hợp; xử lý censoring; quy tắc loại cell (parse lỗi, thiếu RPT); đơn vị cluster; ngưỡng "materiality" (xem §6, G4); quy tắc dừng; danh sách dataset confirmatory.
6. **Thừa nhận exploratory:** toàn bộ 310 cell hiện đã bị nhìn qua pilot [M R3] ⇒ kết quả trên chúng là exploratory/"transparent post-hoc"; pre-registration thực sự chỉ có hiệu lực trên dữ liệu chưa mở (xem §2.6).

### 2.5 Baseline reviewer sẽ đòi

| Baseline | Mục đích | Ghi chú |
|---|---|---|
| Naive numeric comparison, định nghĩa mặc định (D2/80%/tol 5%) | "gate có thêm gì" | Bắt buộc |
| Single-definition engine (engine hiện tại) | công kích tuyên bố "engine kiểm tra tốt hơn" | Cần engine tham số hóa (§7) |
| Structural-only validation (SHACL cấu trúc) | cho thấy kiểm tra cấu trúc bỏ sót bất ổn ngữ nghĩa | Rẻ: shapes đã có |
| Gate ngẫu nhiên cùng coverage | đường chuẩn của coverage–risk | Bắt buộc, rất rẻ |
| Prior/majority (luôn `not_comparable`) | ~60% claim thật là not_comparable [M R4], majority baseline mạnh | Chống lặp lại bài học slot-baseline 0,875 |
| Claim-text-only baseline (đọc từ khóa điều kiện) | chống thiên vị nhãn từ chuỗi claim | Rẻ |
| Lecu | đối thủ gần nhất | **Chưa khả thi**: không có toàn văn, không có `src/`, không có Neo4j [M R1 §0, §4]; không hứa head-to-head; chỉ mô tả khác biệt thiết kế và, nếu có thể, tái hiện *quy tắc được mô tả* trên tập con A123 ≤~5 claim — kèm cảnh báo cỡ mẫu |
| Oracle gate (biết định nghĩa k) | trần | Dùng ở Lớp 1 |

### 2.6 Leakage/overfitting đặc thù và cách "freeze"

Rủi ro cụ thể:
1. **Policy đã tune sau khi thấy outcome**: "52/54 với POL v1.0.0; 48/48 là conformance" [M R3 §1e, REMEDIATION B4]; bugfix "fade tolerance cap = 5x absTol" nằm trong `policy_v3.json` amendments [C]. Mọi tham số hiện có là "đã nhìn".
2. **Cell-level split bỏ qua cụm**: `build_benchmark_v3.py:189-192` chia theo hash của `cellId` (clusterId=cellId) trong khi ISU có 3–4 cell/nhóm cùng điều kiện (rò rỉ nhóm giữa dev/test); và `evaluate_v3.py:72-92` chạy *mọi* bundle, không dùng split; kiểm tra "overlap" (`:94-96`) vô nghĩa vì mỗi cell chỉ xuất hiện một lần trong split (luôn rỗng). [C]
3. **Dữ liệu confirmatory không còn**: cả 310 cell đã qua pilot [M]. Cần dữ liệu *chưa mở*: ứng viên Mendeley Samsung 25R 28 cell (CC BY 4.0) hoặc Sandia/Preger (licence cần xác minh) [M R4 §4]; nhưng mất 10–24 giờ đưa vào.
4. **Rò rỉ nhãn giữa Lecu và ta**: Severson của ta ≈ tập con 124 cell của Lecu [M R1 §4]; không dùng Lecu output làm nhãn.
5. **Admissible set tuning**: nguy cơ chọn tập sau khi thấy flip — xem §2.1.

Freeze nên hoạt động thế nào: (i) `git init` + tag; (ii) *manifest freeze* gồm: tập admissible + nguồn, lưới tolerance, lưới claim tổng hợp, danh sách claim thật (ID, nguồn, locator), danh sách cell/dataset confirmatory (hash SHA-256 file nguồn), giao thức người chấm, mã phân tích (commit hash), phiên bản môi trường; (iii) **hash công bố công khai (OSF timestamp)** *trước* khi (a) chạy trên dataset confirmatory và (b) rater thấy bất kỳ claim nào; (iv) rater độc lập với người phát triển engine (người phát triển không được là rater duy nhất); (v) chia dev/confirmatory theo *dataset và nhóm*, không theo cell; (vi) thay đổi sau freeze phải ghi như "deviation", không đổi tên; (vii) script không được ghi đè kết quả cạnh mã [C `evaluate_v3.py:114-116`, `rev2_eol_stage.py:88-101` ghi `freeze_v3_rev2.json` mỗi lần chạy]; ghi vào thư mục có ngày/hash.

### 2.7 Gói tái lập cho journal

Hiện trạng [M R3 §4]: không VCS; `requirements.lock.txt` thiếu `jsonschema, numpy, scipy, h5py`; cảnh báo tương thích SciPy 1.14.1/NumPy 2.4.6; đường dẫn hard-code (`extract_oxford_rpt.py:42`, `soc_reconstruction_audit.py:28`); SHA "kỳ vọng" lấy từ file đang ghi đè (`extract_nasa.py:35-40`); Severson đọc từ bảng dẫn xuất nhưng locator/sha trỏ vào `.mat` gốc [C `build_benchmark_v3.py:93-94`].

Yêu cầu tối thiểu:
- Git (hoặc mirror lưu trữ) + tag cho phiên bản nộp; DOI Zenodo cho code và bảng nhãn biến thể.
- Môi trường khóa đầy đủ (lock với hash, hoặc `uv.lock`/conda-lock/Docker); bản python và các gói khớp; test chạy trong môi trường đó; h5py nếu dùng raw Severson.
- Một lệnh tái lập (hoặc `make`) từ file nguồn có SHA-256 đến từng bảng/hình; không cần đường dẫn tuyệt đối; kiểm SHA từ giá trị *hard-code trong repo*, không đọc từ output.
- Bảng dữ liệu nguồn: dataset, phiên bản, DOI, SHA, licence, vai trò (dev/confirmatory), cách tải. Phát hành chỉ các bảng phái sinh *được phép*: Severson/ISU CC BY 4.0 (ISU "xác nhận qua log", cần kiểm lại [M R3 §2]); Oxford ODbL ⇒ bảng phái sinh chịu share-alike (đọc từ điều khoản, không phải tư vấn pháp lý) — hoặc không phát hành bảng Oxford, chỉ script + hướng dẫn tải; **NASA: không công bố gì đến khi rõ licence**. Chọn licence cho mã (MIT/Apache) và dữ liệu phái sinh (CC BY) tách biệt, ghi chú share-alike.
- Seed và kết quả bootstrap lưu; hash của các CSV đầu ra; tài liệu hóa phiên bản máy (OS).
- Datasheet claim: không phân phối PDF của hãng; chỉ fact + locator (bản quyền) [M R4 §3].
- Checklist journal (Data availability/Code availability; Digital Discovery và Sci Data bắt buộc [M R2 §4]).
- Thay vì sửa bộ 48 claim: **loại** (xem §7).

---

## 3. Thiết kế tối thiểu có thể công bố (khuyến nghị: B + A-lite)

Mỗi thí nghiệm: dữ liệu → thủ tục → đo → **một câu tuyên bố được phép nếu thành công**. Đánh dấu [HR] = cần rater người; [DE] = cần chuyên gia lĩnh vực.

**E0. Chuẩn bị và kiểm tra dữ liệu (không tuyên bố khoa học).** Sửa parse ISU; lấy lại 251 cell với bộ đọc JSON đầy đủ; xác nhận median RPT 19, fade median 52,79% (C/5) [M R3 §1c]. Báo số cell bị loại.

**E1. Phân loại và tiêu chí admissible [DE].** Dữ liệu: mẫu văn liệu/tiêu chuẩn/dataset papers; thủ tục §2.1; đo: bảng nguồn–mức–số nguồn; hai phiếu độc lập (sinh viên + DE). Câu tuyên bố: *"Chúng tôi xác định k mức định nghĩa thường dùng cho mỗi trục SoH/EOL, mỗi mức có ≥2 nguồn độc lập; X mức có bất đồng giữa hai người chấm."*

**E2. Khoảng EOL tolerance-free trên ISU (251 cell, 63 nhóm), Severson (47; 39 chạm EOL), Oxford (8).** Thủ tục: engine tối giản tham số hóa (SoH mẫu số/tham chiếu; reference rule; ngưỡng cho claim thiếu đặc tả; rate C/5 vs C/2 cho ISU); tính EOL interval-censored; w = độ rộng tương đối. Đo: median/p90/max w theo dataset × trục, CI cluster bootstrap (nhóm cho ISU, policy cho Severson), phân rã phương sai/Shapley theo trục, negative-control. Câu tuyên bố: *"Với tập admissible đã đăng ký, EOL của một cell thay đổi median m% (CI [..]) và p90 q% trên [dataset]; trục [t] chiếm tỷ trọng lớn nhất của biến thiên."* (Nếu ngưỡng chi phối, nói đúng như thế.)

**E3. Đường flip–tolerance và dải bất định theo vị trí claim (lưới claim tổng hợp).** Dữ liệu: như E2. Thủ tục: claim tổng hợp tại lưới claim/EOL; tol quét 0–20% (+ sàn đo); flip 'definite' vs 'possible'. Đo: flip rate theo (tol, vị trí claim) và độ rộng dải; **không** có một con số headline. Câu: *"Tỷ lệ verdict đảo trên [dataset] dao động từ a đến b khi tolerance quét 0–20% và nằm trong dải |claim/EOL−1| ≤ d; ở ngoài dải verdict ổn định."*

**E4. Xác nhận trên dataset chưa mở (confirmatory).** Dữ liệu: 1 dataset ngoài (đề xuất: Mendeley Samsung 25R 28 cell, CC BY 4.0, ≤1000 chu kỳ, check-up 0,2C mỗi 30 chu kỳ [M R4 §4]) *sau* freeze. Đo: w theo trục so với vùng dự đoán đăng ký từ dev. Câu: *"Hiệu ứng [có/không] tái hiện trên một dataset không dùng khi xây tập; [hạn chế]."* Nếu không tái hiện, báo "không tái hiện".

**E5. Gate khoảng và kiểm tra leave-one-definition-out (A-lite, không người).** Thủ tục §2.3 Lớp 1; baseline: gate ngẫu nhiên, majority, mặc định. Đo: AURC/AUGRC, coverage ở risk cố định, cluster bootstrap. Câu: *"Một quy tắc gate khoảng dự đoán tính bất biến của verdict dưới định nghĩa chưa thấy tốt hơn gate ngẫu nhiên cùng coverage (AUGRC Δ=..., CI [..]) trên lưới claim tổng hợp."* (Không phải claim về claim nhà sản xuất.)

**E6. Case study claim thật [HR][DE].** Dữ liệu: ≤24 claim độc lập (12 datasheet A123 + 5 Lecu-gold + 7 Kokam thứ cấp) [M R4 §4]; mỗi claim được phân loại tự xác định/thiếu đặc tả/ngoài phạm vi; giao thức hai giai đoạn §2.3 Lớp 2, hai rater độc lập, κ hoặc AC1. Đo: phân bố loại claim, tỷ lệ claim mà verdict phụ thuộc định nghĩa (CP CI), κ/AC1, hội tụ gate–bất đồng (mô tả). Câu: *"Trong N claim thật, k được phân loại thiếu đặc tả; hai người chấm bất đồng nhiều hơn ở claim mà gate abstain (r1 vs r2; mô tả, không kiểm định)."* Nếu không có người thứ hai: bỏ E6, giữ chỉ mô tả của một người, ghi rõ "một người chấm".

**E7. Truncation oracle (tùy chọn) trên Severson 39 cell.** Đo: abstention do censoring so với verdict toàn chuỗi dưới định nghĩa cố định. Câu: *"Với f=60/80% chuỗi, gate phát verdict cho X% claim và sai Y%."* Chỉ làm nếu thời gian còn.

**E8. Checklist báo cáo + nhãn biến thể phát hành.** Thủ tục: từ E2, mỗi mục checklist ứng với trục có w lớn; ước lượng phần bất định còn lại nếu mục được khai báo. Câu: *"Khai báo 4 mục [..] khóa X% biến thiên EOL quan sát được."* Phát hành bảng biến thể (CC BY; Oxford theo ODbL hoặc chỉ script).

---

## 4. Ước lượng giờ (khoảng) và đường găng

Giả định: tôi cộng lại từ R3 §3.3 (48–88 h cho phân tích tái lập) và thêm viết bài, confirmatory và case study; con số là ước lượng của tôi, không đo.

| WP | Nội dung | Giờ (khoảng) | Phụ thuộc/ghi chú |
|---|---|---:|---|
| WP0 | Git, lock, env (h5py), hash script, loại bỏ code benchmark cũ (§7) | 8–14 | Làm trước hết |
| WP1 | Reader có SHA (Severson raw/derived-with-hash, ISU parse fix, trục tuần, Oxford); mapping nhóm→điều kiện ISU (arXiv 2307.08382 hoặc tải 10,2 GB) | 12–24 | R3: 8–14 + 4–10 |
| WP2 | Nguồn admissible + pre-registration + hai phiếu; cần [DE] 1–3 h | 14–26 | Nút cổ chai về con người |
| WP3 | Engine tối giản độc lập (không refactor rule engine) + unit test | 10–20 | Phụ thuộc WP2 chốt trục |
| WP4 | Phân tích: interval-censored, cluster bootstrap, phân rã, spec curve, hình | 16–28 | |
| WP5 | Dataset confirmatory (1) | 10–24 | Cần licence |
| WP6 | Claim thật: trích ≤24, protocol, thử 10 claim, hai rater (giờ người chấm 2: 6–12) | 14–30 | Cần rater 2; ISU/NASA hầu như không đóng góp claim độc lập |
| WP7 | Gate khoảng + leave-one-definition-out + baseline | 8–16 | |
| WP8 | Gói tái lập + kiểm licence | 10–18 | |
| WP9 | Viết bài (≈8–10k từ, 6–8 hình) | 30–50 | Thường bị đánh giá thấp |
| WP10 | Review nội bộ, trả lời, submission | 6–12 | |

Tổng: **B lõi (WP0–4, 8–10)** ≈ 106–192 h; **B + confirmatory (WP5)** ≈ 116–216 h; **A-lite (thêm WP6 rút gọn, WP7)** ≈ 138–262 h; **A đầy đủ (≥100 claim, 3 dataset ngoài, 2 rater)** ≈ 250–430 h và cần đồng tác giả. (Khoảng đó không bao gồm vòng revision sau phản biện của journal.)

**Đường găng:** WP0 → WP1 (ISU parse + mapping) → WP2 (admissible; cần chuyên gia) → freeze → WP3/WP4 → (WP5, WP6 song song nếu có người) → WP9 → WP10. Nút cổ chai không phải code mà là **(a) người chuyên gia ký tập admissible, (b) rater thứ hai, (c) licence/tải dữ liệu confirmatory**. Mỗi nút đều ngoài tầm kiểm soát một mình.

### 4.1 Lịch go/no-go với hạn 31/12 (paper ≤ ~1/3 giờ/tuần)

Từ 11/11 đến 31/12 ≈ 7 tuần × 10–15 h = 70–105 h; một phần ba ≈ 23–35 h cho đường paper. (Cả ngân sách trước 1/1 chỉ đủ WP0 + WP1 một phần + khởi đầu WP2.)

| Mốc | Việc (≤ giờ) | Cổng |
|---|---|---|
| 11–25/11 | WP0 + ISU parse fix + lock + git (≤10 h) | **G1** |
| 26/11–15/12 | Nguồn admissible, danh sách trục theo dataset, mapping ISU từ bảng bài báo (≤12 h); tìm chuyên gia/cố vấn | **G2** |
| 16–31/12 | Course ưu tiên; chỉ phác pre-registration, không chạy confirmatory (≤8 h) | **G3** |
| 1–31/1/2027 | WP3, WP4 trên dữ liệu dev; E2/E3 exploratory | **G4** |
| 1–28/2 | Freeze + WP5 confirmatory; WP7 | **G5** |
| 1–31/3 | WP6 (nếu có rater 2), WP8, viết | **G6** |
| ≥ 1/4 | WP9–WP10, nộp | **G7** |

**Nộp sớm nhất đáng tin:** B ≈ **tháng 3/2027** (lạc quan cuối 2/2027; thực tế nhiều khả năng 4/2027). A-lite ≈ **tháng 4–5/2027**. A đầy đủ ≥ **8/2027** và chỉ nếu có đồng tác giả + rater 2. Dựa trên: (i) 12 h/tuần trung bình từ 1/1 (10–15); (ii) 25–35 h trước 1/1; (iii) chuyên gia sẵn sàng 2–4 h trước 31/1; (iv) mapping ISU lấy từ bảng bài báo, không phải tải 10 GB; (v) không gặp blocker licence cho 1 dataset confirmatory; (vi) hệ số trượt 20–30% (lập kế hoạch trượt thường gặp). Nếu không có (iii) hoặc (v), lùi 1–2 tháng.

### 4.2 Việc có thể kiêm sản phẩm của môn học (chỉ nếu quy định của môn cho phép; tôi không biết nội dung môn — [S])

- Kiểm toán dữ liệu và sửa lỗi parse ISU (có bằng chứng định lượng 40/251) — bài tập "data validation".
- Bộ đọc dữ liệu có SHA + env khóa + test (WP0, WP1).
- Phân tích khám phá Severson/ISU: phân phối EOL shift theo trục (E2 phiên bản dev, một dataset) — báo cáo kỹ thuật.
- Hình/bảng EDA, tổng quan định nghĩa SoH/EOL (E1 bản nháp).
Không dùng chung phần pre-registration/confirmatory để tránh vấn đề liêm chính học thuật (cần kiểm quy định môn).

---

## 5. Kill criteria và cổng quyết định

Quy ước: "downgrade A→B" = bỏ E5/E6 khỏi bài; "abandon" = dừng đường journal, chuyển sang báo cáo kỹ thuật/Data in Brief/arXiv.

| Cổng | Ngày | Điều kiện đo được | Hành động nếu *không* đạt |
|---|---|---|---|
| **G1** | 25/11 | (a) Parse ISU sửa; tái tính ra n_rpt median 19 và 251 cell khớp `isu_parse_audit.csv`; (b) git + lock cài được trên máy sạch, 40 test pass | Nếu >10 h đã dùng hoặc không tái lập: dừng đường paper đến 1/1, dồn vào môn học |
| **G2** | 15/12 | (a) Bảng nguồn admissible có ≥2 nguồn độc lập cho ≥70% mức dự kiến; (b) tìm được ≥1 [DE] đồng ý đọc/ký tập (2–4 h) | Không có [DE] trước 31/1/2027 ⇒ giảm xuống Data in Brief/báo cáo kỹ thuật; không nộp journal chính |
| **G3** | 31/12 | Sản phẩm môn học xong; giờ paper ≤ 1/3 | Nếu vượt: đóng băng paper đến sau hạn |
| **G4** | 31/1 | Trên dữ liệu dev, đã đăng ký trước: **materiality**: p90 của w (khi bỏ trục ngưỡng cho claim tự xác định) ≥ 5% ở ≥2 trong 3 dataset *và* ≥1 trục non-threshold chiếm ≥25% phương sai | Nếu trục non-threshold gần như không đóng góp (median w<2%, p90 <5%): kết quả là "chỉ ngưỡng quan trọng" → **downgrade xuống short communication/Data in Brief**, bỏ A |
| **G4b** | 31/1 | Leave-one-definition-out: AUGRC của gate khoảng so với gate ngẫu nhiên cùng coverage, CI cluster bootstrap loại trừ 0 | CI chứa 0 ⇒ bỏ E5, **A→B** |
| **G5** | 28/2 | Dataset confirmatory: w nằm trong vùng dự đoán đã đăng ký (±hệ số đã khóa) hoặc báo "không tái hiện" | Không tái hiện ⇒ bỏ mọi tuyên bố tổng quát, bài trở thành "case study trên 3 dataset" (venue thấp hơn) |
| **G6a** | 1/3 | Có rater thứ hai và ≥12 claim thật *quyết định được*; κ/AC1 cận dưới 95% ≥0,6 trên ≥30 claim kép sau tối đa 1 vòng sửa giao thức | Không đạt ⇒ bỏ E6, **A→B** |
| **G6b** | 1/3 | Giờ đã dùng ≤1,5× kế hoạch tương ứng | >1,5× ⇒ cắt E7/E8 phụ; nếu vẫn >1,5× ở G7: abandon |
| **G7** | 15/4 | Bản thảo đủ để nộp (hình, bảng, gói tái lập chạy sạch từ máy sạch) | Không đạt ⇒ chuyển arXiv + báo cáo kỹ thuật; nộp Data in Brief với bảng nhãn biến thể |
| **Abandon** | bất kỳ | (i) phát hiện lỗi dữ liệu thứ hai bất khả sửa trong >15 h; (ii) bài tương đương (đa dataset + phân rã trục) xuất hiện trên arXiv; (iii) licence cản trở phát hành mà không có phương án chỉ-script | Dừng, giữ báo cáo kỹ thuật |

---

## 6. Kiểm tra code benchmark/đánh giá (v3/bench/*.py) — bỏ hay giữ

**Bỏ (không tái sử dụng):**

| File:dòng | Lý do | Căn cứ |
|---|---|---|
| `build_benchmark_v3.py:150-159, 167-175` | Nhãn sinh từ chính trajectory (c1 = claim = measured fade; c2 = measured+5; c3 so sánh bản ghi với chính nó; c4 cửa sổ vượt) — vòng tròn, nhãn là hàm của rule | [C] + [M R3 §1e] |
| `build_benchmark_v3.py:153-154` | `comparability` giữa bản ghi và chính nó ⇒ luôn comparable | [C] |
| `build_benchmark_v3.py:43-49, 52-53` | Bug parse ISU (`]` đầu tiên); đồng thời `head_capacity` lấy `f.read(6<<20)` rồi cắt, và `isu_record` chỉ lấy `[:30]` đầu | [C] + [M R3 §1c] |
| `build_benchmark_v3.py:78-80` | Mẫu thưa (3 chu kỳ đầu + bội số 25, cắt 24 điểm) ⇒ censor giả; gây "2/6" của rev2 | [C] + [M R3 §1a] |
| `build_benchmark_v3.py:93-94` | Locator/SHA trỏ `.mat` gốc trong khi dữ liệu thực dùng bảng dẫn xuất | [C] + [M R3 §4 #5] |
| `build_benchmark_v3.py:185-192` | Split dev/test theo hash của cell, bỏ qua cụm nhóm ISU; split không được dùng ở đánh giá | [C] |
| `build_benchmark_v3.py:186` | Salt in cứng + "FRZ" dựa hash tự khai, không có attestation | [C] |
| `evaluate_v3.py:55-63` | Slot baseline đọc đuôi claimId chứng minh benchmark vô nghĩa; chỉ giữ như bài học (ghi vào bài như ví dụ hạn chế của benchmark tự dựng) | [C] |
| `evaluate_v3.py:76-88, 105` | `conformanceRate` so với nhãn tự dựng; báo "accuracy" ở dạng khác bị cấm | [C] |
| `evaluate_v3.py:94-96` | Kiểm leakage vô nghĩa (mỗi cell một lần trong split ⇒ overlap luôn rỗng) | [C] |
| `evaluate_v3.py:43-44` | Nhánh conflict gán cứng `"consistent"` cho cả hai bên trước khi resolve | [C] |
| `evaluate_v3.py:114-116`, `rev2_eol_stage.py:88-101` | Script ghi đè kết quả/freeze cạnh mã; freeze không bất biến | [C] |
| `rev2_eol_stage.py:61-65` | Với claim "good": `expected` và `got` cùng bằng `good["status"]` ⇒ tính đúng là *tautology* ("EOL 4/4") | [C] |
| `rev2_eol_stage.py:68-75` | Cặp stage-disjoint do cắt BOL/EOL nhân tạo ⇒ not_comparable là hệ quả định nghĩa | [C] |
| `rev2_eol_stage.py:81-83` | Đếm "flip" D1↔D2 trên 6 cell đầu của `per_cycle` (không đồng nhất với `eol_recs`) và trên chuỗi thưa | [C] + [M R3 §1a] |
| `ablation_v3.py:43-50, 70-77` | Chuyển D1 chỉ là chia 1,1; claim fade tính tương đối ⇒ tỉ lệ triệt tiêu: "0/24" là hệ quả toán học, không phải kết quả | [C] + [M R3 §4 #4] |
| `ablation_v3.py:86-95` | Stage-aware vs blind: 0/66 dựa trên cặp dựng; không có phân phối thực | [C] + [M R1 §1] |

**Giữ có điều kiện (ý tưởng/hàm tái sử dụng sau khi viết lại có test):**
- `eol_v3.py:15-20` logic "chỉ số đầu tiên có SoH<ngưỡng" — **chỉ như baseline của engine mặc định**; cần tham số hóa nominal, ngưỡng, đơn vị, interval-censored (hiện `eol_v3.py:12, 17, 34` hard-code).
- `policy_v3.json` — giữ làm *cấu hình mặc định* để cho baseline, không cho tập admissible.
- `soc_reconstruction_audit` (Oxford): giữ như kết quả mô tả phụ, kèm cảnh báo quá thế dòng 1C vs 40 mA [M R3 §1b].
- Pilot của R3 (`r_pilot.py`): dùng làm khung exploratory sau khi đồng bộ đơn vị.

---

## 7. Điều tôi tin / không tin từ vật liệu

- **Tin:** D1 tái tạo `cycle_life` Severson 39/39 (nhưng từ bảng dẫn xuất); SoC audit 24/24; lỗi parse ISU 40/251; ngưỡng EOL là trục lớn; flip phụ thuộc dung sai [M R3].
- **Không tin/không dùng:** 48/48, 0,875, 54/54, 52/54 như accuracy; "D1↔D2 2/6"; "EOL 4/4"; ablation 0/24, 0/66; bất kỳ số ISU lưu trong repo; số NASA; "63 điều kiện" như biến [M R3 §5].
- **Chưa biết/chưa kiểm:** toàn văn Lecu (mọi tuyên bố "Lecu không có X" là yếu); độ tin gap trung bình [M R2]; trích dẫn phương pháp của tôi (Steegen 2016; Simonsohn 2020; Turnbull; Hanley–McNeil; Gwet AC1; GEE) từ trí nhớ, chưa kiểm trong phiên này.

---

**Xác nhận:** chỉ đọc `D:\Project_3` (và scratchpad R1–R4/out); các tính toán nhỏ (CP, SE kappa, Hanley–McNeil) chạy bằng system python trong scratchpad, không ghi file nào dưới `D:\Project_3`. Tệp này là file duy nhất tôi tạo.
