# TASK STATUS — v3.0, V0 (scope, định nghĩa, dữ liệu)

> 🔧 **CẢI CHÍNH 11/11/2026 (audit AI, không có review của người):**
> - **Lỗi parse ISU đã sửa.** Parser cũ cắt mảng tại `[]` (RPT thiếu) → 40/251 cell sai `n_rpt`/`cap_last`/`fade`. Số đúng: RPT/cell **2–80, median 19** (không phải 17); fade C/5 median **52,79%** (không phải 51,05%). `v3/data/isu_rpt_summary.csv` và `v3/data/campaign2/isu_cells.csv` đã sinh lại, khớp 251/251 với bản audit độc lập. Mọi số ISU ghi trước ngày này trong file này, `paper/draft.md`, `data/ACQUISITION_LOG.md`, `analysis/EVIDENCE_DEPTH_v3.md` là **số cũ**.
> - **`v3/bench/` ngừng dùng làm bằng chứng** (xem `v3/bench/README.md`). Không trích: 54/54, 52/54, 48/48, 0,875, "2/6 cell", "EOL 4/4", ablation 0/24 và 0/66.
> - **Test v3 hiện là 43** (40 + 3 test parser); con số "35" và "116" bên dưới là số cũ.
> - C/2 **có** trong cả 251 file RPT; bảng nhóm→điều kiện của ISU **vẫn thiếu**.
> - Hướng paper đã đổi: `plan/paper/PAPER_PLAN_2026-11-11.md`.

**Ngày:** 01/11/2026 — **cập nhật sau review độc lập: các gate V1–V4 MỞ LẠI.**  
> ⚠️ **RÚT TUYÊN BỐ:** review độc lập ngày 01/11/2026 phát hiện blocker (benchmark circular, 6/6 nhãn conflict sai cell, leakage/split, policy bị tune sau khi xem outcome, Tier B/absolute và stage chỉ kiểm nhãn tự khai). **Không dùng "accuracy 54/54" hay "gate đã đóng"** cho đến khi sửa. Biên bản: `v3/reviews/INDEPENDENT_REVIEW_2026-11-01.md`; sửa chữa: `v3/reviews/REMEDIATION_2026-11-02.md`. Đã sửa B1–B4 + coverage/trace + SHACL tier/stage + mapping; **còn nợ** claim schema, D3-2 strictness, checkpoint key, fade cap, comparability 4 trục, CQ. Benchmark hiện là **conformance 48/48 với nhãn tự dựng, slot-baseline 0,875** — không phải accuracy; **kết quả lịch sử cần báo là 52/54 (POL v1.0.0)**.
**Phạm vi:** V0 đóng có điều kiện; V1–V5 **mở lại ở mức tuyên bố**.
**Trạng thái gate V0:** **Closed — conditional (V0c)** theo `DEC-V3-003` (owner ký 01/11/2026; IR-D2 defer).  
**Nguyên tắc:** `Done` = có artefact; `Proposed` = artefact chưa được duyệt; `IR-DEFERRED` = đóng có điều kiện; không task nào được gọi là "đã duyệt" hay "đã kiểm chứng".

---

## 0. Tổng hợp

| Task | Output | Trạng thái |
|---|---|---|
| V0.1 | Scope + D3-1…D3-4, D3-6…D3-8 + `DEC-V3-001/002` | **Approved — owner ký 01/11/2026** |
| V0.2 | `v3/data/register_v3.csv` + `v3/data/evidence_tiers.csv` + Oxford Tier A | **Done — Proposed; Tier A Oxford đạt** |
| V0.3 | `v3/decisions/RISK_REGISTER_V3.md` | **Done — Proposed; IR-DEFERRED (IR-D2)** |
| V0.4 | `v3/protocol/freeze_v3.md` | **Done — Proposed** (spec, chưa freeze) |
| **Gate V0** | định nghĩa + register + protocol + chữ ký | **Closed — conditional (V0c)** |

---

## 1. Bảng task V0.1–V0.4

