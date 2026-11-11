# R2 – Scoping search: khoảng trống tài liệu và địa điểm đăng (journal venues)

Ngày: 2026-11-11. Phạm vi: scoping search, KHÔNG phải systematic review. Đã đọc source_matrix.csv (18 nguồn) và không liệt kê lại trừ khi cần.

## 0. Giới hạn trung thực của lần search này (đọc trước)
- Hầu hết trang journal (ScienceDirect, MDPI, Nature, Springer, IOP) trả 403 hoặc redirect đăng nhập khi fetch. Trình duyệt tích hợp cũng 403. Vì vậy MỌI thông tin venue ở mục 4 là từ trích đoạn kết quả search của chính trang journal, KHÔNG phải mở trang trực tiếp. Gắn nhãn "chưa xác minh từ site journal".
- APC ở nhiều journal Elsevier mâu thuẫn giữa các trang (xem bảng). Phải kiểm tra lại khi nộp.
- Các tiêu chuẩn IEC/ISO đều bị paywall; không đọc được văn bản chuẩn nào. Chỉ có tóm tắt thứ cấp.
- Nhãn nguồn: [FT] full-text (qua WebFetch, có thể chỉ phần đầu), [AB] abstract/trang arXiv, [SN] chỉ snippet search, [MX] chỉ từ source_matrix của nhóm, chưa mở lại.
- Search tool là US-only và tóm tắt bằng mô hình nhỏ: số liệu trích dẫn trong báo cáo này chỉ là những gì thấy trong kết quả; cần kiểm lại trước khi đưa vào bản thảo.

## 1. Gap map

### A. Mơ hồ định nghĩa (SoH / EOL / reference cycle / knee)
**Đã có:**
- Attia et al. 2022, review "Knees" (JES 169, 060517), doi:10.1149/1945-7111/ac6d13, arXiv 2201.02891 [AB]. Kết quả search nói cộng đồng chưa thống nhất định nghĩa knee và đạo hàm bậc hai rất nhạy với cách tính [SN]; đã thử nhiều phương pháp xác định knee trên MỘT cell của Severson [SN]. Không phải so sánh đa dataset.
- Tan et al. BatteryLife (KDD 2025), arXiv 2502.18807v7 [FT, đọc ~96%]: EOL = SoH<=80%; SoH thường theo nominal Q0, một số công trình dùng Q1 (chu kỳ đầu); CALB dùng Q1 và ngưỡng 90%; cell chưa chạm ngưỡng thì ngoại suy tuyến tính nếu cuối đời trong ngưỡng λ+2.5%; chỉ trích việc dùng chu kỳ cuối làm nhãn gây "label noise". KHÔNG có phân tích độ nhạy theo ngưỡng/reference. DOI KDD chưa điền trong bản arXiv.
- Preger, Wittman, Harris, Dubarry 2026, "Are capacity and energy loss equivalent metrics...", JEECS 23(2):021109, doi:10.1115/1.4071224 [AB/news qua sandia.gov, chưa mở full paper]: dùng 80% energy thay 80% capacity làm EOL làm giảm tới 15% số chu kỳ ở một số cell; năng lượng gần như luôn suy giảm nhanh hơn dung lượng. Số cell/dataset không xác minh được. ĐÂY LÀ công trình gần nhất với "label instability do định nghĩa" nhưng khác trục (đại lượng đo capacity vs energy, không phải reference cycle/RPT/ngưỡng/life-stage) và không nói tới verdict.
- Bilfinger et al. 2025, arXiv 2508.15517 [AB]: nêu chưa có phương pháp SoH chuẩn ở cấp xe/pack; đề xuất SoH theo capacity/energy. Cấp pack, không phải cell.
- Zhu, Wang, Wen, BatteryLake arXiv 2607.09762 (v1, 6/2026, có vẻ preprint) [FT qua summarizer]: 41 dataset đăng ký (chỉ 12 curate đầy đủ; số liệu tự mâu thuẫn), task SoH/RUL chuẩn hóa, agent LLM trích metadata với "verbatim evidence" và abstain; 26 luật validation. KHÔNG nêu mẫu số SoH, KHÔNG ablation định nghĩa, ngưỡng EOL theo manifest từng dataset.
- Gering et al. 2023 (Front. Energy Res.), doi:10.3389/fenrg.2023.1125175 [AB/partial]: độ không chắc chắn dữ liệu từ thiết bị; nói biến động nhiệt độ ảnh hưởng dữ liệu nhiều hơn sai số thiết bị.
- Hayman et al. 2023 editorial doi:10.3389/fenrg.2023.1271196 [FT]: kêu gọi chuẩn hóa dữ liệu; KHÔNG bàn mâu thuẫn định nghĩa cụ thể.
- Review dataset: "Aging Datasets of Commercial Lithium-Ion Batteries: A Review" (HAL hal-04487676) [SN; trang bị chặn]: >25 nguồn, >1300 cell; chỉ ra điều kiện test dị biệt. Không thấy so sánh định nghĩa capacity.
- Battery Archive (Sandia) dùng cycle life = 85% dung lượng ban đầu trong một phân tích [SN]; Battery Data Commons registry (Hassini, Joule 2026) [MX].
- Hiện tượng nhỏ lẻ: một nghiên cứu NMC/C-SiO cho 860 vs ~1530 EFC giữa ngưỡng 80% và 70% [SN, qua search, nguồn gốc không mở].

