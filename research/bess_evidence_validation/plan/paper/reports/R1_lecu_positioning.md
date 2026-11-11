# R1 — Định vị v3 so với Lecu et al. (2026), Batteries 12(8):314

Quy ước nhãn: **[FT]** = verified-from-full-text (KHÔNG CÓ mục nào, xem §0); **[REPO]** = verified-from-repo (bản local `external/data_src/lecu_batterykG`, hoặc repo v3); **[ABS]** = abstract-only (Crossref/OpenAlex); **[INF]** = suy luận của tôi.

## 0. Phạm vi truy cập (đọc trước)

- **Không truy cập được toàn văn.** MDPI (`/2313-0105/12/8/314`, `/htm`, `/pdf`) trả HTTP 403; DOI redirect về MDPI; không thấy preprint arXiv (2 lần search). Một proxy đọc-trang bị hệ thống chặn nên không dùng.
- Truy cập được: **abstract** qua Crossref API (published 20/08/2026, CC BY 4.0, 27 references) và tóm tắt OpenAlex (14 referenced works). Từ khóa phần phương pháp/kết quả/limitations/future work/số trang/section: **KHÔNG xác minh được**. Mọi ô "locator section/page" của paper bên dưới = "N/A (không có toàn văn)".
- Bản repo local là **tập con**: chỉ có `data__README.md`, 1 file gold Samsung (A1), 3 file second-annotator (A2: A123, LG, Panasonic), `data__eval__questions.jsonl` (62 câu), snapshot cạnh Severson, kết quả exp11 (Samsung held-out), LICENSE. **Không có `src/`, không có `claims/*.yaml` (A1 của 3 cell kia nằm ở `v2/data/lecu/claims/` theo register của ta), không có code discrepancy/abstention/ontology, không có measurement, không có kết quả IAA.** Do đó phần "code" và "cơ chế abstention" của Lecu gần như chỉ dựa [ABS].
- Fierro (arXiv:2608.15948) [abs page only]: đề xuất giao diện validation "evidence-carrying" — mỗi node-shape check trả về *satisfaction trace* hoặc *failure witness* (ràng buộc, cardinality, path, supporting triples), cài trong Shifty (SHACL validator thực nghiệm); overhead median 1,54–2,07× so với conformance-only; trang abstract không nhắc abstention, không nhắc pin/battery. Chỉ đọc abstract.

## 1. Hồ sơ Lecu et al.