| ID | Task | Owner | Output | Acceptance (theo `plan/v3/01_WBS.md`) | Status | Evidence |
|---|---|---|---|---|---|---|
| V0.1 | Chốt scope + D3-1…D3-4, D3-6…D3-8 | R+A | `plan/v3/00_SCOPE.md` rev.2; `DEC-V3-001-scope.md`; `DEC-V3-002-definitions-freeze.md` | owner ký; advisor xác nhận nếu có; ghi rõ ngoại lệ so với `DEC-V2-001` §35 | **Approved — owner ký 01/11/2026** | cả hai DEC đã ký bởi chủ dự án ngày 01/11/2026 (xác nhận qua phiên); advisor không có nên cột advisor để trống, không suy diễn; ngoại lệ so với `DEC-V2-001` §35 đã ghi ở `DEC-V3-001` §1 |
| V0.2 | Data register v3 (trajectory + BMS) | R | `v3/data/register_v3.csv`; `v3/data/evidence_tiers.csv`; `v3/data/oxford_rpt_summary.csv`; `v3/data/ACQUISITION_LOG.md` | mỗi nguồn có licence/hash/locator; tách `has_bms_ground_truth` | **Done — Proposed; Tier A Oxford đạt** | 9 dòng dữ liệu; **10 giá trị hash đã tính lại và khớp** ngày 01/11/2026; mọi dòng `has_bms_ground_truth=no`; **Oxford Tier A đã tải**: 266.164.290 B, sha256 `a8f0b928…`, 8 cell, 519 dòng characterization 1C/40 °C, `rpt-local-verified`; Severson = Tier B; SNL Tier A tiềm năng nhưng chưa có raw/licence (`SNL_REQUEST.md` chưa gửi). Phân tích: `v3/analysis/EVIDENCE_DEPTH_v3.md` |
| V0.3 | Risk/decision log v3 | R | `v3/decisions/RISK_REGISTER_V3.md` | RK-V3-01…09 có entry gate + close; **review độc lập** | **Done — Proposed; IR-DEFERRED (IR-D2)** | đủ 9 risk (thêm RK-V3-09 IR-deferred), mỗi risk có trigger/mitigation/close/gate; review độc lập **chưa có**, được defer theo `DEC-V3-003` §4 (IR-D2) |
| V0.4 | Freeze protocol v3 (kế thừa v2 §8) | R | `v3/protocol/freeze_v3.md` | JCS/salt/split theo cell; khác biệt v2 được nêu rõ | **Done — Proposed** | §2 kế thừa JCS/salt/verifier/cluster; §3 nêu 5 khác biệt (split theo cell, policy stratum, freeze trước outcome, định nghĩa freeze từ V0, SOC window trong context); **không có salt, không có ngày freeze** |

Ghi chú V0.3: `Done — Proposed` chỉ nói **artefact đã có**. Acceptance của WBS yêu cầu "review độc lập"; hiện chưa có IR người, nên **V0.3 chưa đạt acceptance đầy đủ**. Không được đọc dòng này như "risk đã được review".

---

## 2. Gate V0 — đóng có điều kiện (V0c)

| Điều kiện gate (`00_SCOPE` §8) | Trạng thái | Ghi chú |
|---|---|---|
| D3-1…D3-4, D3-6…D3-8 freeze | **Đạt** | `DEC-V3-002` đã ký owner 01/11/2026; giá trị + hệ quả + thẩm quyền đầy đủ |
| Data register v3 | **Đạt** | `register_v3.csv` + `evidence_tiers.csv`; 10 hash kiểm lại; 0 nguồn BMS |
| `DEC-V3-001/002` ký | **Đạt** | owner ký 01/11/2026 (xác nhận qua phiên); không có advisor |
| Advisor xác nhận | **Không áp dụng** | repo không có advisor; ghi limitation, không thay bằng AI |
| Review độc lập V0.3 | **Deferred** | `DEC-V3-003` §4, mục **IR-D2**; artefact gắn nhãn "no human IR" |
| Freeze protocol V0.4 | **Đạt ở mức spec** | đúng "spec, chưa freeze"; không salt/ngày |

