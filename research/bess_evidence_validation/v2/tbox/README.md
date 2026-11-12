# TBox subsets — W1.1/W1.2

**Ngày:** 31/10/2026; cập nhật 11/11/2026  
**Phiên bản:** rev.6 — restriction closure và import/bridge cleanup  
**Mục đích:** tạo subset ổn định từ ontology đã pin để W1.3 mapping và W2–W5 dùng, không kéo full EMMO/BTO/BDO vào package.

## 1. Artefact

| File | Nội dung |
|---|---|
| `bto_subset.ttl` | BTO namespace + external class/property definitions trong file BTO + blank-node closure; 711 triple, 68 class, 38 property, 32 restriction (32/32 resolved trong subset) |
| `battinfo_bdo_subset.ttl` | 26 seed BDO 0.21 + EDO 0.39/EMMO ancestors + restriction dependencies; 2818 triple, 212 class, 135 restriction (135/135 resolved; `xsd:string` là built-in) — sinh lại 12/11/2026 bằng `build_subsets.py` hiện tại |
| `bto_import_map.json` | Import BTO chưa version → file pin BTO stack; hai alias được khai báo và kiểm IRI đích |
| `battinfo_import_map.json` | 17 import BattINFO/BDO 0.21/EDO 0.39/Chemsub → file pin; key khớp ontology IRI hoặc `owl:versionIRI` |
| `bridge_candidates.csv` | Legacy BTO BDO/EDO IRI → pinned local ID; bốn EDO candidate đã defined nhưng vẫn `needs_w1_3_review` |
| `subset_manifest.json` | Source/output hash, canonical graph hash, ancestors added/missing, số restriction có dangling ref và số distinct dangling ref |
| `build_subsets.py` | Script tái tạo subset và copy restriction dependencies đến fixed point |
| `verify_subsets.py` | Verify hash/restriction/seed/import identity/SoC-SoH/bnode/bridge; BDO floor 118 restriction, không chấp nhận non-builtin dangling ref |
| `import_coverage.json` | 47 import duy nhất: 21 mapped + 1 other-stack + 5 alias_exact + 5 alias_version + 15 absent có lý do; dangling = 0 |
| `audit_imports.py` | Sinh coverage từ mọi file pin, dùng ontology IRI + `owl:versionIRI`; `--write` giữ reason/note và schema verifier |
| `verify_imports.py` | Fail khi import mới không được map/ghi lý do, gap mất note, hoặc dangling profile đổi; `--self-test` chứng minh không pass rỗng |

## 2. Đã sửa sau review

- Copy **blank-node closure** và giữ `hasInput/hasOutput/hasTask/hasBeginTask/hasEndTask/hasNext`.
- Giữ **external class/property definitions** mà chính file BTO định nghĩa; legacy `owl:equivalentClass` đã hạ thành `rdfs:seeAlso`, không tự suy `owl:sameAs`.
- Tách **hai import map theo stack**; rev.6 thêm 5 module BDO + 2 module EDO và sửa key `reference/battery-quantities`.
- Kiểm mỗi import key bằng ontology IRI hoặc `owl:versionIRI`; hai alias BTO (EMMO monolith và EDO unversioned) phải khớp IRI đích được khai báo.
- Copy 27 IRI EMMO/EDO còn treo từ file pin vào subset đến fixed point; rev.6 có **0 dangling ref**, tách `danglingRestrictionCount` khỏi số distinct ref.
- Thay `missingAncestors` stale bằng danh sách `ancestorsAddedFromPins` đã kiểm lại; `missingAncestors=[]`.
- Bốn bridge EDO có target trong `edo_0.39.0_reference_electrochemistry-reference.ttl`; trạng thái là **pinned + needs_review**, không còn `unpinned`, không tự accepted.
- Thêm **canonical graph hash** và self-test cho import coverage.

## 3. Phạm vi W1.2

W1.2 là subset **BDO entity/test/minimal quantity**:

