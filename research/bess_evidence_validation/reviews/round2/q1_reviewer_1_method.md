# Review — Q1 Reviewer 1: Theory & method

**Ngày:** 28/10/2026  
**Plan:** v0.2  
**Vai trò:** Q1-style theory/method reviewer  
**Khuyến nghị:** Major revision có điều kiện; reject nếu nộp nguyên trạng như method paper.

> Review được giữ nguyên từ subagent độc lập. Đây là mô phỏng học thuật, không phải quyết định biên tập.

## 1. Tóm tắt và recommendation

Plan v0.2 đã sửa thật một phần lỗi vòng 1: bỏ nhãn proof/evidence-carrying, tách coverage/outcome/comparability, giảm benchmark, JSON-first, thêm B0′ và đảo thứ tự pilot–freeze. Đây không chỉ là đổi chữ. Nhưng các sửa chủ yếu **thu hẹp tuyên bố** và **tăng kỷ luật vận hành**, chưa chạm hai lỗi bản chất: (i) đối tượng được validate là bundle đã được tác giả gán nhãn thủ công, không phải dossier nguồn; (ii) không có ngoại kiểm trên hệ thống đã công bố, trong khi Lecu 2026 đã release code MIT, 103 claim, 164 annotation và 124 cell. Vì vậy các sửa đứng về kỹ thuật, nhưng chưa đứng về khoa học.

**Recommendation: Major revision — conditional; reject nếu nộp nguyên trạng như Q1 method paper.** Khả năng Q1: thấp–trung bình (method paper ~10–15%; resource/applied paper ở JWS/Computers in Industry/Semantic Web resources ~30–40% nếu làm MF1–MF3 và có ngoại kiểm). Đây là judgment học thuật, không phải quyết định biên tập.

## 2. Điểm mạnh

1. Vấn đề có thật và được phát biểu sắc: khác cấp đối tượng, khác loại bằng chứng, khác điều kiện đo, thiếu nguồn.
2. Kỷ luật provenance tốt: raw value/unit, locator, hash, licence, không biến datasheet thành measured.
3. Finding schema + trace tối thiểu + `ruleId`/`policyId`/`missing` là nền kỹ thuật tốt, dễ kiểm toán.
4. Reproducibility trên mức trung bình: freeze, hash, clean replay, blind input, hold-out operator, negative case.
5. Plan dám ghi descope/no-go và không giấu khả năng kết quả âm. Đây là điểm cộng thật.

## 3. Major comments

**M1 — Genre và novelty: resource nhỏ đang bị đánh giá như method paper.** Lecu 2026 không còn là "đối thủ cần xem xét": code MIT, 103 claim + 164 annotation + 124 cell, cell-only, có abstention. Vì vậy câu "không mặc định tái dùng nếu licence không tương thích" (03 §2.6) không còn đứng vững. CIRPASS v0.2.0 là structural (86/100 attribute); Fierro là generic KG. Delta còn lại là cross-level + profile + rule trace + benchmark, nhưng cross-level thật yếu: BYD là stack, Pylontech là module candidate, de la Vega là pack EV; không có chuỗi cell→module→pack thật. Benchmark 12–16 bundle nhỏ hơn 103 claim của Lecu, và chưa có bằng chứng tái dùng. Đây là resource paper nhỏ, không phải method paper; gap statement 00 §2.3 vẫn quá rộng so với artifact.

**M2 — Construct validity: validator đang validate annotation, không phải dossier.** Input là YAML/JSON đã có `subjectLevel`, `assertionType`, `parameterDefinition`, `context`. R03 không thể biết cell hay pack nếu `subjectLevel` do tác giả gán; R05 kiểm tra field presence; R07 kiểm tra context đã khai. Benchmark lại được tạo bằng mutation trên chính các field đó (03 §5.1), gần 1:1 với rule; chỉ 2/12 operator là hold-out (03 §5.2). Vì vậy kết quả đo khả năng phát hiện mutation, không đo khả năng validate dossier. Cần đánh giá bước ingestion/annotation (IAA, extraction accuracy, provenance) hoặc đổi tên đối tượng thành "structured claim bundle validation" và bỏ claim "dossier validation".

**M3 — Status algebra vẫn chưa đóng.** Bảng 02 §5.4 là hàm bộ phận: thiếu `comparison/evaluated/pass/unknown` và `fail/unknown`; `not_applicable/not_selected` không có status nhưng finding schema bắt buộc status. R07 vừa là rule vừa là trục: "outcome=fail" của R07 thực chất là "not comparable", không phải violation — đây là type error. Không có pair universe (cặp nào được sinh?), không có group comparability (không transitive), không có finding identity khi một claim có nhiều defect. 01 §10 và 03 §9.2 vẫn dùng "status-level macro-F1" trong khi 02 §5.5 cấm roll-up. Cần định nghĩa finding types (violation/deferral/coverage-gap), projection total/partial, pair generation, và bỏ status-level F1 hoặc định nghĩa roll-up có kiểm soát.

