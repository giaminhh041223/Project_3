# Claim schema v2 — W3.1

**Ngày:** 31/10/2026  
**File:** `v2/schema/claim_v2.json`  
**Trạng thái:** Provisional (DEC-V2-007); G1/G3 chưa đóng.

## Nội dung

- Required: claimId, subject, quantityKind, quantityDefinition, rawValue, rawUnitText, assertionType, claimUse, contextId, sourceEvidence, origin.
- `quantityDefinition` enum nominal/rated/usable/limit/test-reference.
- `assertionType` published/measured/derived.
- `claimUse` descriptive/comparison/quality-qualified.
- `origin` real_measured_pair/real_source_recorded/real_published/reconstructed/synthetic.
- `sourceEvidence` ≥1; unitIri/uncertainty/derivedFrom optional.

## Giới hạn

- Schema không chặn SoC/SoH quantity; scope guard ở SHACL `V2ForbiddenQuantityShape`; rule SoC/SoH chưa có.
- Chưa phải schema cho Measurement/SourceRef (W3.2).
- `origin` đã có trong profile/shape W1.6; v1 claim chưa có origin nên cần migration trước khi dùng schema v2.
- `additionalProperties:false` là chủ ý; field W3.2/W3.4 (algorithm/version) phải thêm bằng schema mới, không nhét extra.
- `claimId` JSON map sang `dcterms:identifier`; chưa có `bev:claimId`.
- Chưa bind vào ABox/engine (W5).
- Test ở `v2/tests/test_claim_schema.py`; chạy `python -m unittest discover -s v2/tests -p "test_*.py"`.

## W3.2 Measurement/Test/SourceRef

- `measurement_v2.json` định nghĩa `SourceRef`, `Test`, `Measurement` (oneOf).
- SourceRef bắt buộc `sourceId`, `locator`, `hash`; page/table/row/file/line optional.
- Measurement bắt buộc measurementId, subject, quantityKind, value, unit, testId, sourceRef.
- Test bắt buộc testId, method, sourceRef; equipment/calibration/sample/protocol optional.
- Test ở `v2/tests/test_measurement_schema.py` (10 test).
- Chưa bind ABox/engine (W5); chưa map PROV-O (W3.5).

## W3.4 DerivedClaim

- Claim schema thêm optional `algorithm`, `algorithmVersion`, `inputs`.
- `assertionType=derived` bắt buộc `derivedFrom`, `algorithm`, `algorithmVersion`, `inputs` (W3.4).
- Model `v2/model/derived.py`; test `v2/tests/test_derived.py`.
- `origin` mặc định reconstructed; quantity SoC/SoH/RUL bị model từ chối.
