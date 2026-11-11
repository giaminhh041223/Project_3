# 02 — Mô hình bằng chứng và kiến trúc validator

**Trạng thái:** Draft v0.1  
**Mục đích:** đặc tả application profile, ngữ nghĩa bốn trạng thái, rule catalog và kiến trúc triển khai đủ chi tiết để có thể review độc lập và cài đặt.

---

## 1. Yêu cầu thiết kế

Mô hình phải:

1. Tái sử dụng BTO cho phương pháp thử, thiết bị, hiệu chuẩn, môi trường và trace data.
2. Tái sử dụng BattINFO/domain-battery cho đối tượng pin, cấu trúc và quantity kind.
3. Thêm lớp ứng dụng cho claim, evidence, context, policy và finding.
4. Không yêu cầu nạp toàn bộ EMMO closure để chạy validator.
5. Không tạo ra xung đột do các tiên đề EMMO toàn cục (đặc biệt inverse-functional unit).
6. Cho phép kiểm tra offline, tất định, có version.
7. Sinh output có thể đọc bởi người và máy.
8. Không che giấu missing data hoặc biến “khác” thành “mâu thuẫn”.

### 1.1. Quyết định kiến trúc cấp cao

| Quyết định | Lý do |
|---|---|
| Profile cục bộ, không hợp nhất toàn bộ ontology | Tránh import drift và chi phí suy diễn |
| OWL cho định nghĩa ngữ nghĩa, SHACL/rule cho kiểm tra đóng | Phù hợp với khác biệt open-world/closed-world |
| Không dùng reasoner consistency làm kết luận dossier | Đã thấy khác biệt owlrl/HermiT và typed overlay trong baseline BTO |
| Lưu raw value/unit tách khỏi normalized value | Bảo toàn truy vết và tránh chuẩn hóa không có căn cứ |
| Không dùng chung một unit individual cho nhiều claim | Tránh hệ quả inverse-functional của `hasMetrologicalReference` |
| Rule engine là hàm thuần, không gọi mạng | Tái lập và kiểm thử |
| Trace tối thiểu ở mức miền, không xây engine proof mới | Tận dụng ý tưởng evidence-carrying validation, giảm scope |

---

## 2. Các lớp ngữ nghĩa

### 2.1. Layer 0 — Vocabulary gốc

- BTO: method, sample/DUT, hardware, calibration, environment, parameters, trace.
- BattINFO/domain-battery: cell/module/pack, quantity kind, material/interface terms.
- EMMO: upper-level semantics khi thật cần.
- QUDT/OM: quantity kind, unit, dimension.
- PROV-O: source, activity, derivation.
- SHACL: shape/validation.

Không thêm `owl:equivalentClass` chỉ vì nhãn gần nhau. Mọi mapping phải có:
- nguồn;
- định nghĩa;
- IRI;
- version;
- mức tin cậy;
- test coherence/profile.

### 2.2. Layer 1 — Dossier và claim

Các lớp ứng dụng dự kiến (tên làm việc, namespace nháp `urn:bev:`; IRI chính thức sẽ được chốt sau review):

| Lớp | Vai trò | Ví dụ |
|---|---|---|
| `bev:Dossier` | Tập claim/evidence về một cấu hình | Hồ sơ BYD HVS 5.1 |
| `bev:TechnicalClaim` | Một phát biểu tham số | “Usable energy = 5.12 kWh” |
| `bev:ClaimSet` | Nhóm claim cùng query/context | So sánh datasheet với test record |
| `bev:ComparisonContext` | Chữ ký điều kiện so sánh | 25 °C, 0.2C, 100% DOD |
| `bev:ComparisonPolicy` | Quy tắc tương đương/dung sai | Nhiệt độ exact; C-rate ±0.02C |
| `bev:EvidenceRequirement` | Yêu cầu bằng chứng tối thiểu | Measured cần test + method + equipment |
| `bev:ValidationFinding` | Kết quả kiểm tra | R08, `not_comparable` |
| `bev:ValidationTrace` | Chuỗi giải thích | Input, path, evidence, missing |

### 2.3. Layer 2 — Evidence

