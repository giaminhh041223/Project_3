# 03 — Work packages v2

**Tổng effort:** 338 giờ core (300h gốc + 10h freeze tool + 18h benchmark/IAA + 10h enumerator/B3-S2) + ~398 giờ gồm buffer; không phải deadline 31/12.  
**Nhịp gợi ý:** 9–12 tháng ở 10–15h/tuần hoặc 6–9 tháng ở 15–20h/tuần.  
**Đơn vị:** bundle = dossier/tình huống; claim = assertion; finding = rule outcome. Binding target: 20 bundle/80 claim/60 finding/30 negative; planning ceiling 20–30/80–120/60–100. `SOC window` là điều kiện test, không phải quantity SoC/SoH.  
**Owner:** R = researcher, A = advisor, IR = independent reviewer.

---

## W0 — Governance và scope (16h)

| ID | Task | Owner | h | Dep | Output | Acceptance |
|---|---|---|---:|---|---|---|
| W0.1 | Chốt scope v2 và non-goals | R+A | 2 | — | `DEC-V2-001` | A chấp nhận; SoH/SoC ngoài v2 |
| W0.2 | Pin version BTO/BattINFO/BDO/QUDT | R | 2 | W0.1 | `ontology_pins.json` | commit/tag/release rõ |
| W0.3 | Data/licence register | R | 2 | W0.1 | `data_register.csv` | mỗi nguồn có licence/hash |
| W0.4 | Benchmark/freeze protocol v2 | R | 1 | W0.1 | `benchmark_protocol_v2.md` | split/freeze/IAA |
| W0.5 | Risk/decision log | R | 1 | W0.1 | `RISK_REGISTER_V2.md`; `DECISION_LOG.md` | 18 risk; decision/pending tách; review 2 agent |
| W0.6 | Data/people feasibility spike | R | 8 | W0.3 | `results/G0.5_feasibility.md` | Lecu licence + 3 pair pilot; campaign 2 + 3 pair; second rater tên; 30h cam kết |

Gate G0: scope + pins + data register.
Gate G0.5a: 3 pair pilot + licence + rater + 30h trước W6; G0.5b: campaign 2 + 3 pair + external data trước W2.2/W6.4/W7.2; không chặn W1.

**Nếu chưa có advisor:** W0 vẫn là proposal; chỉ W0.2/W0.3 làm được. W1–W6 chờ G0/G0.5.

---

## W1 — Ontology inheritance và mapping (44h)

| ID | Task | Owner | h | Dep | Output | Acceptance |
|---|---|---|---:|---|---|---|
| W1.1 | Tạo BTO subset snapshot | R | 6 | G0 | `tbox/bto_subset.ttl` | parse; import closure |
| W1.2 | Tạo BattINFO/BDO subset | R | 8 | G0 | `tbox/battinfo_bdo_subset.ttl` | class/property dùng thật |
| W1.3 | Mapping exact IRI 30–50 term | R | 8 | W1.1–W1.2 | `mapping_v2.csv` | source/target/version/test |
| W1.4 | Mapping audit độc lập | IR | 8 | W1.3 | `mapping_review.md` | precision/coverage; bất đồng ghi |
| W1.5 | CQ register v2 (8 CQ) | R | 4 | W1.3 | `cq_v2.csv` | CQ→SPARQL/rule |
| W1.6 | SHACL shapes v2 | R | 6 | W1.1–W1.3 | `shapes/v2.ttl` | structural/evidence/context |
| W1.7 | Regression test v1→v2 | R | 4 | W1.6 | `tests/regression` | v1 cases vẫn pass |

Gate G1: mapping + shapes + CQ + regression.

---

## W2 — Entity/instance hierarchy (34h)

