# 01 — Phạm vi và thiết kế nghiên cứu

**Trạng thái:** Draft v0.1  
**Phụ thuộc:** `00_MASTER_PLAN.md`  
**Mục đích:** biến ý tưởng “kiểm chứng bằng chứng cho hồ sơ BESS” thành một thiết kế nghiên cứu có thể bảo vệ, triển khai và đánh giá.

---

## 1. Vấn đề và phát biểu nghiên cứu

### 1.1. Phát biểu vấn đề

Các hồ sơ kỹ thuật pin/BESS hiện đại có ba đặc điểm cùng lúc:

1. **Đa nguồn:** datasheet, test report, dataset, tài liệu vận hành, tính toán nội bộ.
2. **Đa cấp đối tượng:** cell, module, pack, stack, BESS.
3. **Đa ngữ cảnh:** nhiệt độ, C-rate, SOC window, phương pháp, thiết bị, hiệu chuẩn, thời điểm.

Khi các nguồn này được đưa vào một graph, việc kiểm tra “đủ trường” hoặc “đúng kiểu” không đủ để kết luận hồ sơ nhất quán. Cần kiểm tra thêm:

- phát biểu có đúng chủ thể và cấp đối tượng;
- giá trị có đúng loại bằng chứng;
- hai phát biểu có cùng ngữ cảnh so sánh;
- bằng chứng có đủ mạnh cho kết luận;
- kết luận có truy vết được.

### 1.2. Câu hỏi trung tâm

> Làm thế nào để kiểm tra tính nhất quán của một hồ sơ kỹ thuật BESS dựa trên **bằng chứng**, **điều kiện so sánh** và **cấp đối tượng**, với kết quả có thể giải thích và tái lập?

### 1.3. Phạm vi khái niệm

| Khái niệm | Định nghĩa làm việc | Không phải |
|---|---|---|
| Dossier | Tập claim + evidence + metadata về một đối tượng/cấu hình | Toàn bộ hồ sơ pháp lý hay passport đầy đủ |
| Claim | Một phát biểu tham số có chủ thể, đại lượng, giá trị, điều kiện, loại và nguồn | Một triple rời rạc |
| Evidence | Tài liệu, phép đo, chứng chỉ, derivation hoặc protocol có thể hỗ trợ/phản bác claim | “Có mặt trong graph” |
| Evidence adequacy | Mức đủ của evidence đối với loại claim và CQ | Chất lượng vật lý của phép đo |
| Comparability | Quan hệ cho phép hai claim được đối chiếu theo policy | Giống nhau tuyệt đối |
| Consistency | Không vi phạm rule đã kiểm trong phạm vi đã công bố | Chân lý vật lý |
| Finding | Một kết quả kiểm tra có rule, status, input, evidence, thiếu gì | Một điểm accuracy chung |

---

## 2. Mục tiêu nghiên cứu

### Mục tiêu chung

Xây dựng và đánh giá một **application profile + validator** để kiểm tra hồ sơ kỹ thuật BESS ở mức bằng chứng, điều kiện và cấp đối tượng, với kết quả có thể giải thích và tái lập.

### Mục tiêu cụ thể

1. **O1:** Đặc tả 5–6 câu hỏi năng lực (CQ) và ánh xạ chúng thành construct, rule, dữ liệu và output.
2. **O2:** Xây application profile tối thiểu trên BTO + BattINFO/domain-battery, có provenance và context.
3. **O3:** Định nghĩa hình thức bốn trạng thái và quan hệ comparability/evidence adequacy.
4. **O4:** Cài đặt validator tất định, sinh finding có trace.
5. **O5:** Xây benchmark 48–60 case với oracle độc lập và các nhóm lỗi.
6. **O6:** Đánh giá bằng baseline structural-only, các ablation và phân tích lỗi.
7. **O7:** Đóng gói tái lập và viết báo cáo có giới hạn rõ.

---

## 3. Câu hỏi năng lực

Các CQ dưới đây là **CQ mở rộng**, tách khỏi 11 CQ gốc của BTO. Không dùng kết quả BTO gốc để tính là đã đáp ứng CQ mở rộng.

### ECQ1 — Đối tượng và cấp

**Câu hỏi:** Phát biểu/thông số này thuộc đối tượng nào, ở cấp cell/module/pack/stack/BESS nào, và liên hệ với cấu hình BESS ra sao?

**Output tối thiểu:**

- subject ID;
- `entityLevel`;
- đường quan hệ tới cấu hình (nếu có);
- source cho quan hệ;
- trạng thái nếu chưa xác định.

**Rule liên quan:** R-ENTITY-01, R-ENTITY-02.

