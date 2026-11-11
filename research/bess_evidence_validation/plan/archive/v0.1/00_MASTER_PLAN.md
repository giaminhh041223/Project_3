# 00 — Master Plan v0.1

**Tên làm việc:** Kiểm chứng bằng chứng cho hồ sơ kỹ thuật BESS — application profile BTO–BattINFO và benchmark  
**Tên tiếng Anh làm việc:** *Evidence-Aware Validation of Battery Energy Storage Technical Dossiers: A BTO–BattINFO Application Profile and Benchmark*  
**Mã:** `BEV-BESS`  
**Phiên bản:** 0.1 — draft trước phản biện độc lập  
**Ngày:** 28/10/2026  
**Mốc bàn giao Project 3:** 31/12/2026  
**Giả định nỗ lực:** 10–15 giờ/tuần, một nghiên cứu sinh, có giảng viên hướng dẫn và một người phản biện kỹ thuật không trực tiếp viết code.

---

## 1. Tóm tắt điều hành

Hồ sơ kỹ thuật pin và BESS thường chứa các con số đến từ nhiều nguồn khác nhau: datasheet nhà sản xuất, báo cáo thử nghiệm, dataset cell, tài liệu vận hành và tính toán nội bộ. Việc đưa các con số này vào cùng một knowledge graph không làm chúng trở nên nhất quán. Một giá trị có thể:

- thuộc cell nhưng bị dùng như thể là của pack;
- là công bố của nhà sản xuất nhưng bị đọc như kết quả đo;
- được đo ở nhiệt độ, C-rate hoặc SOC khác với giá trị đối chứng;
- thiếu nguồn, thiếu phương pháp hoặc thiếu điều kiện áp dụng;
- khác nhau một cách hợp lệ vì bản chất phép đo, không phải vì dữ liệu sai.

Đề tài xây dựng một **application profile bằng chứng** trên nền BTO và BattINFO/domain-battery, kèm một **validator tất định** và một **benchmark có oracle độc lập**. Đầu ra không phải một ontology BESS vạn năng, mà là một phương pháp kiểm tra có thể trả lời:

> Phát biểu kỹ thuật này có đúng đối tượng, đúng đại lượng, đủ điều kiện so sánh và đủ bằng chứng để đưa ra kết luận đã nêu không?

Kết quả kiểm tra có bốn trạng thái: `consistent_with_checked_rules`, `inconsistent`, `insufficient_evidence`, `not_comparable`. Mỗi kết quả phải chỉ ra rule, dữ liệu đầu vào, bằng chứng, điều kiện và phần còn thiếu.

### Đóng góp dự kiến

1. **Mô hình bằng chứng theo miền pin/BESS:** phân biệt loại phát biểu, cấp đối tượng, điều kiện thử, nguồn và mức đủ bằng chứng.
2. **Ngữ nghĩa so sánh có điều kiện:** định nghĩa khi nào hai phát biểu được so sánh, khi nào phải trả `not_comparable`.
3. **Bộ quy tắc có phiên bản và finding có thể giải thích:** structural, semantic, evidence, comparability, conflict.
4. **Benchmark BESS dossier validation:** case thật/tái dựng/synthetic có nhãn, oracle tách biệt, negative case và ca thiếu bằng chứng.
5. **Đánh giá thực nghiệm có đối chứng:** structural-only SHACL so với full evidence-aware; ablation context/evidence; phân tích lỗi và tái lập.

### Không phải đóng góp

- Không đề xuất một thuật toán SHACL mới.
- Không xây engine suy diễn OWL mới.
- Không tuyên bố “first evidence-aware validation” hay “first battery KG”.
- Không chứng nhận pin an toàn, đạt hiệu năng hoặc đủ điều kiện vận hành.
- Không dự đoán SoH/RUL, không điều khiển EMS/MPC, không xây digital twin.

---

## 2. Vấn đề nghiên cứu

