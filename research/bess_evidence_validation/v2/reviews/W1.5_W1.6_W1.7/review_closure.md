# W1.5/W1.6/W1.7 — Closure review

**Ngày:** 31/10/2026  
**Verdict:** W1.5 CLOSE, W1.6 CLOSE, W1.7 CLOSE.

## W1.5 CQ register

- 8 CQ, đủ RQ2.1–2.4; CQ7/CQ8 Target.
- `verify_cq.py`: ID CQ1–CQ8, rule allowlist, implementation, RQ matrix, scope guard `\brul\b`, assertions CQ1/CQ6/CQ7/CQ8.
- Chạy: 8 row, 0 fail.
- CQ1–CQ6 MVP nhưng chưa executable; CQ7/CQ8 chờ W2.4/W5.6+W6.8.

## W1.6 SHACL

- Terms đúng v1: `context`, `entityLevel`, `ComparisonContext`, `claim`, `hash`; level system/sample.
- `quantityDefinition`/`unitIri`; forbidden filter gồm `soc_estimate`.
- pySHACL 0.40.1: valid=True, invalid_conforms=False (StateOfCharge + SOC_estimate).
- Không claim shape kiểm cell→pack/cycle; CQ7 Target.

## W1.7 Regression

- 29/29 v1 tests OK, skipped 0; pyshacl 0.40.1.
- SHACL runtime log valid/invalid; không claim v2 engine benchmark.
- Mapping verify log riêng W1.3.

W1.5/W1.6/W1.7 đóng **Done — Proposed**. G1 vẫn chờ W1.4 IR audit.