| Mục | Nội dung | Nhãn / locator |
|---|---|---|
| Vấn đề | KG có provenance chứa claim nhà sản xuất, measurement, test độc lập cho cell Li-ion thương mại; gắn cờ khác biệt claim↔measurement và claim↔claim **chỉ khi điều kiện test so sánh được**; dự đoán cycle life và **abstain khi coverage của graph mỏng** | [ABS] Crossref abstract |
| Loại claim | Thông số datasheet (dung lượng danh định, điện áp, dòng sạc, thời gian sạc, nhiệt độ vận hành, khối lượng, v.v.) — phần lớn là **thông số tĩnh**. Claim liên quan suy giảm rất ít: `cycle_life_cycles`, `cycle_life_retention_pct`, `capacity_retention_at_cycle_pct`. Có claim dạng cận (vd "Over 1,000 cycles", "≥60%") và omission có chủ đích | [REPO] 4 file gold; đếm: Samsung 2, A123 3, LG 3 (+4 retention-theo-nhiệt-độ, không phải suy giảm), Panasonic 0 (omission) |
| Số claim, nguồn | Gold 103 claim [ABS]. Local: Samsung 41 (A1) + 62 câu hỏi eval cho A123/Panasonic/LG (12+28+22) = 103 [INF: khớp số, paper chưa xác nhận cách đếm]. 4 datasheet PDF (A123 1 trang; Panasonic; LG PS-HG2-Rev0; Samsung 25R held-out) | [REPO] `data__README.md` §3; `data__eval__questions.jsonl` (62 dòng) |
| Cell/dataset đo | 124 cell Severson (A123 APR18650M1A, 30 °C, 4C discharge) [REPO README §1] — khớp "124-cell" [ABS]; HUST 77 cell A123 (§5); SNL LFP 30 cell A123 (§6); Attia batch 4 (§7); Sandia 24 cell **bị chính họ gắn cờ là characterisation, không tin cycle-life** (§2); lygte-info (3 trang review, dữ liệu chỉ ở dạng ảnh biểu đồ → `chart_only`). **Chỉ cell A123 có dữ liệu cycling thật khớp datasheet** | [REPO] README §1–§7 |
| Matching claim↔measurement | Cùng cell model; so sánh theo property + điều kiện (conditions parse thành `charge_voltage_v`, `discharge_c_rate`, `dod_pct`, `temperature_c`…). Cơ chế chi tiết (ngưỡng, logic) **không xác minh được** | [REPO] schema gold + eval; logic [ABS] |
| Comparability | "Chỉ khi điều kiện test so sánh được"; cuối abstract: ~1/3 so sánh chéo-tài liệu có conflict/condition mismatch. Trục cụ thể không xác minh | [ABS] |
| Abstention "coverage-gated" | Gate theo coverage của graph để **loại dự đoán cycle-life** có sai số lớn: giảm sai số giữ lại ~40% ở retention 60%; trên study ngoài: từ chối toàn bộ ở 1 study, nhận một phần ở study khác; coverage **không** cải thiện point prediction. → abstention của Lecu chủ yếu thuộc **đầu dự đoán**, không phải verdict claim-vs-measurement [INF từ abstract] | [ABS]; `data__README.md` §7 ("abstention on novel protocols is the correct outcome") |
| Ontology/vocabulary | Property vocabulary tự định nghĩa ("canonical vocabulary exp11 v3", `gen_claims_vocab.py`), lưu Neo4j. **Không thấy BTO/BattINFO/EMMO trong phần local**; không xác minh được trong paper | [REPO] exp11 `gold_revision_note`; README §6 (Neo4j) |
| Nhãn & IAA | A1 (hand) và A2 (annotator thứ hai, 14/08/2026) cho 3 datasheet; A2 thêm `new_properties` và `omissions`. **Không có số kappa/agreement trong repo local.** Phép đếm thô của tôi (property+value trùng giữa A1-question và A2): A123 8 (A1 12, A2 17); LG 21 (22, 35); Panasonic 12 (19, 30) — chỉ là overlap thô, KHÔNG phải IAA của họ | [REPO]; ghi chú: gold Samsung bị **sửa sau khi chạy blind** (v1→v2→v3: thêm/xoá claim, đổi tên property; predictions không đổi), `exp11 results.json` `gold_diff_*` |
| Metric/kết quả chính | LLM cục bộ 70B + validator tất định: F1=0,78, 0 giá trị unsourced; recall tụt trên bảng held-out đến khi thêm row-level grounding; coverage-gate −40% sai số @60%; ~1/3 cặp tài liệu có conflict/mismatch | [ABS]. Exp11 local (Llama-3.3-70b, Groq, 3 run): trên gold v3 F1 0,4912, P 0,875, R 0,3415 [REPO] (gold v1: F1 0,28) |
| Baseline | Không xác minh trong paper. Repo: so sánh cấu hình raw_single_run vs validator/second-pass (exp11) | [REPO] |
| Limitations/future work | Không xác minh được | N/A |
| Reproducibility | Code + gold MIT; raw data gitignored, tải lại bằng `python -m src.ingestion.download` (Severson, Sandia), HUST tải tay; cần Neo4j sống | [REPO] README |

## 2. Bảng delta (Lecu | v3 hiện thực hôm nay | ai dẫn trước)

