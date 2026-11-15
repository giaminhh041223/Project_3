# Ontology tích hợp bằng chứng thử nghiệm để kiểm tra tính nhất quán hồ sơ kỹ thuật BESS

**Báo cáo cuối kỳ Project 3 — bản thảo**
**Ngày bản thảo:** 13/11/2026 (hạn bản thảo theo kế hoạch: 22/12/2026)
**Trạng thái:** bản thảo do Claude (AI) viết từ các file trong repo; **AI-assisted; no human review**. Chưa có giảng viên hay người thứ hai đọc. Định dạng nộp: docx (owner chọn 13/11/2026), dựng từ file Markdown này bằng `python report/build_docx.py`.

> Quy ước của bản thảo: mỗi con số đều có file kết quả hoặc lệnh tái lập ghi ngay bên cạnh hoặc ở mục 9. Mọi đường dẫn tính từ `research/bess_evidence_validation/` trừ khi ghi khác.

---

## Tóm tắt

Đề tài xây một bộ kiểm tra ngoại tuyến cho **hồ sơ claim kỹ thuật pin có cấu trúc**: mỗi phát biểu thông số (dung lượng, điện áp, năng lượng…) được kiểm xem có đúng đối tượng/cấp, đúng đại lượng và định nghĩa, đủ điều kiện để so sánh, đủ bằng chứng cho mục đích sử dụng, và có mâu thuẫn thật hay không. Kết quả là các finding có mã quy tắc, lý do và locator bằng chứng, với bốn trạng thái `consistent_with_checked_rules`, `inconsistent`, `insufficient_evidence`, `not_comparable`.

Ba phần việc chính:

1. **Tái lập BTO (Battery Testing Ontology)** ở mức đối chiếu chức năng: ba truy vấn minh họa Hình 9/10/11 khớp 3/3, 7/8, 6/6 dòng kỳ vọng ở chế độ suy luận chính; các sai khác được truy nguyên và giữ nguyên, không sửa dữ liệu để ép khớp.
2. **Engine 6 quy tắc (R01–R06)** trên một profile bằng chứng tối thiểu, kèm phần mở rộng v2 (subset BTO/BattINFO-BDO được pin, mapping, SHACL).
3. **Bộ đánh giá A3**: 42 bundle mới (10 từ nguồn thật, 32 đột biến có kiểm soát), nhãn viết theo rubric commit trước, freeze trước khi chạy engine. Trên tập test (22 bundle, 42 finding kỳ vọng), cấu hình đầy đủ B3 khớp 42/42; chỉ kiểm cấu trúc (B0′) đạt F1 0,133; thêm đối tượng/đơn vị (B1) 0,353; thêm khả năng so sánh (B2) 0,800.

**Không được đọc kết quả B3 = 42/42 là bằng chứng engine đúng ngoài thực tế**: người gán nhãn duy nhất là AI đã đọc code engine, chưa có người chấm thứ hai, và ca đột biến bám sát ngữ nghĩa quy tắc. Phần có giá trị hơn là thứ hạng giữa các mức kiểm tra, hai lỗi engine thật mà bộ ca tìm ra (đã sửa ở rules 1.1.0), và các giới hạn được lộ rõ: mọi so sánh giữa số công bố và số đo thật đều ra `not_comparable`, và các claim tuổi thọ/retention — loại claim quan trọng nhất của datasheet — chưa mã hoá được.

---

## 1. Bài toán và câu hỏi nghiên cứu

Hồ sơ kỹ thuật BESS gộp phát biểu từ nhiều nguồn (datasheet nhà sản xuất, báo cáo thử nghiệm, giá trị dẫn xuất) ở nhiều cấp (cell, module, pack, stack) và nhiều điều kiện (nhiệt độ, C-rate, cửa sổ SoC). Kiểm tra cấu trúc (đủ trường, đúng kiểu) không phát hiện được các lỗi hay gặp hơn: gán số cấp cell cho pack, so hai giá trị đo ở điều kiện khác nhau rồi kết luận mâu thuẫn, hay dùng datasheet làm "bằng chứng đo".

