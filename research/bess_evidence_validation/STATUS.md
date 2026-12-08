# Pre-gate implementation status

> Ảnh chụp ngày 28/10/2026, giữ làm lịch sử. Hiện trạng: [STATUS.md gốc](../../STATUS.md).

**Ngày:** 28/10/2026  
**Trạng thái:** pre-gate implementation snapshot; code + fixture suite + report đã chạy; **G0/G1 chưa đóng**, external validation chưa làm.

## Gate status

| Gate | Trạng thái |
|---|---|
| G0 Plan | Chưa đóng: advisor checkpoint `DEC-002` blocked |
| G1 Protocol | Chưa đóng chính thức: source/external decisions deferred |
| G2 Profile/engine | Implementation snapshot |
| G3a/G3 | Early snapshot 28/10; planned final freeze 01/12 |
| G4/G5 | Internal experiment/analysis done |
| G6/G7 | Package có; advisor/independent human review chưa có |

## Đã hoàn thành

- G1 artefacts: CQ/rule/evidence/source matrix, baseline checks, data ethics (gate chưa đóng).
- Schema JSON, profile TTL, SHACL structural shapes, mapping 21 term.
- Rule engine 6 rule + assessment algebra + CLI.
- 8 bundle: 4 dev + 4 test; 48 claim; 24 finding.
- 29/29 unit/integration test pass.
- B3 test: 20/20 finding; micro-F1 1.0000.
- Baseline B0–B3; ablation B3−R04/B3−R05/B3−R06; B0P-S6 claim-level F1 0.5263.
- RDF export B-001; SHACL conforms.
- RDF-authored bundle B-00-rdf; round-trip T-004 qua TTL giữ input + assessment status/rule/focus.
- Mapping audit 21/21 local target terms; chưa import BTO/BattINFO/BDO.
- Source-locator self-audit 10/10; không phải independent IR.
- Leakage audit: 0 duplicate ID; 23 claim occurrences across 3 near-duplicate groups; test shares BYD base (not independent).
- Clean replay từ ZIP package: 29/29 test pass; B3 20/20 finding; F1 1.0000.
- Run manifest, results, report, error analysis.

## Chưa hoàn thành / còn mở

- Independent second reviewer cho labels.
- de la Vega pack: chưa tải/derive.
- Pylontech datasheet gốc: chưa verify.
- Lecu external subset: chưa kiểm code/data/licence.
- CIRPASS mapping: chưa chạy; chỉ deferred.
- Profile local `urn:bev:` + 21-term crosswalk; chưa import/đo mapping precision với BTO/BattINFO/BDO.
- Full JSON→RDF→JSON round-trip; hiện là input round-trip, chưa import assessment fields.
- Uncertainty propagation; temporal revision.
- Clean replay trên venv mới (đã chạy trong venv hiện tại).
- Package ZIP cuối.

## Kết luận trung thực

MVP chứng minh implementation và hướng baseline, không chứng minh external validity. B3 F1=1.0 trên fixture có kiểm soát; không dùng làm claim hiệu năng BESS.
