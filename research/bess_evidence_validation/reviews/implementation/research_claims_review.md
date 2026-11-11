# Independent implementation review — research claims

**Ngày:** 28/10/2026  
**Reviewer:** subagent độc lập (review-only, không sửa file)  
**Phạm vi:** plan, README, STATUS, report, results, protocol, literature.

## Findings và xử lý

| ID | Finding | Severity | Trạng thái sau review |
|---|---|---|---|
| R1 | B3 F1=1.0 là tautology/fixture, không phải benchmark | Critical | **Accepted**: report/README/package gọi pre-gate implementation snapshot; 20/20 injected; 22/28 claim labeled; 6 negative; no external |
| R2 | Baseline B0′ không cùng check-count, B3−R05 mất R06 | Critical | **Partially fixed**: report ghi B0′ R01-strict; B3_NO_R06 added; fair six-check baseline vẫn chưa |
| R3 | External validity gần 0; test 100% synthetic; real claims không label | Critical | **Accepted**: external_check + report; external tasks blocked |
| R4 | Leakage “0 family overlap” misleading; 23 claim occurrence/19-claim group | High | **Fixed**: audit sourceFamily, count, docs corrected |
| R5 | R04 không effectiveUse | High | **Fixed**: effectiveUse + test |
| R6 | Profile BTO–BattINFO chưa import/mapping precision | High | **Accepted**: docs gọi local urn:bev + 20-term crosswalk; P2.3 partial |
| R7 | Freeze/manifest/package stale | Medium | **Pending**: final rebuild/replay |
| R8 | Metric “false consistency” misnamed | Medium | **Fixed**: renamed missed finding rate / wrong inconsistent share |
| R9 | Gate/status overclaim | Medium | **Fixed**: TASK_STATUS 54/63 done, 6 partial, 3 blocked; STATUS gate table; G0/G1 open |
| R10 | RQ4/external/independent human review chưa có | Medium | **Blocked/deferred** |

## Tuyên bố đã hạ cấp

- Từ “MVP validated” → **pre-gate implementation snapshot**.
- Từ “B3 full evidence-aware” → **B3 cumulative profile**.
- Từ “B0′ six checks” → **R01-strict baseline**.
- Từ “24 adjudicated” → **24 author-labeled, single-rater**.
- Từ “leakage sạch” → **23 near-duplicate claim occurrences, shared BYD base**.
- Từ “application profile BTO–BattINFO” → **local profile + 20-term crosswalk**.

## Kết luận

Các finding critical về diễn giải đã được xử lý bằng cách hạ claim, không bằng cách tăng synthetic case. Các task external/independent human vẫn blocked và phải giữ nguyên trạng thái đó.