Câu hỏi nghiên cứu (phạm vi 07/10, `ke_hoach/SCOPE_VA_PLAN_PROJECT3_2026-10-07.md` §2):

- **RQ1** Tái lập được những truy vấn nào của BTO, và sai khác nào do dữ liệu, phiên bản, truy vấn hoặc suy luận?
- **RQ2** Mô hình liên kết có trả lời được các câu hỏi năng lực (CQ) về đối tượng, thông số, phép thử và nguồn không?
- **RQ3** Kiểm tra đối tượng/ngữ cảnh có giảm kết luận sai về bất nhất so với chỉ kiểm tra cấu trúc không?

**Phạm vi chốt (12/11/2026, chờ giảng viên xác nhận):** sản phẩm môn học là engine v1 cộng phần v2 đã xong; bằng chứng đo ở cấp cell (Oxford, Severson, ISU-ILCC) và hồ sơ pack BYD HVS chỉ ở mức thông số công bố. Không có phép đo pack/BESS, không suy diễn cell → module/pack/BESS. Lớp LLM là phần có điều kiện, mặc định không làm.

---

## 2. Tái lập BTO (E0, trả lời RQ1)

Nguồn: `research/bto_reproduction/README.md`, `GHI_CHEP_GIAI_DOAN.md` (T01–T16, chốt ở T13 ngày 24/10/2026), `GAPS.md` (G1–G9).

### 2.1 Thiết lập

- Upstream BTO tại commit `c4bcc825…` (không sửa); đầu vào chính là file schema-and-individuals (ký hiệu B, 752 triple asserted), SHA-256 `95c0c038…`.
- Không có Stardog SL (cần licence). Thay bằng ba chế độ có tên riêng: owlrl RDFS (baseline cũ), **RDFS strict literals** (chế độ chính), OWL RL (kiểm tra chéo). Đây là đối chiếu chức năng, không tương đương SL.
- Kỳ vọng chép độc lập từ ảnh Hình 9–11 vào `research/bto_reproduction/paper_expected.json` (17 dòng / 65 ô) trước khi so.

### 2.2 Kết quả

| Cấu hình | Hình 9 | Hình 10 | Hình 11 |
|---|---|---|---|
| B, RDFS strict (chính) | 3 dòng; 3/3 | 9 dòng; 7/8 | 6 dòng; 6/6 |
| B, owlrl RDFS | 3/3 | 7/8 | 7 dòng; 6/6 + 1 thừa |
| B + tập imports (33.666 triple), OWL RL | 3/3 | 11 dòng; 7/8 | 6/6 |

Nguồn: `GHI_CHEP_GIAI_DOAN.md` T13 §3, `GAPS.md` G3–G5, `research/bto_reproduction/results/t09_snapshot_scan.csv`, `results/t10_closure_run.log`. "Khớp" ở đây so theo chuỗi hiển thị (giữ language tag, ô có `...` khớp theo tiền tố), **không phải** khớp từng RDF term.

### 2.3 Sai khác và nguyên nhân (đã truy nguyên, không sửa để ép khớp)

- **Hình 11, 7/6 ở owlrl RDFS:** luật ẩn của owlrl coi hai literal cùng giá trị khác language tag là một, chép `"Keysight Technologies"@en` sang tên nhà sản xuất. Bỏ riêng luật này (RDFS strict) hoặc dùng OWL RL đều cho 6/6.
- **Hình 10, 7/8:** dòng `CurrentSpecification` có đơn vị fA trong ảnh không có trong 9 snapshot công khai đã quét; dòng `HardwareType1` có trong kết quả nhưng không có trong ảnh, và không do mức suy luận gây ra. Giả thuyết (DB tác giả khác, ảnh bị cắt, hành vi Stardog) chưa kiểm được.
- **Imports:** manifest T08 có 52 mục IRI, 47 nội dung SHA-256 khác nhau; 3 mục khác IRI, 1 mục thiếu (chemicalsubstance 0.4.0-beta); closure chứa đồng thời EMMO beta5 và beta7.
- **Nhất quán logic:** khi khai báo kiểu cho 15 tên thuộc tính dễ đọc của B (lớp phủ, không sửa B), HermiT kết luận **không nhất quán**, justification 9 axiom: Length1 và Width1 dùng chung một cá thể đơn vị, EMMO khai báo thuộc tính cha inverse functional nên suy ra hai cá thể là một, rồi giá trị số functional buộc 50 = 70. B nguyên trạng thì HermiT báo nhất quán vì OWL API bỏ qua 16 triple không dịch được (`research/bto_reproduction/results/protege_typed_hermit_explain.txt`).

