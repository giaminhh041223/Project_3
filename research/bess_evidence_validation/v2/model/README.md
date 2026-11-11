# v2 model — provisional

**Ngày:** 31/10/2026  
**Phạm vi:** W2.1 CellModel/CellInstance; W3.4 DerivedClaim. Chưa phải engine/ABox.

## W2.1

- `CellModel`: model-level, `entity_kind=model`, không có asset level.
- `CellInstance`: cell-level, serial/lot optional, không cùng ID với model.
- Module/pack/stack là W2.2, chưa làm.

## W3.4

- `DerivedClaim`: bắt buộc derived_from/algorithm/algorithm_version/inputs/source_evidence.
- uncertainty optional, không âm, phải có unit.
- Cấm quantity SoC/SoH/RUL.
- `to_dict()` được validate bằng `claim_v2.json`.

## Giới hạn

- Chưa bind ABox/engine/PROV-O.
- `inputs` chưa resolve sang evidence/claim.
- Không thay G1/G3 hoặc human review.