### 2.1. Vấn đề thực tiễn

Một hồ sơ kỹ thuật BESS có thể “đúng cú pháp” nhưng vẫn không đáng tin:

- trường bắt buộc có mặt nhưng giá trị không có nguồn;
- đơn vị đúng định dạng nhưng sai chiều;
- thông số cell được gắn vào pack;
- hai giá trị bị coi là mâu thuẫn dù đo ở điều kiện khác nhau;
- một kết luận được đưa ra từ bằng chứng không đủ mạnh;
- báo cáo chỉ nói “pass/fail” mà không nói đã kiểm tra gì, bỏ sót gì.

Các ontology pin hiện có chủ yếu giải quyết **biểu diễn và tương tác ngữ nghĩa**. Chúng chưa cung cấp đầy đủ một giao diện kiểm chứng hồ sơ có tính đến loại bằng chứng, cấp đối tượng và điều kiện so sánh.

### 2.2. Khoảng trống học thuật cần kiểm chứng

Khảo sát sơ bộ cho thấy ba nhóm công trình gần nhau nhưng không trùng mục tiêu:

| Nhóm | Ví dụ | Đã làm | Khoảng trống với đề tài |
|---|---|---|---|
| Ontology pin/BTO | Del Nostro et al. 2025; BattINFO/domain-battery; BPO 2026 | Mô hình phương pháp thử, đối tượng, đại lượng, sản xuất, traceability | Chưa có validator hồ sơ dựa trên evidence adequacy + comparability + benchmark |
| Validation tổng quát cho KG | Fierro 2026, evidence-carrying validation; SHACL + inference | Cung cấp satisfaction trace/failure witness cho SHACL | Không mô hình hóa loại bằng chứng, cấp đối tượng pin, điều kiện thử hay `not_comparable` |
| Battery passport/data space | CIRPASS-2, BatteryPass, BPO, Battery Data Commons | Định danh, traceability, metadata registry, lifecycle | Chưa kiểm tra tính nhất quán giữa claim kỹ thuật và bằng chứng thử ở cấp dossier |

**Kết luận gap có điều kiện:** cần một lớp ngữ nghĩa miền nằm giữa ontology pin và validator tổng quát, biến “có triple” thành “có bằng chứng đủ và có thể so sánh”. Đây là giả thuyết làm việc; novelty cuối cùng phải được xác nhận bằng systematic search và phản biện.

### 2.3. Định vị novelty

Đề tài **không** cố gắng phát minh lại proof trace. Nếu dùng SHACL, có thể tái sử dụng ý tưởng evidence-carrying validation của Fierro (2026) hoặc tự sinh trace ở mức ứng dụng. Đóng góp nằm ở:

1. **miền hóa** khái niệm bằng chứng và so sánh cho dữ liệu thử pin;
2. **bốn trạng thái** phản ánh cả thiếu bằng chứng và không so sánh được;
3. **policy** xác định bằng chứng nào đủ cho loại phát biểu nào;
4. **benchmark** có ca `insufficient_evidence` và `not_comparable`, không chỉ đúng/sai;
5. **đánh giá thực nghiệm** xem ngữ nghĩa miền có giảm lỗi so với structural-only hay không.

Nếu kết quả cho thấy full validator không tốt hơn structural-only, báo cáo trung thực và chuyển đóng góp sang phân tích điều kiện/giới hạn của semantic validation.

---

## 3. Câu hỏi nghiên cứu và giả thuyết

### RQ1 — Biểu diễn

Làm thế nào biểu diễn một hồ sơ kỹ thuật BESS và bằng chứng thử nghiệm bằng cách tái sử dụng BTO + BattINFO/domain-battery, sao cho giữ được:

- cấp đối tượng (cell/module/pack/BESS);
- loại phát biểu (`published`, `measured`, `derived`);
- đại lượng, đơn vị và điều kiện;
- nguồn, locator và phương pháp;
- quan hệ hỗ trợ/phản bác giữa bằng chứng và claim?