**Kết luận: Gate V0 = Closed — conditional (V0c).** Điều kiện kèm theo `DEC-V3-003` §2: nhãn `AI-assisted technical review; no human IR`; không dùng kết quả để công bố trước khi có IR; không nới dữ liệu/định nghĩa.

**Nợ còn lại (không chặn V1):**
1. **IR-D2** — IR người review `RISK_REGISTER_V3.md` (mở lại trước công bố/G6).
2. **Baseline hash `v2/` — đã xong 01/11/2026.** `v2/MANIFEST_BASELINE.sha256` (182 file) + `v2/tools/hash_baseline.py --verify` = 0 drift; từ nay mọi sửa `v2/` phải verify lại. Phần review owner/IR của RK-V3-08 vẫn mở.
3. **D3-7** — đang chờ owner chọn A/B/C (`v3/analysis/EVIDENCE_DEPTH_v3.md` §6); `DEC-V3-004` ở trạng thái Proposed, **chưa có hiệu lực**.

---

## 3. V1–V5 — V1 Done (V1.1–V1.5), V2–V5 chưa mở

| Gate | Trạng thái | Điều kiện / blocker |
|---|---|---|
| V1 — ontology mở rộng | **Done — Proposed (V1.1–V1.5)** | 4 verifier Failures 0; V1.3 ở mức technical audit (IR‑D3) |
| V2 — trajectory/stage model | **Done — Proposed (V2.1–V2.4; DEC-V3-007)** | Hai nhánh per-cycle/checkpoint; 10 fixture; 17/17 test OK; `v3/reviews/V2/review_v2.md` |
| V3 — rule engine | **Done — Proposed (POL-V3-001 approved; DEC-V3-008)** | 4 rule + trace; **116 test OK** (29 v1 + 52 v2 + 35 v3); gate đóng mức kỹ thuật; `v3/reviews/V3/review_v3.md` |
| V4 — benchmark/freeze/IAA | **V4.1/2/4/5 Done — Proposed; V4.3 (IAA) mở; gate có điều kiện** | 12 bundle / 54 claim / 36 finding / 18 negative; freeze FRZ-V3-001 (8 dev / 4 test, 0 overlap); accuracy **1,0000** sau DEC-V3-009; `v3/reviews/V4/review_v4.md` |
| V5 — external/ablation/draft | **V5.1/V5.2 Done — Proposed; V5.3 chưa** | NASA 4 cell + Lecu corpus ngoài (mô tả, không nhãn); ablation âm tính 0/24, 0/66; draft cần IR |

### V1.1–V1.5

| ID | Task | Trạng thái | Evidence |
|---|---|---|---|
| V1.1 | Sửa stub pin EDO/BDO (A3/A5) + subset v3 | **Done — Proposed** | `v3/tbox/onto_pins_v3.json` (11 file, sha256, `definesDomainTerms`/`isImportStub`), `subset_v3.ttl` (16 term/240 triple, graph `5a18fa47…`), `build_v3_subset.py`, `verify_v3_subset.py` **Failures 0**; `reviews/V1.1/review_v1_1.md`. EDO stub bị cấm làm nguồn term; 9/16 term có định nghĩa |
| V1.2 | Mapping v3 cho term lão hóa | **Done — Proposed** | `v3/tbox/mapping_v3.csv` 16 dòng (14 exact/2 close; BDO 10/EDO 6), mỗi dòng có evidence OWL + sha nguồn; `local_fields_v3.csv` 11 trường; `verify_mapping_v3.py` **Failures 0**; review `v3/reviews/V1.3/mapping_review_v3.md` |
| V1.3 | Audit mapping v3 | **Done — technical audit; IR‑DEFERRED (IR‑D3)** | review kỹ thuật + verifier; **không phải IR người**, không gọi "mapping approved" |
| V1.4 | SHACL v3 (stage/evidence/trajectory) | **Done — Proposed** | `v3/tbox/profile_v3.ttl`, `v3/shapes/v3.ttl` (4 shape), 5 fixture dương/âm, `verify_shapes_v3.py` **Failures 0**; cấm SoC/SoH estimate, cấm stage từ cycle_life, Tier B không dùng cho claim tuyệt đối |
| V1.5 | CQ v3 (6 CQ) | **Done — Proposed** | `v3/cq/cq_v3.csv` 6 CQ (RQ3.1), rule/definition/data source hợp lệ; `verify_cq_v3.py` **Failures 0** |

