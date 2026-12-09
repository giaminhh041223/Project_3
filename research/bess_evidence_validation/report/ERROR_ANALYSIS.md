# Error analysis

## A. E1 trên bộ A3 đã freeze (12/11/2026)

**AI-assisted; no human review.** Freeze `bench/freeze_2026-11-12_a3.json` (commit `4324cfc`); nhãn commit `50b55fe` trước mọi lần chạy engine trên ca A3. Sau đó có bản `freeze_2026-11-12_a3_r2.json`: chỉ sửa harness (`src/bev/benchmark.py`, `run_all.py` lọc ca MVP), code rule và ca không đổi; E1 chạy lại trên r2 cho kết quả trùng khớp hoàn toàn với r1. Bản `freeze_2026-11-12_a3_r3.json` là engine rules **1.1.0** (sửa ER13/ER14, mục A.4); ca, nhãn, policy không đổi. Lệnh: `python tools/run_e1.py` (tự kiểm hash freeze hiện hành, từ chối chạy nếu lệch). Kết quả đầy đủ: `results/E1/A3_E1_RESULTS_rules-<phiên bản>.md` và `.json` (thư mục `results/` không được git theo dõi; kết quả 1.0.0 được chạy trên freeze r2). Bảng A.1 là rules 1.0.0. Từ 08/12/2026 `tools/run_e1.py` dùng freeze r4 (`bench/freeze_2026-12-08_a3_r4.json`, rules **1.1.1**, mục A.5); số trên test không đổi qua ba phiên bản.

### A.1 Kết quả chính — A3 test (22 bundle, 80 claim, 42 finding kỳ vọng)

Strict match (rule, focus, status). CI95 = bootstrap 2000 lần theo bundle, seed 20261112.

| Profile | TP | FP | FN | F1 | CI95 F1 | Kết luận `consistent` khi kỳ vọng `insufficient_evidence` |
|---|---:|---:|---:|---:|---|---:|
| B0 (R01 lỏng) | 1 | 0 | 41 | 0,047 | [0,038; 0,140] | 19/19 |
| B0′ (R01 strict) | 3 | 0 | 39 | 0,133 | [0,045; 0,259] | 18/19 |
| B1 (R01–R03) | 9 | 0 | 33 | 0,353 | [0,105; 0,559] | 18/19 |
| B2 (B1 + R05) | 28 | 0 | 14 | 0,800 | [0,635; 0,920] | 8/19 |
| **B3 (đủ 6 rule)** | **42** | **0** | **0** | **1,000** | [1,000; 1,000] | **0/19** |
| B3 bỏ R04 | 38 | 0 | 4 | 0,950 | [0,885; 0,989] | 4/19 |
| B3 bỏ R05 | 13 | 0 | 29 | 0,473 | [0,267; 0,640] | 14/19 |
| B3 bỏ R06 | 32 | 0 | 10 | 0,865 | [0,719; 0,971] | 4/19 |

- Theo họ lỗi (B3): F1–F6, ca biên và ca nguồn thật đều 100% khớp nhãn; 2 ca đối chứng không sinh finding nào (đúng kỳ vọng).
- `not_comparable` bị kết luận thành `inconsistent`: 0/9 ở mọi profile. Con số này bằng 0 do cấu trúc engine (R06 chỉ chạy khi R05 kết luận comparable), không phải bằng chứng độ bền.
- Claim-level, B0′ sáu kiểm tra cấu trúc (`structural_baseline.py`): recall 0,167 (2/12 claim có lỗi R01–R04); B3: 12/12.
- A3 dev (20 bundle, 32 finding): B3 TP 29, FN 3, FP 0 (F1 0,951). MVP test (4 bundle): B3 20/20, chỉ là kết quả fixture giai đoạn MVP.

### A.2 Diễn giải — đọc trước khi trích số

B3 khớp 42/42 **không** phải bằng chứng engine đúng. Lý do:

