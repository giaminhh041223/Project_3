# Decision log — v2

**Ngày:** 30/10/2026  
**Nguyên tắc:** decision record chỉ ghi quyết định, lý do, điều kiện và hệ quả; không thay thế protocol.

| ID | Quyết định | Trạng thái | Liên quan |
|---|---|---|---|
| DEC-V2-001 | Scope/non-goals v2; SoH/SoC thuộc v3 | G0 approved (self) 31/10/2026 | `DEC-V2-001-scope.md` |
| DEC-V2-002 | Benchmark target binding 20/80/60/30; 15 pair/10 source_native/5 consistent; conditional G0.5 | Proposed — conditional | `DEC-V2-002-benchmark-target.md` |
| DEC-V2-003 | Freeze procedure JCS/salt/verifier; chưa tạo salt | Proposed — chưa freeze | `DEC-V2-003-freeze-procedure.md` |
| DEC-V2-004 | Downgrade tự động sang internal nếu G0.5 fail/thiếu pair | Proposed — áp dụng nếu trigger | `DEC-V2-004-downgrade-rule.md` |
| DEC-V2-005 | G0 self-approval: 4 điều kiện; mở W1.1/W1.2; W0.6 partial; W6 vẫn chặn | Closed — self-approved; chưa independent advisor | `DEC-V2-005-g0-approval.md` |
| DEC-V2-006 | W1.2 scope entity/test/minimal quantity; EDO electrode bridge deferred/pin-required | Accepted — project owner 31/10/2026 | `DEC-V2-006-w1-subset-scope.md` |
| DEC-V2-007 | Provisional W2.1/W3.1 while G1 open; no gate/validated claim | Accepted — project owner 31/10/2026 | `DEC-V2-007-provisional-w2-w3.md` |
| DEC-V2-008 | Provisional W3.2 Measurement/Test/SourceRef; G1/G3 open | Accepted — project owner 31/10/2026 | `DEC-V2-008-provisional-w3-2.md` |
| DEC-V2-009 | Pin EDO 0.39; expand W1.2 upper terms; bridge rows; W1.2 re-review | Accepted — project owner 31/10/2026 | `DEC-V2-009-pin-edo-expand-w1-2.md` |
| DEC-V2-010 | Provisional W3.4 DerivedClaim; G1/G3 open | Accepted — project owner 31/10/2026 | `DEC-V2-010-provisional-w3-4.md` |
| DEC-V2-011 | Provisional W3.5 PROV-O alignment; G1/G3 open | Accepted — project owner 31/10/2026 | `DEC-V2-011-provisional-w3-5.md` |
| DEC-V2-012 | Provisional W3.6 Evidence adequacy; G1/G3 open | Accepted — project owner 31/10/2026 | `DEC-V2-012-provisional-w3-6.md` |
| DEC-V2-006 | G0.5a data GO (3 pair) but people NO-GO; G0.5b NO-GO campaign 2; W0.6 data GO/people NO-GO | Recorded — G0.5 blocked | `DEC-V2-006-g05-feasibility.md` |

## Decision pending

- Advisor approval G0: chưa có.
- Human second rater: chưa có tên.
- Salt value + freeze date: chưa tạo; working 28/02/2027, sớm nhất 31/01/2027.
- Target/internal status: chưa quyết định vì G0.5 chưa đóng; DEC-V2-004 quy định tự động.

## Không phải decision

- W0.4 protocol rev.4 là spec, không phải approval.
- Risk register là công cụ theo dõi, không phải bằng chứng đã giảm risk.
- Target 20/80/60 chưa đạt; 0 real measured pair.