| Lớp | Vai trò | Trường bắt buộc tối thiểu |
|---|---|---|
| `bev:EvidenceItem` | Lớp cha | ID, type, source, locator |
| `bev:SourceDocument` | Datasheet, report, protocol | publisher/model/revision/locator/hash |
| `bev:MeasurementEvidence` | Kết quả đo | test ID, method, equipment, sample, conditions, raw/summary |
| `bev:DerivationEvidence` | Giá trị tính toán | formula, inputs, units, assumptions |
| `bev:CalibrationEvidence` | Hiệu chuẩn | instrument, date/validity, certificate/source |
| `bev:AssertionSupport` | Quan hệ evidence–claim | role, scope, condition, note |

`AssertionSupport` cho phép một evidence:
- `supports`;
- `contradicts`;
- `contextualizes`;
- `derives`.

Một evidence có thể hỗ trợ claim ở cấp này nhưng không hỗ trợ claim ở cấp khác. Do đó support phải có `appliesToLevel` và `appliesToSubject`.

### 2.4. Layer 3 — Rule và finding

`bev:Rule` có:
- `ruleId`;
- `ruleVersion`;
- `ruleType` ∈ {structural, semantic, entity, provenance, evidence, comparability, conflict};
- `severity` ∈ {blocking, error, warning, info};
- `description`;
- `appliesTo`;
- `requiredInputs`;
- `policyId` nếu có;
- `source`/justification.

`bev:ValidationFinding` có:
- `findingId`;
- `ruleId`, `ruleVersion`;
- `caseId`, `focusClaimId`;
- `status`;
- `severity`;
- `checkedPath`;
- `expected`;
- `actual`;
- `inputRefs`;
- `evidenceRefs`;
- `missingRefs`;
- `explanation`;
- `traceHash`.

---

## 3. Thuộc tính claim tối thiểu

| Thuộc tính | Kiểu | Bắt buộc | Ghi chú |
|---|---|---|---|
| `claimId` | IRI/local ID | Có | Không dùng tên file làm ID thực thể |
| `subject` | IRI | Có | Cell/module/pack/BESS hoặc research group |
| `subjectLevel` | enum | Có | `cell`, `module`, `pack`, `stack`, `system`, `sample` |
| `quantityKind` | IRI | Có | QUDT/BattINFO/EMMO term đã khóa |
| `parameterDefinition` | IRI/text | Có | Nominal, measured, rated, usable... |
| `rawValue` | literal + datatype | Có | Giữ nguyên giá trị nguồn |
| `rawUnitText` | string | Có | Không chuẩn hóa cưỡng bức |
| `unitIri` | IRI | Khuyến nghị | QUDT/OM; không bắt buộc nếu chưa xác định |
| `normalizedValue` | literal | Không | Chỉ khi có transform xác định |
| `normalizedUnit` | IRI | Không | Phải có transform ID |
| `assertionType` | enum | Có | `published`, `measured`, `derived` |
| `context` | IRI | Có | Trỏ tới `ComparisonContext` |
| `sourceEvidence` | IRI | Có | Tối thiểu một evidence hoặc `missing` có lý do |
| `validFrom` / `validTo` | date | Không | Dùng khi policy yêu cầu |
| `note` | string | Không | Không dùng để thay thế trường bắt buộc |

### 3.1. Quy ước giá trị và đơn vị

- Không dùng `emmo:hasMeasurementUnit` trong core profile nếu có nguy cơ kích hoạt inverse-functional toàn cục.
- Lưu `rawUnitText` và `unitIri` như metadata của claim.
- Chỉ tạo normalized value khi:
  1. quantity kind đã xác định;
  2. unit dimension tương thích;
  3. transform có ID;
  4. raw value được giữ;
  5. lịch sử transform được lưu.
- Không chuyển Ah ↔ kWh nếu thiếu điện áp và định nghĩa phép tính.
- Không đổi °C ↔ K nếu chưa xác định đại lượng là nhiệt độ tuyệt đối hay chênh lệch.

### 3.2. Entity level

Thứ bậc làm việc:

```text
system (BESS)
  └── stack / rack
       └── pack
            └── module
                 └── cell
```

Quy tắc:
- Một claim ở cấp X chỉ được dùng làm bằng chứng trực tiếp cho claim cùng cấp X, trừ khi có `ScaleUpEvidence`.
- Quan hệ `partOf` phải có nguồn; không suy ra từ tên model.
- BYD HVS 5.1 là `pack/stack` theo datasheet, không phải cell.
- Oxford record là `cell`/research sample, không phải pack.
- Không nối cell Oxford vào pack BYD.

