# V1.3 — Technical audit mapping v3 (thay IR, IR‑D3 defer)

**Ngày:** 01/11/2026  
**Trạng thái:** **Technical audit pass — KHÔNG phải IR người; acceptance V1.3 CHƯA ĐẠT** vì mapping không có chiều asserted/alias/bridge (chỉ label+definition; `byBasis.asserted-axiom = 0`). IR‑D3 vẫn nợ theo `DEC-V3-003`.  
**Phạm vi:** `v3/tbox/mapping_v3.csv` (16 dòng), `v3/tbox/local_fields_v3.csv` (11 trường), `v3/tbox/mapping_v3_manifest.json`.  
**Cách kiểm:** `v3/tbox/verify_mapping_v3.py` — target phải là `owl:Class` trong `subset_v3.ttl`, evidence phải có và nhắc đúng label, stack phải khớp file nguồn, sha khớp pin, mapping_id tính lại, không target SoC/SoH, local field phải có lý do.

## 1. Kết quả

| Hạng mục | Số lượng |
|---|---:|
| Dòng mapping | 16 |
| BDO stack | 10 |
| EDO stack | 6 |
| `exact` | 14 |
| `close` | 2 |
| Local field (không có ontology term) | 11 |
| Failures | **0** |

## 2. Hai dòng `close` và lý do

1. **`capacity_fade` → `CapacityFadeRate`** — ontology định nghĩa *tốc độ* giảm capacity; v3 dùng cả **delta tuyệt đối** giữa hai mốc, nên không tuyên bố exact. Hệ quả: claim fade phải ghi rõ là rate hay delta.
2. **`reference_performance_test` → `BatteryCycling`** — không có lớp RPT trong pin (đã kiểm EDO/BDO/CHAMEO). RPT được biểu diễn bằng `BatteryCycling`/`BatteryTest` + trường context `measurementRate`, `temperatureBasis`, `socWindowAchieved` ở V2. Không tự chế IRI.

## 3. Local fields — vì sao không map

11 trường (`referenceCycle`, `sohDefinition`, `stage`, `kneeObserved`, `evidenceTier`, `measurementRate`, `temperatureBasis`, `socBasis`, `socWindowAchieved`, `eolThreshold`, `definitionId`) là **trường hồ sơ**, không phải lớp ontology. Chúng nằm trong profile local `urn:bev:v3:` (V1.4) và **không** được gọi là term ontology. `kneeObserved` thay cho lớp knee; `sohDefinition` thay cho lớp `StateOfHealth` (RQ3.2 đóng).

## 4. Rủi ro còn lại

- Chưa map **đơn vị** (Ah, Ohm, %) — WBS V1.2 chỉ yêu cầu term lão hóa; đơn vị thuộc measurement schema V2. Đã ghi `outOfScope.units` trong manifest.
- `CapacityFadeRate`/`DCInternalResistance` là term của EDO quantities; nếu claim về điện trở dùng pulse DCIR của ISU thì phải khai báo `method` (pulse) trong context, không chỉ term.
- Chưa có IR người: không được gọi "mapping approved".

## 5. Kết luận

Mapping v3 đạt yêu cầu kỹ thuật của V1.2: mỗi dòng có evidence OWL từ pin, không trộn stack, 2 dòng `close` có lý do, local fields được khai báo tách riêng. **Đủ điều kiện mở V1.4 (SHACL)**; V1.3 vẫn chờ IR người để đóng chính thức.