### ECQ2 — Loại phát biểu và provenance

**Câu hỏi:** Giá trị được công bố, đo hay suy diễn; từ nguồn, phương pháp, thiết bị và điều kiện nào?

**Output tối thiểu:**

- `assertionType` ∈ {`published`, `measured`, `derived`};
- evidence item và source locator;
- method/test ID nếu là measured;
- condition set;
- raw value/unit;
- missing fields.

**Rule liên quan:** R-PROV-01, R-PROV-02, R-EVID-01.

### ECQ3 — Khả năng so sánh

**Câu hỏi:** Hai phát biểu có đủ điều kiện để so sánh trực tiếp không?

**Output tối thiểu:**

- `comparable` / `not_comparable` / `insufficient_evidence`;
- các trục so sánh: subject level, quantity kind, parameter definition, unit dimension, temperature, C-rate, SOC, age/history, method;
- policy ID và lý do;
- phần thiếu nếu không kết luận được.

**Rule liên quan:** R-CMP-01, R-CMP-02, R-CMP-03.

### ECQ4 — Lỗi cấu trúc và ngữ nghĩa

**Câu hỏi:** Hồ sơ thiếu trường, sai kiểu, sai đơn vị, sai quantity kind hoặc sai quan hệ đối tượng nào?

**Output tối thiểu:**

- finding theo rule;
- focus node và path;
- giá trị/kiểu/đơn vị quan sát được;
- expected constraint;
- severity.

**Rule liên quan:** R-STRUCT-01..03, R-SEM-01..02.

### ECQ5 — Đủ bằng chứng và mâu thuẫn

**Câu hỏi:** Với bằng chứng hiện có, phát biểu có được hỗ trợ đủ không; nếu đủ và so sánh được, có mâu thuẫn với phát biểu khác trong cùng ngữ cảnh không?

**Output tối thiểu:**

- `insufficient_evidence` nếu thiếu requirement;
- `inconsistent` nếu conflict vượt tolerance;
- `consistent_with_checked_rules` nếu đủ và không conflict;
- danh sách evidence hỗ trợ/phản bác;
- rule và policy.

**Rule liên quan:** R-EVID-02, R-CONFLICT-01, R-ROLLUP-01.

### ECQ6 — Bổ sung để kiểm tra tiếp

**Câu hỏi:** Cần bổ sung trường, nguồn, điều kiện hoặc phép chuẩn hóa nào để kiểm tra tiếp?

**Output tối thiểu:**

- missing field/evidence;
- đề xuất chuẩn hóa **chỉ khi xác định**;
- raw → normalized trace;
- không tự điền giá trị.

**Rule liên quan:** R-EVID-03, R-NORM-01.

> ECQ6 có thể bị cắt nếu deadline căng; ECQ1–ECQ5 là lõi không cắt.

---

## 4. Ánh xạ CQ → construct → artifact → đánh giá

| CQ | Construct | Thành phần artifact | Cách đánh giá |
|---|---|---|---|
| ECQ1 | Entity scoping | subject/entityLevel/part-of relations; R-ENTITY | So khớp subject/cấp với oracle; lỗi cell↔pack |
| ECQ2 | Provenance & assertion type | evidence item, source locator, method, context | Độ đầy đủ provenance; phân loại published/measured |
| ECQ3 | Comparability | comparison policy, context signature | Status đúng; false inconsistency trên cặp khác điều kiện |
| ECQ4 | Structural/semantic validity | SHACL + semantic checks | Precision/recall theo rule |
| ECQ5 | Evidence sufficiency & conflict | evidence requirement matrix, conflict rule | False consistent trên hồ sơ thiếu; conflict đúng |
| ECQ6 | Actionability | missing evidence output, safe transforms | Độ đúng/đầy đủ của đề xuất |

---

## 5. Giả thuyết và biến

### 5.1. Biến độc lập

- **Mức ngữ nghĩa:** structural-only / +entity / +comparability / +evidence / full.
- **Có proof trace hay không** (trong expert evaluation).
- **Loại case:** valid, structural, entity, evidence, comparability, conflict.
- **Nguồn:** BYD, Oxford, BTO pilot, synthetic.

### 5.2. Biến phụ thuộc

- Finding-level precision/recall/F1 theo rule/nhóm.
- Status-level accuracy và macro-F1.
- Tỷ lệ false inconsistency trên case valid/không so sánh được.
- Tỷ lệ false consistent trên case thiếu bằng chứng.
- Tỷ lệ finding có trace đầy đủ.
- Thời gian chạy và khả năng tái lập.
- Điểm explanation (nếu có expert evaluation).

