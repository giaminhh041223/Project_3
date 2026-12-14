# R5 — Khảo sát: độ nhạy định nghĩa SoH, SoC và lão hoá theo giai đoạn vận hành

**AI-assisted; no human review.** Claude (AI) viết ngày 19/11/2026 theo `SURVEY_BRIEF_stage_soc.md`. Không có chuyên gia pin đọc. Không tải dataset, không tạo tài khoản, không liên hệ ai.

**Nhãn truy cập:** [FT] đã đọc toàn văn (hoặc phần liên quan của toàn văn); [ABS] chỉ abstract hoặc trang mô tả; [SN] chỉ trích đoạn của công cụ tìm kiếm; [LOCAL] file đã có trong repo. Các trang [FT] được đọc qua công cụ fetch có tóm tắt tự động, nên câu trích là của công cụ, chưa đối chiếu từng chữ với bản PDF.

**Giới hạn của lần khảo sát:** khoảng 25 truy vấn web, một lượt. Hai PDF (Preger 2020 trên OSTI, một bài của Chalmers) bị công cụ fetch tự lưu vào thư mục kết quả của phiên, ngoài repo; không đọc được nội dung (PDF nén), không dùng. MDPI và batteryarchive.org không mở được bằng công cụ tự động. "Không tìm thấy" dưới đây nghĩa là không tìm thấy trong các truy vấn đã chạy, **không** có nghĩa là không tồn tại.

**Cập nhật rà soát 25/11/2026 (AI-assisted; no human review):** lượt này mở lại brief, đọc lại các file ngữ cảnh và kiểm lại một số nguồn đang ở nhãn [SN]/"không xác minh" bằng Crossref và OpenAlex (chỉ metadata và abstract, không tải file). Thay đổi: (a) bài Dubarry et al. trên *Joule* nay đã đăng, doi:10.1016/j.joule.2026.102540 [ABS]; (b) Fermín-Cueto 2020 nâng từ [SN] lên [ABS]; (c) thêm một ví dụ về SoC lưu trữ tính theo dung lượng thực (nguồn TUM, [SN]); (d) hai mục "không xác minh được" về danh sách trích dẫn và giấy phép Severson đã được PREREG_DRAFT §7 (mục 6 và 8, 19/11) xử lý bằng nguồn khác; báo cáo này không tự kiểm lại hai điểm đó. Kết luận và khuyến nghị không đổi; H5/H6 đã nằm trong PREREG_DRAFT. Không dùng số đã rút trong master plan §2.

---

## 1. Công trình trước về sự phụ thuộc của độ nhạy định nghĩa vào giai đoạn và chế độ vận hành

**Đã có (phải trích, không được trình bày là mới):**

- **Preger et al. 2026** [FT, R1 §7]: trục capacity vs energy. Chênh lệch energy loss so với capacity loss tại EOL nhỏ (<1 điểm %) ở điều kiện vừa phải và **lớn hơn khi nhiệt độ thấp, DoD cao, rate cao**; tới 15% chu kỳ ít hơn khi dùng 80% energy. Đây chính là "độ nhạy định nghĩa phụ thuộc chế độ vận hành", nhưng **chỉ cho một trục**. Bài đi kèm: Dubarry, Harris, Wittman, Preger, "A mechanistic investigation of the relationship between battery energy and capacity", *Joule* 10(10):102540 (2026), doi:10.1016/j.joule.2026.102540 [ABS: metadata Crossref và abstract OpenAlex, chưa đọc toàn văn; OA CC BY-NC-ND]. Theo abstract, tỷ số năng lượng/dung lượng "rất nhạy" và phụ thuộc hoá học, chế độ vận hành, nhiệt độ và độ sâu xả. Cũng là một trục (capacity so với energy), nên không thay đổi nhận định "chỉ một trục". Slide Sandia từng ghi bài này là "accepted" [SN, lỗi thời].
- **Attia et al. 2022, review "Knees"** [FT, arXiv 2201.02891]:
  - Vị trí knee phụ thuộc **quy ước** phân tích: "the convention used for analyzing and visualizing lifetime data impacts the definition and location of the knee"; knee xuất hiện sớm và gắt hơn khi vẽ theo throughput thay cho số chu kỳ (§2).
  - Phụ thuộc **đại lượng**: "energy and power knees are more sensitive to rate than the capacity knees"; knee do tăng trở có thể "biến mất" khi chạy ở rate thấp hoặc cut-off thấp, gọi là "pseudo-knees" (§3.3).
  - Phụ thuộc **điều kiện**: tăng rate sạc làm knee đến sớm hơn (§4.2.1); tác động của rate xả không nhất quán (§4.2.2); cửa sổ điện áp rộng (DoD cao) làm knee đến sớm hơn (§4.2.3); lưu trữ ở SoC cao và nhiệt độ cao làm knee đến sớm hơn, ví dụ của Ecker et al.: lưu ở 100% SoC có knee sau khoảng 100 ngày, ở ≤85% SoC thì không sau 400 ngày (§4.2.4); "high" charging rate và "low" temperature "do not have consistent quantitative definitions" (§3.1.2).
  - Trên 303 cell của 17 dataset: quan hệ tuyến tính mạnh giữa knee và EOL 80%; knee nằm tại hoặc trước EOL (trừ một dataset); và "many cells reach 80% capacity without exhibiting a knee" (§5.0.1).
