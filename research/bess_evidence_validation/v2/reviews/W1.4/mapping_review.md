# W1.4 — Mapping review (AI-assisted technical audit)

**Ngày:** 31/10/2026  
**Reviewer:** `AI-assisted technical audit (Qoder agent) - not human IR`  
**Trạng thái task:** **AI-assisted audit complete — human IR sign-off pending** (W1.4 **không** Done; G1 **không** đóng theo audit này.)  
**Input đã audit:** `v2/tbox/mapping_v2.csv` 50 row (post-audit sha256 `52151329c66adbe5…`, pre-audit `bd571abc1ec454f3…`, bản trước audit giữ tại `v2/reviews/W1.4/mapping_v2.pre_audit.csv`), `mapping_manifest.json`, `bridge_candidates.csv`, `bto_subset.ttl`, `battinfo_bdo_subset.ttl`, `upstream/*`.  
**Công cụ:** `v2/reviews/W1.4/audit_check.py` (độc lập với `verify_mapping.py`), `apply_review.py`, kết quả máy tại `audit_findings.json`, quyết định từng row tại `audit_sheet.csv`.

`verify_mapping.py`: **Failures 0** trước và sau audit.

> **Post-audit change (31/10/2026 17:45, phiên song song):** row `M-2a40d70da8` (Fixture→OutputCable) đã bị **xoá khỏi `mapping_v2.csv`** theo action A2, nên CSV hiện có **49 row** (accepted 44 / needs_review 1 / deferred 4). Báo cáo này giữ nguyên số liệu tại thời điểm audit (50 row); các kết luận còn lại không đổi. Manifest bị rebuild nên trường `mappingReview.humanIRSigned` không còn — dấu "not human IR" vẫn nằm ở cột `reviewer` của từng row.

---

## 1. Phạm vi audit so với yêu cầu của pack

| Nhóm | Row bắt buộc theo pack | Row đã audit | Đạt |
|---|---:|---:|---|
| Asserted exact | ≥30% của 36 | 36/36 (100%) | Yes |
| Alias canonical | 100% của 9 | 9/9 | Yes |
| Bridge deferred/needs_review | 100% của 5 | 5/5 | Yes |
| Semantic flag (upstream_category) | 100% của 4 | 4/4 | Yes |
| **Tổng tối thiểu 29** | 29 | **50/50** | Yes |

100% row được kiểm máy móc (cạnh OWL, kind class/property, label, definition, namespace, hash), không dùng mẫu.

## 2. Kết quả quyết định

| Quyết định | Số row | Ghi chú |
|---|---:|---|
| accepted | 44 | 35 asserted + 9 alias; mọi cạnh chứng minh được trong subset pin |
| needs_review | 5 | `M-e818b1cd43` VoltageSource→ReferenceSample + 4 bridge EDO (`M-b748179444`, `M-c43b507519`, `M-1a4f8bb94b`, `M-3a38f80779`) |
| rejected | 1 | `M-2a40d70da8` Fixture→OutputCable |
| **Precision (accepted/audited)** | **44/50 = 88%** | 6 row không đủ evidence hoặc sai loại |

Máy móc: 46/50 row pass toàn bộ check; 4 row fail duy nhất ở check `source_label` (nhãn legacy không có trong subset — F6).

`mapping_v2.csv` sau audit: `review_status` = accepted 44 / needs_review 2 / deferred 4; `reviewer` và `review_notes` đã điền, gắn nhãn rõ "not human IR". Row Fixture giữ `needs_review` trong CSV vì `verify_mapping.py` chỉ cho phép bridge ở `{deferred, needs_review}`; quyết định **rejected** nằm ở `reviewer_decision` + `review_notes` + F3/A2.

## 3. Coverage đo được (không phải tự khai)

| Stack | Term trong scope | Có row trực tiếp | reachable qua cha trong stack | không có đường tới pin |
|---|---:|---:|---:|---:|
| BTO (`emmo-bto/bto#`) | 67 | 23 | 61 (91%) | 6: `BatteryTestingOntology`, `btoDatatypeProperty`, `btoObjectProperty` (meta), `CalibrationForBatteryCharacterization`, `hasAccuracy`, `hasProductionDate` |
| BattINFO-BDO (`battery#battery_`) | 26 | 22 | 22 (85%) | 4: `Battery`, `BatteryEnergy`, `BatteryInterface`, `BatteryQuantity` |

