# 04 — Data, benchmark và evaluation v2

**Mục tiêu:** đánh giá v2 ngoài fixture, có real claims, baseline ngoài và abstention.

---

## 1. Nguyên tắc data

1. Mỗi value có source locator + hash/version.
2. Real/reconstructed/synthetic có nhãn riêng.
3. Không trộn cell/instance/module/pack.
4. Không dùng datasheet như measured.
5. Không suy cell→pack/BESS.
6. Không dùng synthetic để chứng minh external validity.
7. Không đưa restricted data vào package.
8. Test set freeze trước khi xem kết quả.
9. Không dùng validator sinh label.
10. Không đổi metric sau khi xem test.

---

## 2. Nguồn dữ liệu

### 2.1. Nền ontology/test

| Nguồn | Vai trò | Điều kiện |
|---|---|---|
| BTO repo/paper | test method/process | pin commit; import subset |
| BattINFO/BDO | entity/quantity | pin commit/tag |
| QUDT/OM | quantity/unit | pin release |
| PROV-O/SHACL | provenance/validation | W3C |

### 2.2. Real cell claims/measurements

| Nguồn | Vai trò | Ghi chú |
|---|---|---|
| Lecu 2026, 103 claim/124 cell | claim-vs-measurement, coverage, abstention | paper CC BY 4.0; repo MIT; data licence phải verify trước khi dùng |
| Severson 124 cell | cycle life/early-cycle | dùng làm nền Lecu, không tự nhận data mới |
| HUST 77 cell | zero-shot/coverage | chỉ dùng nếu licence |
| Attia 45 cell | external check | coverage proxy risk |
| SNL 30 cell | external/claim update | capacity/conditions |

### 2.3. Pack/module/test

| Nguồn | Vai trò | Ghi chú |
|---|---|---|
| BYD HVS 5.1 | published pack/stack | facts/locator; không measured |
| de la Vega 2025 | measured EV pack | CC BY 4.0; capacity derived; not BESS |
| Pylontech US5000 | module published | verify datasheet; no open licence |
| BTO separator | method/sample | reconstructed; not cell/pack |

### 2.4. Standards/passport

| Nguồn | Vai trò | Giới hạn |
|---|---|---|
| CIRPASS-2 battery shapes | structural baseline | draft; mapping assessment |
| BatteryPass | passport context | không full import |
| QUDT/OM | unit | conversion policy |

---

## 3. Data manifest bắt buộc

Mỗi nguồn:

```yaml
sourceId:
title:
publisher:
url/doi:
retrievedAt:
version/hash:
objectLevel:
sourceCampaign:
evidenceType: published|measured|derived|measured+derived
claimPairReady: pair|source_recorded_only|candidate_pending|not_applicable
licence:
licenceEvidence:
fieldsObserved:
conditionsObserved:
fieldsMissing:
localPath:
allowedForRelease:
```

Không có manifest → không dùng.

---

## 4. Benchmark v2

### 4.1. Quy mô — binding target

Target binding theo `v2/protocol/benchmark_protocol_v2.md` §2:

| Thành phần | Target |
|---|---:|
| Total bundles | 20 |
| Total claims | 80 (50 positive + 30 negative) |
| Expected findings | 60 |
| Real measured pairs | ≥15 |
| Real measured findings (source_native) | ≥10 |
| Real measured consistent pairs | ≥5 |
| Real measured bundles | ≥4 |
| Independent measurement campaigns | ≥2 |
| Non-synthetic bundles | ≥10 |
| Synthetic bundles | ≤10 |
| Real/reconstructed claims | ≥20 |

- 20–30/80–120/60–100 trong master plan là **planning ceiling**, không phải gate. Gate dùng 20/80/60.
- Real measured phải là cặp claim–measurement độc lập; `real_source_recorded` (Oxford ExampleDC) không tính.
- Real measured finding phải `source_native`; lỗi author cài trên cặp thật chuyển thành reconstructed/authored, không tính.
- Lecu/Severson là một campaign; cần campaign thứ hai (HUST/Attia/SNL; de la Vega chỉ derived, không phải gate chính).
- Nếu G0.5 fail: internal 16 bundle/64 claim/48 finding/24 negative; không gọi target/external.

### 4.2. Phân tầng

- Valid.
- Structural.
- Unit/quantity.
- Entity/level.
- Evidence/provenance.
- Comparability.
- Conflict.
- Insufficient/abstention.
- `mixed` chỉ là secondary tag.
- Error provenance: source_native / authored / mutation; không gọi authored là natural.

### 4.3. Split

- Dev 8 (40%), test 12 (60%).
- Mỗi stratum có ≥1 bundle mỗi bên.
- Split theo cluster `sourceRecordId`, deterministic bằng salt commit–reveal; không theo mutation.
- Mọi bundle/claim cùng record vào cùng split; cluster trải stratum thì ghi imbalance.
- Freeze test trước khi chạy.
- Không để claim cùng record ở hai split.
- Family-disjoint chỉ claim được nếu ≥5 campaign; nếu không, audit overlap và ghi limitation.
- Audit exact/normalized claim signature; báo tổng occurrence, không chỉ số nhóm.

### 4.4. Nguồn case

- Real: Lecu claim vs measurement; Severson cell; BYD/de la Vega/Pylontech.
- Reconstructed: real facts organized into dossier.
- Synthetic: mutation, boundary, negative.
- Synthetic không dùng để claim external validity.

---

## 5. Labels và IAA