**Trả lời RQ1:** tái lập được cả ba truy vấn ở mức đối chiếu chức năng (16/17 dòng kỳ vọng ở chế độ chính); sai khác còn lại đến từ dữ liệu/ảnh (Hình 10) và luật suy luận (Hình 11 ở owlrl RDFS), không từ truy vấn. Chưa tái lập được môi trường tác giả (Stardog SL, closure imports đầy đủ). Theo kế hoạch, phần này **không đào thêm**.

---

## 3. Mô hình claim–bằng chứng

### 3.1 Đơn vị dữ liệu

Một **bundle** là một hồ sơ gồm `assets` (đối tượng, cấp, quan hệ partOf), `claims` (phát biểu thông số), `contexts` (điều kiện thử), `evidence` (nguồn), `comparison_groups` (các claim mà hồ sơ khẳng định là so được với nhau) và `policies` (trục bắt buộc và dung sai). Lược đồ: `schema/`; mã: `src/bev/model.py`.

Mỗi claim mang:

- **đối tượng và cấp** (`subject` → asset có `level` ∈ cell/module/pack/stack/system/sample);
- **đại lượng và định nghĩa** (`quantityKind`, `quantityDefinition` ∈ nominal/rated/usable/limit/test-reference);
- **loại khẳng định** (`assertionType` ∈ published/measured/derived) và **mục đích dùng** (`claimUse` ∈ descriptive/comparison/quality-qualified);
- **ngữ cảnh** (`contextId`) và **bằng chứng** (`sourceEvidence`).

Bằng chứng có bốn dạng: `SourceDocument` (nhà xuất bản, tài liệu, locator), `MeasurementRecord` (mã phép thử, đối tượng, phương pháp, nguồn, locator), bản đo có hiệu chuẩn, và `DerivationRecord` (công thức, đầu vào, đơn vị). Yêu cầu tối thiểu theo cặp loại khẳng định × mục đích: `protocol/evidence_matrix.md`.

### 3.2 Liên kết với BTO và BattINFO (phần v2)

- Subset BTO pin tại commit upstream: 711 triple, 32/32 restriction giải được (`v2/tbox/bto_subset.ttl`).
- Subset BattINFO/BDO 0.21 + EDO 0.39/EMMO: 2818 triple, 212 class, 135/135 restriction giải được, 0 tham chiếu treo (`v2/tbox/battinfo_bdo_subset.ttl`, sinh lại 12/11/2026).
- 47 import được phân loại: 21 mapped, 1 thuộc stack khác, 5 alias chính xác, 5 alias khác phiên bản, 15 vắng có lý do (`v2/tbox/import_coverage.json`).
- Mapping 49 dòng (`v2/tbox/mapping_v2.csv`); 4 verifier `v2/tbox` báo Failures 0.
- Profile của engine v1 vẫn là từ vựng cục bộ `urn:bev:` + crosswalk; **chưa** import trực tiếp subset v2 khi chạy quy tắc. Phân cấp Module/Pack/BESS của v2 (W2.2) chưa làm.

Kiểm tra mapping là AI-assisted, chưa có review độc lập của người (IR được hoãn).

---

## 4. Quy tắc và câu hỏi năng lực (trả lời RQ2 một phần)