---

## 4. Evidence adequacy policy

### 4.1. Ma trận tối thiểu

| Loại claim | Evidence tối thiểu | Evidence có thể bổ sung | Kết luận nếu thiếu |
|---|---|---|---|
| `published` | Tài liệu chính thức của nhà sản xuất/tổ chức, có model, revision, locator | Test report, independent measurement | `insufficient_evidence` nếu không có nguồn chính thức |
| `measured` | Test record có sample, method, equipment, conditions, raw/summary, source | Calibration, environmental log, independent replicate | `insufficient_evidence` nếu thiếu bất kỳ trường bắt buộc |
| `derived` | Derivation record có formula, inputs, units, assumptions, source | Independent recomputation | `insufficient_evidence` nếu thiếu input/trace |
| `validated/verified` | Chỉ dùng nếu có protocol và kết quả kiểm chứng tương ứng | — | Không dùng trong MVP nếu chưa có định nghĩa |

### 4.2. Quy tắc loại bằng chứng

1. Datasheet chỉ đủ cho claim `published`.
2. Một measured claim không được “nâng cấp” thành published chỉ vì nhà sản xuất công bố.
3. Một published claim không được coi là measured chỉ vì có số cụ thể.
4. Test record cell không đủ cho claim pack/BESS nếu không có scale-up evidence.
5. Derivation không đủ nếu thiếu một input hoặc unit.
6. “Không tìm thấy nguồn” là `insufficient_evidence`, không phải `inconsistent`.
7. Hai nguồn khác nhau không tự động là mâu thuẫn; phải qua comparability.

### 4.3. Không dùng confidence score tùy ý

MVP không có `confidence: 0.87`. Nếu cần độ tin cậy:
- dùng `evidenceType` + `requirementMet`;
- dùng `measurementUncertainty` nếu nguồn cung cấp;
- dùng `reviewStatus` nếu có người duyệt;
- mọi scoring phải có định nghĩa và calibration, không đưa vào core khi chưa có.

---

## 5. Comparison context

### 5.1. Context signature

| Trục | Bắt buộc cho so sánh | Kiểu | Ghi chú |
|---|---|---|---|
| Subject ID + level | Có | IRI + enum | Khác cấp → không so sánh |
| Quantity kind | Có | IRI | Phải tương thích dimension |
| Parameter definition | Có | IRI/text | Nominal vs measured vs usable |
| Method/test family | Có | IRI/text | Capacity check, cycling, OCV... |
| Temperature | Có nếu ảnh hưởng policy | value + unit | Không tự mặc định 25 °C |
| C-rate/current | Có nếu ảnh hưởng policy | value + unit | Không suy từ tên cell |
| Voltage window | Có nếu ảnh hưởng policy | range | |
| SOC window | Có nếu ảnh hưởng policy | range | |
| Cycle/age/history | Có nếu ảnh hưởng policy | value/date | |
| Equipment/calibration | Theo policy | IRI | |
| Sample/preparation | Theo policy | IRI/text | |
| Environment | Theo policy | context | |

### 5.2. Policy tương đương

Mỗi trục có một trong các policy:

- `exact`;
- `tolerance` (absolute/relative);
- `category-map`;
- `not-required`;
- `unknown`.

Kết quả:

```text
Nếu bất kỳ trục bắt buộc nào unknown
    → insufficient_evidence
Nếu bất kỳ trục bắt buộc nào mismatch ngoài tolerance
    → not_comparable
Nếu tất cả trục bắt buộc khớp
    → comparable
```

**Không có default tolerance toàn cục.** Mỗi ngưỡng phải:
- lấy từ tiêu chuẩn/tài liệu;
- hoặc là quyết định chuyên gia có ghi ngày/người;
- hoặc là giả định của case synthetic được ghi rõ.

### 5.3. Conflict

Chỉ kiểm tra conflict khi:

1. hai claim cùng subject;
2. cùng quantity kind và parameter definition;
3. `comparable = true`;
4. cả hai có giá trị và đơn vị xác định.

Công thức làm việc:

```text
conflict nếu |normalized(a) - normalized(b)| > tolerance(policy, quantity)
```

