# RISK REGISTER — v2 (register-of-record)

**Ngày:** 30/10/2026  
**Phạm vi:** BEV-BESS v2 (W0–W8)  
**Quy ước:** ID `RK-V2-xx`; không dùng lại R1–R15 của 05 làm ID theo dõi.  
**Nguyên tắc:** risk chỉ đóng khi có artefact/gate pass; mitigation không phải bằng chứng đã xử lý.  
**Liên quan:** `DEC-V2-001-scope.md`, `DEC-V2-002-benchmark-target.md`, `DEC-V2-003-freeze-procedure.md`, `DEC-V2-004-downgrade-rule.md`, `v2/protocol/benchmark_protocol_v2.md`

---

## 1. Bảng risk

| ID | Risk | L | I | Trigger | Mitigation / artefact | Owner | Entry gate | Final close | Status |
|---|---|---|---|---|---|---|---|---|---|
| RK-V2-01 | Licence paper CC BY không áp dụng cho measurement dataset; Severson licence trống | Cao | Cao | licence không rõ; hash thiếu; redistribution | Tách licence paper/data; `LICENCES.md`; chỉ dùng fact nếu thiếu data licence | R+A | G0.5a | licence từng artefact + 3 pair hash | Blocking |
| RK-V2-02 | Campaign 2 không độc lập: HUST/Attia/SNL lấy từ bảng harmonized của Lecu | Cao | Cao | locator trỏ Lecu; cell ID trùng Severson | `pair_register.source_origin`; DOI/hash gốc; overlap audit 0 cell | R | G0.5b | 0 cell trùng + locator gốc | Open |
| RK-V2-03 | Không tải được campaign 2 | Cao | Cao | 403/404; hash fail; không licence | Ưu tiên SNL/HUST; de la Vega derived không thay cell; internal fallback | R | G0.5b | 3 pilot pair + hash | Open |
| RK-V2-04 | Origin inflation: reconstructed/published được nâng thành `real_measured_pair`; pair không độc lập | Cao | Cao | claim copy measurement; measurement derive từ claim; author sửa claim | §2.2 independence; `pair_register.independence_statement`; reviewer kiểm 100% pair | R+IR | G0.5a | 15 pair đạt §2.2; 0 inflation | Open |
| RK-V2-05 | Source-native scarcity: <10 finding thật | Cao | Cao | <10 source_native; toàn authored/mutation | Không thay bằng authored; `natural_errors.md`; internal fallback | R | G6 | ≥10 source_native có locator | Open |
| RK-V2-06 | Không đạt 15 pair/5 consistent/4 bundle | Cao | Cao | pilot yield thấp; context mismatch | Dừng target; internal 16/64/48/24; báo CI | R | W6.3 | target hoặc internal decision | Open |
| RK-V2-07 | Không có second rater/IAA; advisor COI | Cao | Cao | không có người ≥30h; advisor vừa duyệt rule vừa chấm | Rater độc lập tên; 60 opportunity 30/30; author-adjudicated nếu thiếu; G6 fail | R+A | G0.5a entry | IAA report W6.6 | Blocking |
| RK-V2-08 | Enumerator/label drift: thiếu opportunity, trùng ID, count lệch | Cao | Cao | `universeHash` lệch; key không khớp; enumerator do author viết | Enumerator độc lập (W4.7, IR); reconciliation log; freeze fail nếu lệch | IR | W4.7 | 0 mismatch chưa adjudicate | Open |
| RK-V2-09 | Lecu circular: dùng discrepancy/nhãn Lecu làm source_native | Cao | Cao | `natural_errors.md` trỏ output Lecu; case/baseline cùng cell | Mode A/B; hold-out cell; adjudication blind; cấm output Lecu làm label | R | G0.5a | hold-out audit W7.1 | Open |
| RK-V2-10 | Rule-count confound: B3 hơn chỉ vì nhiều rule | Cao | Cao | B3 > B2 nhưng B3-S2 không chạy | B3-S2 placebo R04P/R06P (W6.9); per-rule ablation; primary B3 vs B2 | R | W6.9 | B3-S2 + ablation report | Open |
| RK-V2-11 | Freeze JCS/salt/verifier sai; test bị xem trước | Cao | Cao | hash lệch; salt không commit; verifier fail | W5.8 `freeze.py`; JCS vectors; dry-run v1; salt commitment trước split; custodian | R | W5.8 | verifier pass + salt record | Open |
| RK-V2-12 | Cell/record leakage giữa dev/test | Cao | Cao | cùng sourceRecordId hai split | Split cluster `sourceRecordId`; audit; freeze fail nếu trùng | R | W6.7 | 0 cluster overlap | Open |
| RK-V2-13 | Campaign overlap: không family-disjoint với 2–4 campaign | Trung bình | Cao | cùng campaign hai split | Audit `sourceCampaign × split`; ghi limitation; không claim family-disjoint | R | W6.7 | overlap report | Open |
| RK-V2-14 | Overclaim “validated/approved” khi 0 pair/0 IAA | Cao | Cao | report/abstract dùng từ validated | Claims-evidence matrix; G8 checklist; review độc lập; nhãn Proposed | R+A | G6/G8 | G8 checklist pass | Open |
| RK-V2-15 | Scope creep SoH/SoC | Cao | Cao | yêu cầu SoH/SoC trong v2 | Non-goals DEC-V2-001; SHACL reject; v3 gate | R+A | G0/G1 | scope review | Open |
| RK-V2-16 | Licence/package/replay: PDF/MAT restricted; clean replay fail | Trung bình | Cao | package chứa restricted; hash mismatch | `allowed_for_release`; locator/hash; E6 clean replay; data-availability statement | R | G8 | E6 + licence review | Open |
| RK-V2-17 | Effort/timeline vượt; gate trượt | Cao | Cao | 14/11 hoặc 28/11 trượt | 338h core; buffer; internal fallback; không nén chất lượng | R | G0.5a/b | G0.5a/b pass đúng hạn + effort log; nếu trễ → DEC-V2-004 internal | Open |
| RK-V2-18 | Ontology import/unit/tolerance/coverage confound | Trung bình | Cao | import closure fail; unit conversion sai; tolerance chọn sau data; coverage–lifetime confound | Pin/closure test; QUDT allowlist; pre-register tolerance; coverage không làm lifetime proxy | R | G1/G4 | mapping + sensitivity report | Open |

