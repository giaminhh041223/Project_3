# Review — Critic A: Methodology & novelty

**Ngày:** 28/10/2026  
**Plan được review:** v0.1  
**Vai trò:** method reviewer độc lập (KG/ontology, đánh giá thực nghiệm)  
**Phạm vi:** chỉ đọc và phản biện; không sửa plan.

> Review dưới đây được giữ nguyên nội dung từ subagent độc lập. Các nguồn cần được kiểm chứng lại ở bước hợp nhất; không tự động coi mọi khẳng định là đúng.

## 1. Tóm tắt

Vấn đề có thật và được phát biểu tốt: một dossier có thể "đúng cú pháp" nhưng sai cấp đối tượng, sai loại bằng chứng hoặc khác điều kiện đo. Việc tách `published`/`measured`/`derived`, không ép dossier thành một nhãn, tách oracle khỏi input, freeze/hash là những điểm mạnh thật (00 §4.4, §5.3; 03 §5, §14).

Nhưng với tư cách một bài method Q1, đóng góp đang bị ép từ hai phía. Thứ nhất, một bài gần như trùng khung đã công bố tháng 8/2026 trên *Batteries*: Lecu, Hawizy & Groza biểu diễn **claims, measurements và independent tests** với provenance, phát hiện discrepancy **có điều kiện theo comparability của test condition**, và dùng **coverage-gated abstention** — tức đúng `insufficient_evidence` — với gold standard 103 claim và 124 cell Severson. Thứ hai, một **SHACL conformance profile cho battery DPP** đã tồn tại (CIRPASS-2 `battery-shapes.ttl` v0.2.0, 86/100 attribute), bao trùm baseline cấu trúc B0 và phần R01/R04. Fierro 2026 vẫn là chuẩn trace mạnh hơn trace của plan.

Không thể kết luận từ v0.1: (i) bốn nhãn là phân hoạch; (ii) evidence matrix khớp thực hành đo; (iii) B3 > B0; (iv) suite 48–60 case có external validity; (v) plan khác Lecu 2026 ở điểm nào ngoài việc dùng SHACL/ontology.

## 2. Năm major comments

**M1 — Đối thủ trực tiếp bị bỏ sót: Lecu et al. 2026.** Bài *Reconciling Manufacturer Claims with Measured Degradation in Commercial Lithium-Ion Cells: A Provenance-Aware Knowledge Graph with Coverage-Gated Abstention* (Batteries 12(8):314) làm đúng H1–H3 và đóng góp #2/#4 của plan: claim nhà sản xuất vs đo độc lập, provenance đầy đủ, discrepancy chỉ xét khi điều kiện so sánh được, abstention khi coverage thấp, LLM extraction có validator (F1=0.78), gold standard 103 claim, cross-validation trên 124 cell và zero-shot trên hai study khác. Plan 00 §2.2 khẳng định "chưa có validator hồ sơ dựa trên evidence adequacy + comparability + benchmark"; khẳng định này không còn đứng. Dữ liệu của Lecu thật hơn, đã peer review, và benchmark lớn hơn suite 48–60 case (30–40 synthetic) của plan. Phải viết lại gap thành "chuẩn hóa ontology-level cho dossier pack/BESS + trace rule-level kiểm chứng được + suite tái dùng", và đưa Lecu vào baseline/related work. Nếu không, reviewer sẽ đọc đây là replication với ít dữ liệu hơn.

**M2 — CIRPASS-2 shapes là baseline ngoài, không chỉ "bối cảnh".** Repo `CIRPASS-2/ontologies-battery` có `battery-shapes.ttl` v0.2.0 (2/9/2026), validate 86/100 attribute theo Regulation (EU) 2023/1542 và BatteryPass-Ready Long List v1.3, gồm cardinality, datatype, closed vocabulary; README nêu rõ **không** validate semantics, evidence hay measurement conditions. Ba hệ quả: (a) nó bao trùm B0 và phần R01/R04; (b) nó cho baseline B-CIRPASS miễn phí để tách hiệu ứng "nhiều rule" khỏi "ngữ nghĩa miền" — điều B0–B3 hiện không làm được; (c) nó vạch đúng ranh giới novelty: semantics + conditions + evidence. Plan 00 §11 chỉ trỏ trang JS `dpp.vocabulary-hub.eu`, không trỏ artifact — sai đối tượng trích dẫn. Thêm nữa, Boero & Las Heras Hernández 2026 (DP-AWB, Open Research Europe) đã làm "SHACL-based deterministic assessment" cho passport model với "use-case coverage evidence"; các từ "coverage", "assessment", "conformance" cần được định nghĩa lại để không trùng.