1. **Nhãn không độc lập với engine.** Người gán nhãn duy nhất là AI đã dựng ca và đã đọc code engine (danh sách enum, trường bắt buộc, bảng đơn vị) trước khi viết 5 quy ước rubric bổ sung (`04c36ec`). Quy ước như thứ tự R05 hay mẫu số dung sai có thể đã được viết khớp với cách engine làm. Phép đo này chủ yếu cho thấy engine nhất quán với đặc tả do chính người đó viết.
2. **Ca đột biến bám sát ngữ nghĩa rule** (ER1 ở phần MVP vẫn đúng): mỗi toán tử được thiết kế từ cột `checks` của register.
3. **Không có người chấm thứ hai** (A3d chưa có người): nhãn một tác giả, không κ.

Phần có thông tin thật hơn là thứ hạng giữa các profile (B0 < B1 < B2 < B3) và ablation: bỏ R05 làm mất nhiều nhất (F1 0,473), bỏ R04 mất ít nhất (0,950). Thứ hạng này phụ thuộc vào cách phân bổ toán tử trong bộ ca, nên cũng chỉ là mô tả.

### A.3 Lỗi và giới hạn phát hiện ở lượt này

| ID | Vấn đề | Bằng chứng | Hành động |
|---|---|---|---|
| ER13 | R01 không báo khi claim **thiếu hẳn khoá** `sourceEvidence`, dù register liệt kê trường này cho R01 (R04 vẫn bắt) | A3 dev MD-01: kỳ vọng R01 `insufficient_evidence`, B3 trả `consistent` | **Đã sửa ở rules 1.1.0** (mục A.4) |
| ER14 | Trùng `claimId` bị **loader từ chối cả bundle** thay vì thành finding R01 `inconsistent` như register ghi | A3 dev MD-02: `ValueError: duplicate claimId`, mọi finding của bundle bị bỏ sót | **Đã sửa ở rules 1.1.0** theo register (mục A.4). Trùng ID của asset/evidence/context vẫn là lỗi nạp |
| ER15 | Mọi so sánh claim công bố ↔ đo thật đều ra `not_comparable` vì khác `quantityDefinition` (nominal/rated vs test-reference) | R-001, R-003, R-006 | Đúng đặc tả, nhưng nghĩa là engine chưa bao giờ kết luận được "datasheet đúng/sai" trên dữ liệu thật. Cần một chính sách so sánh nominal ↔ đo có nguồn, nếu muốn |
| ER16 | Claim tuổi thọ (chu kỳ) và retention (%) không mã hoá được: bảng đơn vị không có đơn vị chu kỳ và không có quantityKind tỷ lệ | A123 "over 1000 cycles", retention ~93%; Kokam 500 cycles | Loại khỏi bộ ca; ghi là giới hạn phạm vi. Đây là loại claim quan trọng nhất của datasheet |
| ER17 | Bảng đơn vị đặt `K` và `°C` cùng hệ số 1,0 (không có offset 273,15) | `src/bev/units.py`, thấy khi đọc code | **Ghi sai, đính chính 08/12:** hàm đổi đơn vị trả về `None` cho K, nên chương trình không đổi K sang °C ngầm. Đã thêm test `test_kelvin_is_never_converted_silently`. Giới hạn còn lại: claim nhiệt độ ghi bằng K không so được với claim ghi bằng °C |
| ER18 | Dữ liệu BYD trùng giữa MVP dev (B-001/B-004) và test (MVP T-00x, A3 `byd-real`): 4 chữ ký claim | `results/leakage_audit.json` `allCrossSplitDetail`; trong riêng bộ A3 là 0 | Không ảnh hưởng vì engine không chỉnh sau MVP; ghi là giới hạn |
| ER20 | Lời giải thích R05 chung chung ("khác context/policy") cả khi lý do là khác `quantityDefinition`; check R06 in |Δ| theo đơn vị nội bộ, không ghi đơn vị | `python demo.py` trên R-001 và MT-12 | Lỗi truy vết (ER6 cũ); sửa text ở phiên bản engine sau |
| ER21 | Đọc đơn vị không phân biệt hoa thường làm `mWh` thành `MWh` và `MΩ` thành `mΩ` (lệch 10^9 lần) | Đọc lại code 08/12; không ca nào trong 42 bundle dùng hai đơn vị này | **Đã sửa ở rules 1.1.1** (mục A.5) |
| ER22 | Khi bằng chứng thuộc sai loại so với mức yêu cầu, R04 kết luận đúng `insufficient_evidence` nhưng danh sách phần còn thiếu rỗng | CQ22 (ECQ6 trên `dev/R-010`): đáp án là thiết bị, hiệu chuẩn, mẫu; `python tools/run_cq.py` | Giữ nguyên, không sửa sau khi xem kết quả; ghi là giới hạn |
| ER19 | Ca nguồn thật ít đa dạng: 10 bundle, 3 ca chỉ có đối chứng hợp lệ, 1 claim thứ cấp (Herle) không có hash | R-002/R-004/R-007; `ev-herle-table1` | Ghi giới hạn; không gọi là external validation |

