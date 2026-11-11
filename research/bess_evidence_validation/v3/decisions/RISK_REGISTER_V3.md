# RISK REGISTER — v3.0 (register-of-record)

**Ngày:** 01/11/2026  
**Phạm vi:** BEV-BESS v3.0 — aging-aware claim validation (V0–V5)  
**Quy ước:** ID `RK-V3-xx`; không dùng lại ID của `RISK_REGISTER_V2.md`; crosswalk ở §5.  
**Nguyên tắc:** risk chỉ đóng khi có artefact/gate pass; mitigation đang chờ **không** phải bằng chứng đã xử lý; không risk nào được gọi "mitigated" chỉ vì đã có kế hoạch.  
**Căn cứ:** `plan/v3/00_SCOPE.md` §10 (nguồn của RK-V3-01…08); `plan/v3/01_WBS.md` V0.3; `v3/decisions/DEC-V3-001-scope.md`; `v3/decisions/DEC-V3-002-definitions-freeze.md`; `v2/decisions/RISK_REGISTER_V2.md` (khuôn mẫu)

---

## 1. Bảng risk

| ID | Risk | L | I | Trigger / cách phát hiện | Giảm thiểu / artefact | Owner | Gate liên quan | Close condition | Trạng thái |
|---|---|---|---|---|---|---|---|---|---|
| RK-V3-01 | **Definition shopping** — chọn D1/D2 (hoặc ngưỡng 90/80) theo kết quả thuận | Cao | Cao | Định nghĩa đổi sau khi đã xem status; artefact không ghi `sohDefinition`; cùng một bảng dùng D1 cho cell này, D2 cho cell khác; báo cáo chỉ nêu định nghĩa cho kết quả đẹp | `DEC-V3-002` freeze trước benchmark (chưa có benchmark tại 01/11/2026); bắt buộc `definitionId` trong mọi trace; ablation D1 vs D2 ở V5.2 báo **cả hai**; review độc lập V0.3 | R+A | V0, V5.2 | `DEC-V3-002` có chữ ký owner (+advisor nếu có) **và** 0 thay đổi định nghĩa sau khi xem outcome **và** ablation D1/D2 công bố cả hai | **Open** — freeze đã ghi, chưa ký |
| RK-V3-02 | **Stage leakage** — nhãn stage suy từ chính outcome (hoặc từ `cycle_life`, charge time) | Cao | Cao | Nhãn BOL/MOL/EOL lấy từ `cycle_life`/EOL80; stage tính từ kết quả rule; stage dùng chu kỳ tuyệt đối; stage tính từ charge time | D3-4: stage chỉ từ SoH đã freeze + reference cycle; cấm `cycle_life` làm nhãn; fixture "thiếu reference cycle", "stage không từ cycle_life" (V2.3); audit 100% label ở V4.3 | R | V2, V4 | V2.2 chỉ nhận SoH trajectory + `definitionId`; fixture negative pass; V4 label audit 0 nhãn lấy từ `cycle_life`/outcome | **Open** |
| RK-V3-03 | **Protocol confounding** — 20 policy, 1–vài cell/policy; gộp policy rồi so sánh | Cao | Cao | Bảng "tuổi thọ trung bình" gộp 20 policy; so sánh policy không có n; kết luận protocol khi mỗi policy 1–vài cell; policy label bị dùng như biến độc lập | Stratum theo policy label; **không pool**; báo n cell + variance từng policy; chỉ mô tả, không nhân quả; V4.2 chia stratum theo policy | R | V4 | Benchmark V4 có stratum policy, báo n và variance từng policy; 0 bảng gộp 20 policy không khai báo; 0 claim nhân quả protocol | **Open** |
| RK-V3-04 | **Pseudoreplication** — coi chu kỳ là mẫu độc lập (26.904 dòng nhưng chỉ 47 cell) | Cao | Cao | n = số dòng chu kỳ; CI/bootstrap theo chu kỳ; split theo chu kỳ; p-value theo cycle; "n = 26.904" trong báo cáo | Đơn vị thống kê = **cell**; cluster split theo cell; bootstrap theo cell; `freeze_v3.md` cấm split theo chu kỳ; báo n cell | R | V4 | Freeze split theo cell + 0 cell overlap hai bên + mọi CI khai báo đơn vị cell | **Open** |
| RK-V3-05 | **Ontology overreach** — gán cơ chế lão hóa (LLI/LAM/SEI…) không evidence loại | Cao | Cao | Term cơ chế xuất hiện trong claim/label; "knee = LAM"; dùng vocabulary lão hóa ngoài BTO/BattINFO chưa pin; SHACL không chặn | D3-5: chỉ `knee_observed` + phương pháp; cấm gán cơ chế; SHACL reject term cơ chế khi thiếu evidence type (V1.4); audit mapping V1.3 | R+IR | V1, V2 | V1.4 shapes reject case cơ chế; V1.3 IR audit pass; fixture "knee không kết luận cơ chế" pass | **Open** |
| RK-V3-06 | **SoC không có ground truth** — dùng SoC tái tạo như SoC đo, hoặc mở RQ3.2 thiếu BMS | Cao | Cao | Gọi SoC tái tạo là "SoC đo"; đưa SoC vào claim; suy SoC module/pack; mở RQ3.2 khi register chưa có BMS | RQ3.2 **đóng**; register v3 mọi dòng `has_bms_ground_truth=no`; nhãn "reconstructed"; cấm suy cell→pack; DEC-V2-001 §35 giữ nguyên | R+A | V0; RQ3.2 (conditional) | Chỉ đóng khi có BMS/charger + ground truth + protocol kiểm sai số + owner DEC mở RQ3.2; trước đó không đóng | **Open** |
| RK-V3-07 | **Trộn stack pin** — BTO-stack ≠ BattINFO-stack; IRI legacy chưa pin | Trung bình | Cao | Hai namespace trong một file; term mới dùng IRI legacy; pin không có hash/slice; vocabulary lão hóa ngoài được trộn vào BTO | `stack_guard`; pin riêng + hash + audit kiểu W1.4 (V1.1–V1.3); không tự chế IRI | R+IR | V1 | V1.3 IR audit + 0 hàng mapping trộn namespace + subset hash khớp pin | **Open** |
| RK-V3-08 | **Scope creep ngược vào v2** — sửa `v2/` để "tiện", hoặc dùng v3 để claim v2 đã validated | Cao | Cao | Có diff trong `v2/`; field v3 thêm vào schema v2; sửa mapping/label v2; report v3 nói v2 "validated" | Integration contract `00_SCOPE` §7; mọi thay đổi v2 phải qua owner + IR; v3 chỉ tạo file mới trong `v3/`; non-goals DEC-V3-001 §5 | R+A | V0–V3 | 0 file `v2/` bị sửa trong V0–V3 (so hash baseline) + review owner/IR; 0 câu "v2 validated" trong artefact v3 | **Open — baseline hash `v2/` đã tạo 01/11/2026** (182 file, `v2/MANIFEST_BASELINE.sha256`, verify 0 drift); còn chờ review owner/IR |
| RK-V3-09 | **IR deferred** — không có independent reviewer người; gate đóng có điều kiện nên lỗi mapping/định nghĩa có thể lọt | Cao | Trung bình | Gate đóng bằng DEC-V3-003 mà không có IR; artefact gọi "approved/validated"; không có sổ IR-deferred; dùng kết quả để công bố | DEC-V3-003: nhãn "AI-assisted technical review; no human IR"; sổ IR-deferred (IR-D1…D4); mở lại trước công bố/G6/G8 | R+A | V0–V6 | IR người review IR-D1…D4; nếu IR bác, gate re-open + sửa artefact; 0 câu "validated" trước IR | **Open** — đang defer theo DEC-V3-003 |