**M3 — Fierro 2026: "evidence" là proof object, không phải source; RQ4 so với strawman.** Fierro định nghĩa evidence là "mutually recursive objects that retain constraints, cardinality decisions, paths, and supporting triples"; mỗi check trả satisfaction trace hoặc failure witness; có target coverage và missing obligations; đo trên 45 Brick + 19 ASHRAE 223P với chi phí 1.54–2.07×. Plan 02 §8.2 tự nhận không làm proof, 02 §8.1 không có supporting triple, và 03 §9 so trace với status-only. Nếu domain trace thắng status-only, không suy ra thắng SOTA; baseline đúng là Shifty-style trace. Phải chọn: (a) implement interface Fierro cho battery profile, hoặc (b) bỏ nhãn "evidence-carrying"/"proof", gọi là domain explanation và hạ RQ4. Đồng thời "OWL cho nghĩa, SHACL cho đóng" (02 §1.1) là kiến trúc chuẩn, không phải đóng góp: Robaldo & Batsakis 2024 và Jin et al. 2024 đã xử lý validation trên graph suy diễn.

**M4 — Bốn trạng thái không phải phân hoạch; chúng trộn hai trục và thiếu precedence.** Ví dụ: claim A `published` cấp pack (BYD), claim B `measured` cấp cell (Oxford). R03 trả `inconsistent` (sai cấp), R05 trả `insufficient_evidence` (published không đủ cho measured), R07 trả `not_comparable` (khác level/condition). Ba nhãn cho cùng một cặp; 02 §7.1 không có hàm ưu tiên; 02 §7.3 rollup lại ưu tiên `inconsistent` tuyệt đối nên `not_comparable` biến mất khỏi case-level. R01/R02 còn cho phép hai nhãn cho cùng điều kiện (02 §6.1). Hệ quả: oracle không duy nhất, "status-level macro-F1" không định nghĩa, và case-level F1 đo policy rollup chứ không đo validator. Cần tách ba chiều trực giao — coverage (`evaluated`/`not_applicable`/`not_selected`), outcome (`pass`/`fail`/`unknown`), comparability (`comparable`/`not_comparable`/`unknown`) — định nghĩa phép chiếu ra bốn nhãn, bảng composition, và finding phải là **pair-level** với canonical orientation.

**M5 — Adequacy là checklist, comparability chưa có lý thuyết, metric thiếu trade-off deferral.** 02 §4.1 là danh sách trường, không phải adequacy: thiếu uncertainty, calibration validity, independence, method conformance, sample representativeness. BTO đã mô tả "required test hardware and calibration procedures" cho cell test và có khái niệm accuracy; plan không dùng. H3 gần tautology vì case được tạo bằng cách xóa đúng trường matrix yêu cầu, oracle cùng tác giả. Comparability (02 §5.2) dựa tolerance từng trục nên **không bắc cầu**, không có canonical comparison set; cặp thật duy nhất (pack 25 °C/0.2C vs cell 40 °C/1C) trivially `not_comparable`, nên policy không được test. R08 bỏ qua uncertainty nên có thể báo conflict cho scatter hợp lệ. Metric (03 §7) không có risk–coverage/AURC hay deferral rate; "false inconsistency" gần như là R07 recall; "false consistent" trộn false-pass-on-insufficient với missed-conflict. Với 4 conflict case, 4/4 đúng chỉ cho cận dưới khoảng 47%.

## 3. Mười minor comments

**m1.** RQ1 không có metric: cần coverage trên N dossier công khai, reuse ratio theo term BTO/BDO, và discrimination test; "đầu ra: application profile" không phải kết quả nghiên cứu.