### A.4 Engine rules 1.1.0 — sửa ER13/ER14 sau freeze (12/11/2026)

- **Nguyên nhân gốc ER13:** `Claim.from_dict` đổi khoá `sourceEvidence` vắng mặt thành `[]`, nên R01 (kiểm `None`/`""`) không thấy thiếu. Sửa: `Claim.source_evidence_declared`; R01 coi khoá vắng là thiếu. `sourceEvidence: []` khai báo rõ vẫn để R04 xử lý (giữ nhãn MVP B-004).
- **Nguyên nhân gốc ER14:** `Bundle.load` dùng `_index_unique` cho claim, ném lỗi trước khi rule chạy. Sửa: giữ claim đầu, ghi `Bundle.duplicate_claim_ids`; R01 trả `inconsistent` cho ID trùng.
- Test hồi quy: `tests/test_engine.py::test_r01_flags_duplicate_id_and_absent_source_evidence_key` (thay test cũ khẳng định hành vi lỗi). Vẫn 29 test v1.
- `RULE_VERSION` 1.0.0 → 1.1.0; freeze r3 ghi file đổi (`model.py`, `rules.py`, `__init__.py`).

| Tập | Profile | rules 1.0.0 (TP/FP/FN, F1) | rules 1.1.0 (TP/FP/FN, F1) |
|---|---|---|---|
| A3 test | mọi profile | không đổi | không đổi (B3 42/0/0) |
| MVP test | mọi profile | không đổi | không đổi (B3 20/0/0) |
| A3 dev | B0′ | 1/0/31, 0,061 | 3/0/29, 0,171 |
| A3 dev | B2 | 20/0/12, 0,769 | 23/0/9, 0,836 |
| A3 dev | B3 | 29/0/3, 0,951 | 32/0/0, 1,000 |

**Không đọc dev 32/32 là cải thiện được kiểm chứng:** bản sửa nhắm đúng hai ca dev đã thấy lỗi (MD-01, MD-02). Tập test không có ca nào chạm hai lỗi này, nên E1 trên test không đo được bản sửa; bằng chứng duy nhất là test hồi quy.

### A.5 Engine rules 1.1.1 — sửa ER21 (08/12/2026)

- **Nguyên nhân gốc:** `raw_unit_key` hạ toàn bộ chữ về chữ thường trước khi tra bảng, nên mất phân biệt m (milli) và M (mega). Sửa: chữ "M" đứng đầu được tra ở bảng mega riêng; thêm `mWh`, `MΩ` vào danh sách đơn vị.
- Test hồi quy: `test_si_prefix_case_is_not_folded`. Test v1: 29 → 31 (thêm cả test K ở ER17).
- Freeze r4; ca, nhãn, policy không đổi. E1 chạy lại: mọi số trùng 1.1.0. Vì không ca nào chạm lỗi này, E1 không đo được bản sửa; bằng chứng duy nhất là test hồi quy.

### A.6 Câu hỏi năng lực và thời gian chạy (08/12/2026)

- 22 câu trên 12 bundle, 6 mẫu SPARQL (`protocol/cq/`). Đáp án viết tay và commit (`a3bb57a`) trước lần chạy đầu; người viết là AI đã đọc code engine, nên không độc lập. Lệnh: `python tools/run_cq.py`.
- Đúng 21/22: ECQ1 3/3, ECQ2 4/4, ECQ3 5/5, ECQ4 3/3, ECQ5 3/3, ECQ6 3/4. Câu sai: ER22. ECQ3–ECQ5 truy vấn chính finding của engine nên không độc lập với E1.
- Thời gian trên 42 bundle (một máy cá nhân, ba lần đo ngày 08/12/2026): nạp và kiểm trung vị 2–5 ms, lớn nhất 3–11 ms; thêm xuất và đọc lại RDF: trung vị 63–144 ms, lớn nhất 88–354 ms.

