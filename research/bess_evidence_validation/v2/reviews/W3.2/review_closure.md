# W3.2 — Provisional closure

**Ngày:** 31/10/2026  
**Verdict:** CLOSE — **Provisional (DEC-V2-008)**; G1/G3 vẫn mở.

- SourceRef bắt buộc sourceId/locator/hash; page/table/row/file/line optional.
- Measurement bắt buộc measurementId/subject/quantityKind/value/unit/testId/sourceRef.
- Test bắt buộc testId/method/sourceRef.
- 10 test pass; thêm negative Test thiếu method/sourceRef, Measurement thiếu testId/sourceRef.
- `oneOf` SourceRef/Test/Measurement không multiple-match với fixture hiện tại.
- Chưa bind ABox/engine/PROV-O; page/row optional là giới hạn đã ghi.
- Không claim G3/validated.