| Chiều | Lecu | v3 (as implemented) | Dẫn trước |
|---|---|---|---|
| Vấn đề | Reconcile claim datasheet ↔ đo, KG + dự đoán cycle life | Validate claim suy giảm cấp cell (fade, EOL, SoH@N) ↔ trajectory, 4 trạng thái | Lecu rộng hơn; v3 hẹp/sâu hơn về suy giảm |
| Loại claim | Chủ yếu thông số tĩnh; suy giảm = 1–3 claim/datasheet, dạng cận | Trajectory claim: fade % trong cửa sổ, EOL cycle (`fade_v3`, `eol_v3`); **dung sai hai phía, không có ngữ nghĩa cận trên/dưới** | Lecu (claim thật); v3 chưa mô hình hóa claim cận |
| Số/nguồn claim | 103 gold từ 4 datasheet thật, người gán, 2 annotator | 48 claim do **sinh từ chính trajectory**; slot-baseline 0,875 (draft §4) | **Lecu** (rõ rệt) |
| Cell/dataset | 124+77+30(+24 yếu) cell, đều A123 ở phía claim; 3 phòng lab | Oxford 8, ISU 251, Severson 47; nhưng **không có claim nhà sản xuất thật nào chạy qua** | v3 đa dạng nguồn (Tier A thật); Lecu đa dạng claim thật. Hòa/khác trục |
| Matching | Theo cell model + parse điều kiện | `claim` + `record` theo bundle/cellId; rate ±10%, T ±2 °C (`policy_v3.json`) | Chưa so được (logic Lecu không thấy) |
| Comparability | Theo điều kiện test [ABS] | 8 trục: rate, T, reference-method, sohDefinition, socWindow, protocol (nếu khai), stage-overlap, tier (`comparability_v3.py`); thiếu trục EOL/DOD; 0 negative case `not_comparable` trong benchmark gốc (6/6 stage-disjoint ở rev2) | v3 giàu trục hơn (**chưa chứng minh có giá trị**) |
| Abstention | Gate coverage của dự đoán; từ chối study ngoài | Abstain là kết quả verdict: 12 reason code máy đọc (`abstain_v3.py`), coverage 0,625 | Khác loại: Lecu có validation thực trên study ngoài; v3 chỉ trên bench tự dựng |
| Ontology | Vocabulary riêng, Neo4j | Pin BTO/BattINFO, 16 term, `mapping_basis`: 16 label+definition, **0 asserted-axiom** | v3 (ý định), nhưng mapping mỏng/ chưa duyệt người |
| Nhãn / IAA | A1+A2; gold sửa sau blind (điểm yếu của họ) | Không IAA, không nhãn độc lập | Lecu |
| Metric/kết quả | F1 0,78; −40% error @60%; ~1/3 conflict | Conformance 48/48 (không phải accuracy); 52/54 pre-registered lịch sử; ablation âm tính 0/24, 0/66 | Lecu |
| Baseline | Raw vs validator (repo) | Slot-baseline chỉ đọc claimId | Lecu (baseline có nghĩa) |
| SoH/EOL definition | Repo: EOL 80% của **1,1 Ah danh định** (SNL, README §6) = D1-like; thông số claim dùng ngưỡng 60% của Cnom (Samsung/LG) | D1 vs D2 freeze (DEC-V3-002); `eol_v3` hard-code `EOL_SOH=0.80`, chỉ nhận D1/D2 — **không nhận ngưỡng EOL của claim** | v3 (explicit) về định nghĩa, nhưng không thể biểu diễn EOL 60% |
| Reference cycle | Không thấy [REPO]; README: cycle 1 vắng ở mọi cell Severson | D3-2: mean 3 chu kỳ đầu/checkpoint đầu, `validate_record` bắt buộc | v3 |
| Evidence tier/RPT | Phân loại nguồn (datasheet/Severson/lygte/…); không RPT vs in-protocol [INF] | Tier A (RPT riêng: Oxford, ISU) vs Tier B (in-protocol, Severson); TIER_B_ABSOLUTE | v3 |
| Stage-awareness | Không thấy | BOL/MOL/EOL theo %SoH 90/80; NO_STAGE_OVERLAP; tác động đo được ở rev2: 6/6 | v3 (chưa kiểm ngoài) |
| Achieved-SOC-window | Không thấy | `socWindowAchieved` như trục comparability + audit (OCV vs coulomb 3,3–11,3 điểm %) | v3 (RQ3.2 đóng) |
| Multi-campaign | Severson+HUST+SNL (+Attia): transfer/abstention thật | 3 campaign nhưng không cùng cell model; chưa có benchmark đa-campaign | Lecu |
| Reuse BTO/BattINFO/EMMO | Không thấy [REPO] | Pin + subset + mapping (V1.3 chưa đạt) | v3 (chưa mạnh) |
| Trace/explanation | Provenance trên node/edge [ABS]; trace verdict không rõ | Trace dict mỗi claim fade (`claims.jsonl`), reason code; không phải SHACL evidence như Fierro | Hòa/chưa rõ |
| Reproducibility | MIT, README lệnh, nhưng cần Neo4j + dữ liệu tải tay | Hash-pinned, SHA assert, freeze FRZ-V3-003; nhưng nợ: policy tune post-hoc, hardcode path đã sửa | v3 ở kỷ luật hash; Lecu ở dữ liệu công khai/chạy được |