| ID | Task | Owner | h | Dep | Output | Acceptance |
|---|---|---|---:|---|---|---|
| W2.1 | CellModel/CellInstance | R | 6 | G1 | `model/entity.py` | model≠instance |
| W2.2 | Module/Pack/Stack/BESS boundary | R | 8 | W2.1, G0.5b | `model/hierarchy.py` | partOf + level |
| W2.3 | Topology series/parallel/count | R | 4 | W2.2 | `model/topology.py` | chỉ khi có nguồn |
| W2.4 | No cell→pack rule | R | 4 | W2.2 | `rules/entity_rules.py` | cell evidence không pass pack |
| W2.5 | Fixtures cell/module/pack | R | 6 | W2.1–W2.4 | `fixtures/entity` | positive/negative |
| W2.6 | Entity audit với BTO/BattINFO | A+IR | 6 | W2.5 | `reviews/entity.md` | không category error |

Gate G2: entity hierarchy + no-cross-level + review.

---

## W3 — Claim/evidence/provenance (34h)

| ID | Task | Owner | h | Dep | Output | Acceptance |
|---|---|---|---:|---|---|---|
| W3.1 | Claim schema v2 | R | 4 | G1 | `schema/claim_v2.json` | subject/quantity/type/use |
| W3.2 | Measurement/Test/SourceRef | R | 6 | W3.1 | `schema/measurement_v2.json` | locator/page/row/hash |
| W3.3 | CellInstance separation | R | 4 | W2.1 | `model/instance.py` | serial/lot optional |
| W3.4 | DerivedClaim + algorithm/version | R | 4 | W3.1 | `model/derived.py` | provenance/uncertainty |
| W3.5 | PROV-O mapping | R | 6 | W3.2 | `profile/prov_mapping.ttl` | used/wasDerivedFrom |
| W3.6 | Evidence adequacy v2 | R | 6 | W3.2–W3.5 | `rules/evidence_v2.py` | documented/reported/qualified/derived |
| W3.7 | Fixtures/finding tests | R | 4 | W3.6 | `tests/evidence` | positive/negative/unknown |

Gate G3: claim/evidence/provenance.

---

## W4 — Context/comparability (36h)

| ID | Task | Owner | h | Dep | Output | Acceptance |
|---|---|---|---:|---|---|---|
| W4.1 | Context schema v2 | R | 4 | G1 | `schema/context_v2.json` | T/C-rate/SOC/method |
| W4.2 | Policy registry theo test type | R | 6 | W4.1 | `policies/v2/` | source/tolerance |
| W4.3 | R05 comparability v2 | R | 6 | W4.2 | `rules/comparability_v2.py` | unknown/mismatch |
| W4.4 | R06 conflict + uncertainty | R | 6 | W4.3 | `rules/conflict_v2.py` | không chạy khi NC |
| W4.5 | Multi-level comparison | R | 4 | W4.1 | `rules/level.py` | cell vs pack = NC |
| W4.6 | Context tests | R | 4 | W4.3–W4.5 | `tests/context` | boundary cases |
| W4.7 | Opportunity enumerator độc lập | IR | 6 | W4.1–W4.4 | `tools/enumerate_opportunities.py`; `enumerator_diff.json` | 0 key/count mismatch chưa adjudicate |

Gate G4: comparability + tests.

---

## W5 — Validation engine (46h)

| ID | Task | Owner | h | Dep | Output | Acceptance |
|---|---|---|---:|---|---|---|
| W5.1 | RDF ABox builder | R | 6 | G3 | `src/bev/rdf_abox.py` | JSON→RDF |
| W5.2 | SHACL validation | R | 6 | W5.1 | `validation/shacl.py` | v2 shapes |
| W5.3 | SPARQL CQ runner | R | 6 | W1.5 | `validation/cq.py` | CQ outputs |
| W5.4 | Python rule integration | R | 6 | W4 | `rules/engine_v2.py` | 8–10 rule |
| W5.5 | Trace builder v2 | R | 4 | W5.4 | `report/trace_v2.py` | rule/policy/evidence/missing |
| W5.6 | Report + coverage JSON | R | 4 | W5.5 | `report/report_v2.py` | machine-readable |
| W5.7 | Regression/clean run | R | 4 | W5.1–W5.6 | `tests/full_v2` | v1 + v2 pass |
| W5.8 | Freeze tooling JCS/salt/verify | R | 10 | W5.7 | `tools/freeze.py` | JCS vectors; dry-run 8 v1; verify pass |