**Đầu ra:** application profile, mapping table, ontology fragment, ví dụ dossier.

### RQ2 — So sánh

Ngữ nghĩa comparability có điều kiện có giúp phân biệt:

- mâu thuẫn thật;
- khác biệt hợp lệ do điều kiện;
- thiếu điều kiện để so sánh;
- thiếu bằng chứng để kết luận

tốt hơn kiểm tra cấu trúc hoặc so sánh số học đơn thuần không?

**Đầu ra:** định nghĩa `Comparable`, `Conflict`, `Insufficient`, policy ngưỡng/dung sai và kết quả đánh giá.

### RQ3 — Bằng chứng

Evidence adequacy policy theo loại phát biểu có giảm kết luận `consistent` khi bằng chứng chưa đủ không, và có làm tăng tỷ lệ `insufficient_evidence` đúng không?

**Đầu ra:** evidence requirement matrix, rule R-EVID, kết quả theo nhóm case.

### RQ4 — Giải thích và tái lập

Finding có proof trace ở mức miền (rule + input + evidence + missing evidence) có giúp người đánh giá xác định đúng lỗi và hành động cần làm tốt hơn finding chỉ có trạng thái không?

**Đầu ra:** rubric đánh giá explanation, thử nghiệm với 2–3 người đánh giá độc lập ở mức khả dụng, phân tích lỗi và giới hạn.

### Giả thuyết

- **H1:** Full evidence-aware validation phát hiện nhiều lỗi entity-level/context/evidence hơn structural-only, trong khi không tăng quá mức false inconsistency trên ca hợp lệ.
- **H2:** Comparability rules làm giảm đáng kể việc gán `inconsistent` cho các cặp khác điều kiện so với baseline không có comparability.
- **H3:** Evidence adequacy rules làm giảm kết luận `consistent` trên hồ sơ thiếu bằng chứng so với baseline chỉ kiểm tra trường bắt buộc.
- **H4:** Proof trace ở mức miền cải thiện độ đúng và độ đầy đủ của giải thích so với output chỉ có status/rule ID.

Các ngưỡng định lượng cho H1–H4 **không đặt trước khi có pilot**. Sau pilot 20 case, ngưỡng và metric chính được đóng băng trước khi mở test set.

---

## 4. Phương pháp nghiên cứu

### 4.1. Khung phương pháp

Áp dụng **Design Science Research** kết hợp benchmark thực nghiệm:

1. **Rigor cycle:** khảo sát ontology pin, validation KG, measurement semantics, battery passport.
2. **Design cycle:** xây application profile, rule catalog, validator, finding model.
3. **Relevance cycle:** kiểm tra trên hồ sơ BYD + Oxford + ca lỗi có kiểm soát.
4. **Evaluation:** so sánh baseline, ablation, phân tích lỗi, đánh giá giải thích, tái lập.

### 4.2. Đơn vị phân tích

Một **case** là một dossier hoặc một cặp claim–evidence được đóng gói độc lập, gồm:

```text
case/
├── input/
│   ├── manifest.yaml
│   ├── claims.yaml
│   ├── evidence.yaml
│   └── sources/            # metadata/locator, không nhất thiết chứa PDF gốc
├── oracle/
│   ├── expected_findings.json
│   └── rationale.md
└── metadata.yaml            # real/reconstructed/synthetic; family; split
```

Case không phải một dòng SPARQL. Một case có thể sinh nhiều finding; metric được tính ở cả finding-level và case-level.

### 4.3. Kiến trúc tổng thể

```text
Nguồn có kiểm soát
   │
   ├─ datasheet / test report / dataset metadata
   ▼
Chuẩn hóa có provenance
   │
   ├─ raw value + unit + locator + hash
   ▼
Application profile (BTO + BattINFO + evidence layer)
   │
   ├─ RDF graph + SHACL shapes
   ▼
Validator
   ├─ structural checks
   ├─ semantic/entity checks
   ├─ evidence adequacy
   ├─ comparability
   ├─ conflict detection
   └─ finding + trace
   ▼
Báo cáo JSON/Markdown + benchmark harness
```