**m2.** "BattINFO/domain-battery" bị gộp sai: battinfo.org nói BattINFO là "non-normative implementation layer", ontology là source of truth. Phải pin BDO commit và BattINFO tag riêng, nêu rõ cái nào normative (02 §10.2).

**m3.** BPO nên được trích đúng: mạnh về traceability sản xuất và có SHACL constraints; chính bài nêu SHACL authoring across sites chưa được đo. Đây là gap chính xác hơn "BPO thiếu validator".

**m4.** R01/R02 phải map 1:1 sang một status hoặc có precedence function công bố trước; nếu không oracle không tái lập được.

**m5.** Phân tầng mâu thuẫn: 01 §7.2 có Conflict 8 + Mixed 4; 03 §4.2 có Conflict 4, thêm Unit 8, không Mixed. Đây là hai benchmark khác nhau.

**m6.** Tổng case mâu thuẫn: 48–60 (00/03) vs dev 20–24 + test 36–40 = 56–64 (01 §7.4). Phải định nghĩa "48–60" là tổng hay test set.

**m7.** Lịch freeze bất khả thi: G3 freeze 05/12 (00 §7) trước gate pilot 07/12 (04). Freeze trước gate là freeze hình thức.

**m8.** 03 §6.1 ghi "B3 = B0–B08" — typo; baseline phải là danh sách rule ID đóng. Đồng thời thiếu JSON Schema cho finding nên enum giữa oracle và validator có thể lệch.

**m9.** "Oracle" quá mạnh khi một người viết và advisor duyệt 30%; nên gọi "adjudicated gold labels", báo Krippendorff α trên subset double-annotated. Advisor cũng duyệt rule nên expert review không độc lập; cần khai báo COI.

**m10.** BYD HVS 5.1 là pack hay stack chưa quyết (02 §3.2), nên R03 không có ground truth cho case thật duy nhất; đồng thời title "BESS" rộng hơn dữ liệu (một datasheet pack, một dataset cell, một pilot separator).

## 4. Bảng novelty

● đầy đủ, ◐ một phần, ○ không.

| Công trình | Evidence model | Comparability | Status/abstention | Trace/validator | Benchmark | Khoảng trống còn lại |
|---|---|---|---|---|---|---|
| Lecu et al. 2026, Batteries | ● claim/measurement + provenance | ● theo test condition | ● coverage-gated abstention | ◐ KG + LLM validator | ● 124 cell + 2 study | Ontology chuẩn hóa dossier pack/BESS; trace rule-level |
| Fierro 2026 (preprint) | ○ domain evidence | ○ | ◐ coverage pass/fail | ● supporting triples | ● 45 Brick + 19 ASHRAE | Domain battery, comparability, 4 nhãn |
| CIRPASS-2 shapes v0.2.0 | ○ | ○ | ○ | ◐ SHACL only | ◐ 86/100 attribute | Semantics, evidence, conditions |
| Boero 2026, DP-AWB | ○ | ○ | ◐ | ◐ SHACL structural | ◐ passport models | Semantic equivalence, evidence |
| BTO 2025 | ◐ hardware, calibration, cell test | ○ | ○ | ○ | ◐ 1 scenario | Dossier validator, pack level |
| BPO 2026 | ◐ production traceability | ○ | ○ | ◐ SHACL constraints | ◐ case study | Claim-vs-evidence validation |
| BattINFO/BDO | ○ | ○ | ○ | ○ | ○ | Toàn bộ validation layer |
| SHACL+inference (Robaldo 2024; Jin 2024) | ○ | ○ | ◐ pass/fail/unknown | ● inference-aware | ◐ performance | Không domain battery |
| **BEV-BESS v0.1** | ◐ checklist | ◐ policy, chưa test thật | ◐ 4 nhãn chưa hình thức | ◐ domain explanation | ◐ 48–60, đa số synthetic | Cần chứng minh khác Lecu/CIRPASS |

## 5. Ba must-fix

