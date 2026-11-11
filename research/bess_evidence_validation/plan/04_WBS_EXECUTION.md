# 04 — WBS thực thi v1.0

**Trạng thái:** Chốt sau 4 review  
**Mốc:** 31/12/2026  
**MVP bắt buộc:** 6 rule, 8 bundle, 30 claim, 20 finding  
**Ngân sách MVP:** 128 giờ  
**Nhịp:** 14–16 giờ/tuần, peak 18 giờ ở W2  
**Target mở rộng:** 8 rule, 12 bundle, 30 finding (+25–30h, chỉ sau G3a)

---

## 1. Vai trò

| Mã | Vai trò |
|---|---|
| R | Researcher |
| A | Advisor |
| IR | Independent reviewer |
| AR | AI assistant hỗ trợ; R chịu trách nhiệm cuối |
| Q | Q1-style reviewer |

---

## 2. Definition of Done

1. Artefact có trong thư mục.
2. Có version/ngày.
3. Có test/checklist/review.
4. Không placeholder chưa ghi `TBD`.
5. Không sửa baseline BTO/dữ liệu gốc.
6. Có hash/manifest nếu là data/output.
7. Gate task có A/IR duyệt.

---

## 3. Phase 0 — Khóa nhánh (5h)

**28–31/10/2026**

| ID | Task | Owner | h | Dep | Output | Acceptance |
|---|---|---|---:|---|---|---|
| P0.1 | Branch manifest + baseline diff | R | 1 | — | `branch_manifest.yaml` | Baseline unchanged |
| P0.2 | Quyết định storage/Git local | R | 1 | P0.1 | `decisions/DEC-001-storage.md` | Không remote; snapshot G0 |
| P0.3 | Plan v1.0 + response log | R | 1 | Q1 reviews | `plan/00..06` | Mọi comment có quyết định |
| P0.4 | Advisor scope checkpoint | A | 1 | P0.3 | `DEC-002-scope.md` | A xác nhận/ghi điều kiện |
| P0.5 | Licence/secret checklist | R | 1 | P0.1 | `LICENSES.md` draft | Không credential/restricted file |

**Gate G0:** 31/10.

---

## 4. Phase 1 — Protocol và source matrix (14h)

**01–07/11/2026**

| ID | Task | Owner | h | Dep | Output | Acceptance |
|---|---|---|---:|---|---|---|
| P1.1 | CQ register 6 câu | R | 2 | G0 | `protocol/cq_register.csv` | Output/rule/metric |
| P1.2 | Rule register 6 MVP + 2 target | R + A | 2 | P1.1 | `rule_register.csv` | Đóng; R05/R06 rõ |
| P1.3 | Evidence profile/claim use matrix | R | 2 | P1.2 | `evidence_matrix.md` | Không self-declared strength |
| P1.4 | Context policy khung | R | 2 | P1.2 | `comparability_policy.md` | Unknown/mismatch riêng |
| P1.5 | Benchmark protocol | R | 2 | P1.1 | `benchmark_protocol.md` | 8/12/16; freeze 01/12 |
| P1.6 | Source–claim–rule matrix | R | 2 | P1.3–P1.5 | `source_claim_rule_matrix.csv` | Mỗi rule có case thật/synthetic ghi rõ |
| P1.7 | Analysis plan + B0′ checks | R | 1 | P1.3–P1.5 | `analysis_plan.md`, `baseline_checks.csv` | Metric/CI; 6 check |
| P1.8 | Licence/ethics + external feasibility | R | 1 | P1.6 | `data_ethics.md` | ODbL/CC BY; Lecu/CIRPASS decision |

**Gate G1:** 07/11; A duyệt.

---

## 5. Phase 2 — Profile và model (18h)

**08–14/11/2026**