---

## B. MVP (28/10/2026, giữ làm lịch sử)

**Ngày:** 28/10/2026  
**Phạm vi:** test/dev fixture suite; không phải external validation.

## 1. Kết quả tổng quát

- 20/20 expected test finding được B3 phát hiện.
- 4/4 expected dev finding được B3 phát hiện.
- 0 false positive trong fixture hiện tại.
- 29/29 unit/integration test pass.
- SHACL structural shapes conform trên RDF export B-001.

Con số 0 false positive **không** chứng minh precision ngoài thực tế: test suite chủ yếu là mutation có kiểm soát, chưa có negative control tự nhiên đủ mạnh.

## 2. Lỗi/điểm yếu đã biết

| ID | Vấn đề | Mức | Bằng chứng | Hành động |
|---|---|---|---|---|
| ER1 | B3 perfect do fixture gần rule semantics | Cao | F1=1.0 trên synthetic test | Không claim external validity; cần external test |
| ER2 | Single-rater labels | Cao | `meta.json` independentReview=false | Cần second reviewer/IAA trước paper |
| ER3 | Multi-rule overlap trên cùng claim | Trung bình | `t1-definition-invalid` có R01 và R02; `t1-missing-quantity` có R01/R02 | Giữ cả hai vì rule khác nhau; báo metric theo rule, không gộp |
| ER4 | R04 qualified không có case thật | Cao | Không nguồn nào có calibration/equipment/sample | Giữ synthetic-only; hạ claim qualified |
| ER5 | R05/R06 chỉ có synthetic cases | Cao | 3 R05 + 1 R06 test finding đều synthetic | Cần pack data/WLTP comparison |
| ER6 | Near-duplicate giữa test và dev | Trung bình | 3 signature lặp | Family split; không gọi independent natural benchmark |
| ER7 | BYD datasheet là published, không measured | Cao | Evidence type SourceDocument | Không dùng cho measured claim |
| ER8 | Oxford 740 mAh là declared | Trung bình | README evidence | Giữ claim published, không rated capacity |
| ER9 | R02 dùng allowlist hẹp | Trung bình | fA, một số đơn vị khác bị insufficient | Ghi rõ allowlist; mở rộng sau |
| ER10 | Chưa external Lecu/CIRPASS | Cao | `deferred` trong source matrix | G1/P6 follow-up |
| ER11 | RDF export chưa phải full round-trip | Trung bình | Chỉ JSON→RDF→parse test | Ghi limitation; cần RDF→JSON loader sau |
| ER12 | Không uncertainty propagation | Trung bình | R06 dùng tolerance policy | Ghi limitation; thêm uncertainty sau |

## 3. Phân bố finding test

| Rule | Expected | Detected B3 |
|---|---:|---:|
| R01 | 4 | 4 |
| R02 | 3 | 3 |
| R03 | 5 | 5 |
| R04 | 4 | 4 |
| R05 | 3 | 3 |
| R06 | 1 | 1 |
| **Tổng** | **20** | **20** |

## 4. Diễn giải

- R01/R02/R03 hoạt động như unit/integration test cho structural/semantic/entity.
- R04 đã implement `effectiveUse` cho claim trong comparison group và có test; chưa có case thật để kiểm adequacy sâu.
- R05/R06 cần dữ liệu thật cùng cấp; hiện chỉ có synthetic.
- B0/B0′ thấp là dự kiến vì không kiểm semantics; B0′ hiện là R01-strict, không phải sáu structural check, nên baseline bị confound bởi số rule. Không dùng để nói B3 “tốt hơn” ngoài fixture.

## 5. Việc cần làm trước external claim

1. Second reviewer cho 20 test finding.
2. de la Vega derive capacity/charge hoặc bỏ R06 thật.
3. Lecu subset/CIRPASS mapping nếu dùng được.
4. Thêm negative control tự nhiên.
5. Chạy clean replay trong venv mới.
