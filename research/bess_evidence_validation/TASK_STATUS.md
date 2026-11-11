# Task status — WBS v1.0

**Ngày:** 28/10/2026  
**Kết quả:** 57/63 task mandatory hoàn thành; 3 partial; 3 blocked bởi dữ liệu/người thật. Optional O1–O5 deferred.

## 0. Tổng hợp

| Phase | Tổng | Done | Partial | Blocked |
|---|---:|---:|---:|---:|
| P0 | 5 | 4 | 0 | 1 |
| P1 | 8 | 8 | 0 | 0 |
| P2 | 7 | 6 | 1 | 0 |
| P3 | 8 | 8 | 0 | 0 |
| P4 | 7 | 6 | 1 | 0 |
| P5 | 6 | 5 | 0 | 1 |
| P6 | 6 | 5 | 0 | 1 |
| P7 | 5 | 5 | 0 | 0 |
| P8 | 6 | 5 | 1 | 0 |
| P9 | 5 | 5 | 0 | 0 |
| **Tổng** | **63** | **57** | **3** | **3** |

`Done` = có artefact và kiểm chứng. `Partial` = phần lõi có, phần phụ thuộc nguồn ngoài chưa có. `Blocked` = cần advisor/người thật/dữ liệu ngoài.

---

## P0 — Khóa nhánh

| ID | Task | Status | Evidence |
|---|---|---|---|
| P0.1 | Branch manifest + baseline diff | Done | `branch_manifest.yaml`; baseline unchanged |
| P0.2 | Storage/Git decision | Done | `decisions/DEC-001-storage.md` |
| P0.3 | Plan v1.0 + response | Done | `plan/00..08`; `MANIFEST.sha256` |
| P0.4 | Advisor scope checkpoint | **Blocked** | `decisions/DEC-002-scope.md`; chưa có advisor |
| P0.5 | Licence/secret checklist | Done | `LICENSES.md`; package không credential |

## P1 — Protocol

| ID | Task | Status | Evidence |
|---|---|---|---|
| P1.1 | CQ register | Done | `protocol/cq_register.csv` |
| P1.2 | Rule register | Done | `protocol/rule_register.csv` |
| P1.3 | Evidence matrix | Done | `protocol/evidence_matrix.md` |
| P1.4 | Context policy | Done | `protocol/comparability_policy.md` (policy inline cases; plan) |
| P1.5 | Benchmark protocol | Done | `protocol/benchmark_protocol.md` |
| P1.6 | Source–claim–rule matrix | Done | `protocol/source_claim_rule_matrix.csv`; deferred sources marked |
| P1.7 | Analysis plan + B0′ checks | Done | `protocol/analysis_plan.md`, `baseline_checks.csv` |
| P1.8 | Licence/ethics/external decision | Done | `protocol/data_ethics.md`; `results/external/external_check.md` |

## P2 — Profile/model

| ID | Task | Status | Evidence |
|---|---|---|---|
| P2.1 | Namespace/version manifest | Done | `profile/manifest.yaml` |
| P2.2 | JSON Schema + model | Done | `schema/bundle.schema.json`; `src/bev/model.py` |
| P2.3 | Profile TTL + mapping | Done | Local `urn:bev:` profile + 21-term crosswalk; `results/mapping_audit.json` 21/21 local targets; import BTO/BattINFO ngoài MVP |
| P2.4 | Examples BYD/Oxford/de la Vega | **Partial** | BYD/Oxford/BTO examples; de la Vega deferred |
| P2.5 | RDF-authored bundle | Done | `cases/rdf/B-00-rdf/bundle.ttl`; test pass |
| P2.6 | Fixture âm + SHACL | Done | `fixtures/`; `shapes/structural.ttl`; SHACL conforms |
| P2.7 | RDF round-trip + model review | Done | Input + assessment round-trip; model review internal |

## P3 — Engine

| ID | Task | Status | Evidence |
|---|---|---|---|
| P3.1 | Ingest/report skeleton | Done | `src/bev/ingest` logic in `model.py`; `report.py` |
| P3.2 | R01/R02 | Done | `rules.py`; test |
| P3.3 | R03 + assets | Done | `rules.py`; test |
| P3.4 | R04 | Done | `rules.py`; never-inconsistent test |
| P3.5 | R05 | Done | `rules.py`; test |
| P3.6 | R06 | Done | `rules.py`; conflict/within test |
| P3.7 | CLI + tests | Done | `cli.py`; 29/29 unittest |
| P3.8 | Alpha demo | Done | `demo/alpha.md` |

## P4 — Pilot

