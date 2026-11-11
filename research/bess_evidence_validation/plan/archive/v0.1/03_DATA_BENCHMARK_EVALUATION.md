# 03 — Dữ liệu, benchmark và đánh giá

**Trạng thái:** Draft v0.1  
**Mục đích:** đặc tả nguồn dữ liệu, cách tạo case, oracle, metric, thí nghiệm, phân tích thống kê và điều kiện tái lập.

---

## 1. Nguyên tắc dữ liệu

1. **Không có dữ liệu vô chủ:** mỗi giá trị phải có source ID, locator, ngày truy cập, hash/version nếu có.
2. **Không trộn loại bằng chứng:** `published`, `measured`, `derived` được ghi riêng.
3. **Không suy diễn cấp đối tượng:** cell không trở thành pack; pack không trở thành BESS.
4. **Không dùng datasheet như measured evidence.**
5. **Không đưa dữ liệu không có quyền vào bản công khai.**
6. **Case synthetic phải được ghi rõ** và không dùng để chứng minh tính chất vật lý.
7. **Input và oracle tách biệt vật lý:** validator không được đọc oracle.
8. **Test set đóng băng** trước khi chạy thí nghiệm chính.

---

## 2. Nguồn dữ liệu hiện có

### 2.1. BYD Battery-Box Premium HVS 5.1

| Trường | Giá trị |
|---|---|
| Nguồn | BYD datasheet BCU2.0, V1.0, file label 250328 |
| Đường dẫn | `research/bto_reproduction/source_documents/BYD_HVS_BCU2_0_V1_0_250328.pdf` |
| SHA-256 | `c3de612d4595cab0c43170e315f88dc43589670e08ce84b9337999ba4d16735d` |
| Cấp đối tượng | Battery stack/pack; có module HVS |
| Loại bằng chứng | `manufacturer_declared_specification` |
| Thông số dùng được | DC usable energy 5.12 kWh; nominal voltage 204.8 V; operating voltage 160–240 V; max output 25 A; peak 50 A/3 s; 2 module; 91 kg; LFP |
| Điều kiện | DC usable energy ở 100% DOD, 0.2C charge/discharge, +25 °C |
| Thiếu | Serial, as-built installation, cell count/topology nội bộ, log V/I/T/SOC, measured capacity, calibration/test method, inverter cụ thể |
| Licence | Công khai truy cập; chưa thấy open-data licence cho tái phân phối |
| Vai trò | Hồ sơ công bố cấp pack/stack; **không phải** đo BESS |

**Quy tắc sử dụng:** chỉ tạo claim `published`; không tạo claim `measured`; không liên kết vật lý với cell Oxford.

### 2.2. Oxford Battery Degradation Dataset 1

| Trường | Giá trị |
|---|---|
| Nguồn | Oxford ORA, DOI `10.5287/bodleian:KO2kdmYGg` |
| Tệp đã kiểm | `Readme.txt`; `ExampleDC_C1.mat` |
| SHA-256 | Readme `f04c8bd...c0def`; MAT `144cdf5...a97d` |
| Cấp đối tượng | Cell/research sample; 8 cell Kokam SLPB533459H4 740 mAh |
| Thiết bị | Bio-Logic MPG-205 8 kênh; buồng nhiệt 40 °C |
| Phép đo | 1-C = 740 mA; pseudo-OCV = 40 mA; characterization sau mỗi 100 chu kỳ Artemis Urban |
| Trường | `t` [s], `v` [V], `q` [mAh], `T` [°C]; ExampleDC thêm `i` [mA] |
| Licence | ODbL 1.0 (database), DbCL 1.0 (contents) |
| Thiếu | Chemistry; CV trong aging; `T` là cell hay chamber; ngày bắt đầu rõ ràng; file chính 253,8 MB chưa dùng |
| Vai trò | Nguồn measured cấp cell và metadata test; không phải pack/BESS |

**Quy tắc sử dụng:** `q` là điện lượng tích lũy, không tự là capacity/SoH; 740 mAh là thông tin nghiên cứu, chưa đủ điều kiện gán manufacturer-rated nếu thiếu định nghĩa; không tạo cell serial từ tên file.

### 2.3. BTO separator pilot