| Quy tắc | Kiểm | Không bao giờ |
|---|---|---|
| R01 CLAIM-FIELDS | đủ trường bắt buộc, enum hợp lệ, ID không trùng | tự điền trường thiếu |
| R02 UNIT-DEFINITION | đơn vị đúng thứ nguyên của đại lượng; định nghĩa hợp lệ | đổi Ah sang kWh |
| R03 ENTITY-SCOPE | đối tượng tồn tại, cấp hợp lệ, partOf không vòng | suy cell → pack |
| R04 EVIDENCE-ADEQUACY | loại bằng chứng đủ cho loại khẳng định và mục đích; phạm vi đối tượng của bằng chứng | kết luận `inconsistent` (thiếu ≠ mâu thuẫn) |
| R05 COMPARABILITY | cùng đối tượng/đại lượng/định nghĩa; trục bắt buộc có đủ và trong dung sai | tạo finding mâu thuẫn |
| R06 CONFLICT | chỉ khi R05 comparable: giá trị lệch quá dung sai tương đối | chạy khi không so được |

Nguồn: `protocol/rule_register.csv`, `protocol/comparability_policy.md`; mã `src/bev/rules.py` (rules 1.1.0).

Năm CQ của engine (ECQ1–ECQ5, `protocol/cq_register.csv`) được trả lời trực tiếp bằng output quy tắc: claim thuộc đối tượng/cấp nào (R03), là công bố/đo/dẫn xuất từ nguồn nào (R04), hai claim có so được không (R05), claim thiếu/sai gì (R01–R03), có đủ bằng chứng và có mâu thuẫn không (R04–R06). v2 có 8 CQ (`v2/cq/cq_v2.csv`), kiểm bằng `python v2/cq/verify_cq.py` (8 dòng, Failures 0). **Chưa đo độ đúng CQ một cách độc lập** — đây là phần chưa trả lời đầy đủ của RQ2.

---

## 5. Bộ đánh giá A3

Giao thức và rubric: `protocol/benchmark_protocol.md`. Thứ tự commit được giữ đúng và kiểm được bằng `git log`:

| Bước | Commit |
|---|---|
| Giao thức + rubric | `18cfdda` |
| Bổ sung 5 quy ước rubric, trước khi có ca | `04c36ec` |
| Input 42 bundle (không có nhãn) | `81b6b69` |
| Nhãn viết tay | `50b55fe` |
| Freeze (hash input, nhãn, code, giao thức) | `4324cfc` (`bench/freeze_2026-11-12_a3.json`) |

### 5.1 Thành phần

- **10 bundle nguồn thật** (`tools/build_a3_cases.py`, R-001…R-010): datasheet A123 APR18650M1A (qua bản trích của Lecu et al.) và đo Severson 2019; README Oxford, Herle et al. (thứ cấp) và đo Oxford 1C; README ISU-ILCC và RPT C/5; datasheet BYD HVS 5.1 và năng lượng stack dẫn xuất từ module. Mỗi số đo có locator và SHA-256 file nguồn; một số giá trị Severson đã đối chiếu lại trực tiếp với file `.mat` gốc.
- **32 bundle đột biến** (MD-01…14 dev, MT-01…18 test): 20 toán tử phủ 6 họ lỗi (thiếu trường; sai kiểu/đơn vị; sai cấp; nhầm công bố/đo; khác điều kiện; mâu thuẫn thật), 3 ca đối chứng hợp lệ, 4 ca tại biên dung sai. Ba toán tử chỉ có ở tập test.
- **Chia dev/test theo họ nguồn:** dev = Oxford, ISU; test = A123/Severson, BYD. Trùng lặp claim giữa dev và test trong bộ A3: 0 (`python tools/audit_cases.py`). Dữ liệu BYD dùng chung với bộ MVP cũ (4 chữ ký claim) — giới hạn có từ MVP.
- **Nhãn:** 74 finding kỳ vọng; 6 chỗ phán đoán ghi trong `labels/notes.md`.

| Tập | Bundle | Claim | Finding kỳ vọng |
|---|---:|---:|---:|
| A3 dev | 20 | 63 | 32 |
| A3 test | 22 | 80 | 42 |