| ID | Task | Status | Evidence |
|---|---|---|---|
| P4.1 | 4 dev bundle | Done | `cases/dev/B-001..B-004` |
| P4.2 | Labels + review | Done | `labels/`; author-labelled; no human independent |
| P4.3 | Generator + hold-out | Done | `tools/mutate_cases.py`; `cases/holdout/H-001`; no labels |
| P4.4 | B0–B3 pilot | Done | `results/dev/benchmark.json` |
| P4.5 | Error analysis/fix | Done | `report/ERROR_ANALYSIS.md` |
| P4.6 | Freeze profile/rule | Done | `decisions/DEC-003-rule-freeze.md`; `bench/freeze` |
| P4.7 | Source-locator audit | **Partial** | `reviews/source_locator_audit.md`; author self-audit 10/10, no IR |

## P5 — Test freeze

| ID | Task | Status | Evidence |
|---|---|---|---|
| P5.1 | 4 test bundle | Done | `cases/test/T-001..T-004` |
| P5.2 | Labels test | Done | 20 finding labels |
| P5.3 | Independent label review | **Blocked** | Chưa có human second rater |
| P5.4 | Leakage audit | Done | `results/leakage_audit.json` |
| P5.5 | Freeze test/labels | Done | `bench/freeze_2026-10-28.json` (early freeze) |
| P5.6 | Baseline conformance | Done | `results/E1/benchmark.json`; B0P-S6 claim-level fair structural control (F1 0.5263); engine B0′ is R01-strict proxy |

## P6 — Experiments

| ID | Task | Status | Evidence |
|---|---|---|---|
| P6.1 | E1 main | Done | `results/E1/benchmark.json` |
| P6.2 | E2 ablation | Done | `results/E2/benchmark.json` |
| P6.3 | External feasibility/run | **Blocked** | `results/external/external_check.md`; Lecu/CIRPASS/de la Vega deferred |
| P6.4 | Metrics/CI | Done | `results/benchmark.json`; `constructMetrics` |
| P6.5 | Run manifest + replay | Done | `results/run_manifest.json`; clean replay |
| P6.6 | Code freeze | Done | `decisions/DEC-004-code-freeze.md` |

## P7 — Analysis

| ID | Task | Status | Evidence |
|---|---|---|---|
| P7.1 | Tables | Done | `results/E1`, `report/MVP_REPORT.md` |
| P7.2 | CI/error analysis | Done | `report/ERROR_ANALYSIS.md`; descriptive CI |
| P7.3 | Figures | Done | `report/figures/benchmark_f1.svg` |
| P7.4 | Validity/limitations | Done | report + error analysis |
| P7.5 | Results review | Done | `decisions/DEC-005-results.md` |

## P8 — Report/package

| ID | Task | Status | Evidence |
|---|---|---|---|
| P8.1 | Outline | Done | `report/OUTLINE.md` |
| P8.2 | Methods/Results | Done | `report/MVP_REPORT.md` |
| P8.3 | Discussion/limitations | Done | `report/MVP_REPORT.md` |
| P8.4 | Repro README/clean replay | Done | `package/README.md`; `results/clean_replay` |
| P8.5 | Licence/package/advisor | **Partial** | Licence/package done; advisor review blocked |
| P8.6 | Report candidate | Done | `report/MVP_REPORT.md`; `DEC-006` |

## P9 — Final QA

| ID | Task | Status | Evidence |
|---|---|---|---|
| P9.1 | Clean replay | Done | `results/clean_replay_2026-10-28.txt` |
| P9.2 | Fix blocker | Done | RDF URI/round-trip fixes; tests 29/29 |
| P9.3 | Checklist/hash | Done | `package/SUBMISSION_CHECKLIST.md`; `MANIFEST.sha256` |
| P9.4 | Demo/abstract | Done | `demo/alpha.md`; `report/ABSTRACT.md` |
| P9.5 | Archive/backlog | Done | `report/POST_PROJECT_BACKLOG.md` |

## Optional

| ID | Task | Status |
|---|---|---|
| O1 | R07 provenance/R08 context | Deferred (target) |
| O2 | +4 bundle/+10 finding | Deferred (target) |
| O3 | Lecu subset | Blocked (external data) |
| O4 | CIRPASS mapping | Blocked (mapping/data) |
| O5 | RQ4 trace usability | Blocked (human reviewer) |

## Kết luận

Mandatory MVP đã hoàn tất ở mức code + fixture verification. Không có cơ sở để gọi 3 blocked task là hoàn thành. External validation và independent human review là điều kiện tiếp theo, không phải việc có thể thay bằng synthetic case.
