# DEC-V2-011 — Provisional W3.5 PROV-O alignment

**Ngày:** 31/10/2026  
**Trạng thái:** Accepted — project owner  
**Liên quan:** DEC-V2-010, `v2/profile/prov_mapping.ttl`

---

## 1. Quyết định

Mở W3.5 provisional:

- Map profile classes/properties sang PROV-O bằng `rdfs:subClassOf`/`rdfs:subPropertyOf`.
- Bắt buộc: claim/evidence/assessment là `prov:Entity`; measurement là Entity; test là Activity; sourceEvidence/derivedFrom là `prov:wasDerivedFrom`.
- Không `owl:sameAs`, không full PROV import.
- Chưa bind ABox; G1/G3 mở.

## 2. Giới hạn

- Một số property như `sourceDocument→wasAttributedTo`, `measurement→used` là profile alignment, chưa chứng minh domain/range.
- Chưa có activity graph/generatedBy.
- Không thay W1.4/G1 hoặc human review.