**Còn thiếu:** Không tìm thấy công trình nào định lượng *độ bất ổn của nhãn/verdict* dưới tập định nghĩa "chấp nhận được" (nominal vs reference measured, chu kỳ tham chiếu, ngưỡng, RPT vs in-protocol) trên NHIỀU dataset công khai, và cũng không thấy "verdict flip rate". Cũng không thấy so sánh SoC OCV-lookup vs coulomb-counting theo tuổi cell.
**Độ tin gap thật: TRUNG BÌNH (medium).** Lý do: ba lần search (một lần "extended") không ra; những kẻ gần nhất (BatteryLife, BatteryLake, Preger 2026) đều ghi nhận vấn đề nhưng không định lượng theo trục của bạn. Nhưng: (i) công cụ search yếu với văn bản full-text, một ablation nằm trong appendix của paper ML sẽ không hiện; (ii) Preger/Dubarry có thể mở rộng sang reference/threshold; (iii) BatteryLake đang tiến nhanh về chuẩn hóa nhãn. Cần search thủ công thêm Google Scholar/Semantic Scholar trước khi khẳng định "first".

### B. Claim-vs-evidence verification trong pin / năng lượng
**Đã có:**
- Lecu et al. 2026 (loại trừ theo yêu cầu). Chỉ ghi: không tìm được paper nào trích hoặc trông giống nó ngoài nhóm đã biết.
- AutoVerifier arXiv 2604.02617 [SN]: pipeline LLM xếp bậc bằng chứng (đo thực nghiệm cao nhất), KG claim-triple, kiểm chéo nguồn; áp dụng cho "emerging tech", không phải pin.
- Passport/SoH: Annex VII / Điều 14 Reg. (EU) 2023/1542 yêu cầu SoH và expected lifetime cho một số loại pin (EUROBAT position paper [SN]); các nguồn thứ cấp mâu thuẫn về lịch áp dụng; "first harmonised standard" (Intertek blog 9/2026 [SN]) chưa xác minh. Văn bản gốc EUR-Lex KHÔNG mở được. Bilfinger 2025 nêu quy định thiếu định nghĩa/chuẩn đo SoH [AB; trang không nhắc quy định cụ thể, nên câu "quy định thiếu" là ý trong snippet search, cần kiểm lại].
- Passport semantic: CX-0160 Catena-X/IDTA (DIN DKE SPEC 99100) [SN]; KG4S workshop paper CEUR Vol-4002 paper3 [SN]; BPO (JWS 89), Digital Passport Workbench (ORE) [MX]. Tất cả kiểm tra cấu trúc (structural), không kiểm tra evidence adequacy.
- Datasheet-vs-đo thực: chỉ thấy báo cáo UK HSE về cell vape có dung lượng quảng cáo phi thực [SN, URL gov.uk/media/6405dccbd3bf7f25f3391167/testing-of-vape-batteries.pdf, không mở]. Phần lớn còn lại là blog vendor (không dùng).
**Còn thiếu:** SHACL/KG validation có abstention cho SoH; datasheet-vs-measured có đối chiếu điều kiện thử có hệ thống ngoài Lecu.
**Độ tin: TRUNG BÌNH-CAO** cho "không có SHACL+SoH+abstention" (search nhiều lần ra rỗng) nhưng **THẤP** cho "không có datasheet-vs-measurement học thuật" (search yếu, cần tìm thêm theo hướng test lab độc lập/hậu kiểm warranty).