**Ngoài phạm vi V1.1 (ghi để không hiểu nhầm):** `knee`, `reference performance test`, `StateOfHealth` ontology — không có term có nguồn trong pin; xử lý theo `00_SCOPE` §6 (knee = cờ claim D3-5; RPT = `BatteryCycling`/`BatteryTest` + context ở V1.2; SoH ontology đóng cùng RQ3.2). Chi tiết: `v3/tbox/subset_v3_manifest.json` → `outOfScope`.

### V2.1–V2.4

| ID | Task | Trạng thái | Evidence |
|---|---|---|---|
| V2.1 | Trajectory model | **Done — Proposed (DEC-V3-007)** | `v3/schema/trajectory.v1.json` hai nhánh `per-cycle` (mean-3-cycles) và `checkpoint` (first-checkpoint, bắt buộc `amendmentId`); `v3/model/trajectory.py` (schema + semantic: reference khớp mean, soh khớp capacity/reference, point tăng ngặt) |
| V2.2 | Stage model (BOL/MOL/EOL, knee flag) | **Done — Proposed** | `v3/model/stage.py`: ngưỡng 0,90/0,80, biên thuộc MOL, cấm cycle_life/chargetime, `knee_flag` chỉ observed+method+params, `mechanism: null` |
| V2.3 | Fixtures positive/negative | **Done — Proposed** | `v3/fixtures/stage/` **10 JSON** từ dữ liệu thật: Severson 22 điểm (Tier B) + Oxford 78 checkpoint (Tier A); case âm: thiếu reference, đổi định nghĩa SoH, knee gán cơ chế, pack-level, checkpoint thiếu amendment |
| V2.4 | Claim/evidence v3 backlink | **Done — Proposed** | `v3/schema/claim_trajectory_v3.json` (claimIdV2, stageAtCycle, window); model kiểm window/stage; không sửa schema v2 |
| — | Test | **17/17 OK** | `python -m unittest discover -s v3/tests -p "test_*.py"` |

**Gate V2 đóng ở mức kỹ thuật:** `DEC-V3-007` đã ký; hai nhánh trajectory + 10 fixture + 17 test; chưa có IR người, chưa có rule engine (V3).

### V3.1–V3.6

| ID | Task | Trạng thái | Evidence |
|---|---|---|---|
| V3.1 | Comparability v3 | **Done — Proposed** | `v3/rules/comparability_v3.py`: rate ≤10% tương đối, T ±2 °C, reference method trùng, stage giao; thiếu → `not_comparable` + lý do |
| V3.2 | Fade/cycle-life rule | **Done — Proposed** | `v3/rules/fade_v3.py`: dung sai 1,0 điểm % **hoặc** 5% tương đối (DEC-V3-009); Tier B + absolute → `insufficient_evidence`; thiếu điểm cuối → không nội suy |
| V3.3 | Stage-aware conflict | **Done — Proposed** | `v3/rules/conflict_v3.py`: chỉ chạy khi hai kết quả `consistent`; upstream abstain → abstain |
| V3.4 | Abstention/coverage | **Done — Proposed** | `v3/rules/abstain_v3.py`: 12 mã lý do machine-readable + coverage |
| V3.5 | Trace/report | **Done — Proposed** | `v3/report/trace_v3.py`: rule/version/policy/definition/amendment/evidence/missing + `traceId` |
| V3.6 | Regression | **Done — Proposed** | v1 **29** + v2 **52** + v3 **35** = **116 test OK**; baseline `v2/` 0 drift |
| — | Policy | **Approved — DEC-V3-008; sửa bởi DEC-V3-009** | `v3/rules/policy_v3.json` POL‑V3‑001 v1.1.0 (rate 10%, T ±2 °C, fade abs 1,0 điểm % **hoặc rel 5%**, conflict 1,0 điểm %); review `v3/reviews/V3/review_v3.md` |