### 5.3. Biến kiểm soát

- Cùng bộ case, cùng phiên bản ontology, cùng oracle.
- Cùng ngưỡng tolerance cho các baseline (trừ khi ablation cố ý thay đổi).
- Cùng môi trường Python/Java nếu dùng reasoner.
- Cùng quy trình chia dev/test.

---

## 6. Thiết kế đánh giá

### 6.1. Baseline

| ID | Baseline | Thành phần | Mục đích |
|---|---|---|---|
| B0 | Structural-only | Required fields, datatype, unit syntax, basic relation | Đại diện kiểm tra “hồ sơ hợp lệ” thông thường |
| B1 | Entity-aware | B0 + entity level, subject relation, quantity kind | Đo giá trị của entity semantics |
| B2 | Comparability-aware | B1 + context signature + comparability policy | Đo giá trị của comparability |
| B3 | Full EAV | B2 + evidence adequacy + conflict + trace | Artifact đề xuất |

### 6.2. Ablation

- **A1 — bỏ comparability:** B3 không có R-CMP; đo false inconsistency.
- **A2 — bỏ evidence adequacy:** B3 không có R-EVID; đo false consistent.
- **A3 — bỏ trace:** chỉ giữ status/rule ID; dùng trong expert evaluation.
- **A4 — tolerance ±:** thay đổi ngưỡng trong khoảng hợp lý để kiểm tra độ nhạy, không chọn ngưỡng đẹp sau khi xem test.

### 6.3. Đánh giá của người

Mục tiêu tối thiểu:

- 2 người đánh giá (giảng viên + một người có kiến thức pin/KG, nếu có).
- 12–15 case, chọn đủ 4 trạng thái và 3 nhóm lỗi.
- Mù điều kiện baseline/full ở mức có thể.
- Rubric 1–5 cho: đúng vấn đề, đủ căn cứ, giải thích dễ hiểu, hành động tiếp theo.
- Báo cáo agreement; nếu chỉ 1 người, ghi rõ “single-rater feasibility review”, không gọi là inter-rater.

Nếu không có người thứ hai, **không** biến phần này thành tuyên bố valid hóa bên ngoài.

---

## 7. Mẫu và chiến lược chọn case

### 7.1. Quy mô

| Mức | Số case | Khi nào dùng |
|---|---:|---|
| Tối thiểu | 40 | Deadline hoặc dữ liệu hạn chế |
| Mục tiêu | 48 | Cân bằng nhóm lỗi |
| Mong muốn | 60 | Đủ 6 nhóm × 8 case + 12 valid |

### 7.2. Phân tầng

| Nhóm | Mục tiêu 60 | Mô tả | Ví dụ |
|---|---:|---|---|
| V — Valid | 12 | Đủ dữ liệu, không vi phạm rule | Datasheet pack có đủ điều kiện; test record cell có provenance |
| S — Structural | 8 | Thiếu trường, sai kiểu, sai đơn vị cú pháp | Capacity thiếu unit; value là string; relation sai domain |
| E — Entity | 8 | Sai cấp/chủ thể | Cell value gắn cho pack; module value gắn cho BESS |
| P — Provenance/evidence | 10 | Nguồn/loại bằng chứng không đủ | Datasheet được gắn `measured`; thiếu source; calibration không có |
| C — Comparability | 10 | Khác điều kiện nhưng bị đem so sánh | 15 °C vs 25 °C; 0.2C vs 1C; SOC window khác |
| X — Conflict | 8 | Cùng context, khác giá trị quá tolerance | Hai measured records cùng cell/điều kiện |
| M — Mixed | 4 | Nhiều lỗi đồng thời | Vừa thiếu nguồn vừa sai cấp |

Tổng: 12 + 8 + 8 + 10 + 10 + 8 + 4 = 60.

### 7.3. Nguồn case

- **Real:** 8–12 case từ BYD HVS 5.1, Oxford record, BTO pilot; mỗi case có source/hash/locator.
- **Reconstructed:** 8–12 case dựa trên thông số công khai nhưng được tổ chức lại thành dossier; ghi rõ “reconstructed”.
- **Synthetic:** 30–40 case sinh có kiểm soát từ template; chỉ kiểm tra logic, không đại diện vật lý.
- **Không** dùng synthetic để tuyên bố độ chính xác ngoài thế giới thực.

### 7.4. Chia dev/test

- Dev: 20–24 case, dùng để phát triển rule/validator.
- Test: 36–40 case, không chỉnh rule sau khi xem kết quả.
- Chia theo `family_id` (nguồn gốc/tình huống), không chia theo paraphrase.
- Test đóng băng **05/12/2026**.
- Mọi thay đổi sau freeze phải tạo version mới và báo cáo riêng.

