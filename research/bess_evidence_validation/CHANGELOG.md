# Changelog — BEV-BESS

## MVP implementation — 2026-10-28

- 6 rule engine + CLI + JSON Schema + TTL profile + SHACL shapes.
- 8 bundle/48 claim/24 finding; test 4 bundle/28 claim/20 finding.
- B0/B0′/B1/B2/B3 benchmark + ablation B3−R04/B3−R05.
- 29/29 tests; RDF export + SHACL conforms; clean replay from ZIP.
- Source-locator audit, leakage audit, run manifest, MVP report, error analysis.
- External validation (Lecu/CIRPASS/de la Vega) still deferred.

## v1.0 — 2026-10-28

- Chốt đối tượng: structured battery claim bundle, không dossier nguồn.
- MVP: 6 rule, 8 bundle, 30 claim, 20 finding; 128h.
- Target: 8 rule, 12 bundle, 48 claim, 30 finding.
- Assessment algebra: coverage/outcome/comparability; bốn status.
- `claimUse` + `evidenceProfile` thay `claimStrength`.
- JSON-first; 1 RDF-authored bundle; round-trip; mapping precision.
- B0′ 6 structural checks; external Lecu/CIRPASS feasibility.
- Hoàn tất 2 critic + 2 Q1-style review; response log đầy đủ.
- Tạo one-page brief, literature matrix, manifest.

## v0.2 — 2026-10-28 (interim)

- Định vị lại novelty trước Lecu 2026/CIRPASS-2.
- Chuyển từ 48–60 case sang bundle/claim/finding.
- Tách coverage/outcome/comparability.
- JSON-first một rule engine.
- Thêm de la Vega pack dataset; B0′; adjudicated labels.
- Đã được 2 Q1 reviewer đánh giá; thay bằng v1.0.

## v0.1 — 2026-10-28

- Master plan + 5 tài liệu chuyên đề đầu tiên.
- 8 rule lõi, 48–60 case dự kiến, SHACL runtime.
- Đã archive tại `plan/archive/v0.1/`.
- Đã qua 2 critic độc lập; bị yêu cầu major revision.