**M4 — `claimStrength` và adequacy còn circular, có thể bị game.** `claimStrength` là optional, self-declared; matrix 02 §3.5 chỉ định nghĩa 4 tổ hợp, không định nghĩa `published/qualified`, `derived/reported`; một claim có nhiều evidence thì strength là gì? Calibration chỉ bắt buộc cho `qualified` tạo incentive hạ nhãn xuống `reported` để pass R05 — 02 §3.5 nói rõ Oxford `reported` có thể pass dù thiếu calibration. Đây là circular: adequacy được định nghĩa bằng chính nhãn do tác giả gán. Calibration không làm measurement "qualified"; cần uncertainty, traceability, independence, sample. Đề nghị tách `assertionType` / `evidenceProfile` (tính từ evidence) / `claimUse`; adequacy = required profile theo use, không theo self-label.

**M5 — Comparability chưa được test thật; baseline chưa công bằng.** Cặp thật duy nhất khác điều kiện là BYD stack 25 °C/0.2C vs Oxford cell 40 °C/1C — trivially `not_comparable` vì khác cấp. Cặp cùng cấp khác điều kiện gần như chỉ có de la Vega (WLTP vs hằng dòng) nếu nguồn dùng được. Không transitivity, không uncertainty, tolerance do tác giả đặt; R08 có thể false conflict. Baseline: 01 §6 định nghĩa B1 = B0′ + R02/R03, B2 = B1 + R06/R07, B3 = B2 + R05/R08, tức B3 nhiều rule hơn B0′ — mâu thuẫn với "same-rule-count". B-CIRPASS optional, B-LECU conceptual; không có external system chạy trên cùng task. Cần ít nhất một ngoại kiểm (Lecu 20–30 claim hoặc CIRPASS mapping) và baseline cùng information/coverage.

**M6 — Metric và power chưa đủ cho kết luận nào.** 03 §9.1 có bốn "primary" metric; finding-level macro-F1 trên 8 rule với 4–5 positive/rule rất bất định. `false consistent` trộn false-pass-on-insufficient với missed-conflict; không có risk–coverage/cost trade-off. 30 finding/8–10 test bundle cho CI rất rộng; bootstrap phải theo bundle (cluster), không theo finding. RQ3 interaction dùng ablation one-at-a-time, không đủ power. 03 §10 nói "chủ yếu descriptive" nhưng RQ2/H1–H3 lại là hypothesis testing. Cần một primary estimand pre-registered + risk–coverage; báo false pass/missed conflict riêng; cluster bootstrap/ICC.

**M7 — Related work và positioning còn lỗ hổng; "BESS" chỉ được sửa một nửa.** Plan thiếu Battery Data Commons (Joule 2026, comparability ở dataset level), BattINFO Converter (2025), ChemSusChem review (2025), Wintercorn 2026 (SHACL supply-chain compliance), xpSHACL 2025 (explanation trace), mutation-based KG testing 2026. `literature/` trống, không có search protocol. Title "Battery Technical Dossiers" vẫn rộng hơn artifact (claim bundles); "benchmark" là overclaim khi chưa có external reuse; "BESS" còn trong mã nhánh/scope; ontology có nguy cơ decorative vì JSON-first không có semantic entailment test. Cần bảng delta 8 chiều và search log.

## 4. Minor comments

**m1.** `README.md` §2 vẫn ghi 8–10 rule, 48–60 case, "oracle độc lập", và `plan/00` là v0.1 — mâu thuẫn trực tiếp với v0.2. Sửa trước khi freeze.

**m2.** Số lượng không nhất quán: 00 §5.1 ghi 12–16 bundle; 03 §3.1 có floor 8; 01 §7.4 split dev 4–6/test 8–10. Chốt một bảng và dùng xuyên suốt.

**m3.** `parameterDefinition` trộn ba lát cắt: nominal/rated/usable (định nghĩa đại lượng), measured/derived (provenance), limit (biên). Không biểu diễn được "measured usable energy". Tách thành `quantityDefinition` + `assertionType`.

**m4.** R01 "missing field → insufficient" và R04 "metadata conflict → inconsistent" là rule/status mismatch: thiếu trường là incompleteness, xung đột metadata là metadata conflict, không phải evidence insufficiency hay value inconsistency. Đổi tên hoặc thêm status.