| ID | Task | Owner | h | Dep | Output | Acceptance |
|---|---|---|---:|---|---|---|
| P2.1 | Namespace/version manifest | R | 1 | G1 | `profile/manifest.yaml` | Pin BTO/BDO/QUDT |
| P2.2 | JSON Schema + model (assets/claims/evidence/context/groups) | R | 3 | P2.1 | `schema/`, `src/bev/model/` | Enum; assets partOf |
| P2.3 | Profile TTL + mapping 20 term | R | 4 | P2.1 | `profile/bev.ttl`, `mapping.csv` | Parse; mapping precision plan |
| P2.4 | Ví dụ BYD + Oxford + de la Vega | R | 3 | P2.2 | `examples/` | 3 cấp; 6 claim |
| P2.5 | RDF-authored bundle | R | 3 | P2.2–P2.4 | `cases/B-00-rdf/` | Cùng claim; round-trip input |
| P2.6 | Fixture âm + SHACL export | R | 2 | P2.2–P2.4 | `fixtures/`, `shapes/` | Bắt 3 lỗi |
| P2.7 | Round-trip + model review | R + IR | 2 | P2.3–P2.6 | `tests/roundtrip/`, `reviews/model.md` | Input/assessment fields giữ |

**Gate G2a:** 14/11.

---

## 6. Phase 3 — Rule engine MVP (24h)

**15–21/11/2026**

| ID | Task | Owner | h | Dep | Output | Acceptance |
|---|---|---|---:|---|---|---|
| P3.1 | Ingest + assessment/report skeleton | R | 3 | G2a | `src/bev/ingest/`, `report/` | Input immutable; status nullable |
| P3.2 | R01/R02 | R | 4 | P3.1 | `rules/r01..r02` | Missing vs invalid |
| P3.3 | R03 + assets/partOf | R | 3 | P3.1 | `rules/r03_entity.py` | Mismatch/unknown |
| P3.4 | R04 evidence profile/use | R | 4 | P3.1 | `rules/r04_evidence.py` | Không bao giờ inconsistent |
| P3.5 | R05 comparability | R | 3 | P3.1 | `rules/r05_comparability.py` | Pair group; not_comparable |
| P3.6 | R06 conflict | R | 3 | P3.5 | `rules/r06_conflict.py` | Chỉ comparable |
| P3.7 | CLI + tests | R | 3 | P3.2–P3.6 | `cli.py`, `tests/` | Positive/negative/unknown; hash |
| P3.8 | Alpha demo 3 bundle | R | 1 | P3.7 | `demo/alpha.md` | BYD/Oxford/negative |

**Gate G2:** 21/11; 6 rule chạy 3 bundle.

---

## 7. Phase 4 — Pilot bundle/labels (15h)

**21–24/11/2026**

| ID | Task | Owner | h | Dep | Output | Acceptance |
|---|---|---|---:|---|---|---|
| P4.1 | 4 dev bundle | R | 4 | G2 | `cases/dev/` | 3 cấp; input/labels tách |
| P4.2 | Labels + review | R + IR | 3 | P4.1 | `labels/dev/` | 100% real/30% synthetic |
| P4.3 | Generator + 2 hold-out operator | R | 2 | P4.1 | `bench/generator/` | Không import rule |
| P4.4 | Chạy B0–B3 pilot | R | 2 | P4.2 | `results/pilot/` | Cùng bundle; manifest |
| P4.5 | Error analysis/fix | R | 2 | P4.4 | `results/pilot/error.md` | Không sửa test |
| P4.6 | Freeze profile/rule | R | 1 | P4.5 | `DEC-003-rule-freeze.md` | Hash/version |
| P4.7 | Source-locator audit 10 claim | IR | 1 | P4.2 | `reviews/source_locator_audit.md` | Locator đúng; lỗi ghi rõ |

**Gate G3a:** 24/11.

---

## 8. Phase 5 — Test freeze (12h)

**25/11–01/12/2026**