**Ghi chú đánh giá L/I:** `L` = khả năng xảy ra, `I` = tác động lên tính đúng của kết luận (không phải tác động thương mại). RK-V3-07 để `L = Trung bình` vì V1 chưa mở; các risk còn lại `L = Cao` vì đều có thể xảy ra ngay trong V0–V3 mà không cần dữ liệu ngoài.

---

## 2. Risk materialized / blocking tại 01/11/2026

- **RK-V3-08 — đã tạo baseline hash 01/11/2026:** `v2/MANIFEST_BASELINE.sha256` phủ **182 file** (trừ 3 file raw Severson 2,02 GB + 89 MB + 12 MB, có ghi size + hash trong `data_register.csv`); `hash_baseline.py --verify` trả 0 changed/missing/added. Từ nay mọi thay đổi `v2/` phải chạy lại verify; bằng chứng "không sửa v2" đã kiểm được bằng máy, phần review owner/IR vẫn mở.
- **RK-V3-01 — chưa materialize nhưng chưa đóng:** `DEC-V3-002` đã freeze trước khi có benchmark và **đã ký owner 01/11/2026**; nghĩa vụ còn lại là ablation D1/D2 ở V5.2.
- **RK-V3-06 — RQ3.2 bị đóng có chủ ý:** 0 nguồn trong `register_v3.csv` có `has_bms_ground_truth=yes`; RQ3.2 bị đóng, không có ngoại lệ.
- **RK-V3-03 / RK-V3-04 — chưa thể đóng:** chưa có benchmark, chưa có split; mitigation mới là quy định trong protocol, chưa có artefact kiểm chứng.
- **Không risk nào ở trạng thái `mitigated`** tại thời điểm này. Mọi dòng là `Open`.

