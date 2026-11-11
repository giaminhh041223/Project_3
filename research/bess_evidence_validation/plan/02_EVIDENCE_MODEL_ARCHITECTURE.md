# 02 — Mô hình bằng chứng và kiến trúc validator v1.0

**Trạng thái:** Chốt sau 4 review  
**Đối tượng:** structured battery claim bundle  
**Mục đích:** đặc tả assessment algebra, evidence profile, comparability, rule engine và kiến trúc JSON-first.

---

## 1. Quyết định thiết kế

| Quyết định | Lý do |
|---|---|
| Canonical input YAML/JSON | Một engine, giảm status drift |
| RDF/TTL là profile/export; 1 bundle RDF-authored | Giữ ontology có vai trò, không decorative |
| Một Python rule engine | Không hai nguồn finding |
| Finding/assessment tách loại | Bốn status không phải phân hoạch mọi record |
| Không roll-up bundle | Tránh che finding |
| `claimUse` + `evidenceProfile` tính từ evidence | Tránh self-declared adequacy |
| QUDT unit IRI trên claim | Không dùng EMMO unit object property |
| `not_comparable` chỉ R05 | Không dùng cho claim check |
| Coverage gap không có status | Tránh ép mọi record vào bốn nhãn |
| Không temporal rule trong MVP | `validFrom/To` không dùng thì bỏ |
| Domain explanation, không proof | Tránh trùng Fierro 2026 |

---

## 2. Layers

```text
Vocabulary: BTO, BDO/BattINFO, QUDT, PROV-O
Profile:    bev:Dossier/Claim/Evidence/Context/Policy
Input:      assets.yaml + claims.yaml + evidence.yaml + comparison_groups.yaml
Engine:     one Python rule engine
Output:     assessments.json + report.md + coverage.json
Export:     TTL/RDF + SHACL (structural)
```

Namespace nháp: `urn:bev:`; persistent IRI chưa chốt. Không tự tạo w3id.

---

## 3. Claim model

| Trường | Kiểu | Bắt buộc | Ghi chú |
|---|---|---|---|
| `claimId` | ID/IRI | Có | Ổn định |
| `subject` | asset ID | Có | Phải có trong `assets.yaml` |
| `quantityKind` | QUDT IRI | Có | `quantitykind:Energy` |
| `quantityDefinition` | enum | Có | `nominal`, `rated`, `usable`, `limit`, `test-reference` |
| `rawValue` | number | Có | Giá trị nguồn |
| `rawUnitText` | string | Có | Không cưỡng bức |
| `unitIri` | QUDT unit IRI | Có nếu so sánh | `unit:KiloW-HR` |
| `assertionType` | enum | Có | `published`, `measured`, `derived` |
| `claimUse` | enum | Có | `descriptive`, `comparison`, `quality-qualified` |
| `contextId` | ID | Có | Trỏ context |
| `sourceEvidence` | array | Có | Ít nhất 1 hoặc missing reason |
| `uncertainty` | object | Không | value/unit/type |
| `derivedFrom` | array | Nếu derived | Input IDs |

### 3.1. Tách ba khái niệm

- `assertionType`: nguồn gốc — published/measured/derived.
- `quantityDefinition`: nghĩa đại lượng — nominal/rated/usable/limit/test-reference.
- `claimUse`: mục đích kiểm tra — descriptive/comparison/quality-qualified.

Ví dụ: “usable energy 5,12 kWh công bố” có:
- assertionType = published;
- quantityDefinition = usable;
- claimUse = comparison (nếu so sánh) hoặc descriptive.

Không đưa `measured`/`derived` vào `quantityDefinition` để tránh trùng.

### 3.2. Assets

`assets.yaml`:

```yaml
assets:
  - id: asset:byd-hvs-5.1
    level: stack
    partOf: null
    source: ev-byd-datasheet
  - id: asset:byd-hvs-module
    level: module
    partOf: asset:byd-hvs-5.1
    source: ev-byd-datasheet
```