Nếu không thể chuẩn hóa an toàn → `insufficient_evidence`.
Nếu context khác → `not_comparable`, không phải `inconsistent`.
Nếu hai nguồn mâu thuẫn trong cùng context → `inconsistent`; không tự chọn nguồn đúng.

---

## 6. Rule catalog v0.1

### 6.1. Tám rule lõi

| ID | Tên | Loại | Điều kiện kiểm tra | Status khi vi phạm | Đầu ra |
|---|---|---|---|---|---|
| R01 | `CLAIM-FIELDS` | structural | Claim có subject, level, quantity kind, raw value, raw unit, assertion type, source/evidence | `inconsistent` (profile violation) hoặc `insufficient_evidence` nếu thiếu dữ liệu | Danh sách trường thiếu/sai |
| R02 | `UNIT-DIMENSION` | semantic | Unit dimension tương thích quantity kind; không so sánh khác dimension | `inconsistent`; `insufficient_evidence` nếu không xác định unit | Dimension/quantity quan sát và kỳ vọng |
| R03 | `ENTITY-SCOPE` | entity | Claim và evidence cùng cấp, hoặc có scale-up evidence; subject không mơ hồ | `inconsistent` nếu gán sai cấp; `insufficient_evidence` nếu không xác định | Subject/level/đường quan hệ |
| R04 | `PROVENANCE` | provenance | Evidence có source, locator, revision/hash; claim trỏ tới evidence | `insufficient_evidence` nếu thiếu nguồn | Evidence ID, locator, phần thiếu |
| R05 | `EVIDENCE-ADEQUACY` | evidence | Evidence type và trường bắt buộc đủ cho `assertionType` | `insufficient_evidence` nếu thiếu; `inconsistent` nếu evidence type xung đột rõ | Requirement matrix, missing fields |
| R06 | `CONTEXT-COMPLETE` | comparability | Context có đủ trục bắt buộc cho phép so sánh | `insufficient_evidence` nếu unknown | Context signature và trục thiếu |
| R07 | `COMPARABLE` | comparability | Context khớp policy; cùng subject/quantity/parameter | `not_comparable` nếu mismatch; `insufficient_evidence` nếu unknown | Policy, mismatch, tolerance |
| R08 | `CONFLICT` | conflict | Trong cùng comparable context, chênh lệch vượt tolerance | `inconsistent` nếu vượt; `consistent_with_checked_rules` nếu không | Giá trị, đơn vị, tolerance, evidence |

### 6.2. Rule mở rộng có điều kiện

| ID | Tên | Khi nào dùng | Ghi chú |
|---|---|---|---|
| R09 | `CROSS-LEVEL-SCALING` | Khi có claim pack/BESS dựa trên cell/module test | Cần `ScaleUpEvidence`; nếu không có → `insufficient_evidence` hoặc `inconsistent` theo policy |
| R10 | `NORMALIZATION-TRACE` | Khi có chuyển đổi đơn vị/giá trị | Bắt buộc raw, transform ID, formula, output |
| R11 | `EVIDENCE-ACTION` | Khi trả `insufficient_evidence` | Sinh missing evidence/field có thể hành động |
| R12 | `REPORT-ROLLUP` | Khi cần báo cáo tổng hợp | Không dùng để che finding lẻ |

### 6.3. Rule template

Mỗi rule phải có file/record:

```yaml
ruleId: R07
version: 0.1.0
type: comparability
severity: error
description: "Hai claim chỉ so sánh khi context khớp policy"
appliesTo: [TechnicalClaim]
requiredInputs: [subject, subjectLevel, quantityKind, parameterDefinition, context]
policy: comparison-policy-v0
statusOnMissing: insufficient_evidence
statusOnMismatch: not_comparable
source: "domain decision / standard / expert review"
tests:
  positive: [case-...]
  negative: [case-...]
  boundary: [case-...]
```

---

## 7. Ngữ nghĩa bốn trạng thái

### 7.1. Định nghĩa

Cho một kiểm tra `c` trên claim `a` với rule `r` và policy `p`:

- **`consistent_with_checked_rules`**: mọi input bắt buộc có mặt; rule không phát hiện vi phạm; evidence đủ theo `p`.
- **`inconsistent`**: có vi phạm rule xác định (structural/semantic/entity/conflict) với evidence đủ để kết luận vi phạm.
- **`insufficient_evidence`**: thiếu input/evidence/condition cần thiết để chạy rule hoặc để kết luận; không đủ để nói vi phạm.
- **`not_comparable`**: không phải lỗi dữ liệu; hai claim không đủ điều kiện so sánh theo policy.