| Trường | Giá trị |
|---|---|
| Nguồn | BTO upstream commit đã khóa; pilot `research/bto_reproduction/pilot/` |
| Cấp đối tượng | Sample/separator; không phải cell/pack |
| Vai trò | Baseline method/evidence; ví dụ BTO process |
| Giới hạn | 139 triple/1 record; không phải validator BESS hoặc benchmark |

**Quy tắc sử dụng:** dùng làm case method/evidence, không dùng làm bằng chứng hiệu năng BESS.

### 2.4. Nguồn pack/BESS thứ hai — bắt buộc xem xét

Để giảm phụ thuộc một nhà sản xuất, trước G3 phải khảo sát thêm **một** nguồn công khai cấp pack/BESS, ưu tiên:

- datasheet có model, revision, định nghĩa thông số và điều kiện;
- hoặc test report công khai có cấp đối tượng rõ;
- hoặc metadata dataset có test pack/module thực.

Nếu không tìm được nguồn đủ điều kiện:

- giữ BYD làm hồ sơ công bố duy nhất;
- giảm claim ngoại suy;
- ghi rõ external validity bị giới hạn;
- không tự tạo nguồn thứ hai.

---

## 3. Cấu trúc một case

```text
cases/C-001/
├── input/
│   ├── manifest.yaml
│   ├── dossier.yaml
│   ├── claims.yaml
│   ├── evidence.yaml
│   └── sources/
│       ├── source_manifest.yaml
│       └── extracted_facts.md      # chỉ facts/trích dẫn ngắn, không PDF restricted
├── oracle/
│   ├── expected_findings.json
│   └── rationale.md
└── case_meta.yaml
```

### 3.1. `case_meta.yaml`

```yaml
caseId: C-001
familyId: BYD-HVS-5.1
origin: real | reconstructed | synthetic
primaryStratum: valid | structural | entity | provenance | comparability | conflict | mixed
secondaryTags: [unit, temperature, pack-level]
split: dev | test
sourceIds: [DS03_BYD_HVS_BCU2_V1]
createdBy: ...
reviewedBy: ...
oracleVersion: 1
notes: "..."
```

### 3.2. `manifest.yaml`

```yaml
caseId: C-001
profileVersion: bev-0.1.0
ontologyPins:
  bto: c4bcc825...
  battinfo: <commit>
  emmo: <commit/version>
  qudt: <version>
inputHash: sha256:...
```

### 3.3. `claims.yaml` ví dụ

```yaml
claims:
  - id: claim-byd-energy
    subject: asset:byd-hvs-5.1
    subjectLevel: pack
    quantityKind: qudt:Energy
    parameterDefinition: usable-energy
    rawValue: 5.12
    rawUnitText: kWh
    unitIri: unit:KiloW-HR
    assertionType: published
    context: ctx-byd-datasheet
    sourceEvidence: [ev-byd-datasheet]
```

### 3.4. `evidence.yaml` ví dụ

```yaml
evidence:
  - id: ev-byd-datasheet
    type: SourceDocument
    publisher: BYD
    document: Battery-Box Premium HVS BCU2.0 Datasheet V1.0
    sourceLocator: "p.2, table: technical parameters"
    revision: V1.0
    hash: sha256:c3de...
    licenceNote: "public access; redistribution not assumed"
```

### 3.5. Oracle

`expected_findings.json` phải chứa:

- finding ID;
- rule ID;
- focus claim;
- status;
- severity;
- missing inputs/evidence nếu có;
- rationale ngắn;
- source/rule reference.

Oracle không chứa output text do validator sinh.

---

## 4. Sinh case và phân tầng

### 4.1. Mục tiêu

| Mức | Số case | Ghi chú |
|---|---:|---|
| Floor | 40 | Chỉ dùng khi deadline/dữ liệu hạn chế |
| Target | 48 | Đủ 6 nhóm lỗi, ít nhất 8 valid |
| Preferred | 60 | 12 valid + 48 lỗi theo phân tầng |

### 4.2. Phân tầng 60 case

| Nhóm | Số | Mutation/đặc điểm | Rule chính |
|---|---:|---|---|
| Valid | 12 | Đủ dữ liệu, context khớp, evidence đủ | Không finding |
| Structural | 8 | Thiếu field, sai datatype, unit không parse | R01 |
| Unit/semantic | 8 | Unit sai dimension, quantity kind sai | R02 |
| Entity | 8 | Cell gắn pack, module gắn system, subject mơ hồ | R03 |
| Provenance/evidence | 10 | Thiếu source, datasheet gắn measured, thiếu method | R04/R05 |
| Comparability | 10 | Khác nhiệt độ/C-rate/SOC/age; unknown context | R06/R07 |
| Conflict | 4 | Cùng context, khác giá trị quá tolerance | R08 |

