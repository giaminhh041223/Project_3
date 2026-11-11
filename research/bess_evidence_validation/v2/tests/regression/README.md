# W1.7 — Regression v1 → v2

**Ngày:** 31/10/2026  
**Lệnh:** `python -m unittest discover -s tests -p "test_*.py" -v`  
**Kết quả:** **29/29 test OK**, 0 skip (pyshacl 0.40.1 đã cài).  
**Log:** `v1_unittest.txt`; SHACL runtime: `v2_shapes.txt`.

## Phạm vi

- v1 rule engine/units/model regression pass.
- v2 shapes parse + pySHACL runtime: valid fixture conforms; fixture `StateOfCharge` bị reject.
- v2 mapping verify 0 fail (log riêng ở W1.3).
- Không có v2 ABox/engine benchmark trong W1.7; W5/W6.

## Giới hạn

- Regression v1 không chứng minh v2 feature correctness.
- v2 shapes chỉ chạy trên fixture nhỏ, chưa chạy toàn bộ case B-001/B-003; W5.2.
- Không claim SHACL thay rule engine/human review.