### 7.2. Quy tắc ưu tiên

`not_comparable` **không** bị đổi thành `inconsistent` chỉ vì hai giá trị khác nhau.
`insufficient_evidence` **không** bị đổi thành `consistent` chỉ vì chưa tìm thấy lỗi.
`inconsistent` phải có rule và evidence cụ thể; không dùng “trông sai”.

### 7.3. Tổng hợp báo cáo

Không ép toàn bộ dossier vào một nhãn duy nhất. Report có:

- `findings[]` theo rule/claim;
- `claimSummaries[]` theo claim;
- `caseSummary` chỉ là thống kê có quy tắc:
  - có ít nhất một `inconsistent` → dossier có vi phạm;
  - không có inconsistent nhưng có `insufficient_evidence` → chưa đủ kết luận;
  - chỉ có `not_comparable` → không có kết luận so sánh;
  - tất cả consistent → consistent trong phạm vi rule.
- `coverage`: rule nào đã chạy, rule nào không áp dụng, rule nào thiếu input.

---

## 8. Finding và proof trace

### 8.1. JSON schema mức cao

```json
{
  "findingId": "F-...",
  "caseId": "C-...",
  "ruleId": "R07",
  "ruleVersion": "0.1.0",
  "status": "not_comparable",
  "severity": "error",
  "focus": {
    "claimId": "claim-...",
    "path": "bev:context/bev:temperature"
  },
  "checks": [
    {
      "field": "temperature",
      "operator": "within-tolerance",
      "expected": "25 °C",
      "actual": "15 °C",
      "result": "mismatch"
    }
  ],
  "inputs": ["claim-a", "claim-b", "policy-p1"],
  "evidence": ["doc-byd", "test-oxford"],
  "missing": [],
  "explanation": "Hai claim khác nhiệt độ thử ngoài tolerance; không đủ điều kiện so sánh trực tiếp.",
  "traceHash": "sha256:..."
}
```

### 8.2. Trace tối thiểu

Trace phải trả lời được:

1. Rule nào chạy?
2. Input nào được dùng?
3. Field/path nào kiểm tra?
4. Giá trị nào quan sát được?
5. Evidence nào hỗ trợ?
6. Thiếu gì?
7. Kết luận bị giới hạn bởi gì?

Không cần chứng minh toàn bộ SHACL satisfaction trace như Fierro (2026). Nếu muốn, ghi rõ trace này là **domain-level explanation**, không phải proof-carrying validation đầy đủ.

### 8.3. Trace hash

- Hash trên canonical JSON của finding (không gồm timestamp).
- Dùng để kiểm tra output không bị sửa.
- Không dùng hash làm chữ ký số.

---

## 9. Kiến trúc triển khai

```text
[1] Dossier bundle (YAML/CSV + source metadata)
        │
        ▼
[2] Ingest & schema check
        │  - JSON Schema / YAML schema
        │  - immutable input hash
        ▼
[3] RDF builder
        │  - bev: claims/evidence/context
        │  - BTO/BattINFO references
        │  - no network
        ▼
[4] Validation
        ├── SHACL: structural rules R01/R04
        ├── SPARQL/Python: R02/R03/R05/R06/R07/R08
        ├── optional R09/R10
        └── trace builder
        ▼
[5] Report
        ├── findings.json
        ├── report.md
        ├── coverage.json
        └── run-manifest.json
        ▼
[6] Benchmark harness
        ├── compare with oracle
        ├── metrics by rule/stratum
        └── export CSV
```

### 9.1. Thành phần code dự kiến

```text
src/bev/
├── ingest/
│   ├── bundle.py
│   └── schema.py
├── model/
│   ├── namespaces.py
│   ├── builder.py
│   └── context.py
├── rules/
│   ├── r01_fields.py
│   ├── r02_units.py
│   ├── r03_entity.py
│   ├── r04_provenance.py
│   ├── r05_evidence.py
│   ├── r06_context.py
│   ├── r07_comparability.py
│   └── r08_conflict.py
├── report/
│   ├── finding.py
│   └── render.py
├── cli.py
└── version.py
```