Cạnh ngoại vi chưa có row: **9** = 6 `missing_row_unresolvable_target` + 1 `deprecated_excluded` (BatteryEnergy) + 2 `range_reference_unmapped` (`hasCellForm`→legacy FormFactor, `hasProductionDate`→xsd:string).

## 4. Findings

**F1 (MAJOR) — BDO `Battery` không có đường kế thừa tới EMMO/CHAMEO với pin hiện tại.**  
`battinfo_bdo_subset.ttl`: `battery_74ed2670…(Battery) rdfs:subClassOf electrochemistry#electrochemistry_0acd0fc2…` — và đó là cha **duy nhất**; IRI đích không được định nghĩa trong bất kỳ file upstream nào (`defined_in=[]`). `BatteryCell` cũng mang thêm cạnh này. Hệ quả: mọi suy luận hierarchy ở W2.2 (module/pack/system ⊑ Battery) và SHACL/CQ dựa trên upper class của EMMO sẽ không chạy được cho lớp gốc. `BatteryInterface` (→`50044b99`) và `BatteryQuantity` (→`aecc6094`, chỉ có trong `edo_0.31.1_electrochemistry-quantities.ttl` của **BTO stack**, tức cross-stack) cùng cảnh ngộ. → A3.

**F2 (MAJOR) — 2 cạnh BTO→BDO legacy không có row.**  
`BatterySample ⊑ battery/battery#Battery`, `BatteryMeasurementProcess ⊑ battery/battery#BatteryMeasurement` (namespace BDO 0.18.6 legacy). `bridge_candidates.csv` đã có 3 candidate `exact_local_id` với `candidate_defined=true` (Battery, BatteryMeasurement, BatteryTimeSeriesDataSet) nhưng manifest chỉ liệt kê chúng ở `unmappedBridgeCandidates`, **không có row nào trong CSV**, kể cả row deferred. → A4.

**F3 (MAJOR) — Row Fixture→OutputCable rejected.**  
Evidence trong subset chỉ là `rdfs:seeAlso` (owl:equivalentClass đã bị W1.1 hạ cấp), target thuộc namespace legacy chưa pin; trong khi `Fixture ⊑ BatteryHolder` đã có đường tới `CHAMEO#Holder` qua `M-f87e21daf1`. Row này không nên dùng làm bridge. → A2.

**F4 (MAJOR) — 4 bridge EDO deferred là đúng, nhưng vì pin EDO rỗng chứ không vì thiếu candidate.**  
`upstream/edo_0.39.0_electrochemistry.ttl` (28 triple) và `edo_0.31.1_electrochemistry.ttl` (28 triple) đều **0 subject typed `owl:Class`** — header/`owl:imports` thôi; candidate `electrochemistry_b6319c74…` v.v. **absent** trong mọi file local. Phán quyết `needs_review`, không accepted (đúng nguyên tắc pack §5: không accepted khi thiếu evidence). → A3, A5.

**F4b (MAJOR, liên quan W0.2) — Một số file "pinned" là import stub, không chứa domain term.**  
Đếm trực tiếp từ file: `bdo_0.18.6_battery.ttl` 25 triple/0 class, `bdo_0.21.0_battery.ttl` 25/0, `bdo_0.21.0_dependencies.ttl` 7/0, `battinfo_5617393.ttl` 29/0, `edo_0.31.1_electrochemistry.ttl` 28/0, `edo_0.39.0_electrochemistry.ttl` 28/0. Có nội dung: `bdo_0.18.6_battery-testing.ttl` 22 class, `*_battery-quantities.ttl` 9 class, `bdo_0.21.0_modules/*`, `chameo` 201, `emmo` 2424, `edo_0.31.1_electrochemistry-quantities` 310, `chemsub` 682. Hệ quả: "50 file verified + sha256" (W0.2) chứng minh **tính bất biến của file**, không chứng minh **term đích tồn tại**; các IRI legacy `battery/battery#Battery|BatteryMeasurement|BatteryTimeSeriesDataSet` chỉ được khai báo bên trong `bto_c4bcc825.ttl`, không ở module BDO nào. → A5.