### 4.4. Nguyên tắc validation

- **Open-world ontology, closed-world profile:** OWL dùng để định nghĩa ngữ nghĩa; SHACL/rule dùng để kiểm tra hồ sơ theo profile.
- **Không dùng reasoner consistency thay cho dossier consistency.**
- **Không tự động sửa dữ liệu:** chuẩn hóa chỉ khi có transform xác định; raw value luôn được giữ.
- **Không chọn nguồn đúng:** khi hai nguồn mâu thuẫn trong cùng context, báo conflict và yêu cầu adjudication.
- **Không coi thiếu record là bằng chứng phủ định:** missing evidence là `insufficient_evidence`, không phải `inconsistent`.

---

## 5. Phạm vi

### 5.1. Trong phạm vi

- Một cấu hình pack tham chiếu: BYD Battery-Box Premium HVS 5.1 (datasheet V1.0).
- Một nguồn thử cell: Oxford Battery Degradation Dataset 1, record metadata đã kiểm hash.
- Một pilot BTO separator hiện có, dùng làm baseline tái lập và ví dụ method/evidence.
- CQ mở rộng: tối đa 6, ưu tiên 5 CQ lõi.
- Rule: 8 rule lõi + 2 rule mở rộng có điều kiện.
- Case: mục tiêu 48–60, tối thiểu 40 nếu dữ liệu/thời gian hạn chế.
- Artifact: CLI Python, RDF/TTL, SHACL, JSON finding, báo cáo Markdown.
- Đánh giá: structural-only baseline, full validator, ablation comparability và evidence adequacy.

### 5.2. Ngoài phạm vi

- Đo pack/BESS thực tế hoặc log BMS.
- Suy diễn hiệu năng pack từ cell.
- Mô phỏng điện hóa, nhiệt, aging.
- SoH/RUL, phát hiện bất thường, predictive maintenance.
- EMS/MPC/MILP, digital twin, điều khiển thời gian thực.
- Chứng nhận an toàn, tuân thủ pháp lý hoặc CE/UL.
- Xây dựng toàn bộ battery passport.
- Fine-tuning LLM; nếu có LLM chỉ là lớp diễn giải có kiểm soát và nằm ngoài đóng góp lõi.
- Hợp nhất toàn bộ EMMO/BattINFO/BPO/CIRPASS-2 vào một ontology.

### 5.3. Tuyên bố kết quả được phép

Được phép:

> “Trong phạm vi 8–10 rule đã công bố và bộ case đã kiểm, validator phát hiện các vi phạm X, phân biệt được Y trường hợp không so sánh được và Z trường hợp thiếu bằng chứng.”

Không được phép:

> “Hệ thống chứng minh hồ sơ BESS đúng/sai” hoặc “hệ thống đánh giá chất lượng pin”.

---

## 6. Sản phẩm bàn giao

| ID | Sản phẩm | Định dạng | Tiêu chí hoàn thành |
|---|---|---|---|
| D1 | Research protocol + CQ/rule register | Markdown/CSV | Có RQ, giả thuyết, CQ, rule, metric, freeze date |
| D2 | Application profile + evidence model | TTL/Markdown | IRI, version, mapping, ví dụ, SHACL shapes |
| D3 | Validator + CLI | Python package | Chạy offline, exit code, JSON finding, tests |
| D4 | Benchmark | Case bundles + oracle | 48–60 case, manifest, split, license note |
| D5 | Experiment results | JSON/CSV/Markdown | Baseline, full, ablation, error analysis |
| D6 | Reproducibility package | ZIP + README | Clean-run script, hashes, versions |
| D7 | Báo cáo cuối kỳ | DOCX/PDF/Markdown | Phù hợp mốc 31/12/2026 |
| D8 | Bản thảo bài báo (sau kỳ) | Markdown/LaTeX | Không bắt buộc hoàn tất trước 31/12 |

