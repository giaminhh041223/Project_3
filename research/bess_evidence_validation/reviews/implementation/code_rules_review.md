# Independent implementation review — code/rules

**Ngày:** 28/10/2026  
**Reviewer:** subagent độc lập (review-only, không sửa file)  
**Phạm vi:** src/bev, tests, cases, results, profile/shapes/schema, package.

## Findings và xử lý

| ID | Finding | Severity | Trạng thái sau review |
|---|---|---|---|
| C1 | R02 PASS khi unit IRI không nhận diện/raw unit trống | Critical | **Fixed**: unit unknown → INS; IRI/raw conflict → INC; test added |
| C2 | Duplicate ID bị dict last-wins; assessmentId trùng khi cùng cặp ở hai group | Critical | **Fixed**: loader reject duplicate ID; assessment ID có groupId; test added |
| C3 | R05 gán `comparability=PASS` thay vì `comparable` | Major | **Fixed**: field đúng miền; test added |
| C4 | R05 bỏ qua context subject/policy; quantity prefix raw | Major | **Fixed**: context subject/policy mismatch → NC; quantity normalized; test added |
| C5 | R03 bỏ sót parent level invalid/None; sample bị INS | Major | **Fixed**: parent level checks; sample partOf không rank; test added |
| C6 | R04 gộp scope mismatch vào missing | Major | **Accepted with design**: R04 vẫn INS, không tạo inconsistent; explanation/checks thể hiện |
| C7 | B3−R05 thực chất bỏ cả R06 | Major | **Fixed**: thêm B3_NO_R06; report ghi “also loses R06” |
| C8 | Leakage audit dựa familyId giả | Major | **Fixed**: báo sourceFamily, 23 claim occurrence, max group 19; docs corrected |
| C9 | Test chủ yếu count-level, thiếu SHACL/schema/round-trip | Major | **Partially fixed**: 28 tests, SHACL B-001, RDF round-trip, unknown unit, duplicate, effectiveUse, qualified/derived, conversion; schema validation runtime vẫn không có |
| C10 | RDF export `_literal(None)` và custom IRI bị map sai; assessment fields thiếu | Minor | **Partially fixed**: None not exported; custom IRI preserved; assessment outcome/comparability/policy/missing/checks/evidence exported; assessment import vẫn chưa |
| C11 | Package/manifest stale | Minor | **Pending**: rebuild sau final run |

## Test coverage hiện tại

- 28/28 unittest pass trong `.venv-bto` Python 3.12.14.
- R01–R06 integration.
- Unknown unit, IRI/raw conflict, duplicate ID, effectiveUse, context subject, parent level.
- R06 kWh↔Wh conversion.
- QualifiedMeasurement và DerivationRecord pass R04.
- RDF authored bundle + round-trip input + SHACL.

## Còn mở

- B0′ không phải six-check control.
- RDF assessment import chưa có.
- JSON Schema runtime validation chưa có.
- External data/labels chưa có.
- Package final chưa rebuild.