- `pytest` cho unit/integration.
- `pyshacl` cho shapes.
- `rdflib` cho graph.
- `pyyaml`/`jsonschema` cho bundle.
- Không thêm dependency nặng nếu không cần.
- Không gọi API/mạng trong test.

### 9.2. CLI dự kiến

```bash
python -m bev validate \
  --bundle data/cases/C-001/input \
  --profile profiles/bev-0.1.0 \
  --out results/C-001 \
  --format json

python -m bev benchmark \
  --cases data/cases \
  --split test \
  --out results/benchmark
```

Yêu cầu:
- exit code 0 = chạy xong, không nhất thiết hồ sơ hợp lệ;
- exit code 2 = input lỗi;
- exit code 3 = lỗi nội bộ;
- không tự sửa input.

---

## 10. Tích hợp BTO và BattINFO

### 10.1. BTO

- Dùng BTO để mô tả test activity: method, sample, hardware, calibration, environment, parameters, trace.
- Không cần nạp toàn bộ BTO import closure để validate dossier.
- Tạo `bto_ref` snapshot tối thiểu, có commit/hash.
- Claim `measured` phải trỏ tới một test activity/BTO record nếu có.
- Nếu test record chỉ có metadata, chỉ kết luận ở mức metadata, không kết luận chất lượng phép đo.

### 10.2. BattINFO/domain-battery

- Dùng class/quantity kind cho cell/module/pack và đại lượng.
- Không tạo `Cell1` từ tên file.
- Không dùng chung unit individual giữa các claim.
- Không khai báo equivalentClass nếu chưa kiểm coherence.
- Nếu BattINFO 0.8 còn rc/draft, pin commit và ghi rõ.

### 10.3. Bảng mapping

Mỗi mapping phải có:

| Source term | Target term | Quan hệ | Định nghĩa | Version/commit | Test |
|---|---|---|---|---|---|
| BTO method | `bev:TestActivity` reference | uses | Phương pháp thử | BTO commit | CQ2/CQ5 |
| BattINFO quantity | `bev:quantityKind` | aligns | Đại lượng | BTO/BattINFO pin | R02 |
| BTO calibration | `bev:CalibrationEvidence` | supports | Hiệu chuẩn | BTO commit | R05 |
| PROV activity | `bev:DerivationEvidence` | wasGeneratedBy | Nguồn gốc | PROV-O | R10 |
| QUDT unit | `bev:unitIri` | aligns | Đơn vị | QUDT version | R02 |

Không dùng mapping bảng làm bằng chứng thay cho test.

---

## 11. Kiểm chứng chính mô hình

Artifact phải tự kiểm tra:

1. **Syntax:** tất cả TTL parse được; SHACL shapes parse được.
2. **Profile tests:** mỗi class/property có ví dụ hợp lệ và không hợp lệ.
3. **Negative tests:** graph thiếu source, sai cấp, sai đơn vị, context khác phải fail đúng rule.
4. **Determinism:** cùng input → cùng finding hash.
5. **Isolation:** validator không đọc oracle, không truy cập mạng.
6. **Version check:** profile/rule/ontology version khớp manifest.
7. **Coverage:** mỗi rule có ít nhất 1 case positive, 1 negative, 1 boundary/unknown.

### 11.1. Không kiểm chứng gì

- Không chứng minh graph nhất quán OWL toàn cục.
- Không chứng minh mọi lớp EMMO thỏa mãn.
- Không chứng minh phép đo vật lý đúng.
- Không chứng minh dữ liệu nguồn là sự thật.

---

## 12. Các quyết định cần reviewer phản biện

1. Tách `rawValue`/`normalizedValue` và không dùng `emmo:hasMeasurementUnit` có làm mất interoperability không?
2. `not_comparable` có nên là status của finding hay của comparison query?
3. Evidence adequacy matrix có quá đơn giản cho measured claims không?
4. Có nên dùng SHACL cho R01/R04 và Python cho R05–R08, hay tất cả nên ở một lớp?
5. Có cần `ScaleUpEvidence` ngay từ MVP hay để R09 ngoài core?
6. Trace tối thiểu có đủ cho RQ4, hay cần formal proof trace?
7. Làm thế nào tránh “rule viết ra để validator luôn đúng”?
8. Có nên lưu context như một graph con thay vì object phẳng?