---

## 7. Tiến độ tổng quát

| Mốc | Ngày | Kết quả phải có | Gate |
|---|---|---|---|
| G0 — Plan review | 31/10/2026 | Plan v1.0 sau 4 review | Không còn mâu thuẫn phạm vi |
| G1 — Profile & rules | 07/11/2026 | 5–6 CQ, 10 rule, evidence matrix | Advisor/technical review |
| G2 — Validator alpha | 21/11/2026 | Chạy 20 pilot case, sinh finding | Không còn lỗi chặn |
| G3 — Benchmark freeze | 05/12/2026 | Test set 40–60 case, oracle khóa | Không sửa test sau ngày này |
| G4 — Experiment freeze | 12/12/2026 | Kết quả baseline/full/ablation | Đủ để phân tích |
| G5 — Analysis | 19/12/2026 | Bảng metric, error analysis, limits | Số liệu đã kiểm |
| G6 — Report candidate | 26/12/2026 | Báo cáo + gói tái chạy | Clean-run thành công |
| G7 — Final | 31/12/2026 | Gói nộp hoàn chỉnh | Checklist ký/kiểm |

Chi tiết task, dependency và acceptance criteria nằm ở `04_WBS_EXECUTION.md`.

---

## 8. Tiêu chí go / no-go

### Go nếu

- Có ít nhất 40 case hợp lệ về mặt protocol và oracle.
- Full validator chạy end-to-end trên ít nhất 3 nguồn/họ case khác nhau.
- Có ít nhất 8 rule được kiểm bởi case dương, âm, thiếu và biên.
- Kết quả tái lập trên clean environment.
- Mọi tuyên bố trong báo cáo ánh xạ được tới artefact.

### Descope nếu

- Không có đủ dữ liệu pack/BESS → giữ claim ở mức dossier/published + cell evidence, bỏ suy diễn cấp hệ.
- Full validator không vượt structural baseline → chuyển đóng góp sang phân tích điều kiện và giới hạn, không tăng case để “đẹp số”.
- Proof trace quá tốn công → giữ trace tối thiểu (rule/input/evidence/missing) và báo cáo giới hạn, không xây engine mới.
- Reviewer/advisor không có đủ thời gian → giảm expert evaluation, ghi rõ giới hạn; không gọi là inter-rater study.

### No-go nếu

- Không thể xác minh nguồn/licence của dữ liệu.
- Oracle bị sinh trực tiếp từ validator mà không có kiểm tra độc lập.
- Kết quả phụ thuộc vào việc sửa dữ liệu thủ công không có log.
- Không có khả năng tái chạy tối thiểu.

---

## 9. Rủi ro cấp cao

| Rủi ro | Tác động | Giảm thiểu |
|---|---|---|
| Overlap với evidence-carrying validation | Mất novelty | Định vị ở domain semantics + comparability + benchmark; trích dẫn và so sánh trực tiếp |
| Thiếu đo pack/BESS | Overclaim | Tách `published`/`measured`; chỉ kết luận mức dossier |
| Ontology drift | Không tái lập | Lock commit, manifest, compatibility test |
| Benchmark nhỏ/thiên lệch | Kết quả yếu | Stratify, oracle độc lập, báo cáo CI, không chỉ accuracy |
| Rule tùy tiện | Giảm validity | Mỗi rule có nguồn/định nghĩa, review, ca biên |
| LLM gây nhiễu | Không kiểm soát | LLM ngoài core; nếu dùng phải có source span và human check |
| Scope creep | Trễ | Gate freeze; chỉ một nhánh mở rộng sau core |

Chi tiết ở `05_GOVERNANCE_RISK_REPRODUCIBILITY.md`.

