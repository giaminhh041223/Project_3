# 05 — Gates, risks và reproducibility v2

**Mục tiêu:** biến v2 thành kế hoạch có thể dừng đúng lúc, không overclaim và không trộn SoH/SoC.

---

## 1. Gates

| Gate | Điều kiện | Nếu fail |
|---|---|---|
| G0 Scope | advisor chấp nhận v2; non-goals rõ | giữ v1; chỉ W0.1–W0.5, không mở W1 |
| G0.5a Data/people | Lecu licence (paper/data riêng) + 3 pair pilot đạt §2.2 + ≥1 source_native có locator + 1 campaign + second rater độc lập (không advisor COI) + 30h; mục tiêu 14/11/2026 | không mở W6 |
| G0.5b Entity/external | campaign 2 + 3 pilot pair từ DOI/hash gốc, không qua bảng harmonized Lecu; 0 cell trùng; de la Vega/Pylontech/CIRPASS 5 attribute; mục tiêu 28/11/2026 | internal only; không target/external |
| G1 Ontology | pin BTO/BDO/BattINFO; mapping >=95%; import closure; SHACL parse | giảm scope, local crosswalk only |
| G2 Entity | CellModel/CellInstance/Module/Pack/Stack; no cell→pack; review | bỏ pack/BESS, giữ cell |
| G3 Claim/Evidence | claim/measurement/source/provenance; tests | không mở real data |
| G4 Comparability | context/policy/tolerance; unknown/mismatch | bỏ R05/R06 real |
| G5 Engine | RDF ABox + SHACL + SPARQL + Python; v1 regression | giữ v1 engine, chỉ ontology |
| G6 Real data | 20 bundle/80 claim/60 finding/30 negative; ≥15 real measured pair từ ≥2 campaign; ≥10 real finding source_native; ≥5 consistent pair; ≥4 real bundle; ≥10 non-synthetic; ≤10 synthetic; ≥20 real+reconstructed claim; human labels/IAA; freeze trước outcome | gọi là ontology upgrade/internal; G6 fail |
| G7 External | Lecu held-out theo cell; CIRPASS structural; error analysis | báo cáo không external finding-level |
| G8 Release | clean replay; licence; claims; hash; freeze verifier | không release |

- Target binding theo `v2/protocol/benchmark_protocol_v2.md`; 20–30/80–120/60–100 chỉ là planning ceiling.
- Freeze sớm nhất 31/01/2027; working assumption 28/02/2027; không claim v2 empirical trước G0.5 + W5.
- 31/12/2026 chỉ giao v1 final + W0 protocol/pins/register.

---

## 2. Risk register

**Register-of-record:** `v2/decisions/RISK_REGISTER_V2.md` (ID `RK-V2-xx`). Bảng dưới là bản tóm tắt cũ; không dùng R1–R15 để theo dõi/đóng risk.

| ID cũ | Risk tóm tắt | Crosswalk |
|---|---|---|
| R1 | Import ontology drift | RK-V2-18 |
| R2 | Lecu data/code licence | RK-V2-01 |
| R3 | No real pack/BESS | RK-V2-03, RK-V2-13; scope DEC-V2-001 |
| R4 | Human labels unavailable | RK-V2-07 |
| R5 | Benchmark too small | RK-V2-06 |
| R6 | Coverage proxy/confound | RK-V2-18 |
| R7 | LLM extraction errors | RK-V2-04 |
| R8 | Tolerance overfit | RK-V2-18 |
| R9 | Scope creep to SoC/SoH | RK-V2-15 |
| R10 | Overclaim | RK-V2-14 |
| R11 | Class vs instance confusion | RK-V2-18 |
| R12 | Unit conversion silent | RK-V2-18 |
| R13 | Provenance incomplete | RK-V2-04, RK-V2-18 |
| R14 | Data leakage | RK-V2-12, RK-V2-13 |
| R15 | Reproducibility fail | RK-V2-16 |

---

## 3. Fallback/descope

### Nếu không có Lecu code/data

- Không dùng Lecu baseline.
- Giữ external comparison conceptual.
- Không claim external validity.

### Nếu không có pack/BESS data

- Chỉ cell/module published.
- Bỏ W2.2/W6.4 pack measurement.
- Không suy cell→pack.

### Nếu không có human reviewer

- Author labels only.
- Không IAA/reliability.
- Không gọi “validated benchmark”.

### Nếu ontology import fail

- Local crosswalk + pinned term snapshot.
- Không claim BTO/BattINFO-based.
- G1 descope.

### Nếu benchmark nhỏ

- Internal 16 bundle/64 claim/48 finding/24 negative; 8 dev/8 test.
- Không gọi target/external validity; G6 fail.
- Báo CI và effect size, không suy population.

---

## 4. Reproducibility

### 4.1. Version

- `profileVersion: bev-2.0.0`
- `ruleVersion: 2.0.0`
- BTO/BDO/BattINFO/QUDT pins.
- cases/labels hash.
- run manifest.

### 4.2. Clean replay

- Venv mới.
- Cài lock.
- Chạy v1 regression + v2 benchmark.
- So hash.
- Không dùng cache.
- Ghi OS/Python/deps.

### 4.3. Package

- Không PDF/MAT/Parquet restricted.
- Source locator/hash.
- `LICENSES.md`.
- `CITATION.cff` nếu public.
- `MANIFEST.sha256`.
- expected summary.

### 4.4. Data protection

- Không API key/credential.
- Không data nội bộ.
- Không upload restricted.
- Nếu LLM: env var/budget/cache.

---

## 5. Review process

1. V2 plan review: 2 critics + 2 Q1-style.
2. G1 mapping review: independent domain reviewer.
3. G3 evidence review: code/data review.
4. G6 label review: human second rater.
5. G7 external review: method/statistics reviewer.
6. G8 release review: reproducibility.

Không dùng AI thay human label/advisor; AI chỉ review kỹ thuật.

---

## 6. Publication strategy

### Resource/applied paper

- profile + benchmark + real data.
- Target: semantic web/industry data journal.
- Claim: evidence-aware validation, not SOTA.

### Method paper

- chỉ sau external validation và ablation.
- Không claim first.

### Negative results

- Có thể báo cáo nếu coverage/abstention không cải thiện.
- Không che.

---

## 7. What not to do

- Không gọi B3 fixture F1=1.0 là external.
- Không gọi CIRPASS mapping là baseline nếu chưa chạy.
- Không dùng Lecu labels làm labels của mình.
- Không dùng coverage làm lifetime proxy.
- Không import full ontology rồi sửa.
- Không thêm SoC/SoH vào v2.
- Không dùng LLM làm oracle.
- Không chứng nhận BESS.

---

## 8. Definition of done v2

- G1–G8 pass hoặc descope có ghi.
- Mapping/import SHA.
- Entity/instance tests.
- Claim/evidence/provenance tests.
- Benchmark real/synthetic.
- Human labels/IAA. Nếu chỉ có author labels: ghi “author-adjudicated”, G6 fail, **không** được gọi validated/reliability.
- Freeze manifest JCS + salt + verifier pass.
- External comparison hoặc explicit fail.
- Clean replay.
- Report limitations.

---

## 9. Kết luận

v2 thành công nếu:

1. Ontology thực sự có nguồn, không chỉ local.
2. CellInstance/Claim/Measurement rõ.
3. Real data + external baseline.
4. Có abstention và trace.
5. Không overclaim.

Nếu thiếu data/người, dừng ở V2A và ghi rõ.
