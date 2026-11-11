# 03 — Dữ liệu, evaluation suite và đánh giá v1.0

**Trạng thái:** Chốt sau 4 review  
**Mục đích:** chốt nguồn, quy mô MVP, labels, baseline, metric và tái lập.

---

## 1. Nguyên tắc

1. Mỗi giá trị có source/locator/hash.
2. Tách assertion type, quantity definition, claim use.
3. Không suy diễn cell → pack → BESS.
4. Không datasheet → measured.
5. Không tái phân phối restricted.
6. Synthetic ghi rõ; ≤50% bundle.
7. Labels ngoài input; validator không đọc.
8. Test freeze 01/12.
9. Không dùng validator sinh labels.
10. Không metric mới sau test.

---

## 2. Nguồn

### 2.1. BYD HVS 5.1 — published stack

| Trường | Giá trị |
|---|---|
| Source | BYD BCU2.0 Datasheet V1.0, file 250328 |
| Local | `research/bto_reproduction/source_documents/BYD_HVS_BCU2_0_V1_0_250328.pdf` |
| SHA-256 | `c3de612d4595cab0c43170e315f88dc43589670e08ce84b9337999ba4d16735d` |
| Level | Stack 2 module |
| Assertion | published |
| Quantity defs | usable energy, nominal voltage, limits |
| Conditions | 100% DOD, 0.2C, 25 °C |
| Thiếu | serial, internal topology, log, measured capacity, calibration |
| Licence | facts/locator; no PDF redistribution |
| Dùng | R01–R04, R03; không R06 thật |

### 2.2. Oxford V1 — reported cell

| Trường | Giá trị |
|---|---|
| DOI | `10.5287/bodleian:KO2kdmYGg` |
| Files | Readme, ExampleDC_C1.mat |
| Hash | Readme `f04c8bd...`; MAT `144cdf5...` |
| Level | Cell/research sample |
| Evidence | reported-test |
| Data | t/v/q/T; ExampleDC + i |
| Thiếu | chemistry, calibration, T sensor, date, main file |
| Licence | ODbL 1.0 + DbCL 1.0 |
| Dùng | R01–R04, R05 context; không qualified; 740 mAh declared, không measured |

### 2.3. de la Vega 2025 — reported pack

| Trường | Giá trị |
|---|---|
| DOI | `10.34810/data2395` |
| Source | CORA, V3, CC BY 4.0 |
| Level | EV pack, 36 cell NCR18650B, 3 parallel branches |
| Data | cell voltage/current/T, pack resistance; CC-CV/WLTP/hằng dòng; PARQUET |
| Capacity | **không tabulated**; phải derive từ Coulomb counting nếu dùng R06 |
| Limits | EV pack, not stationary BESS; 5–60 °C; 1.3 GB |
| Dùng | R03/R04/R05; R06 chỉ khi derive có trace; không dùng hình article (CC BY-NC-ND) |

**Quyết định G1:** nếu không derive được một quantity có context rõ, de la Vega chỉ dùng cho R03/R05, không cho R06 thật.

### 2.4. Pylontech US5000 — candidate module

- Module 48 V LFP; nominal/usable có thể dùng cho R02.
- Chưa có datasheet gốc/hash trong repo.
- Không open licence; chỉ facts.
- Chỉ dùng nếu G1 xác minh datasheet gốc; nếu không, bỏ.

### 2.5. BTO pilot — method evidence

- Sample/separator; không cell/pack.
- Dùng cho provenance/method/context example.
- Không dùng hiệu năng.

### 2.6. CIRPASS-2 shapes — mapping assessment

- `battery-shapes.ttl` v0.2.0 DRAFT; 86/100 attribute; Apache 2.0.
- Structural/draft; không evidence/comparability.
- Không gọi B-CIRPASS baseline nếu chưa map/run; chỉ mapping assessment.
- Nếu map được DPP projection, chạy như baseline phụ.

### 2.7. Lecu 2026 — external check

- DOI `10.3390/batteries12080314`; CC BY 4.0.
- 103 claim/124 cell; code/data license cần verify.
- G1 kiểm code/data; nếu dùng được, map 10–20 claim làm external check.
- Nếu không, ghi “external check not feasible”; không claim external validity.

---

## 3. Source–claim–rule matrix

Bắt buộc ở G1:

| Source | Claim ID | Level | Assertion | Quantity def | Claim use | Evidence profile | Rule | Real/synthetic | Notes |
|---|---|---|---|---|---|---|---|---|---|
| BYD | ... | stack | published | usable | comparison | documented | R01–R04 | real | ... |
| Oxford | ... | cell | measured | test-reference | comparison | reported-test | R01–R05 | real | no calibration |
| de la Vega | ... | pack | measured | test-reference | comparison | reported-test | R03–R05 | real | derive R06 |
| Pylontech | ... | module | published | nominal/usable | comparison | documented | R02/R04 | reconstructed | verify datasheet |
| Synthetic | ... | ... | ... | ... | ... | ... | ... | synthetic | mutation ID |