### C. Tham chiếu phương pháp ngoài pin (reviewer sẽ mong thấy)
- Claim verification trên bảng/chuỗi thời gian: SciTab (EMNLP 2023, arXiv 2305.13186) [AB] có nhãn "not enough info"; TSVer (EMNLP 2025, arXiv 2511.01101) [AB] benchmark kiểm chứng với bằng chứng time-series (Gemini-2.5-Pro ~63.6% verdict acc), chưa xác nhận nhãn NEI; QuanTemp (arXiv 2403.17169) [SN]; CheckThat! 2025 task 3 [SN].
- Selective prediction/coverage–risk: Geifman & El-Yaniv arXiv 1705.08500 [AB]; Traub et al. 2024 arXiv 2407.01032 (AUGRC) [AB; nêu AURC có hạn chế]; Hasan et al. survey arXiv 2304.04906 [AB]. (Rất đáng dùng nếu coi "flip khi đổi định nghĩa" là risk.)
- Mutation testing KG: John, Johnsen, Kamburjan 2026 (Empirical SE 31) [MX/SN; Springer redirect]: "robustness masks" bằng SHACL để test PHẦN MỀM dùng KG, không test shapes. RDFMutate (ISWC 2025, edkamb.github.io/files/iswc2025.pdf) [SN]. Không thấy "mutation score" cho chính bộ shapes/luật validation (SN, search ngắn) → áp mutation vào bộ rule của bạn có thể coi là mới nhưng chỉ ở mức trung bình-thấp tin cậy.
- Evidence-carrying: Fierro 2026 arXiv 2608.15948 [AB] (satisfaction trace/failure witness trong Shifty); overhead 1.5–2.1× so với validate thường.
**Độ tin: CAO** rằng các tài liệu này tồn tại và nên cite; không có "gap" ở đây, chỉ là cần cite đúng. Gap duy nhất: chưa thấy ai ghép coverage–risk với verdict của khẳng định pin.

## 2. Ba khung bài (xếp hạng theo khả năng đăng với dữ liệu hiện có)

### Hạng 1 – "Verdict ổn định dưới tập định nghĩa chấp nhận được + abstention theo độ ổn định" (lai)
- Contribution: định nghĩa tập định nghĩa admissible (reference nominal/đo, chu kỳ ref, ngưỡng, life-stage), đo tỷ lệ verdict bị đảo trên 310 cell/4 dataset, và cho thấy abstention có lý do (not_comparable/insufficient_evidence) đổi risk lấy coverage theo đường coverage–risk.
- Prior gần nhất: BatteryLife (80%/Q0 vs Q1, không đo độ nhạy), Preger 2026 (capacity vs energy EOL, tới 15%), Attia 2022 (knee), BatteryLake (chuẩn hóa nhưng không ablation), Lecu 2026 (abstention, claim hãng, không ổn định định nghĩa).
- Bằng chứng cần: (i) flip rate có khoảng tin cậy bootstrap theo cell; (ii) so sánh với baseline "một định nghĩa cố định"; (iii) coverage–risk với risk = tỷ lệ verdict đảo/sai so với tham chiếu; (iv) kiểm chứng nhãn bằng RPT riêng ở nơi có (Oxford, NASA); (v) code+nhãn công khai; (vi) xử lý cell không chạm EOL (censoring), BatteryLife đã nêu cách ngoại suy.
- Rủi ro bác bỏ chính: bị coi là "hiển nhiên" (đổi định nghĩa thì đổi kết quả) hoặc kết quả "35 chu kỳ" nhỏ so với dải chu kỳ; reviewer hỏi "ground truth của verdict là gì". Cũng rủi ro chồng lấn Lecu nếu bị xem là bản vá abstention.

