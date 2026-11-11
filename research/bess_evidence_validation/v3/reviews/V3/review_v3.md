# V3 — Review kỹ thuật rule engine (comparability, fade, conflict, abstention, trace)

**Ngày:** 01/11/2026  
**Trạng thái:** **V3.1–V3.6 Done — Proposed (technical); gate V3 đóng ở mức kỹ thuật** — POL‑V3‑001 đã được owner duyệt ngày 01/11/2026 (`DEC-V3-008`).  
**Artefact:** `v3/rules/{policy_v3.json,policy.py,comparability_v3.py,fade_v3.py,conflict_v3.py,abstain_v3.py}`, `v3/report/trace_v3.py`, `v3/tests/test_rules_v3.py`.

## 1. Rule và ngữ nghĩa

| Rule | Quyết định | Trạng thái trả |
|---|---|---|
| **V3.1 comparability** | rate (sai khác tương đối ≤10%), nhiệt độ (±2 °C), reference method phải trùng, stage phải giao; thiếu/không parse được → `not_comparable` + lý do | `comparable` / `not_comparable` |
| **V3.2 fade/cycle-life** | so sánh fade claim với fade đo trong window; dung sai 1,0 điểm % **hoặc** 10% tương đối; Tier B + claim tuyệt đối → `insufficient_evidence`; thiếu điểm cuối → `insufficient_evidence` (không nội suy) | `consistent` / `inconsistent` / `insufficient_evidence` |
| **V3.3 conflict** | chỉ chạy khi hai kết quả đều `consistent`; lệch >1,0 điểm % → conflict; upstream abstain → abstain | `conflict` / `consistent` / `abstain` |
| **V3.4 abstention/coverage** | 12 mã lý do machine-readable; coverage = 1 − (insufficient+not_comparable)/total | dict |
| **V3.5 trace** | ruleId/version, policyId, definitionId (+amendmentId nếu checkpoint), evidence locator+sha, inputs, missing, `traceId` | dict |
| **V3.6 regression** | v1 29 + v2 52 + v3 35 = **116 test OK** | — |

## 2. Policy (đang provisional)

`v3/rules/policy_v3.json` — POL‑V3‑001:
- comparability: rate 10% tương đối; nhiệt độ ±2 °C; bắt buộc cùng reference method; bắt buộc stage giao; Tier mismatch vẫn comparable (có ghi nhận).
- fade: 1,0 điểm % tuyệt đối **hoặc** 10% tương đối.
- conflict: 1,0 điểm %.

Không rule nào hard-code ngưỡng; đổi policy là đổi hành vi, có trace `policyId`.

## 3. Kiểm chứng

```
python -m unittest discover -s tests -p "test_*.py"        # 29 OK (v1)
python -m unittest v2.tests...                              # 52 OK (v2)
python -m unittest discover -s v3/tests -p "test_*.py"      # 35 OK (v3)
python v2/tools/hash_baseline.py --verify                   # 0 drift
```

## 4. Giới hạn

- Chưa có benchmark/claim thật (V4): engine mới chạy trên fixture; chưa đo precision/coverage trên bộ claim.
- Policy `provisional`: chưa được owner duyệt, nên **chưa đóng gate V3**.
- Chưa có IR người; chưa nối RDF/SPARQL; trace mới ở mức dict.
- `knee` chưa có rule riêng (D3‑5 mới là cờ; V3.3 xử lý overreach qua SHACL, chưa có rule engine cho knee).

## 5. Kết luận

Engine 4 rule + trace + regression đạt yêu cầu kỹ thuật của V3.1–V3.6. Gate V3 chỉ còn phụ thuộc **quyết định tolerance** của owner.

