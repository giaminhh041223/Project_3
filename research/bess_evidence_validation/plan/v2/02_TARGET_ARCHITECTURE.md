# 02 — Target architecture v2

**Mục tiêu:** nâng v1 JSON-first rule engine thành kiến trúc lai: ontology pin + RDF claim graph + deterministic validation + coverage/abstention.

---

## 1. Kiến trúc tổng

```text
[Sources]
BTO/BattINFO/BDO TBox pins
datasheet / test report / dataset / CIRPASS mapping
        │
        ▼
[Authoring frontend: JSON/YAML]
asset / instance / claim / evidence / context / policy
        │
        ▼
[ABox builder]
RDF graph (named graphs):
  - tbox: bto, battinfo/bdo, qudt/prov
  - data: assets, instances, evidence
  - claims: claims, contexts, policies
  - results: assessments, coverage
        │
        ├── SHACL structural/semantic validation
        ├── SPARQL CQ/coverage queries
        ├── Python numeric/comparability rules
        └── v3-only external estimator (not v2)
        │
        ▼
[Report]
finding + rule/version + evidence + context + missing + abstain reason
        │
        ▼
[Benchmark]
real/synthetic, oracle/IAA, risk–coverage, ablation
```

---

## 2. TBox / ABox / claim graph

### 2.1. TBox

Mục tiêu: chỉ pin những gì dùng, không import toàn bộ.

| Namespace | Vai trò | Pin |
|---|---|---|
| BTO | Test method, hardware, calibration, environment | commit/tag |
| BDO/BattINFO | Cell/module/pack, electrode/electrolyte, quantity | commit/tag |
| QUDT/OM | Quantity/unit/dimension | release |
| PROV-O | Source/activity/derivation | W3C |
| SHACL | Shape/validation | W3C |
| `urn:bev:` | Application profile | v2 version |

Quy tắc:

- Không `owl:equivalentClass` chỉ vì nhãn giống.
- Không import toàn bộ EMMO closure; dùng subset snapshot.
- Mỗi mapping có:
  - source IRI;
  - target IRI/local term;
  - relation (`aligns`, `subClassOf`, `uses`);
  - definition;
  - version;
  - test;
  - reviewer.
- Ghi rõ mapping local vs exact IRI.

### 2.2. ABox

| Nhóm | Ví dụ |
|---|---|
| Asset model | `CellModel`, `ModuleModel`, `PackModel`, `StackModel` |
| Instance | `CellInstance(serial/lot)`, `ModuleInstance`, `PackInstance` |
| Test | `TestActivity`, `CalibrationActivity`, `SamplePreparation` |
| Evidence | `SourceDocument`, `MeasurementRecord`, `QualifiedMeasurement`, `DerivationRecord` |
| Context | `EnvironmentContext`, `TestContext`, `ComparisonPolicy` |
| Claim | `TechnicalClaim`, `DerivedClaim` |
| Result | `Assessment`, `Discrepancy`, `CoverageRecord` |

### 2.3. Claim graph

Mỗi claim tối thiểu:

```text
Claim
├── subject: Cell/Module/Pack/Stack instance
├── quantityKind: QUDT/BattINFO
├── quantityDefinition: nominal/rated/usable/limit/test-reference
├── value + unit (raw + normalized)
├── assertionType: published/measured/derived
├── claimUse: descriptive/comparison/quality-qualified
├── context
├── sourceEvidence
├── method/test ref (nếu measured)
├── algorithm/version (nếu derived)
└── uncertainty (optional)
```

Mỗi measurement:

```text
Measurement
├── test activity
├── instrument/equipment
├── calibration
├── sample/instance
├── conditions
├── raw data locator
└── source
```

---

## 3. Entity hierarchy

```text
BESS / System
  └── Stack / Rack
       └── Pack
            └── Module
                 └── Cell
                      └── ElectrochemicalCell
                           ├── PositiveElectrode
                           ├── NegativeElectrode
                           ├── Electrolyte
                           └── IonBridge/Separator
```

Quy tắc:

- `CellModel` ≠ `CellInstance`.
- `ModuleModel` ≠ `ModuleInstance`.
- `partOf` có source; không suy từ tên model.
- `series/parallel`, `cellCount`, `topology` chỉ khi có nguồn.
- `Pack` không suy trực tiếp từ cell test.
- `BESS` boundary chỉ khi có cấu hình/nguồn; không suy từ datasheet pack.
- Test cell/module/pack ghi rõ `measuredAtLevel`.