- Entity: Battery, BatteryCell, BatteryModule, BatteryPack, BatterySystem, PouchCell, CylindricalBattery, PrismaticBattery, BatteryInterface.
- Specification: Cell/Module/Pack/System/Specification.
- Test/measurement: BatteryTest, BatteryCycling, BatteryMeasurement, BatteryMeasurementResult, BatteryTestResult, BatteryTimeSeriesDataSet, BatteryCycler, BatteryCyclerSystem, BatteryCellHolder.
- Quantity anchors: BatteryQuantity, BatteryEnergy, NominalBatteryProperty.

**Giới hạn phạm vi:**

- EDO 0.39 reference/dependencies đã pin; class ancestors và restriction dependencies có thể kéo Electrolyte/Separator vào subset theo DEC-V2-009. Đây là closure có kiểm soát, **không phải** mở electrode-specific engine hay full EDO coverage.
- Capacity/C-rate/efficiency không phải seed quantity của W1.2; W1.3 map từ EDO/QUDT hoặc ghi defer.
- SoC/SoH bị loại theo DEC-V2-001; output không chứa label cấm, nhưng import files upstream có thể chứa.

## 4. Giới hạn

- Đây là **profile subset**, không phải full OWL import closure; “resolved” nghĩa là mọi non-builtin URI trong restriction có định nghĩa trong subset, còn `xsd:string` là built-in W3C.
- BTO import `symbolic` map vào EMMO monolith; alias EDO legacy map vào unversioned ontology IRI của EDO 0.31.1. Cả hai đều có kiểm tra tường minh.
- BATTINFO map có 17 key; EDO 0.39 dependencies/reference/modules và BDO 0.21 dependencies/modules đã pin và map.
- Import coverage kiểm **toàn bộ** `owl:imports` trong 27 file pin, nên bao phủ cả transitive closure có thể đi tới từ subset; 5 gap version và 15 absent được ghi lý do, không bỏ im lặng.
- Một import thật sự chưa pin là `chemical-substance/0.15.0/dependencies`; vẫn thuộc IR-D4/G1c.
- Bốn bridge EDO và ba bridge BDO là candidate `needs_review`, chưa `owl:sameAs`; Fixture→OutputCable vẫn bị loại khỏi mapping.
- `DEC-V2-006` được đọc cùng addendum DEC-V2-009/rev.6: ancestor closure mở rộng không đổi non-goal của v2.

## 5. Chạy lại

```powershell
python v2\tbox\build_subsets.py
python v2\tbox\verify_subsets.py
python v2\tbox\verify_imports.py --self-test
```

## 6. Review

- W1.1 giữ 711 triple/32 restriction và pass verifier.
- W1.2 rev.6 được mở để sửa metadata, restriction closure, import identity và bridge status sau các vòng HOLD/rev.5.
- Mọi review hiện có là **AI-assisted technical review; no human IR**. G1 chỉ ở trạng thái **G1c** theo DEC-V3-003; không gọi mapping approved/validated.

## 7. W1.3 mapping

- `mapping_v2.csv`: **49 row = 36 asserted + 9 alias-canonical + 4 pinned EDO bridge candidates**.
- Review status: **44 accepted + 5 needs_review + 0 deferred**; năm needs_review gồm VoltageSource và bốn EDO bridge.
- Source: 22 BTO, 23 BattINFO/BDO, 4 BTO-legacy. Target: 13 CHAMEO, 21 EMMO, 11 BDO, 4 EDO 0.39.
- `bridge_mapping_v2.csv`: 3 BTO legacy BDO bridge rows (Battery/BatteryMeasurement/TimeSeries), status needs_review; target defined in BDO 0.21.
- Fixture→OutputCable rejected/removed; giữ `rdfs:seeAlso` annotation.
- Mapping ID = `M-<sha1(source|relation|target)[:10]>`, stable; review status được giữ trừ bốn bridge phải mở review mới vì evidence target đã đổi.
- `verify_mapping.py` kiểm axiom-level, alias 2-edge, target EDO thật, file/version, ID recompute và hashes; hiện **Failures 0**.
- `BatteryEnergy` excluded (deprecated). `VoltageSource→ReferenceSample` vẫn needs_review; không dùng làm cạnh suy luận.
- Audit 50-row ban đầu là snapshot lịch sử; bốn bridge đổi evidence cần re-review rev.6 và vẫn chờ IR ngưới theo IR-D1.