**Gate V3 đóng ở mức kỹ thuật:** engine + trace + 116 test + policy đã duyệt; policy v1.1.0 sau `DEC-V3-009`.

### V4.1–V4.5

| ID | Task | Trạng thái | Evidence |
|---|---|---|---|
| V4.1 | Campaign 2 + metadata | **Done — Proposed** | `v3/data/campaign2/isu_cells.csv` 251 cell ISU-ILCC (RPT count, capacity C/5 đầu/cuối, fade) |
| V4.2 | Benchmark 12 bundle | **Done — Proposed (author labels)** | `v3/cases/` 12 bundle: 6 ISU checkpoint + 6 Severson per-cycle; 54 claim = 36 finding + 18 negative; nhãn author-adjudicated |
| V4.3 | Human labels + IAA | **Mở — chưa có second rater** | Không có nhãn người; không gọi validated/reliability |
| V4.4 | Freeze/leakage audit | **Done — Proposed** | `v3/bench/freeze_v3.json` FRZ-V3-001: 8 dev / 4 test theo hash, 0 cell overlap, 0 duplicate claim, hash từng bundle |
| V4.5 | Coverage/abstention | **Done — Proposed** | `v3/results/coverage/` — accuracy **1,0000** (54/54) sau khi siết fade relative 10%→5% (`DEC-V3-009`) |

**Gate V4:** đóng **có điều kiện** (owner chọn author-adjudicated labels, 01/11/2026); V4.3 vẫn mở, **không** được gọi validated.

### V5.1–V5.3

| ID | Task | Trạng thái | Evidence |
|---|---|---|---|
| V5.1 | External | **Done — Proposed (mô tả, không nhãn)** | NASA PCoE 4 cell (sha `82302a7d…`, `v3/data/nasa_cells.csv`) + Lecu BatteryKG corpus (gold + second annotator); **không** có claim label → không tính accuracy ngoài; `v3/analysis/EXTERNAL_v3.md` |
| V5.2 | Ablation | **Done — Proposed (rev1 âm tính + rev2 dương)** | rev1: D1/D2 **0/24**, stage **0/66** (benchmark không phân biệt); rev2 (`v3/bench/rev2_eol_stage.py`, FRZ-V3-002): **EOL 4/4**, **stage-disjoint 6/6**, D1↔D2 đổi EOL **2/6 cell** → xác nhận D1/D2 chỉ tác động qua EOL |
| V5.3 | Draft | **Draft — Proposed, KHÔNG nộp** | `v3/paper/draft.md` (RQ3.1, số liệu thật + giới hạn); cần IR người trước khi công bố |

**Gate V5:** chưa đóng — V5.3 cần IR; V5.1 chỉ là so sánh mô tả, **không** phải external validation.



---

## 4. Không sửa gì ngoài `v3/`

Đợt V0 (và cập nhật 01/11) chỉ tạo file trong `v3/`: 5 artefact V0 + `DEC-V3-003`, `DEC-V3-004` (Proposed), `v3/data/evidence_tiers.csv`, `v3/analysis/EVIDENCE_DEPTH_v3.md`, `v3/TASK_STATUS.md`. Không sửa `plan/v3/`, `v3_spike/`, `MANIFEST.sha256`, `branch_manifest.yaml`.

Hai thay đổi **ngoài `v3/`** trong cùng phiên, do luồng khác, **không** phải đợt V0: (a) `v2/` — W1.2 rev.5 (coverage import, review, TASK_STATUS); (b) `STATUS.md` ở root — thêm mục BEV-BESS ngày 01/11.

Cảnh báo trung thực: repo **không có git** (`branch_manifest.yaml: gitRepository: false`). Baseline hash `v2/` **đã tạo 01/11/2026**: `v2/MANIFEST_BASELINE.sha256` (**183 file**) + `v2/tools/hash_baseline.py --verify` = 0 drift — từ nay mọi thay đổi `v2/` phải verify lại.