---

## 4. Evidence/provenance

### 4.1. SourceRef

```text
SourceRef
├── document
├── revision/version
├── hash
├── page/table/row/figure
├── url/path
└── retrievedAt
```

Mỗi value phải trỏ tới `SourceRef`; không chỉ document-level.

### 4.2. EvidenceProfile

| Profile | Yêu cầu |
|---|---|
| documented | source + locator + revision |
| reported-test | test id + method + sample + conditions + source |
| qualified-test | + equipment + calibration + uncertainty/accuracy |
| derivation | formula + inputs + units + algorithm/version |

### 4.3. PROV mapping

- `wasDerivedFrom`
- `used`
- `wasGeneratedBy`
- `wasAttributedTo`
- `generatedAtTime`

Dùng cho derived claim, algorithm, pipeline.

---

## 5. Validation layers

### 5.1. OWL

Chỉ dùng cho:

- class/property semantics;
- subclass/subproperty;
- domain/range;
- consistency của TBox/ABox;
- không dùng OWL để kết luận hồ sơ đúng/sai.

### 5.2. SHACL

Dùng cho:

- required fields;
- cardinality;
- datatype;
- unit presence;
- source locator;
- `claimUse`/`assertionType`;
- evidence profile structural;
- context completeness.

### 5.3. SPARQL

Dùng cho:

- CQ;
- comparability queries;
- coverage queries;
- conflict candidate retrieval;
- mapping validation.

### 5.4. Python rules

Dùng cho:

- numeric tolerance;
- comparability policy;
- conflict;
- unit conversion;
- coverage score;
- abstention gate;
- trace builder.

### 5.5. Numeric estimator — v3 only

v2 **không** chứa SoC/SoH estimator. Nếu v3 mở:

- estimator nằm ngoài core validation;
- input/output ghi `DerivedClaim`;
- bắt buộc algorithm/version/uncertainty/provenance;
- không để estimator tự sửa graph.

Trong v2, mọi quantity/claim SoC/SoH bị reject bởi test/SHACL.

---

## 6. Coverage/abstention

### 6.1. Coverage v2

Coverage theo **context profile**, không theo neighbor cell:

```text
coverage = weighted coverage of required context axes
           (chemistry, format, level, T, C-rate, SOC window, method)

`SOC window` ở đây là **điều kiện test** (khoảng SOC áp dụng cho phép đo), không phải quantity/estimate SoC. Quantity `StateOfCharge`/`StateOfHealth` bị cấm trong v2.
```

- Không dùng lifetime/behavior proxy.
- Không coi coverage là confidence.
- Coverage thấp → `insufficient_evidence` hoặc `abstain`.

### 6.2. Gate

- Policy theo test type.
- Threshold từ training/validation, không từ test.
- Lưu `coverage`, `threshold`, `abstainReason`.
- Đánh giá risk–coverage/AURC.

---

## 7. Versioning

- `profileVersion: bev-2.0.0`
- `ruleVersion: 2.0.0`
- BTO/BattINFO/BDO commit/tag.
- QUDT release.
- Case/label hash.
- Run manifest.
- Không “latest” trong code.

---

## 8. Interfaces

```bash
bev validate --bundle cases/B-001 --profile B3
bev benchmark --cases cases --split test --profiles B0 B0P B1 B2 B3
bev export-rdf --bundle ... --out ...
bev import-rdf --ttl ... --out ...
bev coverage --cases ... --policy ...
```

Yêu cầu:

- offline;
- không đọc labels;
- deterministic;
- exit code;
- JSON/Markdown report;
- no silent conversion.

---

## 9. Quality attributes

| Thuộc tính | Yêu cầu |
|---|---|
| Determinism | cùng input → cùng hash |
| Traceability | rule/version/policy/evidence/missing |
| Reversibility | raw value/transform log |
| Isolation | no network/labels |
| Compatibility | v1 test vẫn chạy |
| Extensibility | thêm rule/test không sửa core |
| Auditability | manifest/coverage/finding |

---

## 10. Không đưa vào v2

- SoC/SoH estimator.
- Time-series/BMS/charger.
- Thermal/electrochemical simulation.
- Full battery passport.
- LLM oracle.
- Automatic source ingestion.

Các phần này thuộc v3 hoặc external track.