## 3. Verdict theo contribution ứng viên của v3

(Toàn bộ verdict "không có trong Lecu" bị giới hạn bởi việc chưa đọc toàn văn: nghĩa là *không thấy trong abstract và phần repo local*.)

1. **Comparability stage-aware (stage overlap theo %SoH)** — **SURVIVES (có điều kiện)**. Không thấy stage trong abstract/repo Lecu; nhưng bằng chứng nội bộ chỉ là 6/6 case do ta dựng và ablation rev1 0/66 âm tính.
2. **Khai báo tường minh SoH D1/D2 + reference cycle thành trục comparability/freeze** — **SURVIVES**, nhưng tác dụng thực đo được yếu (D1↔D2 đổi EOL 2/6 cell, không đổi fade %; draft §4.3).
3. **Evidence tiers (Tier A RPT riêng vs Tier B in-protocol) và chặn absolute-claim trên Tier B** — **SURVIVES / nhẹ**. Lecu có phân loại nguồn nhưng không thấy phân biệt RPT vs in-protocol [INF]; chưa được kiểm thực nghiệm, và rule chỉ là nhãn tự khai (đã vá một phần bằng SHACL).
4. **Achieved-SOC-window như trục comparability** — **SURVIVES** về ý tưởng (draft §2; spike thấy 3/4 cell mất bước chuyển ở EOL), nhưng audit tái tạo SoC là kết quả âm và RQ3.2 đóng → chỉ là trục khai báo, không có dữ liệu BMS.
5. **Verdict 4 trạng thái với abstention có reason code + trace** — **PARTIAL**. Lecu có abstention (coverage-gate) và comparability gate [ABS]; ta khác ở chỗ abstain ở mức *verdict* và có reason code, nhưng đây là khác biệt thiết kế, không phải năng lực đã chứng minh. Trace của ta là dict ad hoc; Fierro (2026) đã chiếm ý "evidence-carrying" ở mức SHACL → không claim novelty cho trace.
6. **Kiểm tra claim cycle-life/fade vs trajectory có xét điều kiện** — **PARTIAL (gần SUBSUMED về ý tưởng lõi)**. Lecu đã làm discrepancy claim↔measurement có điều kiện trên dữ liệu thật; ta mịn hơn về trục nhưng đánh giá tuần hoàn.
7. **Reuse thuật ngữ BTO/BattINFO pinned + SHACL** — **PARTIAL**: Lecu dùng vocabulary riêng; ta pin nguồn ngoài nhưng mapping 16/16 chỉ label+definition, 0 axiom, chưa IR người.
8. **Multi-campaign/benchmark** — **SUBSUMED (Lecu dẫn trước)**: Lecu có Severson/HUST/SNL + held-out study + abstention ngoài mẫu; ta chưa có benchmark đa-campaign có nhãn.
9. **Hồ sơ trung thực (conformance vs accuracy, ablation âm tính, retraction)** — **SURVIVES như thực hành**, không phải contribution khoa học.

## 4. Cơ hội tái dùng / head-to-head

**Chạy engine v3 trên gold claim của Lecu?** Chỉ **một phần nhỏ** và có điều kiện:
- Chỉ cell **A123 APR18650M1A** có measurement cycling khớp (Severson/HUST/SNL). Samsung 25R, LG HG2, Panasonic không có trajectory dùng được (Sandia short bị họ loại, lygte chỉ ảnh) → mọi claim cycle-life của 3 cell này sẽ là `insufficient_evidence` — test abstention hợp lệ nhưng nhãn "đúng" là hiển nhiên.
- Claim A123 liên quan: `cycle_life_cycles` ">1000 @ 5C discharge, 100% DOD" (A2 p.1), và 2 điểm retention từ đồ thị (95% @1000 cyc, 94% @~1700, điều kiện 1C/1C). Severson xả 4C → rate 4C vs 5C lệch 20% > ngưỡng 10% ⇒ v3 sẽ `not_comparable` (RATE_MISMATCH) [INF, phép tính từ policy_v3.json và README §1]; điểm retention 1C/1C cũng không khớp 4C. Nghĩa là **kết quả khả dĩ nhất là not_comparable/abstain**, không phải consistent/inconsistent.
- Thiếu để chạy: (a) adapter claim Lecu → `claim_trajectory_v3`/`fade_v3` (claim là cận "Over/≥", EOL 60% Cnom, không có cửa sổ fade; engine hiện hai phía, `EOL_SOH=0.80`, không nhận ngưỡng khai báo); (b) measurement: raw Severson `.mat` tải lại được (data.matr.io) — ta đã có 47 cell hash-pinned; HUST tải tay và có nguy cơ trùng cell (register ta ghi cần audit); (c) code discrepancy của Lecu (`src/kg/discrepancy`) **không có trong bản local** → không chạy được baseline Lecu.
- Tránh trùng lặp dữ liệu: Severson của ta ≈ tập con của 124 cell Lecu ⇒ không phải external validation độc lập về dữ liệu.

