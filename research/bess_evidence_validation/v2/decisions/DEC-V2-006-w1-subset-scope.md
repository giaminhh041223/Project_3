# DEC-V2-006 — W1.2 subset scope và bridge EDO

**Ngày:** 31/10/2026  
**Trạng thái:** Accepted — project owner, 31/10/2026; áp dụng cho W1.2/W1.3  
**Liên quan:** `v2/tbox/README.md`, `bridge_candidates.csv`, `DEC-V2-001-scope.md`

---

## 1. Quyết định

1. W1.2 là subset **BDO 0.21 entity/test/minimal quantity**, không phải toàn bộ BDO/EDO.
2. Không đưa electrode/electrolyte/separator vào W1.2 vì BDO 0.21 không có class; EDO 0.39 chỉ có root, dependencies chưa pin.
3. Capacity/C-rate/efficiency không nằm trong W1.2 quantity anchors; W1.3 map từ EDO 0.31.1/QUDT hoặc defer có ghi chú.
4. Bốn bridge cũ Anode/Cathode/FormFactor/OutputCable đang `unresolved_pin_gap`; W1.3 phải:
   - pin EDO 0.39 reference module chứa term, hoặc
   - ghi `deferred` trong `mapping_v2.csv` và không claim exact mapping.
5. Không dùng `owl:sameAs` cho legacy namespace nếu chưa có bridge evidence; chỉ `rdfs:seeAlso`/mapping record.

## 2. Hệ quả

- W1.2 có thể đóng với scope note này; không được gọi là full BattINFO/BDO/EDO coverage.
- W1.3 acceptance phải có cột `stack`, `status`, `source_file`; exact IRI mapping chỉ khi term tồn tại trong pin.
- W1.4 audit phải kiểm deferred terms và bridge candidates.
- RQ2.4 pack/module không phụ thuộc electrode/electrolyte; nếu cần cho CQ khác, mở task riêng.

## 3. Không quyết định

- Không đổi scope tổng v2 của DEC-V2-001.
- Không tuyên bố EDO 0.39 đã đủ.
- Không thay thế human review.

## 4. Addendum rev.6 — 11/11/2026

- Mục 1.2 được điều chỉnh bởi DEC-V2-009: EDO 0.39 dependencies/reference/modules đã pin; W1.2 được copy class ancestors và restriction dependencies. Electrolyte/Separator có thể xuất hiện qua closure nhưng **không phải seed** và không mở electrode-specific engine.
- Mục 1.4 không còn đúng về trạng thái pin: Anode/Cathode/FormFactor/OutputCable đều có target trong `edo_0.39.0_reference_electrochemistry-reference.ttl`. Bốn bridge chuyển từ `unresolved_pin_gap` sang `needs_w1_3_review` với `candidate_defined=true`; đây là xác nhận **target tồn tại**, không phải chấp nhận semantic equivalence.
- Capacity/C-rate/efficiency vẫn không phải seed W1.2; SoC/SoH vẫn ngoài v2; không suy cell→pack/BESS.
- Addendum chỉ đồng bộ evidence kỹ thuật, không đóng IR-D1/IR-D4, không thay human IR và không mở W6.