- Author tạo `opportunities.json` đóng (mọi claim × rule applicable), rồi `expected_assessments.json`.
- Independent human reviewer:
  - 100% bundle real/reconstructed;
  - ≥30% bundle synthetic;
  - double-annotate 60 opportunity: 30 finding + 30 non-finding, trải ≥5 stratum;
  - raw/weighted exact agreement + CI là primary;
  - PABAK/AC1 secondary;
  - Cohen's κ chỉ khi n≥40 và mỗi lớp ≥10, kèm prevalence;
  - mọi disagreement real/reconstructed adjudicate;
  - adjudication log.
- Ngân sách 30h tối thiểu, 32h kế hoạch, gồm review + annotation + adjudication.
- Nếu không có reviewer/second rater:
  - gọi “author-adjudicated labels”;
  - không claim IAA/reliability;
  - G6 fail.
- Không dùng LLM làm final label; LLM chỉ pre-screen, human confirm.

---

## 6. Baselines

| Baseline | Mô tả |
|---|---|
| B0 | required fields/datatype |
| B0′ (B0P-S6) | sáu structural checks, claim-level |
| B1 | B0′ + entity/quantity |
| B2 | B1 + comparability |
| B3 | B2 + evidence adequacy/conflict |
| B3-S2 | B2 + hai placebo rule luôn consistent (R04P/R06P), cùng input access/số rule với B3 |
| Lecu-style | claim/measurement + conditions + coverage gate; chỉ common subset, hold-out theo cell |
| CIRPASS | structural DPP mapping; không P/R finding |

### Nguyên tắc baseline

- Cùng input/labels/split.
- B0′ định nghĩa rõ 6 check; không treo “cùng check-count với B0′”.
- Lecu-style không dùng output Lecu làm labels; nếu case lấy từ Lecu thì baseline chỉ chạy trên non-Lecu subset hoặc held-out cell.
- CIRPASS chỉ structural; không tính finding-level P/R nếu chưa có gold mapping.
- Primary contrast B3 vs B2; B3 vs B3-S2 kiểm tra rule-count; B3 vs B0/B0′ descriptive.
- Trace tách khỏi F1.

---

## 7. Metrics

### 7.1. Ontology/mapping

- CQ coverage.
- Mapping precision/recall.
- Import closure.
- SHACL conformance.
- Cross-level leakage.
- Round-trip fidelity.

### 7.2. Validation

- Finding-level precision/recall/F1.
- False consistency rate.
- False inconsistency rate.
- Not-comparable accuracy.
- Missed conflict count.
- Trace completeness.

### 7.3. Abstention

- Coverage distribution.
- Risk–coverage curve.
- AURC.
- Retention at 60/80%.
- Calibration/error at retained set.
- Abstain reasons.

### 7.4. Real data

- Claim-vs-measurement discrepancy.
- Condition mismatch detection.
- Source locator completeness.
- Entity/instance accuracy.
- Cross-study generalization.

### 7.5. Cost/runtime

- Runtime per bundle.
- Memory.
- Reproducibility.

---

## 8. Thí nghiệm

### E1 — Main benchmark

- B0, B0′, B1, B2, B3, B3-S2.
- Primary contrast B3 vs B2; B3 vs B3-S2 kiểm tra rule-count.
- Same cases/labels.
- Report per-rule/by-origin/by-level.

### E2 — Ablation

- B3 − R04.
- B3 − R05.
- B3 − R06.
- Trace: báo trace completeness, không kỳ vọng đổi F1.

### E3 — Real external

- Lecu held-out theo cell/record.
- CIRPASS mapping structural.
- Pack source (de la Vega/Pylontech) nếu có.

### E4 — Abstention

- Coverage vs error.
- Compare random/quantile.
- Check coverage–lifetime confound.
- Zero-shot study.

### E5 — Human review

- 60 opportunity double-annotate (30 finding + 30 non-finding).
- IAA/adjudication.
- Explanation usefulness (optional).

### E6 — Clean replay

- New venv.
- Same hashes.

---

## 9. Phân tích thống kê

- Paired bootstrap by bundle (≥2.000), 95% CI.
- McNemar nếu đủ cặp.
- Effect size/CI; không p-hack.
- Subgroup: origin, level, rule, campaign, errorProvenance.
- Không subgroup natural nếu <10 source_native finding.
- Error analysis ER1–ER10.
- Report negative results.
- Không suy rộng nếu <60 expected finding.

---

## 10. Điều kiện dừng

- <15 real measured pair hoặc <10 source_native real finding hoặc <5 consistent pair hoặc <2 campaign → internal only, không external.
- <4 real measured bundle → internal only.
- Không có human labels/IAA → không benchmark validated; G6 fail.
- Lecu data unavailable → external comparison conceptual only.
- Lecu case/baseline không tách được theo cell → bỏ Lecu baseline.
- CIRPASS mapping fail → ghi mapping assessment, bỏ khỏi metric.
- Coverage confound → không dùng coverage làm selection criterion.
- Freeze/verifier fail → không chạy test.

---

## 11. Kết luận

v2 chỉ đáng gọi là “real-data validation” nếu có:

- 20 bundle/80 claim/60 finding/30 negative;
- ≥15 real measured pair từ ≥2 campaign;
- ≥10 real measured finding source_native và ≥5 consistent pair;
- ≥4 real measured bundle;
- human labels/IAA;
- baseline ngoài + B3-S2 control;
- freeze JCS + hash + salt trước outcome;
- coverage/abstention;
- reproducible package.

Nếu không, v2 vẫn là **ontology/engine upgrade** hoặc internal implementation check, không phải empirical validation.