## 2. Risk materialized / blocking

- RK-V2-01, RK-V2-07: **Blocking** — chưa có licence/rater; G0.5a chưa đóng.
- RK-V2-02, RK-V2-03: **Open** — campaign 2 chưa tải.
- RK-V2-04, RK-V2-05: **Open** — 0 pair/source_native.
- RK-V2-06: **Open** — target chưa đạt.
- Các risk còn lại **Open**, không risk nào “Closed”.

## 3. Crosswalk với 05 (legacy summary)

05 §2 dùng R1–R15 như bản tóm tắt cũ; register này là nguồn theo dõi chính.

| 05 ID | RK-V2 |
|---|---|
| R1 import drift | RK-V2-18 |
| R2 Lecu licence | RK-V2-01 |
| R3 no real pack | RK-V2-03, RK-V2-13; pack/BESS scope ở DEC-V2-001 |
| R4 human labels | RK-V2-07 |
| R5 benchmark small | RK-V2-06 |
| R6 coverage confound | RK-V2-18 |
| R7 LLM extraction | RK-V2-04 (LLM không làm final label/origin) |
| R8 tolerance overfit | RK-V2-18 |
| R9 scope creep | RK-V2-15 |
| R10 overclaim | RK-V2-14 |
| R11 class/instance | RK-V2-18 |
| R12 unit conversion | RK-V2-18 |
| R13 provenance | RK-V2-04, RK-V2-18 |
| R14 leakage | RK-V2-12, RK-V2-13 |
| R15 reproducibility | RK-V2-16 |

## 4. Điều kiện đóng risk

| Risk | Đóng khi |
|---|---|
| RK-V2-01 | licence paper/data riêng + 3 pair hash |
| RK-V2-02 | 0 cell trùng + locator gốc |
| RK-V2-03 | campaign 2 + 3 pair + hash |
| RK-V2-04 | 15 pair đạt §2.2; reviewer 100% |
| RK-V2-05 | ≥10 source_native có locator |
| RK-V2-06 | target hoặc internal decision DEC-V2-004 |
| RK-V2-07 | rater tên + 30h + IAA report |
| RK-V2-08 | enumerator + 0 mismatch |
| RK-V2-09 | hold-out audit + blind adjudication |
| RK-V2-10 | B3-S2 + ablation |
| RK-V2-11 | `freeze.py` verify + salt commitment |
| RK-V2-12 | 0 cluster overlap |
| RK-V2-13 | overlap report |
| RK-V2-14 | G8 checklist + independent review |
| RK-V2-15 | SHACL reject + scope review |
| RK-V2-16 | E6 clean replay + licence review |
| RK-V2-17 | G0.5a/b pass đúng hạn + effort log; nếu trễ → internal theo DEC-V2-004 |
| RK-V2-18 | pin/closure + sensitivity report |

## 5. Không dùng risk register để

- thay gate;
- gọi risk “đã giảm” khi chưa có artefact;
- biến target conditional thành approved;
- thay human review bằng AI.