### Hạng 2 – Nghiên cứu thực nghiệm thuần "định nghĩa-nhạy" (definition-sensitivity / verdict instability)
- Contribution: định lượng, trên 4 dataset công khai, mức độ nhãn EOL/SoH@N/knee/cycle-life thay đổi theo định nghĩa admissible, kèm SoC OCV vs coulomb-counting lệch 3–11 điểm % theo tuổi và việc cell cuối đời lệch khỏi protocol gắn nhãn.
- Prior gần nhất: như trên; điểm khác biệt là đa dataset + trục reference/RPT/ngưỡng.
- Bằng chứng cần: bảng độ nhạy có CI, khuyến nghị báo cáo tối thiểu (minimal reporting checklist), phân tích theo chemistry/protocol; nếu muốn Data in Brief/Sci Data thì phải phát hành bảng nhãn biến thể.
- Rủi ro: phản biện "mô tả không giải pháp"; tính mới bị Preger/Dubarry hoặc BatteryLake mở rộng lấn. Đánh giá thẳng: CHẮC ĐĂNG được ở journal cấp trung (JES/Batteries), khó lên cấp cao nếu không có đề xuất chuẩn hoặc kiểm chứng.
- Lý do hạng 2, không phải 1: dữ liệu hiện có hậu thuẫn trực tiếp, ít phụ thuộc đối thủ, nhưng trần đóng góp thấp hơn khung lai.

### Hạng 3 – Khung xác minh claim có evidence tier + ontology EMMO + trace (framework/resource)
- Contribution: khung validation có bậc bằng chứng, quy tắc comparability, mã lý do abstain, tái dùng BattINFO/BDO/BTO, trace máy đọc.
- Prior gần nhất: Lecu 2026 (đối thủ trực tiếp), Fierro 2026 (trace), Soufi BPO, Boero Workbench, AutoVerifier.
- Bằng chứng cần: đánh giá chống mutation (đột biến dữ liệu/bộ luật), so sánh với baseline SHACL cấu trúc, chứng minh lợi thế so với Lecu bằng thí nghiệm.
- Rủi ro: tính mới thấp so với Lecu; reviewer coi là kỹ thuật/engineering; dữ liệu 4 dataset "lab" thiếu claim thực của nhà sản xuất.

Lưu ý ngược: nếu hạng 1 bị chặn do không có "ground truth", rơi về hạng 2 là lối thoát an toàn.

## 3. Bảng căn cứ ngưỡng dung sai (D)
Không có văn bản chuẩn nào đọc được. Mọi con số chuẩn dưới đây là từ tóm tắt thứ cấp.

| Nguồn | Điều đã thấy | Mức xác minh | Dùng thế nào |
|---|---|---|---|
| IEC 62660-1:2018 | Nhiệt độ chuẩn 23 ± 2 °C, tùy chọn −10/−20 °C (batterydesign.net, trang thứ cấp, nói không nêu rate) | [SN] thứ cấp; chuẩn PAYWALL (webstore.iec.ch, iteh, VDE preview không đọc được); một abstract ECS nói 1/3 C ở 25 °C: chưa khớp | Chỉ dùng như "tập tham chiếu cần kiểm", không viết thành tolerance của chuẩn |
| IEC 61960-3:2017 | Endurance 500 chu kỳ ở 20 ± 5 °C; ngưỡng đạt 60% (batterydesign) hay 80% (một báo cáo lab) – MÂU THUẪN | [SN], PAYWALL | Không dùng làm căn cứ ngưỡng; ghi rõ mâu thuẫn |
| ISO 12405-4:2018 | Chỉ thấy mục lục (7.1 dung lượng ở RT, 7.2 theo nhiệt độ/rate); tolerance không xác minh | [SN], PAYWALL; là cấp pack, cell ở IEC 62660 | Không dùng |
| Gering et al. 2023 | Độ chính xác thiết bị ±0.025% ở đúng dải dòng; dQ/dcycle thường <0.005%/chu kỳ; nhiệt độ ảnh hưởng hơn thiết bị | [AB/partial], doi:10.3389/fenrg.2023.1125175 | Căn cứ tốt cho sai số đo; dùng cho độ phân giải verdict |
| Loughborough "Temperature dependency of diagnostic methods" | Sai khác nhiệt độ nhỏ giữa các test gây sai số lớn, đặc biệt <10 °C; cần kiểm soát nếu biến thiên ≥ ±4 °C | [SN], repository.lboro.ac.uk (không mở, không rõ DOI) | Ứng viên cite; cần xác minh |
| Nghiên cứu uncertainty Graz (JPS 2023, pii S0378775323001246) | Kể cả ±0.1 °C vẫn thấy phụ thuộc nhiệt độ của dung lượng | [SN]; PDF 403 | Cần xác minh |
| IEEE Trans. Instrum. Meas. 2024 (không rõ tên) | Độ không chắc chắn tổng hợp <2.4% cho dung lượng/năng lượng | [SN] không có DOI | KHÔNG cite đến khi tìm được DOI |
| BatteryLife / Severson | Ngưỡng EOL 80% (CALB 90%); tham chiếu Q0 vs Q1 | [FT]/[SN] | Căn cứ cho 80% và tính chất "ngưỡng là lựa chọn" |