R03 cross-check `subject`/level với `partOf`. Không suy cấp chỉ từ tên.

---

## 4. Evidence model

| Loại | Trường tối thiểu | Evidence profile |
|---|---|---|
| `SourceDocument` | publisher, doc, revision, locator, hash | `documented` |
| `MeasurementRecord` | testId, subject, quantity, method, source, conditions | `reported-test` |
| `QualifiedMeasurement` | + equipment, calibration, sample, procedure | `qualified-test` |
| `DerivationRecord` | formula, inputs, units, assumptions, source | `derivation` |
| `CalibrationRecord` | instrument, validity, certificate, source | hỗ trợ qualified |

### 4.1. Evidence profile

`evidenceProfile ∈ {none, documented, reported-test, qualified-test, derivation}`

Profile được **tính từ evidence**, không do claim tự khai. Nếu có nhiều evidence, lấy profile cao nhất nhưng ghi tất cả; evidence không hỗ trợ claim không được tính.

### 4.2. Yêu cầu theo claimUse

| claimUse | Yêu cầu tối thiểu | Calibration |
|---|---|---|
| `descriptive` | documented (published) / reported-test (measured) / derivation (derived) | Không |
| `comparison` | documented/reported-test/derivation + context | Không |
| `quality-qualified` | qualified-test | Có |

Nếu claim nằm trong `comparisonGroup`, `effectiveUse = max(claimUse, comparison)`. Không được hạ xuống descriptive để pass R04.

### 4.3. Oxford và 740 mAh

- 740 mAh là thông tin **declared** từ README, không phải measurement.
- `ExampleDC` là measurement record cấp cell; `claimUse=comparison` nếu so sánh, nhưng không `quality-qualified` vì thiếu calibration.
- Không tạo capacity/SoH đầy đủ từ `q`.

### 4.4. Unit allowlist

`kWh`, `Wh`, `Ah`, `V`, `A`, `°C`, `K`, `kg`, `mm`, `%`, `cycle`, `W`, `Ω`.

- Unit ngoài allowlist → insufficient, trừ khi có mapping đã kiểm.
- Convert chỉ khi dimension tương thích, transform ID, raw value giữ.
- Không Ah↔kWh nếu thiếu điện áp.
- Không °C↔K nếu chưa rõ absolute/delta.

---

## 5. Context/comparability

### 5.1. Context signature

Các trục:
- subject + level;
- quantityKind;
- quantityDefinition;
- method/test family;
- temperature;
- C-rate/current;
- voltage window;
- SOC window;
- age/cycle;
- equipment/sample nếu qualified.

Trục bắt buộc theo **policy theo quantity/quantityDefinition**, không theo claim.

### 5.2. Policy

- exact;
- tolerance;
- category-map;
- not-required;
- unknown.

Không default toàn cục. Tolerance phải có source/expert decision/synthetic assumption.

### 5.3. R05

- comparable: context khớp policy;
- not_comparable: mismatch ngoài tolerance;
- unknown: thiếu trục bắt buộc.

Không transitive. Chỉ so trong `comparisonGroup`.

### 5.4. R06 conflict

Chỉ chạy khi R05 comparable. Nếu có uncertainty, dùng uncertainty; nếu không, dùng tolerance policy. Không coi mọi chênh lệch là conflict.

---

## 6. Assessment algebra

### 6.1. Coverage

`evaluated`, `not_applicable`, `not_selected`.

Coverage không phải status.

### 6.2. Record types

| Record | Rule | Outcome/comparability | Status |
|---|---|---|---|
| Claim assessment | R01–R04 | outcome pass/fail/unknown | consistent/inconsistent/insufficient |
| Comparability assessment | R05 | comparability comparable/not_comparable/unknown | consistent/not_comparable/insufficient |
| Conflict assessment | R06 | outcome pass/fail/unknown (chỉ comparable) | consistent/inconsistent/insufficient |
| Coverage gap | bất kỳ | — | null |