**F5 (MINOR, có giá trị với W2/W4) — VoltageSource→ReferenceSample: fidelity đúng, semantics sai.**  
BTO thật sự assert `VoltageSource ⊑ CHAMEO#ReferenceSample` (đã kiểm trong `bto_subset.ttl` và `bto_c4bcc825.ttl`), nên row **không phải lỗi build**. Nhưng `ReferenceSample` được CHAMEO định nghĩa theo ISO Guide 30 ("material, sufficiently homogeneous and stable…") trong khi BTO mô tả thiết bị chuẩn áp → category error **của upstream**. Audit này **không accept** để tránh đưa vào profile như một sự thật ngữ nghĩa; hành động: inherited-only + `do_not_infer` trong SHACL/rules, hoặc retarget sang `CharacterisationMeasurementInstrument`. Liên quan tới `CalibrationForBatteryCharacterization` (F7). → A1.

**F6 (MINOR) — 4 row legacy bridge có `source_label` không tồn tại trong subset.**  
Các subject `electrochemistry/electrochemistry#Anode|Cathode|FormFactor|OutputCable` chỉ mang `rdf:type owl:Class` + `rdfs:seeAlso`, không có `rdfs:label`/`skos:prefLabel`; label trong CSV do builder suy từ IRI fragment. Không làm sai mapping nhưng làm mất bằng chứng nhãn. → A6.

**F7 (MINOR) — Cột `definition` là comment của SOURCE, không phải của target.**  
45/45 row non-bridge có `definition` khớp comment nguồn (không khớp comment đích); `verify_mapping.py` chỉ kiểm non-empty nên không phát hiện. Audit giải thích nghi vấn "M003 hardware/env unit" trong pack §2.4: định nghĩa `BatteryCharacterizationEnvironmentMeasurementUnit` ("…of a specification of a battery characterization hardware") là **nguyên văn comment BTO upstream**, không phải lỗi copy của W1.3; `BatteryCharacterizationHardwareMeasurementUnit` không tồn tại trong BTO. Cần ghi rõ ngữ nghĩa cột trong schema. → A7.

**F8 (MINOR) — Dual superclass của `BatteryTimeSeriesDataSet` hợp lệ.**  
Cả `⊑ EMMO#Dataset` và `⊑ EMMO#DigitalData` đều là assertion BDO 0.21 trong subset; snapshot EMMO 1.0.2 không có axiom subclass hay `owl:disjointWith` giữa Dataset và DigitalData → không mâu thuẫn OWL. Accept cả hai row (`M-13e2a9bff7`, `M-ab9911026c`), ghi chú hai row là **một edge bộ** của cùng một source nên không tính là hai term độc lập khi đếm coverage.

**F9 (MINOR) — `BatteryTestResult ⊑ EMMO#Objective` accept, nhưng yếu.**  
EMMO đặt `MeasurementResult ⊑ Objective`, nên edge không phải category error; accept với điều kiện không dùng nó để suy "result-ness". Edge có giá trị cho validation là `M-c43c6fafef` (BatteryMeasurementResult→MeasurementResult).

**F10 (DOCUMENTATION) — Mục 3 của `audit_pack.md` nói "5 cạnh BDO→EDO chưa có row"; máy đếm được 4 cạnh class-level BDO→EDO (Battery, BatteryCell, BatteryInterface, BatteryQuantity) trên 3 target IRI**, cộng 2 cạnh BTO→legacy-BDO và 2 cạnh `rdfs:range` mà pack không liệt kê. Checklist đã under-count gap. → A8 (sửa pack, đã ghi chú trong pack).

## 5. Action list (người xử lý: R; quyết định ngữ nghĩa cần A/IR người)