Quan sát khi soạn (01/11/2026, khung 10:49–10:52): một số file **ngoài `v3/`** có `LastWriteTime` mới — `v2/TASK_STATUS.md`, `v2/tbox/{audit_imports.py, verify_imports.py, import_coverage.json, README.md}`, `v2/reviews/W1.2/review_coverage_rev5.md` — và `v3/decisions/DEC-V3-001-scope.md` được cập nhật sang trạng thái "Recorded". Các thay đổi đó **không do đợt V0 này thực hiện**: chúng thuộc luồng v2 của cùng phiên làm việc (W1.2 rev.5 — coverage import, `v2/reviews/W1.2/review_coverage_rev5.md`), và `DEC-V3-001` được cập nhật sang "Recorded" bởi luồng v3. Hệ quả: không thể dùng timestamp để chứng minh "không sửa v2"; phải chụp baseline hash trước khi mở V1.

---

## 5. Quy ước `register_v3.csv`

Giá trị `status` đã dùng (định nghĩa tại đây để CSV không cần cột comment):

| Status | Nghĩa |
|---|---|
| `verified-hash-measurement` | File measurement có thật, hash khớp register v2 và đã tính lại |
| `verified-hash-not-usable` | Hash khớp nhưng nội dung chưa đọc được/không dùng làm evidence |
| `claim-side-only` | Chỉ có claim/datasheet hoặc code; **không** dùng làm measurement |
| `candidate-licence-pending` | Ứng viên campaign 2; licence/raw/DOI chưa xác minh |
| `candidate-not-downloaded` | Ứng viên nhưng chưa tải; chưa có hash |
| `partial-source-recorded` | Chỉ có một phần rất nhỏ của dataset; không phải pair |
| `published-not-measured` | Tài liệu công bố (datasheet); không phải measured |

- `has_bms_ground_truth`: **`no` cho cả 12 dòng**. Không có nguồn nào có BMS/charger + ground truth tại V0.
- `has_reference_performance_test` (trong `register_v3.csv`): **Oxford = `yes`** (đã tải, Tier A local); Severson/Lecu/BYD = `no`; SNL/HUST/Attia = `unverified` nhưng **SNL có capacity check 0,5C** trong raw (chưa có file) — chi tiết ở `v3/analysis/EVIDENCE_DEPTH_v3.md` và `v3/data/evidence_tiers.csv`.
- `v3/data/evidence_tiers.csv` phân mức evidence: **Tier A** (reference measurement tách khỏi cycling) / **Tier B** (capacity check mỗi chu kỳ trong protocol); Severson hiện chỉ có Tier B. Việc dùng Tier B cho claim nào vẫn chờ `DEC-V3-004` (Proposed).
- `level`: cell / module / claim-side; không có pack/BESS nào được đo trong register này.

---

## 6. Điểm dữ liệu thiếu hoặc mâu thuẫn phát hiện khi soạn V0

Các điểm dưới đây **không được tự sửa** trong đợt V0; ghi lại để owner/IR quyết.