Quy tắc:
- Mỗi MVP rule có ít nhất 1 case real/reconstructed **hoặc** ghi rõ synthetic-only.
- Không che rule không có case thật.
- Nếu R06 không có case thật, báo rõ.

---

## 4. Đơn vị và quy mô

| Đơn vị | Định nghĩa | MVP | Target | Preferred |
|---|---|---:|---:|---:|
| Bundle | Nhóm claim/evidence/context | 8 | 12 | 16 |
| Claim | Phát biểu tham số | 30 | 48 | 72 |
| Expected finding | Vi phạm/không so sánh/thiếu | 20 | 30 | 42 |
| Negative claim | Claim hợp lệ | 12–16 | 20 | 30 |
| Dev bundle | Phát triển | 4 | 6 | 6 |
| Test bundle | Đánh giá | 4 | 6 | 10 |

### 4.1. Phân tầng MVP 20 finding

| Nhóm | Số | Rule |
|---|---:|---|
| Structural | 3 | R01 |
| Unit/definition | 3 | R02 |
| Entity | 4 | R03 |
| Evidence/provenance | 4 | R04 |
| Comparability | 3 | R05 |
| Conflict | 3 | R06 |

Target 30: tăng mỗi nhóm 1–2. Preferred 42: tăng thêm.

### 4.2. Origin

- Real: BYD, Oxford, de la Vega.
- Reconstructed: Pylontech/BTO nếu có.
- Synthetic: mutation.
- MVP ít nhất 4 bundle real/reconstructed; synthetic ≤50%.
- Báo cáo metric riêng theo origin.
- Natural vs injected errors tách riêng.

---

## 5. Bundle schema

```text
cases/B-001/
├── input/
│   ├── manifest.yaml
│   ├── assets.yaml
│   ├── claims.yaml
│   ├── evidence.yaml
│   ├── contexts.yaml
│   ├── comparison_groups.yaml
│   └── sources/source_manifest.yaml
├── labels/
│   ├── expected_assessments.json
│   ├── rationale.md
│   └── adjudication.md
└── meta.yaml      # ngoài input
```

### 5.1. `comparison_groups.yaml`

```yaml
groups:
  - id: CG-1
    subject: asset:byd-hvs-5.1
    quantityKind: quantitykind:Energy
    quantityDefinition: usable
    policyId: policy-byd-energy
    claimIds: [claim-byd-usable]
```

Chỉ cặp trong group; không all-pairs.

### 5.2. Labels

- `expected_assessments.json` chứa record type, rule, claim/pair, status, coverage, outcome/comparability, missing.
- Labels không nằm trong input.
- Không sinh từ validator.

---

## 6. Mutation và leakage

### 6.1. MVP mutation operators

1. Missing field.
2. Invalid datatype.
3. Wrong unit dimension.
4. Wrong quantity definition.
5. Wrong entity level/partOf.
6. Wrong assertion type.
7. Missing source locator.
8. Missing context axis.
9. Temperature mismatch.
10. C-rate mismatch.
11. Conflict beyond tolerance.
12. Duplicate pair.

### 6.2. Hold-out

- 2 operator chỉ ở test: `quantityDefinition` mismatch và `duplicate pair`.
- Không dùng trong dev.
- Mỗi operator có ID/seed.

### 6.3. Chống leakage

- Validator chỉ đọc `input/`.
- Generator không import rule; không lưu expected.
- Split theo family.
- Near-duplicate audit trên claim.
- Natural errors từ nguồn thật được đánh dấu riêng.

---

## 7. Labels/adjudication

- Tác giả tạo labels từ protocol.
- Reviewer độc lập kiểm 100% real/reconstructed, ≥30% synthetic.
- Second rater 20–25% nếu có; báo raw agreement.
- **Không tính Krippendorff α nếu n<10**; ghi n.
- Advisor duyệt rule không phải independent reviewer; COI.
- Single-rater: gọi “adjudicated labels”, không “oracle độc lập”.
- Freeze labels 01/12.

### 7.1. Source-locator audit

- 10 claim thuộc real/reconstructed bundle.
- Reviewer kiểm locator có mở đúng đoạn/bảng/hàng chứa giá trị.
- Ghi `correct/incorrect/unverifiable`, không sửa claim.
- Đây là audit traceability, **không** phải ingestion/OCR accuracy.
- Kết quả vào `reviews/source_locator_audit.md`; nếu >20% unverifiable, hạ claim provenance.

---

## 8. Baseline

| ID | Baseline | Check |
|---|---|---|
| B0 | Minimal structural | required field, datatype, unit syntax |
| B0′ | 6 structural checks | required fields, datatype, unit syntax, subject present, source present, context present |
| B1 | Entity-aware | B0′ + R02/R03 |
| B2 | Comparability-aware | B1 + R05 |
| B3 | Evidence-aware MVP | B2 + R04/R06 + explanation |
| B-CIRPASS | External structural | mapping assessment; run only if DPP projection |
| B-LECU | External/conceptual | subset only if code/data/licence |