Tổng trong bảng: 12 + 8 + 8 + 8 + 10 + 10 + 4 = 60.

Có thể thêm 4 mixed case bằng cách chuyển từ các nhóm trên, nhưng không vượt 60. Mixed case được ghi secondary tags, không tạo nhóm riêng nếu làm mất cân bằng.

### 4.3. Mutation operators

Chỉ dùng cho synthetic/reconstructed:

1. Xóa field bắt buộc.
2. Đổi datatype (number → string).
3. Đổi unit sang đơn vị khác dimension.
4. Đổi subject level (cell → pack).
5. Đổi `assertionType` từ measured → published hoặc ngược lại.
6. Xóa source locator/hash.
7. Đổi nhiệt độ ngoài tolerance.
8. Đổi C-rate ngoài tolerance.
9. Đổi SOC window.
10. Đổi giá trị vượt tolerance trong cùng context.
11. Xóa context bắt buộc.
12. Thêm hai nguồn xung đột trong cùng context.

Mỗi mutation phải có:
- operator ID;
- input gốc;
- expected status;
- rule;
- rationale;
- source/family;
- seed nếu random.

### 4.4. Chống leakage

- Generator không import validator rule code.
- Oracle không sinh từ validator output.
- Test family không xuất hiện trong dev.
- Không dùng cùng paraphrase của một case ở hai split.
- Không chọn case dựa trên kết quả baseline.
- Trước freeze, chạy script kiểm tra trùng hash/near-duplicate.

---

## 5. Oracle và adjudication

### 5.1. Quy trình

1. Tác giả viết expected từ protocol/rubric.
2. Reviewer độc lập kiểm 100% rule definitions.
3. Reviewer kiểm ít nhất 30% case, gồm 100% real/reconstructed.
4. Bất đồng ghi vào `adjudication.md`, có lý do và quyết định.
5. Nếu 2 người gán độc lập cùng subset, tính agreement.
6. Chỉnh oracle nếu có lỗi; version tăng; không sửa input.
7. Khóa oracle cùng test set ngày 05/12/2026.

### 5.2. Tiêu chí finding khớp

**Strict match:**
- cùng `ruleId`;
- cùng `focusClaimId`;
- cùng `status`.

**Relaxed match:**
- cùng rule family;
- cùng claim;
- status tương đương theo bảng ánh xạ đã định trước.

Báo cáo cả hai. Không chọn relaxed sau khi xem kết quả.

### 5.3. Case không có finding

Case valid có expected findings rỗng. Bất kỳ finding nào trên case valid được tính false positive, trừ khi oracle đã ghi rõ “warning chấp nhận được”. Cảnh báo không được tự động coi là false positive nếu severity = info; phân tích riêng.

---

## 6. Baseline và thí nghiệm

### 6.1. Baseline

| ID | Tên | Có gì | Không có gì |
|---|---|---|---|
| B0 | Structural-only | Required fields, datatype, unit syntax, subject presence | Entity level, evidence adequacy, comparability |
| B1 | Entity-aware | B0 + R03 + R02 | Evidence adequacy, comparability policy |
| B2 | Comparability-aware | B1 + R06 + R07 | Evidence adequacy |
| B3 | Full EAV | B0–B08 + trace | — |

### 6.2. Thí nghiệm chính

**E1 — Main benchmark**

- Chạy B0–B3 trên test set.
- Cùng input, cùng oracle, cùng môi trường.
- Lưu output thô, log, thời gian, hash.

**E2 — Ablation**

- B3 bỏ R07/R08 (comparability) → đo false inconsistency.
- B3 bỏ R05 (evidence adequacy) → đo false consistent.
- B3 không trace → dùng cho expert review.
- B3 thay tolerance ± một bước → sensitivity.

**E3 — Pilot**

- 20 case dev.
- Kiểm tra rule/oracle trước khi mở rộng.
- Không dùng test set để chỉnh rule.

**E4 — Expert explanation review** (có điều kiện)

- 12–15 case, 2 người nếu có.
- So sánh status-only và full trace.
- Rubric 1–5.
- Báo cáo agreement.