1. **RPT — owner chọn C ngày 01/11/2026; Oxford đã xong, SNL chờ email.** Đã tải `Oxford_Battery_Degradation_Dataset_1.mat` (266.164.290 B, sha256 `a8f0b928…`), kiểm 8 cell/519 dòng characterization 1C/40 °C → **Tier A có thật**. SNL có capacity check 0,5C nhưng **chưa có raw/licence**; mẫu email ở `v3/data/SNL_REQUEST.md` (chưa gửi). D3-7 **giữ strict**; `DEC-V3-004` đã **withdrawn**. Bằng chứng: `v3/analysis/EVIDENCE_DEPTH_v3.md` §6/§10, `v3/data/ACQUISITION_LOG.md`.
2. **Không có BMS/ground truth SoC — đã kiểm phạm vi, không chỉ "chưa tìm".** 9/9 dòng `has_bms_ground_truth=no`; đối chiếu danh sách study của BatteryArchive (CALCE, HNEI, ISU-ILCC, ORNL, Oxford, SNL, UL-PUR, MICH) cho thấy tất cả là **lab cycling**; HNEI trên BatteryArchive là 18650 lab 1,5C, không phải EV/BMS. RQ3.2 tiếp tục đóng; mở lại cần đối tác có log BMS + phép đo capacity độc lập.
3. **Campaign 2 — đã có (ISU‑ILCC).** Đã tải và kiểm: **251 cell**, 63 điều kiện, RPT **mỗi 7 ngày** ở **C/5 và C/2**, 30 °C, licence **CC BY 4.0**, hashes đầy đủ; 2–80 RPT/cell (median 17). SNL vẫn giữ làm ứng viên bổ sung (không còn là nguồn duy nhất). V4 vẫn cần freeze + IAA người; v2 G0.5b vẫn có tiêu chí riêng (0 overlap, 3 pair, de la Vega/Pylontech/CIRPASS) nên **chưa tự đóng**. Chi tiết: `v3/data/ACQUISITION_LOG.md` §2b.
4. **D3-2 (trung bình 3 chu kỳ) chưa có số đo độ nhạy.** Spike dùng `Q₁` đơn lẻ; không có số nào trong spike chứng minh mean-3 tốt hơn hoặc khác bao nhiêu. Đây là quy ước, không phải kết quả đo.
5. **Xung đột quy ước BOL giữa spike và D3-4.** Spike định nghĩa "BOL = chu kỳ 1–100" (theo chu kỳ tuyệt đối); D3-4 cấm chu kỳ tuyệt đối và định nghĩa BOL theo `SoH > 0,90`. Vì vậy các số "BOL" trong spike là mô tả, **không** dùng làm nhãn stage v3.
6. **Hai cơ sở trong cùng một nhãn protocol.** `%` trong tên protocol khớp dung lượng tham chiếu ~1,08–1,10 Ah (suy ra từ Ah tại điểm chuyển / % nhãn; **chưa xác minh định nghĩa gốc của tác giả**), trong khi C-rate khớp cơ sở 1,0 Ah; `Q₁` đo được 1,06–1,10 Ah → "5.2C" tương đương ~4,7–4,9C trên dung lượng đo (sai 5–10%, theo `v3_spike/README.md` §3.5.2). D3-8 buộc phải khai báo cả hai, không được gộp.
7. **Oxford — đã cập nhật 01/11/2026.** Bản cục bộ cũ chỉ có `ExampleDC_C1` (1 duty cycle); **nay đã tải dataset gốc** `Oxford_Battery_Degradation_Dataset_1.mat` (266.164.290 B, sha256 `a8f0b928…`) và trích 519 dòng characterization 1C/40 °C. File đã chuyển vào `external/data_src/oxford_v1/full/`, hash kiểm lại sau khi chuyển: khớp. Cell 1 có `T_min = 0,5 °C` bất thường.
8. **BYD: hash khớp nhưng chưa xác minh nội dung.** Tên file `BYD_HVS_BCU2_0_V1_0_250328.pdf` (BCU 2.0) không tự chứng minh tài liệu mô tả đúng model HVS 5.1 trong title; V0 chỉ kiểm hash, chưa đọc lại PDF. Không dùng làm measured.
9. **Không có baseline hash `v2/`.** Không chứng minh được "0 thay đổi v2" bằng máy; xem §4 và RK-V3-08.
10. **Nhãn BOL: hai cỡ mẫu khác nhau.** `v3_spike/README.md` báo "4/4 trace khớp trong 0,65 điểm"; `out/bol_label_stats.json` báo trên **43 cell có nhãn**: median `|Δ|` 0,64, max 1,99, 43/43 trong 2 điểm, 26/43 trong 0,65 điểm, 0 lỗi Qc/Qd. Hai phát biểu không mâu thuẫn nhưng **khác cỡ mẫu**; mọi trích dẫn phải nêu rõ là 4 trace hay 43 cell.
11. **`v3_spike/README.md` §1 ghi "20 nhãn policy"** trên 47 cell; README §4 cũng nói mỗi policy 1–vài cell → trung bình ~2,4 cell/policy, không đủ replicate để suy nhân quả protocol (RK-V3-03).
12. **`RISK_REGISTER_V2.md` và `DECISION_LOG.md` (v2) có ID trùng `DEC-V2-006`** cho hai quyết định khác nhau (W1.2 subset và G0.5 feasibility). Đây là lỗi văn bản của v2, **không sửa** trong v3; ghi nhận để tránh trích nhầm.