B0′ checks phải ghi trong `protocol/baseline_checks.csv` trước test.

---

## 9. Thí nghiệm

### E1 — Main

B0, B0′, B1, B2, B3 trên test. Cùng input/labels/môi trường.

### E2 — Ablation

- B3 − R05 (comparability).
- B3 − R04 (evidence adequacy).
- B3 − explanation (chỉ phân tích trace).
- Không cần factorial đầy đủ nếu MVP 20 finding.

### E3 — Pilot

4 dev bundle; labels; sửa implementation; freeze rule.

### E4 — External feasibility

- G1 kiểm Lecu code/data; CIRPASS mapping.
- Nếu dùng được: 10–20 claim subset.
- Nếu không: ghi lý do.
- Không đưa vào primary metric nếu không cùng task.

### E5 — Clean replay

Venv mới; cài lock; chạy 3 bundle + benchmark; hash.

---

## 10. Metric

### 10.1. Primary

- Finding-level F1 theo rule (strict).
- False consistency rate trên expected insufficient/inconsistent.
- False inconsistency rate trên expected consistent/comparability.
- Missed conflict count.
- Not-comparable accuracy.

### 10.2. Secondary

- Coverage.
- Trace completeness.
- Mapping precision.
- Round-trip fidelity.
- Source-locator audit.
- Runtime.

### 10.3. Công thức

```text
Precision = TP/(TP+FP)
Recall = TP/(TP+FN)
F1 = 2PR/(P+R)

False consistency =
  số assessment consistent trên expected insufficient/inconsistent
  / số expected insufficient/inconsistent

False inconsistency =
  số assessment inconsistent trên expected consistent/not_comparable
  / số expected consistent/not_comparable

Not-comparable accuracy =
  số R05 not_comparable đúng / số expected not_comparable
```

- Không dùng status-level macro-F1.
- Không dùng accuracy tổng.
- Báo count và denominator.

---

## 11. Phân tích thống kê

- Descriptive; 20–42 finding.
- Wilson/bootstrap CI theo bundle; không bootstrap finding.
- Không McNemar/p-value nếu n nhỏ.
- Subgroup theo rule/origin/level.
- Error analysis 10–20 assessment.
- Natural vs injected errors riêng.
- Báo tất cả, kể cả âm.
- Không tuyên bố “B3 > B0′” nếu CI rộng/chồng.

---

## 12. Error analysis

| Mã | Loại |
|---|---|
| ER1 | Rule false positive |
| ER2 | Rule false negative |
| ER3 | Label ambiguity |
| ER4 | Data insufficiency |
| ER5 | Implementation bug |
| ER6 | Coverage/trace gap |
| ER7 | Normalization/derivation error |
| ER8 | Licence/source issue |

---

## 13. Run manifest

```json
{
  "runId": "...",
  "caseSetHash": "...",
  "labelsHash": "...",
  "profileVersion": "...",
  "ruleVersions": {},
  "pythonVersion": "...",
  "dependencyLockHash": "...",
  "command": "...",
  "outputHashes": {}
}
```

Không timestamp trong assessment hash.

---

## 14. Tái lập

- `README.md`;
- `requirements.lock.txt`;
- `setup.ps1`/`setup.sh`;
- `run_benchmark.ps1`/`.sh`;
- input/labels public theo licence;
- source locator cho restricted;
- `LICENSES.md`;
- `CITATION.cff` nếu công khai;
- manifest/hash;
- clean replay script.

Tiêu chí:
- cùng input/version → cùng assessment hash;
- không mạng sau cài;
- không API key/GPU;
- clean replay ở W2/W3 và W8.

---

## 15. Licence

- BYD/Pylontech: facts + locator; không PDF.
- Oxford: ODbL/DbCL; DOI + Birkl thesis; tách Oxford-derived cases.
- de la Vega: dataset CC BY 4.0; article CC BY-NC-ND; không dùng hình.
- BTO/BDO/QUDT: CC BY 4.0; attribution.
- CIRPASS: Apache 2.0 + NOTICE.
- Synthetic: đề xuất CC BY 4.0; code MIT; advisor chốt.
- Không tái phân phối 253,8 MB Oxford/1,3 GB de la Vega; dùng excerpt/hash.
- `LICENSES.md` per-file và ma trận compatibility.

---

## 16. Câu hỏi cho advisor

1. 8 bundle/20 finding có đủ?
2. de la Vega có derive được quantity cho R06?
3. Pylontech có datasheet gốc?
4. Có cần B-CIRPASS quantitative?
5. Có nên dùng Lecu subset?
6. Có cần reviewer thứ hai?
7. Có chấp nhận descriptive/CI thay hypothesis test?
