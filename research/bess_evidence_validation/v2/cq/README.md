# CQ register v2 — W1.5

**Ngày:** 31/10/2026  
**Nguồn:** `v2/cq/cq_v2.csv`; liên quan RQ2.1–2.4, R01–R06, DEC-V2-001.

## 1. Nguyên tắc

- CQ phải trả lời được bằng rule/SPARQL/coverage, không chỉ mô tả ontology.
- Mỗi CQ có `answer_shape` (các field/status cần trả về), `primary_rules`, `implementation`, `test`.
- CQ ngoài MVP ghi `Target`, không giả là đã chạy.
- Không CQ nào yêu cầu SoC/SoH estimator hoặc suy cell→pack.

## 2. Phân bố

| Nhóm | CQ | Trạng thái |
|---|---|---|
| Entity/level | CQ1 | MVP |
| Method/evidence | CQ2 | MVP |
| Comparability | CQ3 | MVP |
| Structural/unit/entity | CQ4 | MVP |
| Conflict | CQ5 | MVP |
| Missing/abstain | CQ6 | MVP |
| Entity/pack boundary | CQ7 | Target (W2.4) |
| Coverage | CQ8 | Target (W5.6/W6.8) |

## 3. Implementation

- Rule-backed: CQ1–CQ7 dùng R01–R06 hiện có/planned; CQ2 dựa BTO process 3 bước.
- SPARQL planned: `v2/cq/queries/CQ*.rq`; W5.3 sẽ viết và chạy trên ABox v2.
- Coverage-backed: CQ8 dùng coverage evaluator W5.6/W6.8; chưa có trong W1.5.
- Test mapping: fixtures ở W4/W5; CQ chưa chạy trong W1.5.

## 4. Giới hạn

- Chưa có ABox v2 nên query chưa executable.
- CQ1/CQ7 phụ thuộc W2 entity hierarchy.
- CQ2 calibration link phụ thuộc W3 evidence.
- CQ7/CQ8 chỉ là target; không dùng để claim no-cell→pack hoặc abstention đã hoạt động.
