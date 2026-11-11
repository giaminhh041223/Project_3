# W2.1/W3.1 — Provisional closure

**Ngày:** 31/10/2026  
**Verdict:** W2.1 CLOSE, W3.1 CLOSE — **Provisional (DEC-V2-007)**; G1/G3 vẫn mở.

- W2.1: `CellModel` không phải asset, `entity_kind=model`; `CellInstance` cell-level; constructor chặn ID trùng/whitespace; NaN/0/negative; parent_module đã bỏ (W2.2). 8 entity test.
- W3.1: claim schema required origin; rawValue string minLength; derived→derivedFrom; uncertainty≥0; additionalProperties; origin có profile/SHACL. 13 schema test.
- Tổng 21 test pass.
- W1.6 SHACL runtime: valid=True, invalid_conforms=False, 0 failure.
- Migration v1 claim chưa có origin được ghi trong schema README.
- Không claim G1/G3 đóng.

Đóng **Done — Provisional**; W2.2 blocked G0.5b; W3.2+ chỉ mở provisional nếu được phép.
