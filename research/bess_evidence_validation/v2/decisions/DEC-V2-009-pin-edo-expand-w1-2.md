# DEC-V2-009 — Pin EDO 0.39 and expand W1.2 upper terms

**Ngày:** 31/10/2026  
**Trạng thái:** Accepted — project owner; W1.2 rev.2 cần review lại  
**Liên quan:** W1.2, W1.4 AI audit F1/F2/F4b, `v2/tbox/ontology_pins.json`

---

## 1. Quyết định

- Pin 7 file EDO 0.39: dependencies, reference quantities/reference, 4 modules.
- W1.2 subset được phép kéo class ancestors từ EDO 0.39/EMMO để BDO `Battery`/`BatteryCell`/`BatteryInterface`/`BatteryQuantity` có đường lên upper class.
- Do đó W1.2 rev.2 có thể chứa Electrolyte/Separator và nhiều EDO upper term; đây là mở rộng có kiểm soát, không phải full closure.
- 3 BTO legacy→BDO bridge rows tách sang `bridge_mapping_v2.csv`, status `needs_review`.
- Fixture→OutputCable bị loại khỏi mapping; chỉ giữ `rdfs:seeAlso`.

## 2. Hệ quả

- F1 (Battery upper) resolved ở mức subset; F2 có bridge file; F4b pins đã bổ sung (57 file verify).
- W1.2 rev.2 phải được review lại vì output thay đổi (1982 triple, 116 restriction, 89 resolved/28 dangling).
- W1.3 `mapping_v2.csv` 49 row + `bridge_mapping_v2.csv` 3 row; chưa đóng W1.4/G1.
- Không claim full EDO closure; vẫn còn 28 dangling refs và 5 mapping needs_review.

## 3. Không quyết định

- Không đóng G1/G2/G3.
- Không thay IR người.
- Không đưa electrode vào engine nếu chưa review W1.2 rev.2.
- Không dùng real data/W6.

## 4. Cập nhật thực thi rev.6 — 11/11/2026

- Subset ghi lúc 11/11 có 2210 triple/150 class/118 restriction, nhưng bản đó sinh trước lần sửa builder cuối. Sinh lại 12/11/2026: 2818 triple/212 class/135 restriction; 135/135 restriction resolved, 0 non-builtin dangling ref. `xsd:string` được ghi riêng là built-in datatype.
- `missingAncestors` stale đã thay bằng `ancestorsAddedFromPins`; `missingAncestors=[]`.
- Import map có 17 key và được kiểm bằng ontology IRI/`owl:versionIRI`; import coverage còn **5 gap version + 15 absent có lý do** (trong đó một `chemical-substance/0.15.0/dependencies` chưa pin), thay số 7 gap do hai manufacturing module đã khớp versionIRI chính xác.
- Bốn EDO bridge giữ `needs_review`; review cũ về target bị thiếu không còn áp dụng cho rev.6.
- Trạng thái gate không đổi: **G1c, AI-assisted technical review; no human IR**; G0.5a/b và W6 không bị ảnh hưởng.