**A2 làm nhãn độc lập?** Không trực tiếp. A1/A2 là nhãn **trích xuất claim từ datasheet** (cái datasheet nói gì), không phải nhãn **verdict** claim↔trajectory. Dùng được làm: (i) tập claim độc lập (không do ta sinh từ trajectory) để dựng benchmark thật; (ii) so sánh khả năng trích claim. Để có nhãn verdict cần người gán mới (≥2 annotator, mù với output rule) → đúng thứ draft §7 đang thiếu. Nhắc: gold Samsung của họ bị sửa sau blind — dùng bản v3 của gold cần ghi nhận.

**Head-to-head cần:** (1) cùng tập claim (103 gold hoặc tập con A123 + claim mới); (2) cùng measurement (Severson 124/HUST/SNL, bản tải gốc có hash); (3) code Lecu bản đầy đủ (repo upstream — URL không có trong bản local, tôi chưa xác minh nó công khai) + Neo4j; (4) nhãn verdict mới độc lập; (5) mở rộng engine v3 cho claim cận, ngưỡng EOL theo claim, và bỏ giả định 80% cố định; (6) metric chung: verdict agreement + abstention rate/coverage, không dùng "accuracy 54/54". Ước lượng thực tế: đủ nội dung cho 1 mục "external comparison" nhưng cỡ mẫu rất nhỏ (≤~5 claim suy giảm A123 có thể chấm).

## 5. Ba phản biện mạnh nhất từ reviewer biết Lecu

1. **Không có đánh giá độc lập; benchmark circular.** Lecu có gold 103 claim từ datasheet thật, 2 annotator, held-out Samsung, và thử trên study ngoài; v3 chỉ có 48 claim sinh từ chính trajectory, nhãn là hàm của rule (slot-baseline 0,875; 52/54 chỉ là kết quả lịch sử, policy từng chỉnh sau khi thấy outcome). Không có IAA.
2. **Claim không thực tế/không biểu diễn được claim thật.** Claim suy giảm của nhà sản xuất là cận một phía kèm EOL 60% Cnom hoặc ">1000 cycles @5C" (Lecu gold). Engine của ta hai phía, hard-code EOL 80%, và nếu chạy trên claim A123 của Lecu sẽ trả `not_comparable` (4C vs 5C). Phát hiện "D1/D2 chỉ đổi EOL 2/6" và stage ablation 0/66 cho thấy trục mới của ta ít thay đổi kết luận.
3. **Đóng góp tăng dần so với Lecu và ranh giới yếu.** Lecu đã có claim↔measurement có điều kiện, abstention, provenance, đa dữ liệu; Fierro đã chiếm "evidence-carrying". Phần còn lại (stage, D1/D2, tier, SOC-window) là tinh chỉnh chưa được kiểm chứng ngoài, trên 8 cell Oxford; mapping ontology chưa có axiom; SoC reconstruction là âm tính. Cộng thêm: ta chưa đọc toàn văn Lecu nên bất kỳ tuyên bố "chưa có trong Lecu" đều chưa an toàn.

## 6. Không xác minh được

Toàn văn Lecu (cấu trúc section, thiết kế comparability/abstention, kappa A1–A2, baselines, limitations, future work, ontology reuse); code `src/` của Lecu; cách đếm 103 claim; URL repo upstream; nội dung đầy đủ Fierro ngoài abstract. Cần người có quyền truy cập MDPI (OA CC BY, 403 với bot) cung cấp PDF để hoàn thiện §1 và nâng verdict §3 từ [ABS/INF] lên [FT].