**E5 — Clean replay**

- Máy sạch/venv mới.
- Cài từ lock, chạy benchmark, so hash.
- Không dùng cache hoặc output cũ.

### 6.3. Thứ tự chạy

```text
Pilot 20 case
  → sửa lỗi implementation, không sửa test
  → freeze profile/rule
  → freeze test/oracle
  → chạy B0–B3
  → ablation
  → expert review
  → clean replay
```

---

## 7. Metric

### 7.1. Primary metrics

1. **Finding-level macro-F1** trên test set, tính theo rule/nhóm.
2. **Status-level macro-F1** cho bốn trạng thái.
3. **False inconsistency rate** trên case valid + comparability.
4. **False consistent rate** trên case provenance/evidence/insufficient.

### 7.2. Secondary metrics

- Precision/recall từng rule.
- Case-level exact match.
- Trace completeness.
- Runtime trung bình/median.
- Số finding/claim.
- Tỷ lệ `not_comparable` đúng.
- Tỷ lệ missing evidence action đúng (nếu có R11).
- Expert rubric score (nếu có).

### 7.3. Công thức

```text
Precision = TP / (TP + FP)
Recall    = TP / (TP + FN)
F1        = 2PR / (P + R)

False inconsistency rate
  = số case dự đoán inconsistent nhưng expected không inconsistent
    / số case expected không inconsistent

False consistent rate
  = số case dự đoán consistent nhưng expected insufficient/inconsistent
    / số case expected insufficient hoặc inconsistent
```

Với multi-label finding, TP/FP/FN tính theo matching rule + claim (+ status nếu strict).

### 7.4. Không dùng accuracy đơn lẻ

Vì case valid và lỗi có thể mất cân bằng, accuracy tổng không phản ánh hành vi `not_comparable`/`insufficient`. Báo cáo confusion matrix và subgroup.

---

## 8. Phân tích thống kê

- Paired bootstrap 10.000 lần trên case cho F1/status.
- 95% CI.
- McNemar cho so sánh nhị phân theo case nếu phù hợp.
- Effect size: chênh lệch F1/score kèm CI.
- Không hiệu chỉnh p-value cho nhiều metric nếu chỉ mô tả; nếu kiểm định confirmatory, ghi rõ primary metric và correction.
- Phân tích subgroup: valid, structural, entity, evidence, comparability, conflict.
- Phân tích lỗi định tính: 20–30 finding sai, phân loại nguyên nhân.
- Báo cáo tất cả, kể cả baseline tốt hơn.

### 8.1. Giới hạn mẫu

40–60 case là mẫu khả thi, không đại diện cho toàn bộ hệ sinh thái BESS. Kết quả là **proof-of-concept có benchmark**, không phải suy luận thống kê ra population. Không tính power giả tạo.

---

## 9. Expert review

### 9.1. Thiết kế

- 12–15 case: 3 valid, 3 structural/entity, 3 evidence, 3 comparability, 2–3 conflict.
- Mỗi case có hai output: status-only và full trace, ẩn nhãn baseline.
- Thứ tự ngẫu nhiên, seed cố định.
- Reviewer chấm:
  - nhận diện đúng vấn đề (1–5);
  - đủ căn cứ (1–5);
  - giải thích dễ hiểu (1–5);
  - hành động tiếp theo (1–5);
  - mức tin cậy (1–5).

### 9.2. Phân tích

- So sánh paired score.
- Nếu 2 reviewer: percent agreement, Cohen's kappa có trọng số.
- Nếu 1 reviewer: ghi “single-rater feasibility review”.
- Không gọi là user study, không suy rộng ra cộng đồng.

### 9.3. Đạo đức

- Consent, mục đích, quyền rút.
- Không thu thập dữ liệu cá nhân ngoài vai trò chuyên môn.
- Lưu phản hồi ẩn danh.

---

## 10. Error analysis

Mỗi lỗi được phân loại:

| Mã | Loại | Ví dụ |
|---|---|---|
| ER1 | Rule false positive | Valid case bị báo conflict do tolerance |
| ER2 | Rule false negative | Cell claim gán pack nhưng không bị phát hiện |
| ER3 | Oracle ambiguity | Hai chuyên gia bất đồng status |
| ER4 | Data insufficiency | Thiếu context, không thể kết luận |
| ER5 | Implementation bug | Rule đúng nhưng code sai |
| ER6 | Trace gap | Status đúng nhưng thiếu evidence/input |
| ER7 | Normalization error | Đổi đơn vị sai hoặc mất raw |
| ER8 | Source/licence issue | Không thể tái phân phối/không xác minh |