### 6.3. Bảng chiếu

```text
Claim:
  evaluated + pass    -> consistent_with_checked_rules
  evaluated + fail    -> inconsistent
  evaluated + unknown -> insufficient_evidence
  not_applicable      -> no status, coverage gap
  not_selected        -> no status, coverage gap

Comparability:
  evaluated + comparable     -> consistent_with_checked_rules
  evaluated + not_comparable -> not_comparable
  evaluated + unknown        -> insufficient_evidence

Conflict:
  evaluated + pass    -> consistent_with_checked_rules
  evaluated + fail    -> inconsistent
  evaluated + unknown -> insufficient_evidence
  not_applicable (not comparable) -> no status, coverage not_applicable
```

Bảng này **toàn phần** cho mọi record type. Không có `status` bắt buộc trên coverage gap.

### 6.4. Không roll-up

Report:

```json
{
  "flags": {
    "hasInconsistent": false,
    "hasInsufficient": true,
    "hasNotComparable": false,
    "coverageComplete": false
  },
  "counts": {"consistent": 0, "inconsistent": 0, "insufficient": 0, "notComparable": 0},
  "coverage": {"evaluated": 0, "notApplicable": 0, "notSelected": 0}
}
```

Không có `bundleStatus`.

---

## 7. Pair universe và identity

- `comparison_groups.yaml` khai báo nhóm cặp:
  - groupId;
  - subject;
  - quantityKind;
  - quantityDefinition;
  - context policy;
  - claimIds.
- Chỉ sinh cặp trong group; không all-pairs.
- Không transitive/closure.
- Canonical orientation: sort claimId; left/right.
- Một R05 assessment/cặp; một R06 nếu comparable.
- `assessmentId = hash(bundleId, ruleId, left, right, policyId, ruleVersion)`.
- Duplicate cặp bị lỗi schema.

---

## 8. Rule catalog

### 8.1. MVP 6

| ID | Rule | Khi nào | Status |
|---|---|---|---|
| R01 | `CLAIM-FIELDS` | Mọi claim | Thiếu field → insufficient; field invalid/duplicate → inconsistent; đủ → consistent |
| R02 | `UNIT-DEFINITION` | Có unit/quantity | Dimension/definition mismatch → inconsistent; unknown → insufficient; đúng → consistent |
| R03 | `ENTITY-SCOPE` | Có subject/asset | partOf/level mismatch → inconsistent; unknown → insufficient; khớp → consistent |
| R04 | `EVIDENCE-ADEQUACY` | Mọi claim | Profile < requirement → insufficient; đủ → consistent; **không bao giờ inconsistent** |
| R05 | `COMPARABILITY` | Comparison group | comparable/not_comparable/unknown |
| R06 | `CONFLICT` | R05 comparable | Vượt tolerance/uncertainty → inconsistent; không → consistent; thiếu số → insufficient |

### 8.2. Target 2

| ID | Rule | Khi nào |
|---|---|---|
| R07 | `PROVENANCE` | Source/revision/locator/metadata conflict; metadata conflict có thể inconsistent |
| R08 | `CONTEXT` | Context completeness tách khỏi R05; missing → insufficient |

R07/R08 không triển khai trước MVP.

### 8.3. Không dùng

- R09 cross-level scaling: ngoài scope; R03 chỉ phát hiện mismatch, không suy scale.
- R10 normalization: ngoài scope; mọi derive phải có record riêng, không rule.

---

## 9. Finding/assessment schema

```json
{
  "assessmentId": "A-...",
  "bundleId": "B-001",
  "recordType": "comparability_assessment",
  "ruleId": "R05",
  "ruleVersion": "1.0.0",
  "coverage": "evaluated",
  "outcome": null,
  "comparability": "not_comparable",
  "status": "not_comparable",
  "severity": "error",
  "leftClaim": "claim-a",
  "rightClaim": "claim-b",
  "comparisonGroupId": "CG-1",
  "checks": [
    {
      "axis": "temperature",
      "operator": "within-tolerance",
      "expected": "25 °C",
      "actual": "15 °C",
      "result": "mismatch"
    }
  ],
  "policyId": "policy-1",
  "evidence": ["ev-byd"],
  "missing": [],
  "ruleSource": "...",
  "policySource": "...",
  "explanation": "Khác nhiệt độ ngoài tolerance; không so sánh trực tiếp.",
  "assessmentHash": "sha256:..."
}
```