Nguồn: `bench/freeze_2026-11-12_a3.json` mục `counts`.

### 5.2 Người chấm thứ hai

Chưa có. Mẫu 15 bundle đã chọn trước bằng seed cố định (`cases/rater2_sample.json`); gói chấm mù tạo bằng `python tools/rater2.py packet <thư mục>` (đổi tên ca thành P01–P15, bỏ meta và nhãn); tập mục tính đồng thuận cố định 272 mục; độ đồng thuận và κ tính bằng `python tools/rater2.py agree <thư mục>`. Đến khi có người chấm, nhãn là **nhãn một tác giả**.

---

## 6. Kết quả E1 (trả lời RQ3)

Lệnh: `python tools/run_e1.py` (kiểm hash freeze trước, từ chối chạy nếu lệch). Khớp nghiêm ngặt (quy tắc, focus, trạng thái). Khoảng tin cậy 95% bằng bootstrap 2000 lần theo bundle. Kết quả đầy đủ: `results/E1/A3_E1_RESULTS_rules-1.1.0.md`.

### 6.1 Tập test A3 (22 bundle, 42 finding kỳ vọng)

| Cấu hình | TP | FP | FN | F1 | CI95 F1 | `consistent` khi kỳ vọng thiếu bằng chứng |
|---|---:|---:|---:|---:|---|---:|
| B0 — R01 lỏng | 1 | 0 | 41 | 0,047 | [0,038; 0,140] | 19/19 |
| B0′ — R01 nghiêm | 3 | 0 | 39 | 0,133 | [0,045; 0,259] | 18/19 |
| B1 — + đối tượng, đơn vị | 9 | 0 | 33 | 0,353 | [0,105; 0,559] | 18/19 |
| B2 — + khả năng so sánh | 28 | 0 | 14 | 0,800 | [0,635; 0,920] | 8/19 |
| **B3 — đủ 6 quy tắc** | **42** | **0** | **0** | **1,000** | [1,000; 1,000] | **0/19** |
| B3 bỏ R04 | 38 | 0 | 4 | 0,950 | [0,885; 0,989] | 4/19 |
| B3 bỏ R05 | 13 | 0 | 29 | 0,473 | [0,267; 0,640] | 14/19 |
| B3 bỏ R06 | 32 | 0 | 10 | 0,865 | [0,719; 0,971] | 4/19 |

Kết quả tập test như nhau ở rules 1.0.0 và 1.1.0. B0′ ở mức claim với sáu kiểm tra cấu trúc riêng (`src/bev/structural_baseline.py`): phát hiện 2/12 claim có lỗi; B3: 12/12.

### 6.2 Diễn giải

- **Về RQ3:** trên bộ ca này, chỉ kiểm cấu trúc bỏ sót gần hết lỗi, và kết luận "nhất quán" cho 18/19 trường hợp thực ra thiếu bằng chứng. Thêm kiểm tra khả năng so sánh (B2) là bước tăng lớn nhất; bỏ R05 làm mất nhiều nhất. Số lần `not_comparable` bị kết luận thành `inconsistent` là 0/9 ở mọi cấu hình — nhưng con số này bằng 0 **do cấu trúc** (R06 chỉ chạy khi R05 cho phép), không phải bằng chứng độ bền.
- **Vì sao B3 = 42/42 không phải bằng chứng engine đúng:** (1) người gán nhãn duy nhất là AI đã dựng ca và đã đọc code engine trước khi viết các quy ước rubric; (2) toán tử đột biến được thiết kế từ cột "kiểm gì" của từng quy tắc; (3) chưa có người chấm thứ hai. Kết quả chủ yếu cho thấy engine nhất quán với đặc tả do chính người đó viết.
- **Thứ hạng giữa các cấu hình** (B0 < B1 < B2 < B3) phụ thuộc vào cách phân bổ toán tử trong bộ ca, nên cũng chỉ mang tính mô tả.