---

## 10. Quan hệ với deadline 31/12/2026

Kế hoạch này **không** thay thế các nghĩa vụ báo cáo hiện có. Nó là kế hoạch thực thi cho nhánh nghiên cứu, với:

- **MVP bắt buộc:** D1–D7, 40–60 case, 8 rule lõi, full validator + structural baseline, báo cáo.
- **Phần có điều kiện:** rule mở rộng, expert evaluation, LLM assist, pack/BESS expansion.
- **Sau 31/12/2026:** mở rộng benchmark, thử application profile trên battery passport, chuẩn bị bản thảo Q1.

Nếu tiến độ chậm, cắt theo thứ tự:

1. bỏ LLM assist;
2. giảm expert evaluation;
3. giảm case xuống 40;
4. giảm rule mở rộng;
5. giữ nguyên: evidence model, 8 rule lõi, benchmark tối thiểu, báo cáo giới hạn.

---

## 11. Tài liệu tham chiếu nền

Các tài liệu dưới đây là điểm khởi đầu; `literature/` sẽ lưu ma trận đầy đủ, DOI, phiên bản và ghi chú kiểm chứng.

1. Del Nostro, P. et al. (2025). *Battery testing ontology: An EMMO-based semantic framework for representing knowledge in battery testing and battery quality control.* Computers in Industry 164, 104203. https://doi.org/10.1016/j.compind.2024.104203
2. Clark, S. et al. (2022). *Toward a Unified Description of Battery Data.* Advanced Energy Materials 12(17), 2102702. https://doi.org/10.1002/aenm.202102702
3. Fierro, G. (2026). *Evidence-Carrying Validation for Knowledge Graphs.* arXiv:2608.15948. https://arxiv.org/abs/2608.15948
4. Soufi, C. et al. (2026). *BPO — A battery production ontology for traceable, transparent, and sustainable electric vehicle batteries.* Journal of Web Semantics. https://doi.org/10.1016/j.websem.2026.100877
5. Hassini, M. et al. (2026). *The Battery Data Commons registry.* Joule. https://doi.org/10.1016/j.joule.2026.102712
6. W3C. *Shapes Constraint Language (SHACL).* https://www.w3.org/TR/shacl/
7. W3C. *PROV-O: The PROV Ontology.* https://www.w3.org/TR/prov-o/
8. QUDT. *Quantities, Units, Dimensions and Data Types Ontologies.* https://qudt.org/
9. Battery 2030+ (2025). *Deliverable 3.1 — Interim report reviewing ontologies and guidelines for their use.* https://battery2030.eu/wp-content/uploads/2026/09/WP3-D3.1-Interim-report-for-ontolgies-and-guidelines-for-their-use.pdf
10. CIRPASS-2 / DPP Vocabulary Hub. *Battery ontology specifications.* https://dpp.vocabulary-hub.eu/specifications

> Ghi chú: các phiên bản cụ thể của BattINFO/domain-battery/CIRPASS-2 phải được khóa trong manifest. Không dùng nhãn “latest” trong code hoặc báo cáo.

---

## 12. Việc cần review ngay

1. Định vị novelty so với Fierro (2026) và BPO (2026) có đủ mạnh không?
2. Bốn trạng thái có thực sự phân biệt được về mặt hình thức, hay chỉ là nhãn báo cáo?
3. Evidence adequacy policy có nguy cơ trở thành “rule tùy tiện” không?
4. Benchmark 48–60 case có đủ để kết luận điều gì, và không kết luận điều gì?
5. Có nên bỏ hoàn toàn LLM khỏi kế hoạch 31/12 để giảm rủi ro?
6. Dữ liệu BYD/Oxford có đủ cho một đóng góp cấp BESS, hay chỉ đủ cho “dossier consistency”?
7. Có cần thêm một nguồn pack/BESS công khai thứ hai để tránh kết quả phụ thuộc một nhà sản xuất?