Báo cáo phân bố lỗi và ví dụ đại diện; không chỉ đưa case đẹp.

---

## 11. Bảng kết quả dự kiến

### 11.1. Main table

| Baseline | Finding macro-F1 [CI] | Status macro-F1 [CI] | False inconsistency ↓ | False consistent ↓ | Trace complete | Runtime |
|---|---:|---:|---:|---:|---:|---:|
| B0 | | | | | | |
| B1 | | | | | | |
| B2 | | | | | | |
| B3 | | | | | | |

### 11.2. By stratum

| Stratum | n | B0 F1 | B3 F1 | Δ [CI] | Ghi chú |
|---|---:|---:|---:|---:|---|
| Valid | 12 | | | | |
| Structural | 8 | | | | |
| Unit | 8 | | | | |
| Entity | 8 | | | | |
| Provenance | 10 | | | | |
| Comparability | 10 | | | | |
| Conflict | 4 | | | | |

### 11.3. Ablation

| Variant | Finding F1 | False inconsistency | False consistent | Kết luận |
|---|---:|---:|---:|---|
| B3 full | | | | |
| B3 − comparability | | | | |
| B3 − evidence | | | | |
| B3 − trace | | | | |

---

## 12. Run manifest

Mỗi lần chạy lưu:

```json
{
  "runId": "...",
  "timestamp": "...",
  "caseSetHash": "...",
  "oracleHash": "...",
  "profileVersion": "...",
  "ruleVersions": {},
  "pythonVersion": "...",
  "dependencyLockHash": "...",
  "command": "...",
  "durationSeconds": 0,
  "outputHashes": {}
}
```

- Không dùng timestamp trong finding hash.
- Run ID tách khỏi case ID.
- Kết quả benchmark lưu raw JSON + summary CSV.

---

## 13. Điều kiện dừng và descope

### Pilot gate

- Nếu oracle disagreement > 20% case → sửa rubric và chạy lại pilot, không mở test.
- Nếu rule nào không có case dương/âm → bổ sung trước freeze.
- Nếu full validator không chạy end-to-end → dừng mở rộng case.

### Nếu kết quả yếu

- B3 không vượt B0: báo cáo trung thực; phân tích lý do; không tăng case để tìm significance.
- B3 tệ hơn trên valid: kiểm tra rule quá chặt; có thể giảm severity, nhưng không sửa test.
- Trace không cải thiện expert score: giữ trace tối thiểu, hạ claim RQ4.

### Descope

- Không thêm nguồn pack thứ hai → giảm claim external validity.
- Không đủ 40 case → ghi rõ exploratory case study, không gọi benchmark đầy đủ.
- Không có expert thứ hai → bỏ inter-rater, chỉ feasibility review.

---

## 14. Tái lập

Gói tái lập phải có:

- `README.md` hướng dẫn từ máy sạch;
- `requirements.lock.txt`;
- `setup.ps1`/`setup.sh`;
- `run_benchmark.ps1`/`.sh`;
- tất cả case input/oracle công khai;
- manifest hash;
- source locators cho dữ liệu không được tái phân phối;
- expected summary;
- script kiểm hash output.

Tiêu chí:

- Cùng input + cùng version → cùng finding hash.
- Không cần mạng sau khi cài dependency.
- Không cần API key/GPU.
- Thời gian chạy dưới ngưỡng được ghi trong README (đo thực tế, không hứa trước).

---

## 15. Câu hỏi cho reviewer

1. 60 case có đủ phân tầng hay chỉ là số lượng hình thức?
2. Case synthetic chiếm 50–65% có làm mất giá trị benchmark?
3. Có nên thêm nguồn pack thứ hai bắt buộc hay chỉ khuyến nghị?
4. Metric primary có nên là status-level F1 thay vì finding-level?
5. False inconsistency/consistent định nghĩa đã đủ chặt chưa?
6. Expert review 12–15 case có đáng làm hay nên bỏ để tập trung reproducibility?
7. Làm thế nào chứng minh oracle không bị circular?