### 6.3 Những gì bộ ca tìm ra

- **Hai lỗi engine thật** (ở tập dev): R01 không báo khi claim thiếu hẳn khoá `sourceEvidence` (loader tự điền danh sách rỗng); trùng `claimId` làm loader từ chối cả hồ sơ thay vì tạo finding R01. Cả hai đã sửa ở **rules 1.1.0** (freeze r3, có test hồi quy). Tập test không có ca nào chạm hai lỗi này, nên E1 trên test không đo được bản sửa; dev tăng 29/32 → 32/32 vì bản sửa nhắm đúng hai ca đó.
- **Giới hạn quan trọng nhất trên dữ liệu thật:** mọi so sánh giữa số công bố (nominal/rated) và số đo (test-reference) đều ra `not_comparable` vì khác định nghĩa (R-001 A123/Severson, R-003 Oxford, R-006 ISU). Engine đúng đặc tả, nhưng nghĩa là nó **chưa bao giờ** kết luận được "datasheet đúng hay sai" trên dữ liệu thật.
- **Claim không mã hoá được:** tuổi thọ (chu kỳ) và retention (%) — ví dụ "trên 1000 chu kỳ" của A123, "500 chu kỳ" của Kokam — vì bảng đơn vị không có đơn vị chu kỳ hay đại lượng tỷ lệ.
- Các lỗi truy vết nhỏ và một lỗi đơn vị chưa có ca kiểm (K và °C cùng hệ số 1,0): `report/ERROR_ANALYSIS.md` ER17, ER20.

Danh sách đầy đủ ER13–ER20: `report/ERROR_ANALYSIS.md` mục A.

---

## 7. Use case mở rộng cấp cell (v3)

v3 mô hình hoá quỹ đạo lão hoá cấp cell (trajectory/stage, 4 quy tắc lão hoá, SHACL, 6 CQ; 43 test). Benchmark v3 cũ đã **ngừng dùng** sau review 01/11/2026 (`v3/bench/README.md`). Chương này chỉ dùng các số tính lại được bằng `python report/cell_extension_numbers.py` từ các bản trích có SHA:

| Dữ liệu | Số liệu |
|---|---|
| Severson 2019, batch 2018-02-20 | 47 cell; 39 cell chạm EOL 80% theo cả hai định nghĩa SoH (mẫu số danh định 1,1 Ah — D1; mẫu số trung bình 3 chu kỳ đầu — D2). D1 so với D2 làm EOL lệch trung vị 2 chu kỳ, tối đa 35. Ngưỡng 0,85 so với 0,80 làm EOL lệch trung vị 27 chu kỳ (D1) / 26 chu kỳ (D2) |
| ISU-ILCC | 251 cell; số RPT mỗi cell 2–80, trung vị 19; fade dung lượng C/5 trung vị 52,79% |
| Oxford Degradation 1 | 8 cell; 519 dòng characterization 1C/40 °C |

Ý nghĩa cho đề tài môn học: kết luận về một claim lão hoá phụ thuộc vào lựa chọn định nghĩa (ngưỡng EOL tác động lớn hơn nhiều so với mẫu số SoH trên Severson). Đây là lý do engine bắt buộc `quantityDefinition` và từ chối so khi định nghĩa khác nhau. Nghiên cứu sâu hơn về độ nhạy định nghĩa là hướng paper riêng (2027), không thuộc sản phẩm môn học.

---

## 8. Giới hạn