- **Fermín-Cueto et al. 2020** [ABS, abstract qua OpenAlex 25/11; chưa đọc toàn văn]: trên dữ liệu sạc nhanh 1C–8C, knee-point trung bình ở khoảng 95% dung lượng, knee-onset ở khoảng 97,1%, cách nhau trung bình 108 chu kỳ. Nếu đúng, ngưỡng EOL 0,80–0,85 trên kiểu dữ liệu này luôn nằm **sau** knee, nơi đường cong dốc.
- **Lecu et al. 2026** [FT, R1 §8]: quy tắc xử lý cell dừng ngay tại ngưỡng quyết định 81/124 nhãn trên Severson. Đây là một hiệu ứng "giai đoạn cuối" (hành vi quanh ngưỡng), nhưng Lecu không phân tầng theo giai đoạn hay chế độ.
- **Preger et al. 2020** [ABS]: trên LFP/NCA/NMC, điều kiện vận hành (rate xả, DoD, nhiệt độ) làm thời gian tới 80% dung lượng chênh hàng nghìn giờ. Đây là ảnh hưởng của điều kiện lên **lão hoá**, không phải lên **độ nhạy định nghĩa**.
- **Dubarry**: các công trình tìm được về chỉ số lão hoá là (a) Preger 2026 (đồng tác giả) và (b) đề xuất dùng tỷ số LAM/LLI thay cho capacity loss làm thước đo sức khoẻ [SN, không xác định được bài gốc trong lượt này]. Không tìm thấy bài Dubarry nào lượng hoá độ lệch EOL do định nghĩa theo giai đoạn.
- **Pregowska & Marynowicz 2026** (arXiv 2604.16580) [ABS]: đặc trưng knee trên NASA, CALCE, ISU-ILCC (>250 cell); tự nêu giới hạn "capacity-based end-of-life definitions", tức **không** quét định nghĩa.
- **Severson 2019, Attia 2020** [ABS/SN]: định nghĩa cycle life cố định (80% danh định); không có phân tích độ nhạy định nghĩa.

**Bài trích dẫn Preger 2026 hoặc Lecu 2026:** không tìm được danh sách "cited by" bằng công cụ tự động; ngoài tài liệu của chính Sandia, **không xác minh được** bài nào trích hai bài này. Cần owner kiểm Google Scholar trước khi freeze.

**Không tìm thấy:** bài nào lượng hoá có hệ thống việc *độ lệch EOL hoặc SoH do đổi một định nghĩa* (mẫu số, quy tắc tham chiếu, ngưỡng, ước lượng) thay đổi theo giai đoạn sống (độ dốc, vị trí so với knee) hay theo chế độ (rate sạc, DoD), trên nhiều dataset. Phần gần nhất là Preger 2026 (một trục, nhiều dataset, phân theo điều kiện) và Attia 2022 (định nghĩa *knee*, không phải EOL).

**Nhận xét của AI (suy luận, không phải nguồn):** với trục ngưỡng, độ lệch bậc nhất là ΔN ≈ ΔSoH / |dSoH/dN| tại ngưỡng (đã có trong PREREG §5). Nên "độ lệch nhỏ sau knee, lớn trước knee" là **hệ quả toán học hiển nhiên**, giống điều reviewer đã nói về ngưỡng 0,85 so với 0,80 (PAPER_PLAN §3). Với trục mẫu số, SoH_danh định = SoH_đo × Q0/Q_danh định là một hằng số nhân, nên ΔN cũng chỉ là ΔSoH chia độ dốc. Phần không hiển nhiên chỉ là: (a) độ lệch *so với nhiễu cell lặp* thay đổi theo giai đoạn ra sao (nhiễu cũng đổi theo giai đoạn), và (b) trục ước lượng (nội suy, độ phân giải checkpoint, quy tắc dừng tại ngưỡng) tương tác với độ dốc thế nào.

## 2. Định nghĩa SoC

**Thực hành:**

