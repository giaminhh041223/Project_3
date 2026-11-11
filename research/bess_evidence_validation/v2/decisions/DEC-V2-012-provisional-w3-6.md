# DEC-V2-012 — Provisional W3.6 Evidence adequacy

**Ngày:** 31/10/2026  
**Trạng thái:** Accepted — project owner  
**Liên quan:** DEC-V2-011, `v2/rules/evidence_v2.py`

---

## 1. Quyết định

Mở W3.6 provisional:

- Rule Python độc lập `assess_evidence` cho SourceDocument/MeasurementRecord/QualifiedMeasurement/DerivationRecord.
- Trả profile `none/documented/reported-test/qualified-test/derivation`, status `consistent_with_checked_rules` hoặc `insufficient_evidence`; **không bao giờ inconsistent**.
- Kiểm subject/scope mismatch; missing field cụ thể.
- Chưa bind ABox/engine; G1/G3 mở.

## 2. Giới hạn

- Chưa dùng v1 engine path; W5.4 sẽ tích hợp.
- Chưa kiểm calibration validity window; W4/W5.
- Không thay W1.4/G1 hoặc human review.