Khuyến nghị: vì căn cứ chuẩn không xác minh được, coi dung sai (nhiệt độ ±2/±5 °C, độ chính xác dung lượng, rate) là tham số quét trong phân tích độ nhạy (đúng tinh thần khung 1/2), cite Gering 2023 + chuẩn như "thực hành điển hình, văn bản gốc paywalled, chưa kiểm". Không tự đặt ngưỡng cứng.

## 4. Bảng venue (E) – TẤT CẢ chưa mở từ site journal; trích từ kết quả search của chính trang journal

| Journal | Scope fit | Loại bài | Data/code | APC (như thấy) | Bài tương đồng (đã biết) |
|---|---|---|---|---|---|
| Energy and AI (Elsevier, OA) | Giao thoa năng lượng–AI; "bài chỉ nói một mặt không phù hợp" | Original, short comm., perspective, review | Chưa xác minh | USD 4,270 (trang chính) vs 3,990 (Insights) – mâu thuẫn | Chưa xác minh bài tương đồng |
| Journal of Energy Storage | Rộng, modelling & analysis | Original, review (thường mời), short comm. | Không thấy trong search | USD 3,820 (một trang), cá nhân hóa khi nộp | Chưa xác minh |
| Batteries (MDPI) | Mọi chủ đề pin; modeling & control | Article, review | Có Data Availability Statement (MDPI chuẩn, chưa xác minh trên site) | CHF 2,700 | Lecu 2026 đăng ở đây [MX] (đối thủ cùng venue: lợi và hại) |
| Computers in Industry | ICT ứng dụng công nghiệp; cần case study thực | Regular/survey ≤~10k từ; case study; note ≤2k từ | Chưa xác minh | USD 4,050 (trang OA) vs 4,190 (cũ) | Del Nostro BTO 2025 (CiI 164) [MX] |
| Journal of Web Semantics | Semantic Web/KG/AI | Regular, survey, ontology, systems, benchmark (15–25 trang; ontology/systems ~6–8) | Chưa xác minh | Chưa xác minh | Soufi BPO (JWS 89) [MX] |
| Journal of Power Sources | Pin, fuel cell, supercap; không nhận Short Comm. (sang JPS Advances) | Research, review | Phải khai data availability khi nộp | USD 4,010 hoặc 4,150 (mâu thuẫn); hybrid OA; JPS Advances 3,350–3,460 | Chưa xác minh |
| Batteries & Supercaps (Wiley/ChemEurope) | Pin: aging, modelling, computational | Research Article 2500–5600 từ, Review, Perspective, Correspondence | Chưa xác minh | USD 4,230 / £3,160 / €3,520 | Plainpan BattINFO Converter 2025 [MX] |
| Digital Discovery (RSC) | Dữ liệu/AI cho khám phá hóa học–vật liệu | Research, Comment/Reply, "Commit" | BẮT BUỘC Data availability statement | £2,200 (từ 1/1/2026) | Chưa xác minh |
| Scientific Data / Data in Brief | Chỉ hợp nếu phát hành bộ nhãn/dataset | Data Descriptor; Data Article | Sci Data: Code availability bắt buộc, dữ liệu công khai trước xuất bản. DIB: bắt buộc repo có PID | Sci Data £2,150/$2,690/€2,390 (cache); DIB ~USD 1,600 (trang cũ ~1 năm) | Chưa xác minh |

Khuyến nghị theo khung:
- Hạng 1 (lai): ưu tiên 1 Energy and AI (phù hợp AI + battery + abstention; trần cao); dự phòng Journal of Energy Storage.
- Hạng 2 (thuần định nghĩa): ưu tiên 1 Journal of Energy Storage hoặc Batteries & Supercaps (aging/modelling); dự phòng Batteries (MDPI) hoặc Data in Brief nếu kèm bảng nhãn phát hành.
- Hạng 3 (framework/ontology): ưu tiên 1 Journal of Web Semantics (ontology/systems) hoặc Computers in Industry (đã đăng BTO, nhưng cần case thực); dự phòng Digital Discovery. Tránh đăng ở Batteries (MDPI) nếu Lecu cùng venue, trừ khi chủ động đối chiếu.
(Đây là lựa chọn dựa trên scope đọc từ snippet, không phải biết thành tích chấp nhận.)