---

## 7. Việc tiếp theo

1. **D3-7 — đang thực hiện C:** Oxford Tier A đã có; gửi `SNL_REQUEST.md` để xin raw + licence; D3-7 strict giữ nguyên; chỉ mở lại `DEC-V3-004` nếu sau này vẫn cần dùng Severson (Tier B) cho claim trajectory.
2. **IR:** giữ sổ IR-deferred (IR-D1…D4) trong `DEC-V3-003` §4; mở lại trước khi công bố/G6/G8. Hiện không chặn tiến độ.
3. **Baseline hash `v2/`** trước khi mở task V1 (đóng phần máy kiểm được của RK-V3-08).
4. **Campaign 2:** đã có ISU‑ILCC (CC BY 4.0, 251 cell, RPT C/5+C/2); giữ email SNL như nguồn bổ sung; phương án dự phòng khác ở `v3/analysis/ALTERNATIVES_v3.md`.
5. **Khi mở V1:** V1.1 có thể dùng `edo_0.39.0_reference_electrochemistry-reference.ttl` đã pin để thay stub A3/A5 (không cần tải thêm), kèm audit V1.3 ở mức technical.
6. **SoC reconstruction audit (DEC‑V3‑006, đã ký):** đã chạy trên Oxford — sai khác OCV‑lookup vs coulomb count median **3,34–11,31 điểm %** (tăng theo tuổi), p90 tới 16,3; kết luận **negative/limited**: không thay coulomb count bằng OCV‑lookup trong cycling. Bảng `v3/data/oxford_soc_audit.csv`, note `v3/analysis/SOC_AUDIT_v3.md`. **Không** mở RQ3.2.
7. **V2 (tiếp theo):** trajectory/stage model — `v3/schema/trajectory.v1.json` (bắt buộc referenceCycle/sohDefinition/evidenceTier/measurementRate/temperatureBasis/socBasis/socWindowAchieved), `v3/model/trajectory.py`, `v3/model/stage.py`, fixtures positive/negative (`thiếu reference cycle`, `đổi định nghĩa SoH`, `knee không kết luận cơ chế`), `v3/schema/claim_trajectory_v3.json` backlink claimId v2. Chưa mở task.

---

## 8. Kết luận trung thực

V0 đã có **artefact và chữ ký owner**: 8 định nghĩa freeze (có căn cứ/hệ quả/thẩm quyền), data register 9 nguồn (10 hash kiểm lại), risk register 9 risk, freeze protocol, phân tích RPT/BMS và bảng evidence tier. Gate V0 đóng **có điều kiện** theo `DEC-V3-003`, không đóng tuyệt đối:

- **IR người chưa có** (defer, ghi nợ IR-D2…); mọi artefact gắn nhãn "AI-assisted technical review; no human IR";
- **chưa có benchmark**, chưa có bundle/claim/nhãn v3, nên **không có kết quả nào để gọi là đã kiểm chứng**;
- spike chỉ là bằng chứng khả thi, **không phải validation, không phải benchmark**;
- **RPT** đã giải quyết một phần theo hướng C: **Oxford Tier A đã tải và trích** (8 cell, 519 dòng, 1C/40 °C); SNL chờ raw/licence; **BMS** đóng có căn cứ; **campaign 2** và **baseline hash v2** vẫn là nợ dữ liệu/quản trị;
- không được gọi v3 là validated/approved học thuật, không được dùng kết quả V0 để công bố trước khi có IR.