- Hai mẫu số phổ biến: dung lượng định mức (SoC = Q(t)/Q_n) và dung lượng khả dụng hiện tại. Với cell đã lão hoá, hai cách cho số khác nhau; ví dụ minh hoạ trong arXiv 2508.15517: cell 10 Ah danh định còn 8 Ah, khi xả cạn thì SoC tính theo 10 Ah là 20% trong khi SoC thật là 0% [SN]. Các nguồn khác cùng nội dung chủ yếu là blog nhà cung cấp [SN], không dùng làm căn cứ.
- "100%" phụ thuộc điện áp cắt trên và điều kiện kết thúc CV (dòng cắt); một bài trên ResearchGate ("State of charge — What do we really speak about?") nêu khác biệt giữa các định nghĩa đến từ cách định nghĩa trạng thái đầy và điện trở [SN; **không xác minh được** tác giả và nơi đăng].
- OCV-based và coulomb counting: OCV–SoC dịch theo lão hoá; một bài SAE 2025 nêu sai số SoC do dùng quan hệ SoC–OCV cũ tới khoảng 10% [SN, chưa xác minh trong bài]; Campestrini et al. 2016 (J. Energy Storage 7:38–51) đưa phương pháp benchmark ước lượng SoC (độ chính xác, drift, ổn định nhiệt) [ABS]; phần về lão hoá của bài **không xác minh được**.
- Trong nghiên cứu lão hoá lưu trữ, một nghiên cứu của TUM định nghĩa SoC lưu trữ theo **dung lượng thực** của cell chứ không theo mức điện áp ("storage SoCs were always related to the actual cell capacity") [SN; https://mediatum.ub.tum.de/doc/1651485/document.pdf, chưa đọc toàn văn, tác giả và năm không xác minh]. Nghĩa là các dataset calendar khác nhau có thể dùng mẫu số khác nhau; khi hoãn calendar (mục 6) phải kiểm từng dataset.
- Wikipedia định nghĩa SoC "in relation to a given state of ageing", trích Hassini et al. 2023 (*Batteries*), không trích chuẩn nào [FT trang Wikipedia; bài gốc chưa đọc].

**Chuẩn:** không đọc được chuẩn nào định nghĩa SoC (IEC, SAE, DIN đều trả phí). Theo quy tắc của brief, chỉ ghi là "typical practice": SoC tính theo dung lượng định mức hoặc dung lượng hiện tại, tuỳ nhà sản xuất BMS.

**Công trình lượng hoá độ phân kỳ SoC giữa các định nghĩa khi cell lão hoá:** **không tìm thấy** bài peer-reviewed nào làm đúng việc này. Các con số tìm được (drift, sai số OCV) là sai số **ước lượng**, không phải khác biệt **định nghĩa**.

**Nhận xét của AI (suy luận):** nếu hai định nghĩa chỉ khác mẫu số và cùng điểm "đầy", thì SoC_danh định = SoC_hiện tại × SoH, tức độ phân kỳ là một phép nhân đã biết, không cần dữ liệu để chứng minh. Phần cần dữ liệu là định nghĩa "đầy" (điện áp cắt, dòng cắt CV) và OCV-based so với coulomb-count; cả hai cần SoC tham chiếu, mà theo DEC-V3-005 không dataset nào có. Oxford có pseudo-OCV, đó là lý do dự án đã có audit tái tạo SoC trên Oxford (số dùng được: lệch median 3,34–11,31 điểm %, master plan §2).

## 3. Định nghĩa knee / ranh giới giai đoạn như một trục riêng

Danh sách theo Attia 2022 §2 [FT], kèm bài gốc:

| Phương pháp | Bài gốc | Ghi chú |
|---|---|---|
| Độ cong cực đại | — | "đúng về toán" nhưng cần đạo hàm bậc hai, nhạy nhiễu |
| Kneedle | Satopää et al. 2011 | điểm xa nhất so với đường nối đầu–cuối |
| Giao hai đường thẳng | — | phổ biến nhất |
| Bacon–Watts / double Bacon–Watts | Fermín-Cueto et al. 2020, doi:10.1016/j.egyai.2020.100006 | cho cả knee-point và knee-onset |
| Tangent-ratio | Diao et al. 2019, *Energies* 12(15):2910 | |
| Bisector | Greenbank & Howey 2021 | |
| Quantile regression | Zhang et al. 2019 | dùng dữ liệu điện áp, dùng được online |
| Độ cong (curvature-based) | Zhang, Altaf, Wik, arXiv 2304.11671 | sau review |

**Có bất đồng không?**

- Attia 2022 [FT] so các phương pháp trên **một cell** Severson: Kneedle và Bacon–Watts tương quan rất cao (R² ≈ 1,00), bisector cao (≈0,96), tangent-ratio "fairly poorly" (≈0,86); mọi phương pháp cho knee trong khoảng 26 chu kỳ (365–391). Kết quả "có thể nhạy với lựa chọn làm trơn". Cộng đồng "has not aligned on a standardized definition"; định nghĩa của IEEE 485-2020 là định tính, "unusable for quantitative analysis".
- Zhang, Altaf, Wik [ABS]: trên ba dataset, double Bacon–Watts "fails completely" trên một dataset, phương pháp của họ thì không.
- Diao et al. 2019 [SN]: điểm uốn và độ cong cực đại nói chung không biểu diễn đúng knee trên đường fade.

Kết luận: có bất đồng, nhưng chỉ được đo trên một cell (Attia) hoặc trong bài đề xuất phương pháp mới (Zhang). **Không tìm thấy** đánh giá có hệ thống về bất đồng của các phương pháp knee trên nhiều dataset. Thêm nữa, nhiều cell không có knee (Attia §5.0.1), nên "giai đoạn sau knee" không định nghĩa được cho mọi cell; đây là một mức "không áp dụng" phải khai báo trước.

## 4. Dataset theo giai đoạn

Không tải file nào trong lượt này. "Trên máy" = đã có trong repo từ trước (master plan §2).

| Dataset | Cell, hoá học | Số cell | Điều kiện | Giai đoạn phủ | SoC tham chiếu (BMS hoặc đo) | Giấy phép | DOI/URL | Nhãn |
|---|---|---:|---|---|---|---|---|---|
| Severson 2019 | A123 APR18650M1A, LFP/graphite, 1,1 Ah | 124 (+ batch 2018-02-20) | 72 policy sạc nhanh; cycle life 150–2300 | sạc nhanh; sớm → sau knee | Không (DEC-V3-005) | **chưa xác minh** (data.matr.io không đọc được) | doi:10.1038/s41560-019-0356-8; https://data.matr.io/1/ | [SN]; dữ liệu trên máy |
| Attia 2020 | cùng cell A123 | khoảng 45–48 mỗi batch (bảng SI) | sạc nhanh, tối ưu Bayes; chu kỳ ngắn | chủ yếu sớm (dừng sớm) | Không | chưa xác minh | doi:10.1038/s41586-020-1994-5 | [SN] |
| ISU-ILCC | 502030 NMC/graphite pouch, 250 mAh | 251 (bản hiện tại 238 đã xong) | 63 nhóm: rate sạc 0,5–2,5C+, DoD trung bình khoảng 26–98% (bảng `data/isu_group_conditions.csv`), 30 °C | DoD cao, sạc nhanh vừa; RPT C/5 và C/2 hằng tuần | Không | CC BY 4.0 (figshare API) | doi:10.25380/iastate.22582234.v2 | [ABS] + [LOCAL] |
| Oxford Dataset 1 | Kokam SLPB533459H4, 740 mAh pouch | 8 | một điều kiện (drive cycle; chi tiết ở readme, không đọc trong lượt này) | sớm; ít hoặc không có knee | Không; có pseudo-OCV | ODC-ODbL | doi:10.5287/bodleian:KO2kdmYGg | [ABS] + dữ liệu trên máy |
| SNL / Preger 2020 | A123 APR18650M1A (LFP), Panasonic NCR18650B (NCA), LG (NMC) | ≥2 cell mỗi điều kiện; tổng chưa xác minh | rate xả 0,5–3C, cửa sổ SoC 40–60/20–80/0–100%, 15/25/35 °C | DoD, nhiệt độ, rate xả; tới 80% và sau đó | Không | chưa xác minh (batteryarchive.org không mở được) | doi:10.1149/1945-7111/abae37 | [ABS] + [SN] |
| Stanford/Sandia calendar (Lam et al. 2025, *Joule* 9:101796) | 8 loại cell (K2 LFP, Panasonic NCR18650B/GA, Sony VTC6, Tenergy, Ultralife) | 232 | lưu trữ ở **50% và 100% SoC**, 4 nhiệt độ, tới 13 năm | calendar, SoC cao | Không | bài CC BY; giấy phép dữ liệu **chưa xác minh** | https://github.com/viveklam/Joule-Decade-Calendar-Aging | [SN] |
| WMG LGM50 calendar | LG M50 (hoá học không ghi trên trang) | chưa ghi | 0/25/45 °C × 13 mức SoC = 39 điều kiện, khoảng 2 năm | calendar, quét SoC dày | Không | CC BY 4.0 | doi:10.5281/zenodo.14577286 | [ABS] |
| KIT (Luh & Blank 2024, *Sci Data* 11:1004) | NMC/C-SiO | 228, 76 điều kiện | calendar + cyclic + drive cycle, tới khoảng 600 ngày | calendar, cyclic | Không | CC BY 4.0 | doi:10.1038/s41597-024-03831-x; dữ liệu doi:10.35097/1969 | [SN] |
| Mendeley LFP 228 Ah prismatic | LFP, hãng không ghi | chưa ghi | 25/45/60 °C × SoC 30/50/80/100%, 7 ngày một lần đo, 8 tháng | calendar sớm | Không; có OCV–SoC từng đợt | CC BY 4.0 | doi:10.17632/dhr726bk6z.1 | [ABS] |
| Mendeley Samsung INR18650-25R (dataset xác nhận) | NMC/NCA 18650 | 28 | một điều kiện (25 °C) | sạc nhanh vừa, ≤1000 chu kỳ | Không | CC BY 4.0 | doi:10.17632/npjy7vdgky.1 | [LOCAL] (R4) |

**Hệ quả:** không dataset nào có SoC tham chiếu độc lập (khớp DEC-V3-005). Ba dataset dev đã có trên máy đã phủ *sạc nhanh* (Severson), *DoD × rate sạc* (ISU), và *giai đoạn sớm, đường cong phẳng* (Oxford). Giai đoạn "sau knee" chỉ có đủ ở Severson (và có thể một phần ISU). **Calendar ở SoC cao không có trong bất kỳ dataset nào trên máy**; muốn có phải tải dataset mới (cần owner cho phép). Dataset xác nhận Samsung 25R chỉ có một điều kiện, nên **không xác nhận được** bất kỳ giả thuyết nào về chế độ vận hành.

## 5. Khoảng trống và rủi ro

**Có mới không?** Một phần. "Định nghĩa × chế độ" cho trục capacity/energy đã có (Preger 2026). "Định nghĩa knee phụ thuộc quy ước và đại lượng" đã có (Attia 2022). Phần chưa thấy ai làm: phân tầng độ lệch EOL do *nhiều trục định nghĩa* theo giai đoạn (độ dốc, trước/sau knee) và theo chế độ (rate sạc, DoD), **so với nhiễu cell lặp**, trên nhiều dataset. Đây là phần mở rộng tự nhiên của H1–H2, không phải một bài khác.

**Phần SoC có khả thi không khi không có SoC đo?** Chỉ phần thuần định nghĩa (mẫu số), và phần đó là một phép nhân với SoH (mục 2), nên gần như không có kết quả thực nghiệm. Phần có nội dung (định nghĩa "đầy", OCV so với coulomb-count) cần SoC tham chiếu, mà không có. Ngoài ra:
- Master plan §4 quy tắc 12 cấm mở rộng sang RQ3.2 (SoC); DEC-V3-005 cấm dùng SoC tái tạo như SoC đo. Thêm phần SoC vào paper là đổi phạm vi; chỉ owner quyết được, và theo CLAUDE.md quyết định ghi một dòng vào `STATUS.md`, không tạo `DEC-*` mới.

**Reviewer sẽ tấn công gì:**
1. "Độ lệch EOL nhỏ ở đoạn dốc, lớn ở đoạn phẳng" là hiển nhiên từ ΔN ≈ ΔSoH/độ dốc; không phải phát hiện.
2. Giai đoạn bị định nghĩa bằng một phương pháp knee, mà phương pháp knee lại là một lựa chọn định nghĩa (mục 3): kết quả phân tầng có thể chỉ phản ánh phương pháp knee. Phải báo với ≥2 phương pháp và nêu số cell không có knee.
3. Giai đoạn và chế độ bị **trộn**: ở Severson, rate sạc quyết định cả độ dốc lẫn vị trí knee; không tách được "giai đoạn" khỏi "chế độ" nếu không có thiết kế phân tầng đặt trước.
4. Cỡ mẫu: ISU có 3–4 cell mỗi nhóm; chia thêm theo giai đoạn làm khoảng tin cậy rất rộng.
5. Không có dataset xác nhận cho trục chế độ (Samsung 25R một điều kiện).
6. Calendar: "EOL" theo thời gian chứ không theo chu kỳ; trục định nghĩa khác hẳn (quy tắc RPT, thời gian nghỉ); trộn vào cùng bài là hai bài.
7. SoC: không có ground truth, nên mọi kết luận về "định nghĩa SoC đúng hơn" không kiểm được.

**Tiêu chí dừng (PAPER_PLAN §6):**
- "Bài tương đương (đa dataset + phân rã trục)": **không kích hoạt**; không tìm thấy bài nào (với giới hạn ở đầu báo cáo, và chưa kiểm được danh sách "cited by").
- "Lỗi dữ liệu thứ hai" và "giấy phép chặn": không kích hoạt. Giấy phép Severson và SNL vẫn chưa xác minh; Oxford là ODbL (share-alike áp lên bảng dẫn xuất).
- Không có tiêu chí nào bị kích hoạt. Tuy vậy, mở rộng sang SoC và calendar **mâu thuẫn với quy tắc phạm vi** (master plan §4.12) và ngân sách giờ nhánh B trước 31/12.

## 6. Khuyến nghị

Số giờ là **ước lượng của AI, chưa đo**.

| Phần | Khuyến nghị | Lý do | Giờ (ước lượng) |
|---|---|---|---|
| **H5: phụ thuộc giai đoạn** | **Thêm vào pre-registration, dạng giả thuyết phụ/mô tả**, không thuộc cổng G4. Phát biểu: tỷ số r của H2 (|ΔEOL| / nhiễu cell lặp) khác nhau giữa các tầng độ dốc tại ngưỡng; tầng xác định trước khi xem kết quả (ví dụ theo tercile độ dốc SoH tại điểm cắt, hoặc trước/sau knee với ≥2 phương pháp). Báo kèm phép kiểm bậc nhất ΔN ≈ ΔSoH/độ dốc đã có trong PREREG §5, và nói rõ phần nào hiển nhiên. | Dùng lại dữ liệu và code thăm dò; chỉ thêm một lớp phân tầng | 6–10 |
| **H6: phụ thuộc chế độ** (rate sạc, DoD) | **Thêm, chỉ exploratory** trên ISU (63 nhóm, đã có rate sạc và DoD trong `isu_group_conditions.csv`) và Severson (policy). Không xác nhận được trên Samsung 25R; ghi rõ. Trích Preger 2026 như tiền lệ cho một trục. | Biến điều kiện đã có trên máy | 4–8 |
| **Trục định nghĩa knee** | **Thêm như trục ước lượng phục vụ phân tầng**, không như đóng góp: 2–3 phương pháp (Bacon–Watts, Kneedle, bisector hoặc tangent-ratio), báo bất đồng và số cell không có knee. Cần thêm nguồn vào `admissible_sources.csv` (Attia 2022 [FT], Fermín-Cueto 2020). | Bắt buộc để H5 không bị tấn công điểm 2 | 4–6 |
| **Full battery (a): DoD cao / sạc đầy** | Gộp vào H6 qua các nhóm DoD ~97% của ISU và cửa sổ 0–100% của SNL (nếu sau này có SNL). Không tách thành hạng mục riêng. | Có sẵn trong ISU | 0 thêm |
| **Full battery (b): calendar ở SoC cao** | **Hoãn** sang sau bài (hoặc bài thứ hai). Cần tải dataset mới (Stanford/Sandia hoặc WMG LGM50, cần owner cho phép và xác minh giấy phép dữ liệu), định nghĩa EOL theo thời gian khác hẳn. | Ngoài phạm vi dữ liệu và ngân sách | (10–20 nếu làm) |
| **SoC definitions** | **Bỏ khỏi paper.** Tối đa một đoạn ở phần thảo luận nêu quan hệ SoC_danh định = SoC_hiện tại × SoH và trích DEC-V3-005 như giới hạn dữ liệu. Nếu owner vẫn muốn, đó là quyết định đổi phạm vi (master plan §4.12), ghi một dòng vào `STATUS.md`. | Không có ground truth; phần định nghĩa thuần là toán hiển nhiên; quy tắc phạm vi | 1 (đoạn văn) |
| **Kiểm "cited by"** Preger 2026, Lecu 2026 | **Làm trước freeze** (owner, Google Scholar) | Tiêu chí dừng | 1 |

Tổng phần đề xuất thêm: khoảng 15–25 giờ, rơi vào tháng 01/2027 (E2/E3), không trước 31/12. Đổi tên bài thành "độ nhạy định nghĩa SoH, SoC và lão hoá theo giai đoạn" **không** được khuyến nghị: tên đó hứa phần SoC và calendar mà dữ liệu không chống đỡ được.

---

## Bảng nguồn

| # | Khẳng định | Nguồn | DOI/URL | Nhãn |
|---|---|---|---|---|
| 1 | Chênh energy/capacity tại EOL lớn hơn ở nhiệt độ thấp, DoD cao, rate cao; tới 15% chu kỳ ít hơn | Preger, Wittman, Harris, Dubarry 2026, JEECS 23(2):021109 | doi:10.1115/1.4071224; https://escholarship.org/uc/item/0wp7j174 | [FT] (R1 §7) |
| 2 | Bài Dubarry et al. *Joule* từng được ghi "accepted" (nay đã đăng, xem 10b) | Slide DOE peer review 2026 của Sandia | https://doepeerreview.sandia.gov/app/uploads/sites/82/2026/07/405_Preger_Yuliya_Safety-260720.pdf | [SN] |
| 3 | Không có định nghĩa knee chuẩn; IEEE 485-2020 định tính | Attia et al. 2022, J. Electrochem. Soc. 169:060517 | doi:10.1149/1945-7111/ac6d13; https://arxiv.org/html/2201.02891v1 | [FT] |
| 4 | Vị trí knee phụ thuộc quy ước trục (cycles vs throughput) | như #3, §2 | như #3 | [FT] |
| 5 | Knee energy/power nhạy rate hơn knee capacity; pseudo-knee | như #3, §3.3 | như #3 | [FT] |
| 6 | Rate sạc cao, DoD cao, lưu ở SoC cao + nhiệt độ cao làm knee đến sớm; rate xả không nhất quán | như #3, §4.2.1–4.2.4 | như #3 | [FT] |
| 7 | Ví dụ Ecker: 100% SoC có knee sau khoảng 100 ngày, ≤85% SoC không có sau 400 ngày | như #3, §4.2.4 (trích Ecker et al.) | như #3 | [FT] (bài Ecker chưa đọc) |
| 8 | 303 cell/17 dataset: knee–EOL tuyến tính; nhiều cell tới 80% không có knee | như #3, §5.0.1 | như #3 | [FT] |
| 9 | Bảy phương pháp knee; R² Kneedle–BW ≈1,00, bisector ≈0,96, tangent-ratio ≈0,86; khoảng 26 chu kỳ trên một cell | như #3, §2 | như #3 | [FT] |
| 10 | Knee-point ≈95%, knee-onset ≈97,1% dung lượng, cách 108 chu kỳ; Bacon–Watts | Fermín-Cueto et al. 2020, Energy and AI 1:100006 | doi:10.1016/j.egyai.2020.100006 | [ABS] |
| 10b | Energy/capacity ratio nhạy theo hoá học, chế độ, nhiệt độ, DoD (mô hình chế độ suy giảm) | Dubarry, Harris, Wittman, Preger 2026, Joule 10(10):102540 | doi:10.1016/j.joule.2026.102540 | [ABS] |
| 10c | SoC lưu trữ định nghĩa theo dung lượng thực | tài liệu TUM (tác giả/năm không xác minh) | https://mediatum.ub.tum.de/doc/1651485/document.pdf | [SN] |
| 11 | Double Bacon–Watts thất bại trên một trong ba dataset | Zhang, Altaf, Wik, arXiv 2304.11671 | https://arxiv.org/abs/2304.11671v2 | [ABS] |
| 12 | Điểm uốn/độ cong cực đại không biểu diễn đúng knee | Diao et al. 2019, Energies 12(15):2910 | https://www.mdpi.com/1996-1073/12/15/2910 | [SN] |
| 13 | Đặc trưng knee trên NASA/CALCE/ISU, chỉ dùng EOL theo dung lượng | Pregowska & Marynowicz 2026 | https://arxiv.org/abs/2604.16580 | [ABS] |
| 14 | Quy tắc dừng tại ngưỡng quyết định 81/124 nhãn Severson | Lecu et al. 2026, Batteries 12(8):314 | doi:10.3390/batteries12080314 | [FT] (R1 §8) |
| 15 | Điều kiện vận hành làm thời gian tới 80% chênh hàng nghìn giờ | Preger et al. 2020, J. Electrochem. Soc. 167:120532 | doi:10.1149/1945-7111/abae37; https://www.osti.gov/pages/biblio/1650174 | [ABS] |
| 16 | Ma trận SNL: rate xả 0,5–3C, SoC 40–60/20–80/0–100%, 15/25/35 °C, ≥2 cell; cell A123/Panasonic/LG | trích đoạn slide Sandia và bài | như #15 | [SN] |
| 17 | Severson: 124 cell LFP, 72 policy, cycle life 150–2300 | Severson et al. 2019, Nature Energy 4:383 | doi:10.1038/s41560-019-0356-8 | [SN] |
| 18 | Attia 2020: các batch 46/48/45 cell | Attia et al. 2020, Nature 578:397, SI | doi:10.1038/s41586-020-1994-5 | [SN] |
| 19 | ISU-ILCC: 251 cell, 63 điều kiện, 238 đã xong; CC BY 4.0 | figshare API | doi:10.25380/iastate.22582234.v2 | [ABS] |
| 20 | ISU: rate sạc và DoD theo nhóm | README_V2.0 Phụ lục A1, chép vào repo | `plan/paper/data/isu_group_conditions.csv` | [LOCAL] |
| 21 | Oxford: Kokam SLPB533459H4, 8 cell, ODbL | trang ORA | doi:10.5287/bodleian:KO2kdmYGg | [ABS] |
| 22 | Calendar Stanford/Sandia: 232 cell, 8 loại, 50%/100% SoC, 4 nhiệt độ, tới 13 năm | Lam et al., Joule 9:101796; trang Sandia | https://www.sandia.gov/raiice/?p=6811; https://github.com/viveklam/Joule-Decade-Calendar-Aging | [SN] |
| 23 | WMG LGM50: 39 điều kiện lưu trữ, CC BY 4.0 | Zenodo | doi:10.5281/zenodo.14577286 | [ABS] |
| 24 | KIT: 228 cell NMC/C-SiO, 76 điều kiện, CC BY 4.0 | Luh & Blank 2024, Sci. Data 11:1004 | doi:10.1038/s41597-024-03831-x | [SN] |
| 25 | LFP 228 Ah: 25/45/60 °C × SoC 30–100%, OCV–SoC, CC BY 4.0 | Mendeley | doi:10.17632/dhr726bk6z.1 | [ABS] |
| 26 | Samsung 25R: 28 cell, một điều kiện, CC BY 4.0 | Mendeley, qua R4 | doi:10.17632/npjy7vdgky.1 | [LOCAL] |
| 27 | SoC theo 10 Ah danh định đọc 20% khi cell 8 Ah đã cạn | arXiv 2508.15517 | https://arxiv.org/pdf/2508.15517 | [SN] |
| 28 | Sai số SoC do quan hệ SoC–OCV cũ tới khoảng 10% | SAE 2025-01-8558 | https://saemobilus.sae.org/papers/impact-battery-aging-state-charge-open-circuit-voltage-relationship-effects-battery-capacity-estimation-2025-01-8558 | [SN] |
| 29 | Khác biệt định nghĩa SoC đến từ định nghĩa "đầy" | "State of charge — What do we really speak about?" | https://www.researchgate.net/publication/287336237 | [SN]; tác giả/nơi đăng **không xác minh được** |
| 30 | Phương pháp benchmark ước lượng SoC | Campestrini et al. 2016, J. Energy Storage 7:38–51 | https://mediatum.ub.tum.de/node?id=1307253 | [ABS] |
| 31 | SoC "in relation to a given state of ageing" | Wikipedia (trích Hassini et al. 2023) | https://en.wikipedia.org/wiki/State_of_charge | [FT] trang; bài gốc chưa đọc |
| 32 | Không dataset nào có BMS hoặc SoC đo | DEC-V3-005 | `v3/decisions/DEC-V3-005-rq32-closure.md` | [LOCAL] |
| 33 | Bài trích Preger 2026 / Lecu 2026 | báo cáo này không kiểm được; PREREG_DRAFT §7.6 (19/11) ghi kết quả OpenAlex/Semantic Scholar: Preger 5 bài, Lecu 1 bài | — | **không xác minh trong báo cáo này**; xem PREREG |
| 34 | Giấy phép dữ liệu Severson/Attia (data.matr.io) và SNL (batteryarchive) | lần fetch 25/11 chỉ trả tiêu đề trang; PREREG_DRAFT §7.8 ghi "CC BY 4" cho Severson/Attia; SNL chưa xác minh | https://data.matr.io/1/ | Severson/Attia: theo PREREG, **không tự xác minh lại**; SNL: **không xác minh** |
| 35 | Preger 2020: 775 trích dẫn (OpenAlex), hybrid OA CC BY-NC-ND, thời gian tới 80% chênh hàng nghìn giờ | Preger et al. 2020 | doi:10.1149/1945-7111/abae37 | [ABS] |

## Kết luận

Ý tưởng mở rộng có một lõi đáng giữ và hai phần nên bỏ. Lõi: phân tầng độ lệch EOL do định nghĩa theo giai đoạn sống (độ dốc, trước/sau knee) và theo chế độ (rate sạc, DoD), so với nhiễu cell lặp, trên Severson và ISU. Không tìm thấy ai làm việc này cho nhiều trục. Nhưng nó phải trích Preger 2026 (đã làm cho một trục) và Attia 2022 (định nghĩa knee phụ thuộc quy ước và điều kiện), và phải tự nói trước rằng phần "lệch ít ở đoạn dốc" là hiển nhiên về toán. Phần này nên vào pre-registration như H5/H6 mô tả và exploratory, không gắn vào cổng G4, với định nghĩa knee là một trục ước lượng có ≥2 phương pháp. Hai phần nên bỏ hoặc hoãn: (1) định nghĩa SoC, vì không có SoC tham chiếu, phần định nghĩa thuần chỉ là phép nhân với SoH, và vì nó đụng quy tắc phạm vi §4.12 cùng DEC-V3-005; (2) calendar ở SoC cao, vì cần dataset mới chưa có trên máy và là một bài khác. Không tiêu chí dừng nào của PAPER_PLAN §6 bị kích hoạt, với điều kiện owner kiểm danh sách bài trích Preger 2026 và Lecu 2026. Toàn bộ khuyến nghị là của AI, chưa có chuyên gia pin đọc, và số giờ chỉ là ước lượng.
