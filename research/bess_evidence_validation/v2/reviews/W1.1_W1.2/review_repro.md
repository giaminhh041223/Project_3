# W1.1/W1.2 — Review reproducibility (vòng 1)

**Ngày:** 31/10/2026  
**Verdict:** W1.1 **MAJOR**; W1.2 **MAJOR**

## Major findings

1. **Mất restriction âm thầm.** Subset BTO/BDO có bnode `[ ]` nhưng 0 triple `owl:Restriction`/`onProperty`; nguồn BTO có 32. Cần copy bnode closure hoặc bỏ triple trỏ bnode; verify fail nếu còn bnode rỗng.
2. **BTO external BDO không resolve.** BTO dùng `.../domain/battery/battery#`; pin BDO dùng `.../domain/battery#`; 6/6 ref không tồn tại. Import map chỉ map ontology IRI, không cứu được.
3. **Import map trộn stack/thiếu key.** Unversioned `battery-quantities` map BDO 0.18.6, nhưng BDO 0.21 quantities có cùng ontology IRI; EDO quantities tương tự 0.31.1 vs 0.39.0. Thiếu key versioned BDO 0.21 quantities, EDO 0.39 quantities, dependencies.
4. **Manifest/verify false pass.** BDO không có sourceSha256; `missingAncestors=[]` sai; sources ghi 6 module nhưng chỉ parse 4; verify không check source hash/seed/import_map/restrictions. BTO chỉ còn header vẫn pass; xóa import_map vẫn pass; SoC có `rdfs:label`/altLabel không bị bắt.
5. **SoC/SoH chỉ sạch ở output.** Source/mapped files có SoC/SoH; không có allowlist đóng hoặc scan mapped files. Chỉ được gọi “output-only exclusion”.

## Minor

- `emmo_1.0.2.ttl` là EMMO core, không phải module `.../1.2/reference/symbolic`.
- README nói verify seed nhưng script không check.
- Rebuild trong Python 3.13/rdflib 7.6.0 khớp hash; chưa canonical hóa, phụ thuộc serializer; không pin Python/requirements riêng.
- Manifest không có hash import_map/build script; chưa đạt freeze schema.
- BTO 459/654 triple, BDO 168/2891; fidelity nguồn tốt nhưng subset quá mỏng cho W1.3.

## Kết luận

Không đóng W1.1/W1.2. Cần: sửa bnode/restriction và rehash; tách import map theo stack; thêm source hash/seed list/missingAncestors thật; pin môi trường; chốt scope SoC/SoH; review lại.