Gate G5: full validation engine v2.

---

## W6 — Real data, benchmark, abstention (88h)

| ID | Task | Owner | h | Dep | Output | Acceptance |
|---|---|---|---:|---|---|---|
| W6.1 | Lecu 103 claim/124 cell acquisition + 10 pair | R | 8 | G0.5a | `data/lecu/` | licence/hash/schema; 10 pair có 2 locator |
| W6.2 | Second campaign manifest + 5 pair | R | 6 | G0.5b | `data/manifest.csv` | source/kind/licence; 5 pair campaign 2 |
| W6.3 | Real cell claim/measurement cases | R | 8 | W6.1–W6.2 | `cases/real/` | ≥15 real pair; ≥4 real bundle |
| W6.4 | Pack/module data (de la Vega/Pylontech) | R | 8 | G0.5b | `data/pack/` | source/hash; derived label |
| W6.5 | Benchmark 20 bundle/80 claim/60 finding | R | 16 | W6.3–W6.4 | `cases/v2/` | 30 negative; ≥10 source_native real finding; real/synthetic labels |
| W6.6 | Human labels + IAA | R+IR | 30 | W6.5 | `labels_v2/` | second rater; 60 opportunity (30/30); raw/weighted agreement; κ nếu đủ n |
| W6.7 | Freeze/leakage audit | R | 2 | W6.6 | `bench/freeze_v2.json` | JCS/salt/hash; freeze trước outcome eval |
| W6.8 | Coverage/abstention eval | R | 6 | W6.7 | `results/coverage/` | risk–coverage/AURC trên frozen test |
| W6.9 | B3-S2 placebo control | R | 4 | W5.4 | `rules/placebo.py`; `results/E1/b3s2.json` | cùng input access; 2 placebo rule |

Gate G6: real benchmark + IAA + abstention.

---

## W7 — External comparison/publication (28h)

| ID | Task | Owner | h | Dep | Output | Acceptance |
|---|---|---|---:|---|---|---|
| W7.1 | Lecu subset baseline | R | 6 | G6 | `results/lecu_baseline.json` | mapped claims |
| W7.2 | CIRPASS mapping assessment | R | 6 | G6, G0.5b | `results/cirpass/` | attribute mapping |
| W7.3 | External pack/BESS check | R | 4 | W6.4 | `results/external.md` | data or explicit fail |
| W7.4 | Error/ablation analysis | R | 6 | W7.1–W7.3 | `analysis/error_v2.md` | baseline/ablation |
| W7.5 | Resource paper draft | R+A | 6 | W7.4 | `paper/draft.md` | claims matched to evidence |

Gate G7: external + draft.

---

## W8 — Packaging/repro (12h)

| ID | Task | Owner | h | Dep | Output | Acceptance |
|---|---|---|---:|---|---|---|
| W8.1 | Clean environment | R | 3 | G7 | `package/replay.txt` | new venv |
| W8.2 | Manifest/hash | R | 3 | W8.1 | `MANIFEST` | 0 fail |
| W8.3 | Licence/attribution | R | 3 | W8.1 | `LICENSES.md` | all sources |
| W8.4 | Final checklist | R | 3 | W8.2–W8.3 | `SUBMISSION_CHECKLIST` | no blocker |

Gate G8: package release.

---

## Critical path

```text
G0 → W1.1/W1.2 → W1.3 → W1.6 → W2.1 → W3.1
   → W3.6 → W4.3 → W5.4 → W6.3 → W6.6
   → W6.7 → W7.1 → W7.4 → W7.5 → W8
```

## Descope

Nếu thiếu data/người:

- Dừng ở W5 (V2A) — ontology/engine v2.
- Bỏ W6.4 pack; giữ cell.
- Bỏ W7.2 CIRPASS nếu mapping fail.
- Không gọi là v2 validated nếu thiếu W6.6.

## Không bắt đầu

- SoH/SoC estimator (v3).
- Full BESS digital twin.
- Full passport.
- LLM extraction production.
