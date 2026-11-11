# V1.1 — Pin EDO/BDO thật + subset v3 (đóng A3/A5 cho v3)

**Ngày:** 01/11/2026  
**Phạm vi:** `v3/tbox/` — **không sửa `v2/`**.  
**Verdict:** **V1.1 Done — Proposed (technical)**; V1.3 vẫn là **IR‑DEFERRED (IR‑D3)** theo `DEC-V3-003`.  
**Artefact:** `v3/tbox/build_v3_subset.py`, `v3/tbox/verify_v3_subset.py`, `v3/tbox/onto_pins_v3.json`, `v3/tbox/subset_v3.ttl`, `v3/tbox/subset_v3_manifest.json`.

## 1. Vấn đề gốc (A3/A5 của v2 W1.4)

- **A3:** EDO pin cũ chỉ là **stub** (`edo_0.39.0_electrochemistry.ttl`: 28 triple, **0 class**) → `Anode/Cathode/…` không có định nghĩa; "verified hash" không bằng "term resolvable".
- **A5:** `ontology_pins.json` không ghi file nào là import stub, dễ đọc nhầm hash đúng = term dùng được.

## 2. Cách giải (chỉ trong v3)

1. **Chọn đúng file thật làm nguồn term:** `edo_0.39.0_reference_electrochemistry-reference.ttl` (4.534 triple, **476 class**) và `edo_0.39.0_reference_electrochemistry-quantities.ttl` (3.894 triple, 427 class). File stub EDO vẫn được pin nhưng **bị đánh dấu `isImportStub: true` và bị verifier cấm làm nguồn term**.
2. **`onto_pins_v3.json`** ghi cho 11 file: sha256, số triple/class, `definesDomainTerms`, `isImportStub`, role. Như vậy A5 được xử lý đúng nghĩa: hash chỉ là bất biến file, còn "có term" là `classes > 0`.
3. **Subset v3** copy **định nghĩa** của 16 term thực dùng (subject + blank-node closure), kèm provenance `bev:derivedFromFile` + `bev:sourceSha256` trên từng term.

## 3. Term đã pin (9/9 có định nghĩa)

| Term | Nguồn | Có định nghĩa |
|---|---|---|
| `Electrode` | EDO 0.39 reference | có (elucidation) |
| `ElectrochemicalDegradationPhenomenon` | EDO 0.39 reference | có |
| `Capacity` | EDO 0.39 quantities | có |
| `InternalResistance` | EDO 0.39 quantities | có |
| `CapacityFadeRate` | EDO 0.39 quantities | có |
| `DCInternalResistance` | EDO 0.39 quantities | có |
| `BatteryCycling` | BDO 0.21 testing | có |
| `BatteryTest` | BDO 0.21 testing | có |
| `BatteryMeasurement` | BDO 0.21 testing | có |

## 4. Khai báo ngoài phạm vi (theo `00_SCOPE` §6, không tự chế IRI)

| Hạng mục | Lý do |
|---|---|
| **knee** | không có class có nguồn trong pin; D3‑5 chỉ ghi `knee_observed` như cờ claim, không phải term ontology |
| **reference performance test** | không có class có nguồn; biểu diễn bằng `BatteryCycling`/`BatteryTest` + trường context ở V1.2 |
| **StateOfHealth (ontology)** | RQ3.2 đã đóng (`DEC-V3-005`); SoH là tỉ lệ theo D3‑1, không phải lớp estimate |

## 5. Kiểm chứng

```powershell
python v3\tbox\build_v3_subset.py     # terms=9 triples=157
python v3\tbox\verify_v3_subset.py    # Failures: 0
```

Verifier fail khi: sha pin sai, term lấy từ file stub, term thiếu định nghĩa, provenance sai, graph hash lệch, hoặc term SoC/SoH lọt vào subset.

## 6. Giới hạn

- Đây là **slice định nghĩa**, không phải import closure: không copy ancestor EMMO/EDO, không chạy reasoner.
- Chưa map sang claim/evidence v3 (V1.2), chưa có SHACL (V1.4), chưa có CQ (V1.5).
- Chưa có IR người (IR‑D3).

## 7. Kết luận

A3/A5 **được đóng cho v3** mà không sửa v2: EDO stub được nhận diện đúng, term thật lấy từ module reference, mọi term dùng thật đều có định nghĩa + hash + slice. Đủ điều kiện mở V1.2.
