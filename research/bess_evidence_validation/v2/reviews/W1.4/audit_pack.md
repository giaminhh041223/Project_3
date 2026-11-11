# W1.4 — Mapping audit pack

**Ngày:** 31/10/2026  
**Trạng thái:** Audit pack ready; **IR sign-off pending**. AI không thay thế IR.  
**Input:** `v2/tbox/mapping_v2.csv` 50 row, `mapping_manifest.json`, `verify_mapping.py`, `v2/tbox/subset_manifest.json`.

## 1. Phạm vi

| Nhóm | Số row | Cách audit |
|---|---:|---|
| Asserted exact | 36 | 100% sample? tối thiểu 30% + tất cả semantic flag |
| Alias canonical | 9 | 100% |
| Bridge deferred/needs_review | 5 | 100% |
| Semantic flag | 4 | 100% |
| Tổng | 50 | tối thiểu 29 row (18 đặc biệt + 11 asserted) |

## 2. Checklist cho IR

Mỗi row trong `audit_sheet.csv`:

1. Source IRI đúng term trong subset; target IRI đúng term trong pin.
2. Relation asserted/alias/bridge đúng evidence:
   - asserted: triple `source rdfs:subClassOf/subPropertyOf target`;
   - alias: `source subClassOf/subPropertyOf alias` + `alias equivalentClass/Property target`;
   - bridge: target chưa pin hoặc bridge status tương ứng.
3. Không có category error: đặc biệt `BatteryTestResult -> Objective`, `VoltageSource -> ReferenceSample`, `BatteryTimeSeriesDataSet` dual superclass, Fixture -> OutputCable.
4. Definition/target label đủ nghĩa; không copy sai (M003 hardware/env unit).
5. Không dùng label-based sameAs; không legacy target trừ deferred có ghi chú.
6. Mapping ID ổn định; review status/reviewer đúng.

## 3. Known gaps phải nêu trong audit

> **Cập nhật 31/10/2026 (AI-assisted audit, F10 của `mapping_review.md`):** các số dưới đây đã được đếm lại bằng `audit_check.py`; mục in nghiêng là sửa đổi so với bản pack gốc.

- *4* cạnh class-level BDO→EDO chưa có row (Battery, BatteryCell, BatteryInterface, BatteryQuantity) — pack gốc ghi 5.
- 2 cạnh BTO→legacy-BDO chưa có row (`BatterySample ⊑ battery/battery#Battery`, `BatteryMeasurementProcess ⊑ …#BatteryMeasurement`) và 2 cạnh `rdfs:range` (`hasCellForm`, `hasProductionDate`) — pack gốc không liệt kê.
- 3 BTO legacy BDO bridge candidates chưa map: Battery, BatteryMeasurement, BatteryTimeSeriesDataSet *(candidate đã verify là tồn tại trong BDO 0.21 → có thể thành row ở rev.3)*.
- 4 EDO bridge deferred: Anode, Cathode, FormFactor, OutputCable *(lý do thật: file pin EDO 0.31.1/0.39.0 là import stub, 0 `owl:Class`)*.
- BatteryEnergy excluded vì deprecated; replacement TBD.
- Capacity/C-rate/electrode/electrolyte và QUDT units chưa có exact mapping.
- 4 semantic flags cần quyết định accepted/needs_review/reject.
- 5 cạnh BDO→EDO 0.39 chưa có row; W1.4 coverage phải đối chiếu. *(đã sửa ở dòng đầu mục này)*


## 4. Output

- `audit_sheet.csv`: mỗi row `accepted | needs_review | rejected` + reviewer + notes.
- `audit_report.md`: precision/coverage, disagreements, unresolved gaps, signature/date.
  *(31/10/2026: artefact thực tế tên `mapping_review.md` theo WBS `03_WORK_PACKAGES.md` W1.4; `audit_report.md` là tên cũ trong pack — dùng `mapping_review.md` làm bản duy nhất, không nhân đôi.)*
- `audit_findings.json` + `audit_check.py`: số machine-readable, rerun được.
- Cập nhật `mapping_v2.csv` review_status/reviewer/review_notes **sau** audit, không trước.

## 5. Điều kiện Done

- IR độc lập ký audit report.
- 100% alias/bridge/semantic rows được quyết định.
- ≥30% asserted rows được kiểm.
- Mọi rejected/needs_review có lý do và hành động.
- Không có “accepted” cho row chưa đủ evidence.
- AI review chỉ là pre-screen, không tính IR sign-off.