---

## 8. Quy trình oracle

1. Người viết tạo `expected_findings.json` từ rubric và nguồn, **không chạy validator**.
2. Một reviewer độc lập kiểm 100% rule definitions và ít nhất 30% case, trong đó 100% case real/reconstructed.
3. Bất đồng được ghi vào `adjudication.md`; không sửa oracle âm thầm.
4. Nếu 2 người gán nhãn độc lập trên cùng subset, tính agreement; không chọn subset theo kết quả.
5. Oracle tách khỏi input; validator không được đọc file oracle.
6. Trước freeze, kiểm tra không có case nào có expected sinh trực tiếp từ output.

---

## 9. Phân tích thống kê

- Metric chính: finding-level macro-F1 và status-level macro-F1.
- So sánh B3 với B0/B1/B2 bằng **paired bootstrap** trên case (10.000 lần), báo cáo 95% CI.
- Với status đúng/sai theo case, dùng McNemar nếu phù hợp.
- Không dùng p-value đơn lẻ; báo effect size và CI.
- Phân tích theo nhóm lỗi, không chỉ aggregate.
- Sensitivity analysis cho tolerance và cách gom finding.
- Báo cáo tất cả kết quả, kể cả không cải thiện.
- Không thay đổi metric chính sau khi xem test.

---

## 10. Đe dọa validity

| Loại | Đe dọa | Cách xử lý |
|---|---|---|
| Construct | Rule/CQ không đại diện cho kiểm tra hồ sơ thực tế | Advisor review; mapping CQ→rule; ca thật |
| Internal | Case sinh từ template làm lộ rule | Tách generator/oracle; negative case độc lập; audit leakage |
| External | Chỉ một nhà sản xuất, một cell dataset | Ghi rõ; thêm nguồn pack thứ hai nếu khả thi; không claim tổng quát |
| Conclusion | 40–60 case không đủ cho kết luận mạnh | CI, effect size, báo cáo giới hạn; không suy rộng |
| Reliability | Một người gán nhãn | Reviewer 30%, agreement; ghi rõ single-rater |
| Ecological | Dossier không phải quy trình thực | Coi là proof-of-concept, không phải triển khai công nghiệp |
| Ontology | Version drift | Lock manifest, compatibility test |
| Measurement | BYD datasheet không phải đo | Tách `published`/`measured`; không gọi là kiểm định |

---

## 11. Đạo đức, dữ liệu và licence

- Không dùng dữ liệu nội bộ hoặc dữ liệu chưa được phép.
- BYD datasheet: chỉ dùng thông tin công bố, không tái phân phối toàn bộ PDF nếu licence không cho phép; benchmark công khai chỉ chứa metadata/claim và locator.
- Oxford: tuân thủ ODbL 1.0 / DbCL 1.0; giữ attribution và DOI.
- BTO: CC BY 4.0 theo upstream; giữ attribution.
- Case synthetic: ghi rõ synthetic, không gắn tên nhà sản xuất nếu không có nguồn.
- Nếu có người đánh giá bên ngoài: thông báo mục đích, lấy consent, ẩn thông tin cá nhân, không thu thập dữ liệu nhạy cảm.
- Không dùng API key hoặc dữ liệu credentials trong repository.

---

## 12. Sản phẩm của thiết kế nghiên cứu

1. `research_protocol.md` — bản sạch của tài liệu này sau review.
2. `cq_register.csv` — ID, câu hỏi, output, rule, case liên quan, trạng thái.
3. `hypotheses.md` — giả thuyết, metric, ngưỡng sau pilot.
4. `case_protocol.md` — định nghĩa case, phân tầng, split, oracle.
5. `analysis_plan.md` — metric, test, bảng kết quả dự kiến.
6. `deviation_log.md` — mọi thay đổi so với protocol.

---

## 13. Câu hỏi cần reviewer trả lời

1. RQ2 và RQ3 có thể trả lời bằng artifact này không, hay đang hỏi quá nhiều?
2. Bốn trạng thái có phân biệt được bằng oracle không, hay dễ chồng lấn?
3. Việc dùng 60 case synthetic có làm mất giá trị thực nghiệm không?
4. Có nên thêm nguồn pack thứ hai trước khi khóa test?
5. Có nên bỏ ECQ6 và expert evaluation để giảm scope?
6. Cách đo “evidence sufficiency” có nguy cơ circular với rule không?
7. Metric nào là primary, metric nào chỉ exploratory?