- `status` nullable chỉ cho coverage gap.
- `outcome` nullable cho comparability.
- `comparability` nullable cho claim/conflict.
- Hash chỉ trên structured fields, **không** gồm explanation.
- `ruleSource`/`policySource` bắt buộc.

### 9.1. Explanation

Trace phải trả lời:
- rule/version;
- coverage;
- input IDs;
- axis/path;
- expected/actual;
- evidence;
- missing;
- policy;
- giới hạn.

Không gọi là proof.

---

## 10. Kiến trúc

```text
src/bev/
├── ingest/bundle.py, schema.py
├── model/claim.py, evidence.py, asset.py, context.py
├── rules/r01_fields.py
│        r02_units.py
│        r03_entity.py
│        r04_evidence.py
│        r05_comparability.py
│        r06_conflict.py
├── report/assessment.py, render.py
├── rdf/export.py, roundtrip.py
├── cli.py
└── version.py
```

- Python 3.12.
- `rdflib`, `pyyaml`, `jsonschema`, `pytest`; `pyshacl` optional.
- Không BTO import closure runtime.
- Không network/oracle read.
- RDF-authored bundle `B-00-rdf` dùng cùng claims; round-trip input + assessment fields.
- SHACL export R01/R04; cross-check optional, không phải engine thứ hai.

### 10.1. CLI

```bash
python -m bev validate --bundle cases/B-001/input --out results/B-001
python -m bev benchmark --cases cases --split test --out results/benchmark
python -m bev export-rdf --bundle cases/B-00-rdf/input --out results/B-00-rdf.ttl
```

Exit: 0 run done; 2 input error; 3 internal.

---

## 11. Mapping

| Source | Target | Test |
|---|---|---|
| BTO method/calibration | `bev:testMethod`, `QualifiedMeasurement` | R04 |
| BDO quantity | `quantityKind` | R02 |
| QUDT unit | `unitIri` | R02 |
| PROV activity | `DerivationRecord` | R04 |
| BTO sample/hardware | `evidence` | source-locator audit |

Mapping precision: 20 mappings, independent review; report correct/total and unmapped reasons.

---

## 12. Test suite

1. Schema valid/invalid.
2. R01 missing vs invalid.
3. R02 unit allowlist/dimension.
4. R03 partOf mismatch.
5. R04 profile < use.
6. R05 comparable/not/unknown.
7. R06 only comparable.
8. Pair symmetry.
9. Duplicate pair.
10. Coverage gap has null status.
11. Claim use cannot downgrade if in comparison group.
12. RDF round-trip input/assessment.
13. Deterministic hash.
14. No oracle read.
15. No network.

### 12.1. Không kiểm

- OWL consistency toàn cục.
- Mọi lớp EMMO coherent.
- Phép đo vật lý đúng.
- Nguồn là sự thật.

---

## 13. Giới hạn

- Không ingestion/annotation.
- Không temporal revision.
- Không uncertainty propagation đầy đủ; chỉ dùng nếu có.
- Không group comparability/transitivity.
- Không cross-level scaling.
- Không LLM.

---

## 14. Câu hỏi cho advisor

1. 6 rule MVP có đủ?
2. `claimUse` có ổn không?
3. R04 không bao giờ inconsistent có đúng?
4. Metadata conflict để R07 target có ổn?
5. R05 comparable → consistent có gây hiểu nhầm?
6. Có cần SHACL cross-check R01/R04?
7. RDF-authored bundle có đủ chứng minh ontology không decorative?