**MF1 — Định vị lại novelty và thêm baseline ngoài.** Viết lại 00 §2.2 và §11 quanh Lecu 2026, CIRPASS-2 `battery-shapes.ttl` v0.2.0 và Fierro 2026; thêm B-CIRPASS (và nếu được B-Lecu-style abstention) vào 03 §6.1; lập bảng so sánh 8 chiều. Chọn dứt khoát: implement interface Fierro hoặc bỏ nhãn "evidence-carrying".

**MF2 — Hình thức hóa trạng thái và finding.** Tách ba chiều, định nghĩa phép chiếu, bảng composition, precedence; sửa R01/R02 còn một nhãn; thêm `not_evaluated`/`not_applicable`; finding cặp có canonical orientation; công bố JSON Schema.

**MF3 — Thiết kế lại đánh giá.** Thêm ít nhất một cặp thật cùng cấp; neo adequacy vào tiêu chí ngoài (BTO hardware/calibration/accuracy, IEC 62620 nếu áp dụng); đưa uncertainty vào R08; thay/bổ sung macro-F1 bằng risk–coverage/AURC và deferral rate; chốt số case, split và thứ tự freeze–pilot trước khi chạy; báo IAA.

## 6. Khuyến nghị

**Major revision.** Không reject vì niche vẫn còn: chuẩn hóa ontology-level cho dossier pack/BESS, trace rule-level, và suite tái dùng — Lecu không làm SHACL/ontology profile, CIRPASS không làm semantics/evidence. Nhưng v0.1 chưa đủ cho method paper Q1; nếu MF1–MF3 hoàn tất, hướng thực tế là resource/applied paper (JWS, Computers in Industry, Semantic Web), rồi method paper sau 31/12/2026.

**Overclaim risk.** Các disclaimer 00 §1 và §5.3 rất tốt, nhưng title/abstract vẫn hứa "BESS", "benchmark", "evidence-carrying", "consistent". Nên đổi sang "battery technical dossier", bỏ "proof", và không dùng "benchmark" nếu không có hidden split và baseline ngoài.

## 7. Nguồn đã kiểm chứng (truy cập 28/10/2026)

1. Lecu, Hawizy & Groza (2026). *Reconciling Manufacturer Claims with Measured Degradation...* Batteries 12(8):314. https://doi.org/10.3390/batteries12080314 — abstract + API Semantic Scholar.
2. Fierro, G. (2026). *Evidence-Carrying Validation for Knowledge Graphs.* arXiv:2608.15948 (preprint). https://arxiv.org/abs/2608.15948 — abstract + HTML.
3. CIRPASS-2. *ontologies-battery*, `battery-shapes.ttl` v0.2.0 (2/9/2026). https://github.com/CIRPASS-2/ontologies-battery — README.
4. Boero & Las Heras Hernández (2026). *Digital Passport Model Assessment Workbench.* Open Research Europe. https://doi.org/10.12688/openreseurope.24195.2 — abstract.
5. Del Nostro et al. (2025). *Battery testing ontology.* Computers in Industry 164:104203. https://doi.org/10.1016/j.compind.2024.104203 — abstract/metadata.
6. Soufi et al. (2026). *BPO.* Journal of Web Semantics 89:100877. https://doi.org/10.1016/j.websem.2026.100877 — metadata + snippet HAL.
7. BattINFO. https://www.battinfo.org/ — trang dự án ("non-normative implementation layer").
8. EMMO. *domain-battery.* https://github.com/emmo-repo/domain-battery — repo.
9. Robaldo & Batsakis (2024). *On the interplay between validation and inference in SHACL.* Semantic Web 15:567–599. https://www.semantic-web-journal.net/system/files/swj3820.pdf — PDF snippet/metadata.
10. Jin, Zacouris & Acosta (2024). *Efficient Validation of SHACL Shapes with Reasoning.* PVLDB. https://doi.org/10.14778/3681954.3682023 — Crossref.
11. W3C. *SHACL.* https://www.w3.org/TR/shacl/ — chuẩn.

**Mức kiểm chứng:** mục 1–5 đọc abstract/toàn văn một phần; mục 6, 9, 10 chỉ metadata/snippet; không có citation nào được tạo mà không có URL/DOI kiểm tra được.
