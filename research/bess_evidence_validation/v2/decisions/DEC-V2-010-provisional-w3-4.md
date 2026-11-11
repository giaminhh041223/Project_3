# DEC-V2-010 — Provisional W3.4 DerivedClaim

**Ngày:** 31/10/2026  
**Trạng thái:** Accepted — project owner  
**Liên quan:** `DEC-V2-007`, `DEC-V2-008`, `v2/TASK_STATUS.md`

---

## 1. Quyết định

Mở **W3.4 DerivedClaim** provisional:

- Model `v2/model/derived.py`: derived claim phải có `derived_from`, `algorithm`, `algorithm_version`, `inputs`, `source_evidence`.
- Uncertainty optional, không âm.
- Không cho quantity SoC/SoH/RUL trong model.
- Chưa bind ABox/engine/PROV-O; G1/G3 vẫn mở.
- W3.5+ chỉ mở sau quyết định tiếp theo.

## 2. Lý do

- W3.1 claim schema đã có `derivedFrom`/`uncertainty`.
- W3.4 model độc lập, không cần real data.
- Giảm critical path cho W3.6 evidence adequacy.

## 3. Giới hạn

- Không thay W1.4 IR/G1.
- Không claim derived claim đã validated.
- `inputs` là ID/IRI tham chiếu, chưa resolve.
- Không dùng cho SoH/SoC estimator.