1. **Nhãn một tác giả, không mù với code engine.** Chưa có người chấm thứ hai, chưa có κ. Không gọi bộ đánh giá là "validated".
2. **Ca đột biến bám sát ngữ nghĩa quy tắc**; B3 hoàn hảo là kiểm tra nhất quán triển khai, không phải hiệu năng ngoài thực tế.
3. **Không có phép đo pack/BESS.** BYD là thông số công bố; dữ liệu đo chỉ ở cấp cell.
4. **Ca nguồn thật ít** (10) và ít đa dạng: 3 ca chỉ là đối chứng hợp lệ; một nguồn thứ cấp (Herle et al.) không có hash.
5. **So sánh công bố ↔ đo luôn ra** `not_comparable`; claim tuổi thọ/retention chưa mã hoá được.
6. **Profile engine chưa import subset v2**; phân cấp Module/Pack/BESS chưa làm; review mapping là AI-assisted.
7. **BTO chưa tái lập đầy đủ:** không có Stardog SL; closure imports thiếu một mục và trộn hai phiên bản EMMO; Hình 10 còn 1/8 dòng chưa giải thích.
8. **Không có độ bất định đo**; R06 dùng dung sai theo policy, không lan truyền bất định; chưa có trục thời gian/tuổi.
9. **Dung sai và trục bắt buộc là tham số của fixture**, chưa được chuyên gia miền duyệt.
10. **Không đánh giá trích xuất** (PDF/OCR/LLM): bundle do người mã hoá.

---

## 9. Hướng dẫn tái lập

Môi trường: `.venv-bto` (Python 3.12, `research/bto_reproduction/requirements.lock.txt`) cho BTO và v1; `.venv-bev` (Python 3.13, `requirements.v3.lock.txt`) cho v2/v3. Trên máy hiện tại cần đặt `TMP`, `TEMP`, `TMPDIR` về một thư mục ghi được và `BEV_DATA_ROOT` = gốc dự án.

Từ `research/bess_evidence_validation`:

```bash
python -m unittest discover -s tests -p "test_*.py"       # v1: 29 test
python -m unittest discover -s v2/tests -p "test_*.py"    # v2: 52 test
python -m unittest discover -s v3/tests -p "test_*.py"    # v3: 43 test
python v2/tbox/verify_subsets.py                          # và các verifier khác: master plan mục 3.3
python run_all.py                                         # tái lập MVP v1
python tools/audit_cases.py                               # rò rỉ dev/test
python tools/run_e1.py                                    # E1 trên bộ A3 (kiểm hash freeze r3)
python report/cell_extension_numbers.py                   # số liệu chương 7
python demo.py                                            # demo: mở hồ sơ, kiểm tra, in finding
python report/build_docx.py                               # dựng báo cáo .docx (cần python-docx, không có trong lock)
python tools/build_submission.py <out.zip>                # gói nộp + MANIFEST.sha256 bên trong zip
```

Quy trình chạy sạch (A8): `git clone` repo vào thư mục mới; tạo hai venv mới từ hai lock file (Python 3.12 cho `research/bto_reproduction/requirements.lock.txt`, Python 3.13 cho `requirements.v3.lock.txt`), cài bằng `pip install --only-binary :all: -r <lock>`; chạy toàn bộ lệnh trên trong bản clone; dựng gói bằng `tools/build_submission.py`; giải nén gói vào thư mục khác, xoá `results/` và chạy lại để kiểm kết quả trùng. `plan/paper/data/extract_isu_conditions.py` cần thêm PyMuPDF, chỉ dùng khi dựng lại bảng điều kiện ISU.

Tái lập BTO: `research/bto_reproduction/README.md` và T13 trong `GHI_CHEP_GIAI_DOAN.md`.

Dữ liệu thô lớn không nằm trong repo; đường dẫn và SHA-256 ghi trong `v2/data/data_register.csv`, `v3/data/register_v3.csv` và trong evidence của từng bundle.

---

## 10. Việc chưa xong trước khi nộp

- Người chấm thứ hai (hạn tìm người 28/11): nếu có, chạy `tools/rater2.py`, báo κ và tạo freeze mới; nếu không, giữ giới hạn mục 8.1.
- Giảng viên xác nhận phạm vi mục 1 và quyết định có làm lớp LLM (A6).
- Thêm hình (F1 theo cấu hình) nếu cần; điền thông tin sinh viên, giảng viên, trường trên trang bìa.
- Chạy lại sạch và đóng gói lần cuối (A8, 29/12), sau khi báo cáo đã được người đọc. Bản chạy thử 15/11 đã qua (mục 9).
