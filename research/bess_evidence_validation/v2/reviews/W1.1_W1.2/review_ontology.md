# W1.1/W1.2 — Review ontology (vòng 1)

**Ngày:** 31/10/2026  
**Verdict:** W1.1 **MAJOR**; W1.2 **MAJOR**

## Major findings

**M1 — Mất OWL restriction do blank node.** `build_subsets.py` chỉ copy triple có subject trong namespace BTO; mọi bnode `owl:Restriction` bị bỏ. BTO nguồn có 32 restriction, subset còn 0; mất cả 15 khai báo `hasInput/hasOutput/hasTask/hasBeginTask/hasEndTask/hasNext`. Đây là axiom process ordering, không phải external closure.

**M2 — Mất 15 class BTO định nghĩa ngoài namespace + bridge BTO→BDO/EDO.** BTO định nghĩa `Battery ≡ battery_74ed…`, `BatteryMeasurement ≡ battery_6c48…`, `Anode/Cathode`, `FormFactor`, `OutputCable`; subset bỏ, làm `owl:equivalentClass` trỏ class không tồn tại.

**M3 — import_map sai/không đóng.** Map `emmo/1.0.2/reference/symbolic` → `emmo_1.0.2.ttl` (EMMO core, không phải module symbolic); EDO map trỏ file root; 9 import cấp 2 không map. BTO dùng namespace `domain/battery/battery#` trong khi pin BDO dùng `domain/battery#`; 6/6 ref không resolve.

**M4 — W1.2 “superclass closure” rỗng nhưng manifest khai có.** `selectedTerms=26=seedTerms`, `missingAncestors=[]`; thực tế 13 EMMO + 3 EDO parent ngoài subset. Có 18 bnode restriction rỗng.

**M5 — Quantity/electrode không đủ.** Chọn 3/9 quantity, `BatteryEnergy` deprecated; không có Capacity/C-rate. Electrode/electrolyte/separator không có trong BDO 0.21 modules; EDO 0.39 chỉ root 4 KB, chưa pin dependencies. Với W1.3 mapping 30–50 term, BTO đủ tên nhưng không đủ axiom; BDO thiếu 15–25 term.

## Minor

- Manifest BDO không có sourceSha256; không ghi rdflib version.
- `sources` ghi glob `*.ttl` nhưng chỉ đọc 4/6 module.
- `verify_subsets.py` không check source hash/seed/restriction/import map; floor 20 class quá thấp; SoC/SoH check chỉ `skos:prefLabel`.
- README nói “parse pins đủ reasoning” là sai vì thiếu transitive imports.
- Pin BattINFO 0.8 chỉ là import manifest, không có term; file “BattINFO/BDO” thực chất 100% BDO.

## Kết luận

Không đóng W1.1/W1.2. Cần: (a) copy bnode closure/restriction; (b) bridge/normalize BTO→BDO namespace; (c) tách import map theo stack, bổ sung versioned/dependencies; (d) source hash + seed list + missingAncestors thật; (e) pin EDO 0.39 dependencies hoặc decision out-of-scope cho electrode/electrolyte; (f) verify fail được khi restriction/IRI sai.