| ID | Task | Owner | h | Dep | Output | Acceptance |
|---|---|---|---:|---|---|---|
| P5.1 | 4 test bundle | R | 3 | G3a | `cases/test/` | 20 finding; 4–6 claim/bundle |
| P5.2 | Labels test | R | 3 | P5.1 | `labels/test/` | Rationale/adjudication |
| P5.3 | Independent review labels | IR | 2 | P5.2 | `reviews/labels_test.md` | 100% real; 30% synthetic |
| P5.4 | Leakage/near-duplicate audit | R | 1 | P5.1–P5.3 | `bench/audit.json` | Family split; hold-out |
| P5.5 | Freeze test/labels | R | 1 | P5.4 | `bench/freeze_2026-12-01.json` | Hash/ngày/người |
| P5.6 | Baseline conformance | R | 2 | P5.5 | `results/baseline_check/` | B0/B0′/B1/B2/B3 |

**Gate G3:** 01/12.

---

## 9. Phase 6 — Experiments (10h)

**02–08/12/2026**

| ID | Task | Owner | h | Dep | Output | Acceptance |
|---|---|---|---:|---|---|---|
| P6.1 | E1 main | R | 1 | G3 | `results/E1/` | B0–B3; manifest |
| P6.2 | E2 ablation | R | 2 | P6.1 | `results/E2/` | B3−R04, B3−R05 |
| P6.3 | External feasibility/run | R | 2 | G3 | `results/external/` | Lecu/CIRPASS hoặc lý do |
| P6.4 | Metrics/CI | R | 3 | P6.1–P6.3 | `results/metrics/` | Count/CI; no p-hack |
| P6.5 | Run manifest + clean replay sớm | R | 1 | P6.4 | `results/manifests/`, `replay.txt` | Hash khớp |
| P6.6 | Code freeze | R | 1 | P6.5 | `DEC-004-code-freeze.md` | Chỉ sửa blocker |

**Gate G4:** 08/12.

---

## 10. Phase 7 — Analysis (10h)

**09–15/12/2026**

| ID | Task | Owner | h | Dep | Output | Acceptance |
|---|---|---|---:|---|---|---|
| P7.1 | Main/by-rule/by-origin tables | R | 2 | G4 | `analysis/main_tables.md` | Count/denominator |
| P7.2 | CI + error analysis | R | 3 | P7.1 | `analysis/stats.md`, `error.md` | CI; ER1–ER8 |
| P7.3 | Figures | R | 2 | P7.1 | `analysis/figures/` | n, rule, origin |
| P7.4 | Validity/limitations | R | 1 | P7.2 | `analysis/limitations.md` | Không suy rộng |
| P7.5 | Results review | A + IR | 2 | P7.4 | `DEC-005-results.md` | Chấp nhận/chạy lại |

**Gate G5:** 15/12.

---

## 11. Phase 8 — Report/package (15h)

**16–23/12/2026**

| ID | Task | Owner | h | Dep | Output | Acceptance |
|---|---|---|---:|---|---|---|
| P8.1 | Outline + RQ mapping | R | 1 | G5 | `report/outline.md` | Mỗi RQ có bảng/hình |
| P8.2 | Methods + Results | R | 5 | P8.1 | `report/draft.md` | Số khớp artefact |
| P8.3 | Discussion + limitations | R | 2 | P8.2 | `report/draft.md` | Không overclaim |
| P8.4 | Repro README + clean replay | R | 2 | P8.2 | `package/`, `replay.txt` | Venv mới; hash |
| P8.5 | Licence/package/advisor | R + A | 3 | P8.4 | `package.zip`, `DEC-006-report.md` | `LICENSES.md`; A review |
| P8.6 | Report candidate | R | 2 | P8.5 | `report/final_candidate` | Checklist |

**Gate G6:** 23/12.

---

## 12. Phase 9 — Final QA (5h)

**24–31/12/2026**

| ID | Task | Owner | h | Dep | Output | Acceptance |
|---|---|---|---:|---|---|---|
| P9.1 | Clean replay cuối | R | 1 | G6 | `final/replay.txt` | Không cache; hash |
| P9.2 | Fix blocker | R | 1 | P9.1 | `final/fixes.md` | Chỉ blocker |
| P9.3 | Checklist/hash | R | 1 | P9.2 | `SUBMISSION_CHECKLIST.md` | Đủ báo cáo/code/data/licence |
| P9.4 | Demo/abstract (nếu cần) | R | 1 | P9.2 | `final/demo.md` | Không thêm scope |
| P9.5 | Archive/backlog | R | 1 | P9.3 | `POST_PROJECT_BACKLOG.md` | Không trộn scope |