**m5.** R06 và R07 có thể cùng sinh finding cho một trục context thiếu; cần một owner và precedence, nếu không precision bị phạt hai lần.

**m6.** `traceHash` tính trên canonical JSON có `explanation` free-text; đổi wording là đổi hash. Hash chỉ nên phủ structured fields; thêm `ruleSource`/`policySource` vào finding.

**m7.** `validFrom/To` có trong schema nhưng không rule nào dùng. Thêm rule temporal (revision/recall) hoặc bỏ để tránh trang trí.

**m8.** Oxford là ODbL 1.0 + DbCL 1.0; nếu benchmark chứa claim dẫn xuất từ Oxford, có thể là derivative database và không thể relicense CC BY. Cần `LICENSES.md` theo case và tách Oxford-derived cases.

**m9.** CIRPASS v0.2.0 là draft "for exploration", 86/100 là attribute coverage, không phải semantic coverage; không nên gọi B-CIRPASS là "baseline" khi chưa mapping. Đồng thời sửa citation: BTO 164:104203 (OpenAlex ghi 2024, plan ghi 2025), BPO thiếu volume 89, Fierro là preprint không phải "chuẩn trace".

**m10.** RQ4 8–10 case/1–2 reviewer không có power; status-only là strawman. Bỏ hoặc so với SHACL report/xpSHACL. E4 20–30 claim Lecu trong 2h (04 P6.4) là không thực tế.

**m11.** B0′ "same-rule-count" chưa được liệt kê check nào; nếu không enumerate, đây có thể là baseline yếu. Phải cùng input, cùng information, cùng coverage.

**m12.** Chưa tách "natural error" và "injected error" trong kết quả. Với 30 finding chủ yếu injected, paper chỉ là unit test của rule, không phải empirical study. Báo cáo riêng theo origin.

## 5. Bảng novelty/related work

● đầy đủ, ◐ một phần, ○ không.

| Công trình | Evidence model | Comparability | Abstention/status | Trace | Benchmark | Gap còn lại |
|---|---|---|---|---|---|---|
| Lecu 2026 | ● claim/measurement/test + provenance | ● theo test condition | ● coverage-gated | ◐ KG + LLM validator | ● 103 claim/124 cell | Pack/module; ontology profile; rule trace; reuse |
| Fierro 2026 | ● proof object/supporting triples | ○ | ◐ coverage | ● trace/witness | ● 45 Brick/19 ASHRAE | Battery domain; comparability; 4 status |
| CIRPASS-2 shapes | ○ | ○ | ○ | ◐ SHACL report | ◐ 86/100 attr | Semantics, evidence, conditions |
| DP-AWB 2026 | ○ | ○ | ◐ | ◐ model coverage | ◐ model-level | Instance validation; evidence |
| BTO 2025 | ◐ method/calibration | ○ | ○ | ○ | ◐ 1 use case | Dossier validator; pack level |
| BPO 2026 | ◐ production trace | ○ | ○ | ◐ | ◐ case study | Claim-vs-evidence |
| Battery Data Commons 2026 | ○ | ◐ dataset metadata | ○ | ○ | ◐ distributed datasets | Claim-level evidence |
| Wintercorn 2026 | ◐ spec compliance | ○ | ◐ | ◐ SHACL | ◐ supply chain | Battery; evidence adequacy |
| **BEV-BESS v0.2** | ◐ annotation checklist | ◐ policy chưa test | ◐ 4 status (lỗ hổng) | ◐ domain explanation | ◐ 12–16 bundle | Chứng minh delta; ngoại kiểm; natural error |

## 6. Đánh giá RQ/metric

- **RQ1** hiện là design report, không phải research question: CQ coverage và term reuse do tác giả định nghĩa, không có baseline. Cần so coverage với CIRPASS/BTO trên cùng dossier, mapping độc lập, và báo unmapped reasons.
- **RQ2** test được, nhưng confounded vì B1–B3 lồng nhau và cùng tác giả; B0/B0′ không phải SOTA. Cần ngoại kiểm và baseline cùng information.
- **RQ3** là RQ hay nhất nhưng ablation one-at-a-time không đo interaction. Dùng factorial 2×2 (comparability × adequacy), pre-register contrast; nếu không đủ power, hạ thành descriptive.
- **RQ4** nên bỏ; nếu giữ, so với SHACL report/xpSHACL, không so status-only.
- **Metric**: chọn một primary (ví dụ cost-sensitive risk–coverage tại coverage cố định), các metric còn lại là secondary. Báo riêng false pass trên insufficient, missed conflict, false not-comparable; bỏ status-level macro-F1 hoặc định nghĩa roll-up. 30–42 finding chỉ đủ cho error analysis mô tả, không đủ cho tuyên bố "B3 > B0′" có ý nghĩa thống kê.

