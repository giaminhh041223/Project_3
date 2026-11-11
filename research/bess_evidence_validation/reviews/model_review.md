# Model/profile review — MVP

**Ngày:** 28/10/2026  
**Loại:** internal model review, không phải review độc lập bởi chuyên gia.

## Đã kiểm

- `profile/bev.ttl` parse: 77 triple.
- `shapes/structural.ttl` parse: 49 triple.
- `schema/bundle.schema.json` parse.
- `B-00-rdf` authored TTL parse: 38 triple; load qua `rdf_import`; 2 claim chạy B3.
- RDF export B-001 parse; SHACL structural shapes conforms.
- RDF round-trip T-004 giữ claim/asset/evidence/context/policy/group và counts.
- Unit allowlist: QUDT IRI cho Energy, Voltage, ElectricCharge, Temperature, Length, Mass, RelativeHumidity.
- Không dùng `emmo:hasMeasurementUnit` trong core path.

## Chưa kiểm

- OWL DL/coherence toàn cục.
- Full EMMO/BTO import closure.
- Mapping precision bởi reviewer độc lập.
- Temporal/uncertainty semantics.
- RDF terms vs BTO/BDO equivalence.

## Kết luận

Profile đủ cho MVP và có thể export/import ổn định. Không đủ để tuyên bố ontology BESS hoàn chỉnh hoặc OWL-consistent.