---

## 3. Điều kiện đóng risk (tóm tắt theo gate)

| Risk | Đóng khi | Gate |
|---|---|---|
| RK-V3-01 | `DEC-V3-002` ký + 0 đổi định nghĩa sau outcome + ablation D1/D2 đủ hai nhánh | V0 → V5.2 |
| RK-V3-09 | IR người review IR-D1…D4; nếu IR bác thì gate re-open + sửa artefact | V0 → V6 |
| RK-V3-02 | Stage model chỉ dùng SoH đã freeze + fixture negative pass + label audit 0 nhãn từ `cycle_life` | V2 → V4 |
| RK-V3-03 | Stratum theo policy + báo n/variance từng policy + 0 claim nhân quả protocol | V4 |
| RK-V3-04 | Split cluster theo cell + 0 cell overlap + CI khai báo đơn vị cell | V4 |
| RK-V3-05 | SHACL reject cơ chế thiếu evidence + IR audit + fixture knee | V1 → V2 |
| RK-V3-06 | BMS/charger + ground truth + protocol kiểm sai số + DEC mở RQ3.2 | RQ3.2 |
| RK-V3-07 | IR audit mapping + 0 hàng trộn namespace + subset hash | V1 |
| RK-V3-08 | 0 diff `v2/` so baseline hash + review owner/IR + 0 câu "v2 validated" | V0 → V3 |

---

## 4. Không dùng risk register để

- thay gate hoặc thay review độc lập;
- gọi risk "đã giảm"/"mitigated" khi chưa có artefact;
- biến một mitigation đang chờ thành điều kiện đã đáp ứng;
- biến "chưa có benchmark" thành "benchmark đã freeze";
- thay chữ ký owner/advisor bằng ghi chú trong register.

---

## 5. Crosswalk với `RISK_REGISTER_V2.md` (chỉ để tránh trùng lặp)

| RK-V2 | Liên quan RK-V3 | Ghi chú |
|---|---|---|
| RK-V2-12 (cell/record leakage) | RK-V3-04 | v2 split theo `sourceRecordId`; v3 làm rõ cluster = **cell** và cấm split theo chu kỳ |
| RK-V2-13 (campaign overlap) | RK-V3-03, RK-V3-04 | v3 thêm stratum policy; vẫn không claim family-disjoint với 2 campaign |
| RK-V2-14 (overclaim validated/approved) | RK-V3-01, RK-V3-05, RK-V3-08 | v3 cấm gọi spike là validation/benchmark; cấm gọi v2 đã validated |
| RK-V2-15 (scope creep SoH/SoC) | RK-V3-06 | v3 mở RQ3.1 (claim) nhưng RQ3.2 (estimate) vẫn đóng |
| RK-V2-18 (ontology/unit/tolerance confound) | RK-V3-05, RK-V3-07 | D3-5 + `stack_guard` là biện pháp tương ứng |

Các risk v2 còn lại **không** được đóng bởi register này; v3 không kế thừa trạng thái, chỉ kế thừa bài học.