## 7. Ba must-fix trước plan v1.0

**MF1 — Chốt đối tượng và ngoại kiểm.** Hoặc (a) thêm ingestion/annotation evaluation với IAA và provenance, hoặc (b) đổi tên thành "structured claim bundle validation" và bỏ claim dossier. Bắt buộc chạy Lecu 103-claim gold standard (MIT) trên cell subset, và CIRPASS mapping hoặc bỏ B-CIRPASS khỏi claim.

**MF2 — Hình thức hóa status algebra và estimand.** Định nghĩa finding types, projection total/partial cho mọi tổ hợp, pair universe, group comparability, finding identity; một primary estimand + risk–coverage; xóa status-level F1 hoặc định nghĩa roll-up.

**MF3 — De-circularize adequacy/comparability.** Tách `assertionType`/`evidenceProfile`/`claimUse`; bắt calibration/traceability theo use, không theo self-label; neo threshold vào BTO/IEC/ISO hoặc policy có provenance; thêm uncertainty/precision vào R08; tách natural vs injected error và dùng annotator không thấy rule.

## 8. Nguồn đã kiểm chứng (truy cập 28/10/2026)

1. Lecu, Hawizy & Groza (2026). *Reconciling Manufacturer Claims with Measured Degradation...* Batteries 12(8):314. https://doi.org/10.3390/batteries12080314 — abstract + GitHub README/code: 103 claim, 164 annotation, 124 cell, MIT, cell-only.
2. Fierro (2026). *Evidence-Carrying Validation for Knowledge Graphs.* arXiv:2608.15948. https://arxiv.org/abs/2608.15948 — abstract + HTML.
3. CIRPASS-2. *ontologies-battery*, `battery-shapes.ttl` v0.2.0 (2/9/2026). https://github.com/CIRPASS-2/ontologies-battery — README: 86/100, draft, Apache 2.0, không semantics/evidence/conditions.
4. Boero & Las Heras Hernández (2026). DP-AWB. *Open Research Europe* 6:234. https://doi.org/10.12688/openreseurope.24195.2 — abstract.
5. Del Nostro et al. (2024/2025). BTO. *Computers in Industry* 164:104203. https://doi.org/10.1016/j.compind.2024.104203 — metadata/abstract.
6. Soufi et al. (2026). BPO. *Journal of Web Semantics* 89:100877. https://doi.org/10.1016/j.websem.2026.100877 — abstract.
7. Plainpan, Clark & Battaglia (2025). BattINFO Converter. *Batteries & Supercaps.* https://doi.org/10.1002/batt.202500151 — abstract.
8. Clark et al. (2025). Semantic Resources for Managing Knowledge in Battery Research. *ChemSusChem.* https://doi.org/10.1002/cssc.202500458 — abstract.
9. Hassini et al. (2026). The Battery Data Commons registry. *Joule.* https://doi.org/10.1016/j.joule.2026.102712 — abstract.
10. Wintercorn et al. (2026). From Specification to Compliance. *Procedia Computer Science* 277:2848–2858. https://doi.org/10.1016/j.procs.2026.02.321 — metadata/snippet.
11. Publio & Labra Gayo (2025). xpSHACL. arXiv:2507.08432. https://arxiv.org/abs/2507.08432 — abstract.
12. John, Johnsen & Kamburjan (2026). Mutation-based testing of knowledge graphs. *Empirical Software Engineering.* https://doi.org/10.1007/s10664-026-10810-w — abstract.
13. Jin, Zacouris & Acosta (2024). Re-SHACL. *PVLDB.* https://doi.org/10.14778/3681954.3682023 — abstract.
14. de la Vega Hernández et al. (2025). Battery pack cycling dataset. https://doi.org/10.34810/data2395 — metadata; pack, CC BY.

**Mức kiểm chứng:** hầu hết chỉ đọc abstract/metadata; mục 1 đọc thêm GitHub README/code; mục 3 đọc README; mục 10 đọc metadata/snippet. Chưa đọc full text Lecu/BTO/BPO/CIRPASS shapes; không có citation nào được tạo mà không có DOI/URL kiểm tra được. Kết luận "chưa có bài nào làm battery dossier evidence validation cấp pack/module/BESS" là kết quả tìm kiếm web có giới hạn, không phải bằng chứng vắng mặt tuyệt đối.
