# MVP Report — Evidence-Aware Validation of Structured Battery Technical Claims

**Ngày:** 28/10/2026  
**Branch:** `BEV-BESS`  
**Phiên bản:** MVP 1.0  
**Phạm vi:** structured battery claim bundle có kiểm soát; không phải dossier nguồn hoặc BESS đo thực tế.

---

## 1. Tóm tắt

**Trạng thái:** pre-gate implementation snapshot — G0/G1 chưa đóng vì advisor checkpoint và external data còn blocked. Đây không phải “MVP đã validation”.

MVP đã được triển khai end-to-end trên 8 bundle, 48 claim và 24 finding do tác giả gán nhãn (20 test + 4 dev; single-rater). Engine 6 rule chạy offline, sinh assessment có rule, focus, status, evidence, missing và explanation; RDF export parse được và SHACL structural shapes conform trên bundle hợp lệ.

Trên test suite có kiểm soát:

- B3 cumulative evidence-aware profile: micro-F1 **1.0000**, macro-F1 **1.0000**.
- B0 structural-only: micro-F1 **0.1818**.
- B0′ R01-strict baseline (not a six-check control): micro-F1 **0.3333**.
- B1 entity-aware: micro-F1 **0.7500**.
- B2 comparability-aware: micro-F1 **0.8571**.
- Ablation B3−R04: **0.8889**; B3−R05: **0.8889**.

**Đây là kết quả kiểm chứng implementation trên fixture có kiểm soát, không phải bằng chứng hiệu năng trên hồ sơ BESS thực tế.** Test label do một tác giả tạo; chưa có reviewer độc lập.

---

## 2. Câu hỏi và phạm vi

Câu hỏi:

> Phát biểu này có đúng đối tượng, đúng đại lượng/định nghĩa, đủ điều kiện so sánh và đủ bằng chứng cho kết luận đã nêu không?

Đối tượng là **structured claim bundle** do con người mã hóa, có source locator. MVP không đọc PDF/HTML, không OCR, không LLM extraction, không kiểm tra BESS thực tế.

---

## 3. Dữ liệu

| Nguồn | Cấp | Loại | Dùng trong MVP |
|---|---|---|---|
| BYD HVS 5.1 datasheet V1.0 | stack + module | published | 6 claim real in B-001; B-004 reconstructed |
| Oxford V1 ExampleDC | cell | reported measurement | 5 claim real, 2 evidence |
| BTO separator use case | sample | reconstructed paper example | 5 claim reconstructed |
| Synthetic fixtures | cell/module/pack/stack | synthetic | 4 test bundle + 4 dev findings |
| de la Vega 2025 | EV pack | measured | **deferred**, chưa tải/derive |
| Pylontech US5000 | module | published | **deferred**, chưa verify datasheet gốc |
| Lecu 2026 | cell | external | **deferred**, chưa verify code/data |
| CIRPASS-2 shapes | DPP | structural | **deferred**, chưa mapping |

Không có phép đo pack/BESS thực tế. BYD là công bố nhà sản xuất, không phải measured. Oxford `740 mAh` là README-declared, không phải measured capacity.

---

## 4. Rule và assessment algebra

### MVP rules

| Rule | Chức năng |
|---|---|
| R01 `CLAIM-FIELDS` | Required fields, enum, datatype, identity |
| R02 `UNIT-DEFINITION` | Quantity kind/unit dimension, quantity definition |
| R03 `ENTITY-SCOPE` | Subject, asset level, partOf, cycle |
| R04 `EVIDENCE-ADEQUACY` | Source/evidence profile vs claim use; không bao giờ inconsistent |
| R05 `COMPARABILITY` | Context, policy, comparable/not_comparable/unknown |
| R06 `CONFLICT` | Chỉ chạy khi comparable; relative tolerance |

### Status

- `consistent_with_checked_rules`
- `inconsistent`
- `insufficient_evidence`
- `not_comparable`

Ba trục `coverage`, `outcome`, `comparability` được giữ trong assessment. Không roll-up toàn bundle thành một nhãn.

Profile là **local `urn:bev:` vocabulary + 21-term crosswalk**, chưa import BTO/BattINFO/BDO và chưa có mapping precision. Vì vậy không được gọi là “BTO–BattINFO application profile đã kiểm chứng”.

---

## 5. Kết quả

### 5.1. Test suite

- 4 test bundle, 28 claim, 20 expected finding.
- 4 dev bundle, 20 claim, 4 expected finding. 16 dev claim không có finding label; đây không phải held-out natural test.
- Tổng: 8 bundle, 48 claim, 24 author-labeled finding; 22/28 test claim có label, 6 valid test claim làm negative control.

### 5.2. Baseline

| Profile | Micro P | Micro R | Micro F1 | Macro F1 | Missed finding rate | Wrong inconsistent share |
|---|---:|---:|---:|---:|---:|---:|
| B0 | 1.0000 | 0.1000 | 0.1818 | 0.1111 | 0.9000 | 0.0000 |
| B0′ | 1.0000 | 0.2000 | 0.3333 | 0.1667 | 0.8000 | 0.0000 |
| B1 | 1.0000 | 0.6000 | 0.7500 | 0.5000 | 0.4000 | 0.0000 |
| B2 | 1.0000 | 0.7500 | 0.8571 | 0.6667 | 0.2500 | 0.0000 |
| B3 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | 0.0000 |