| ID | Action | Mở block |
|---|---|---|
| A1 | Quyết định VoltageSource→ReferenceSample: inherited-only + `do_not_infer`, hay retarget `CharacterisationMeasurementInstrument`; ghi DEC | W1.6 shapes calibration, W4 |
| A2 | Xoá/hạ row Fixture→OutputCable ở W1.3 rev.3, giữ `rdfs:seeAlso` làm annotation | W1.3 |
| A3 | Pin EDO đầy đủ (module 0.39 thực, không stub) hoặc khai báo Anode/Cathode/FormFactor/OutputCable + đường Battery/BatteryInterface/BatteryQuantity ngoài phạm vi v2 | G1, W2.2, W1.6 |
| A4 | Thêm row cho 3 candidate `exact_local_id` đã verify (Battery, BatteryMeasurement, BatteryTimeSeriesDataSet) hoặc deferred row có lý do | W1.3, G1 |
| A5 | Ghi vào `ontology_pins.json` rằng 6 file pin là import stub (F4b) — "verified hash" ≠ "term resolvable"; thêm cột `definesDomainTerms` | W0.2 (rev), A3 |
| A6 | Với row legacy: hoặc copy label từ file khai báo legacy, hoặc đánh dấu `label=derived-from-IRI` | W1.3 |
| A7 | Chốt ngữ nghĩa cột `definition` (source comment) trong schema + chú thích ở `mapping_manifest.json` | W1.3 |
| A8 | Sửa `audit_pack.md` §3 theo F10; lưu số machine-readable trong `audit_findings.json` | W1.4 vòng IR |
| A9 | `CalibrationForBatteryCharacterization` và `hasAccuracy`/`hasProductionDate` không có đường lên upper (chỉ restriction/meta parent): quyết định có đưa vào v2 vocabulary hay không, vì W1.6 shapes và W4 policy cần `hasAccuracy` | W1.6, W4.2 |

## 6. Bất đồng / điểm người IR phải quyết lại

1. F5: IR có thể chọn **accept with restriction** thay vì needs_review; audit này chọn phương án thận trọng hơn.
2. F3: IR có thể muốn giữ row Fixture ở dạng `needs_review` (không reject) nếu coi `seeAlso` là bridge có chấp nhận được.
3. F4/A3: quyết định "pin thêm EDO" hay "giảm phạm vi từ vựng" là quyết định scope, không phải quyết định kỹ thuật — thuộc advisor/owner.
4. Đếm coverage: audit coi `BatteryTimeSeriesDataSet` là 1 term/2 edge; pack cũ tính 2 row — cần thống nhất trước khi đối chiếu 30–50 term của W1.3 acceptance.

## 7. Giới hạn của audit này (không được đọc thành IR)

- Reviewer là AI: không thoả "independent reviewer" theo `ir_commitment.md` §1 và `audit_pack.md` §5 ("AI review chỉ là pre-screen, không tính IR sign-off").
- Không tự chứng minh tính độc lập, không ký, không đóng G1; `humanIRSigned=false` đã ghi trong manifest.
- Không kiểm định ngữ nghĩa bởi chuyên gia ontology; các phán quyết F1–F10 dựa trên axiom có/không và label/comment đọc được từ file pin.
- RK-V2-18 (thiếu IR/second rater người) vẫn Open; G0.5a vẫn Blocked.

**Chữ ký:** AI-assisted technical audit — Qoder agent, 31/10/2026. **Không phải chữ ký IR người.** IR người cần: xác nhận §6.1–6.2, điền `ir_commitment.md`, ký lại `audit_sheet.csv` hoặc ghi overlay `reviewer=<tên>` cho từng row đã đồng ý.

## 8. Artefact

| File | Vai trò |
|---|---|
| `v2/reviews/W1.4/mapping_review.md` | Báo cáo audit (tên theo WBS `03_WORK_PACKAGES.md`; pack ban đầu gọi `audit_report.md`) |
| `v2/reviews/W1.4/audit_sheet.csv` | 50 row decision, reviewer = AI-assisted |
| `v2/reviews/W1.4/audit_findings.json` | Kết quả máy móc: per-row checks + coverage gaps |
| `v2/reviews/W1.4/audit_check.py` | Script audit độc lập, rerun được |
| `v2/reviews/W1.4/apply_review.py` | Ghi decision vào CSV/manifest, có guard hash + bản pre-audit |
| `v2/reviews/W1.4/mapping_v2.pre_audit.csv` | Snapshot CSV trước audit (sha `bd571abc…`) |