**Gate G7:** 31/12.

---

## 13. Lịch tuần

| Tuần | Ngày | Trọng tâm | Giờ | Gate |
|---|---|---:|---:|---|
| W0 | 28–31/10 | P0 | 5 | G0 |
| W1 | 01–07/11 | P1 | 14 | G1 |
| W2 | 08–14/11 | P2 | 18 | G2a |
| W3 | 15–21/11 | P3 | 18 | G2 |
| W4 | 22–28/11 | P4 + P3 fix + source audit | 17 | G3a |
| W5 | 29/11–05/12 | P5 + P6 start | 15 | G3 |
| W6 | 06–12/12 | P6 + P7 start | 13 | G4 |
| W7 | 13–19/12 | P7 + P8 start | 13 | G5 |
| W8 | 20–23/12 | P8 | 12 | G6 |
| W9 | 24–31/12 | P9/buffer | 7 | G7 |

Tổng 132h gồm buffer nhỏ; ước task 128h. Peak W2/W3 18h. Nếu không thể, descope D1.

---

## 14. Descope

### D1 — 10–12h/tuần

- 6 bundle/24 claim/16 finding.
- 4 rule: R01, R02, R03, R04; R05/R06 synthetic-only.
- Bỏ external check.
- Giữ report/clean replay.
- Tiết kiệm 25h.

### D2 — Giữ 8 bundle, giảm rule

- 8 bundle/20 finding.
- 5 rule, bỏ R06.
- Không khuyến nghị; ưu tiên D1.

### Cắt theo thứ tự

1. Target 8 rule.
2. External check.
3. RQ4.
4. B-CIRPASS.
5. Test bundle 4→3.
6. R06 synthetic-only.
7. ECQ6.

### Không cắt

- 6 rule MVP.
- Labels tách.
- Test freeze.
- Clean replay.
- B0′ same-check-count.
- Limitation.

---

## 15. Optional

| ID | Task | h | Điều kiện |
|---|---|---:|---|
| O1 | Split R07 provenance/R08 context | 4 | Sau G4 |
| O2 | +4 bundle/+10 finding | 8 | Sau G4 |
| O3 | Lecu subset 10–20 claim | 4 | Code/data/licence |
| O4 | B-CIRPASS attribute mapping | 4 | DPP mapping |
| O5 | RQ4 trace usability | 5 | Reviewer |

Không bắt đầu trước G4.

---

## 16. Critical path

```text
G0 → P1.2 → P1.6 → P2.2 → P2.3 → P3.1
   → P3.4/P3.5 → P4.1 → P4.6 → P5.1
   → P5.5 → P6.1 → P6.4 → P7.1
   → P8.2 → P8.4 → P9.1
```

Trễ P1.2/P2.2/P3.4/P5.5 ăn trực tiếp G6.

---

## 17. Checklist gate

### G1
- [ ] 6 CQ.
- [ ] 6 MVP rule.
- [ ] Source–claim–rule matrix.
- [ ] B0′ 6 checks.
- [ ] External feasibility decision.

### G2
- [ ] Profile/schema parse.
- [ ] RDF bundle round-trip.
- [ ] 6 rule.
- [ ] 3 bundle.
- [ ] Assessment schema.

### G3
- [ ] 4 test bundle/20 finding.
- [ ] Labels review.
- [ ] Leakage audit.
- [ ] Freeze hash.
- [ ] Baseline.

### G4
- [ ] E1/E2.
- [ ] External feasibility.
- [ ] Metrics.
- [ ] Code freeze.

### G5
- [ ] Tables/CI/error.
- [ ] Limitations.
- [ ] Review.

### G6
- [ ] Report.
- [ ] Clean replay.
- [ ] Licence.
- [ ] Package.

### G7
- [ ] Final replay.
- [ ] Hash/checklist.
- [ ] Backlog.