**B0′ trong bảng trên là R01-strict, không phải baseline cùng số check với B3.** Planned S01–S06 control đã được implement riêng ở **B0P-S6**, đánh giá claim-level: precision 1.0000, recall 0.3571, F1 0.5263; B3 claim-level 1.0000. B0P-S6 không kiểm unit dimension/entity hierarchy/evidence profile, nên đây là lower-bound structural control. Pair findings bị loại khỏi so sánh claim-level. Chỉ 22/28 test claim có ít nhất một label; 6 claim valid làm negative control. Không có second rater/IAA.

**Diễn giải đúng:** test được xây bằng mutation có kiểm soát gần với rule semantics. B3 đạt F1=1.0 là **implementation verification**, không phải bằng chứng external validity. Precision=1.0 ở mọi profile một phần vì test không có negative control đủ mạnh ngoài các claim valid; cần external test để kiểm false positive.

### 5.3. Ablation

| Variant | Micro F1 | Missed finding rate | Not-comparable accuracy |
|---|---:|---:|---:|
| B3 cumulative | 1.0000 | 0.0000 | 1.0000 |
| B3 − R04 | 0.8889 | 0.2000 | 1.0000 |
| B3 − R05 (also loses R06) | 0.8889 | 0.2000 | 0.0000 |
| B3 − R06 | 0.9744 | 0.0500 | 1.0000 |

R04 và R05 đều đóng góp vào finding coverage; R05 cần thiết cho not-comparable. B3−R05 làm mất luôn R06 vì R06 chỉ chạy khi R05 comparable; vì vậy bảng ghi rõ “also loses R06”. Không có kết luận thống kê do n nhỏ.

### 5.4. Dev suite

B3 đạt 4/4 finding dev; B0–B2 không phát hiện R04. Dev không dùng để tune test labels.

### 5.5. Artifact checks

- 29/29 unit + integration test pass trên Python 3.12.14.
- RDF export B-001 parse được; SHACL structural shapes conforms.
- RDF-authored bundle `B-00-rdf` load được; round-trip T-004 → TTL → bundle giữ input + assessment fields.
- Schema JSON parse được; profile TTL 77 triple; shapes 49 triple.
- Source-locator self-audit: 10/10 claim real/reconstructed kiểm được locator; không phải independent review.
- Leakage audit: 0 duplicate claim ID; 23 claim occurrences across 3 near-duplicate groups; test shares BYD base, so the suite is not independent.
- Clean replay từ ZIP package: 29/29 test pass; B3 micro-F1 1.0000; 20/20 injected fixture finding; trace 1.0000.

---

## 6. Giới hạn

1. **Test synthetic/constructed.** Không phải external validation. B3 perfect score không chứng minh hiệu năng ngoài thực tế.
2. **Single-rater labels.** Không có second reviewer; không có inter-annotator agreement.
3. **No BESS measurement.** BYD là published stack; Oxford là cell; BTO là sample. Không có pack/BESS đo thực.
4. **No external baseline.** Lecu/CIRPASS mapping chưa chạy.
5. **No de la Vega/Pylontech.** Chưa tải/verify; không dùng trong kết quả.
6. **No ingestion.** Không đánh giá annotation/OCR/LLM extraction.
7. **R04 qualified branch không có case thật.** Không nguồn nào có calibration/equipment/sample đầy đủ.
8. **Uncertainty chưa dùng.** R06 dùng tolerance policy, không propagation uncertainty.
9. **B0′ không phải same-check-count control.** Planned S01–S06 chưa implement; baseline comparison bị confound bởi số rule.
10. **Không temporal revision.**
11. **Không chứng nhận an toàn/hiệu năng.**

---

## 7. Tái lập

Từ thư mục branch:

```powershell
& 'D:\Project_3\.venv-bto\Scripts\python.exe' -m unittest discover -s tests -v
& 'D:\Project_3\.venv-bto\Scripts\python.exe' run_all.py
```

Output:

- `results/E1/benchmark.json`
- `results/E2/benchmark.json`
- `results/dev/benchmark.json`
- `results/cases/<bundle>/assessments.json`
- `results/leakage_audit.json`
- `results/run_manifest.json`
- `results/rdf/B-001.ttl`

CLI:

```powershell
& 'D:\Project_3\.venv-bto\Scripts\python.exe' run.py validate --bundle cases/dev/B-001/input --out results/check_B001 --profile B3
& 'D:\Project_3\.venv-bto\Scripts\python.exe' run.py benchmark --cases cases --split test --out results/check_test --profiles B0 B0P B1 B2 B3
& 'D:\Project_3\.venv-bto\Scripts\python.exe' run.py export-rdf --bundle cases/dev/B-001/input --out results/check_B001/bundle.ttl --profile B3
```

---

## 8. Kết luận

MVP chứng minh được:

- profile/assessment algebra chạy được;
- rule engine tất định, offline, có trace;
- baseline structural → entity → comparability → evidence cho thấy hướng đóng góp dự kiến;
- RDF/SHACL và test suite tái lập được.

MVP **chưa** chứng minh:

- độ đúng trên hồ sơ BESS thực;
- external validity;
- superiority thống kê;
- khả năng thay thế thử nghiệm/chứng nhận.

Bước tiếp theo đúng là external validation với Lecu/CIRPASS/de la Vega và reviewer độc lập, không phải tăng số synthetic case để làm đẹp metric.