## 5. Danh sách must-cite (≤25)
1. Attia et al. 2022, "Knees" – doi:10.1149/1945-7111/ac6d13; arXiv 2201.02891 [AB]. Định nghĩa knee không thống nhất; ví dụ nhạy phương pháp.
2. Severson et al. 2019 – doi:10.1038/s41560-019-0356-8 [SN]. Dataset gốc, 80% nominal.
3. Tan et al., BatteryLife – arXiv 2502.18807 [FT]. EOL 80%, Q0 vs Q1, ngoại suy nhãn.
4. Zhang et al., BatteryML, ICLR 2024 – arXiv 2310.14714 [AB]. Nền tảng chuẩn hóa dữ liệu.
5. Zhu, Wang, Wen, BatteryLake – arXiv 2607.09762 [FT/summarizer; preprint]. Chuẩn hóa 41 dataset + abstention, không ablation định nghĩa; đối thủ gần.
6. Preger et al. 2026 – doi:10.1115/1.4071224 [AB/news]. Capacity vs energy EOL tới 15%.
7. Bilfinger et al. 2025 – arXiv 2508.15517 [AB]. Thiếu SoH chuẩn cấp xe.
8. Gering et al. 2023 – doi:10.3389/fenrg.2023.1125175 [AB]. Độ không chắc chắn thiết bị.
9. Hayman et al. 2023 – doi:10.3389/fenrg.2023.1271196 [FT]. Chuẩn hóa/validate dữ liệu pin.
10. Aging Datasets of Commercial Li-ion: A Review – HAL hal-04487676 [SN]. Dị biệt điều kiện test (cần mở để cite).
11. Hassini et al. 2026, Battery Data Commons registry – doi:10.1016/j.joule.2026.102712 [MX].
12. Clark et al. 2022, BattINFO – doi:10.1002/aenm.202102702 [MX].
13. Del Nostro et al. 2025, BTO – doi:10.1016/j.compind.2024.104203 [MX].
14. Lu et al., SciTab, EMNLP 2023 – arXiv 2305.13186 [AB].
15. Strong & Vlachos, TSVer, EMNLP 2025 – arXiv 2511.01101 [AB].
16. QuanTemp – arXiv 2403.17169 [SN].
17. Geifman & El-Yaniv – arXiv 1705.08500 [AB].
18. Traub et al. 2024, AUGRC – arXiv 2407.01032 [AB].
19. Hasan et al. 2023, reject-option survey – arXiv 2304.04906 [AB].
20. Fierro 2026, Evidence-Carrying Validation – arXiv 2608.15948 [AB].
21. John, Johnsen, Kamburjan 2026 – doi:10.1007/s10664-026-10810-w [MX/SN].
22. RDFMutate, ISWC 2025 – edkamb.github.io/files/iswc2025.pdf [SN].
23. AutoVerifier – arXiv 2604.02617 [SN].
24. Regulation (EU) 2023/1542 (Điều 14, Phụ lục VII) – EUR-Lex [không mở; SN].
25. IEC 62660-1:2018 / IEC 61960-3:2017 / ISO 12405-4:2018 – paywalled, chỉ cite như tham chiếu thực hành, không đưa dung sai.

## 6. Bất ngờ lớn & chưa xác minh
- Mạnh lên khung 1/2: Preger 2026 chứng minh cộng đồng chấp nhận "đổi định nghĩa EOL ⇒ đổi số chu kỳ" là đề tài đăng được (JEECS), nhưng cũng đặt trần "đã biết": bài của bạn phải vượt qua "mức độ" sang "verdict + đa dataset + khuyến nghị".
- Yếu đi khung 3: BatteryLake và Lecu cùng tiến vào "abstention + bằng chứng"; BatteryLake chưa có ablation định nghĩa (khoảng trống còn mở, nhưng đang đóng dần).
- Chưa xác minh: nội dung bất kỳ chuẩn IEC/ISO; trang journal trực tiếp (APC, data policy); full-text Preger 2026, Attia (chỉ abstract), Severson, John 2026; văn bản Reg. 2023/1542 & act ủy quyền; dataset-vs-datasheet học thuật; DOI cho BatteryLife KDD; IEEE TIM 2024 và Graz JPS 2023.
