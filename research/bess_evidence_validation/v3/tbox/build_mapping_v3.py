"""Build mapping_v3.csv (V1.2): v3 concepts -> sourced ontology terms.

Plan reference: `plan/v3/01_WBS.md` V1.2 — mapping for aging terms (degradation,
fade, knee, RPT), each row with OWL evidence, no stack mixing.  The slice lives in
`v3/tbox/subset_v3.ttl` (V1.1), so every target IRI is resolved from the same pins
that produced the slice.

Mapping file holds **sourced terms only**.  v3 profile fields that have no sourced
ontology term (referenceCycle, stage, knee_observed, evidenceTier, ...) are declared
separately in `local_fields_v3.csv`, because inventing ontology terms is forbidden
(`plan/v3/00_SCOPE.md` §6).

Outputs: v3/tbox/mapping_v3.csv, v3/tbox/local_fields_v3.csv,
         v3/tbox/mapping_v3_manifest.json
"""

from __future__ import annotations

import csv
import hashlib
import json
import re
from pathlib import Path

from rdflib import Graph, OWL, RDFS, SKOS, URIRef, Namespace

ROOT = Path(__file__).resolve().parents[2]
UP = ROOT / "v2" / "tbox" / "upstream"
TBOX = ROOT / "v3" / "tbox"
EMMO = Namespace("https://w3id.org/emmo#")
DEF_PREDS = [
    SKOS.definition,
    RDFS.comment,
    EMMO["EMMO_967080e5_2f42_4eb2_a3a9_c58143e835f9"],
    EMMO["EMMO_c7b62dd7_063a_4c2a_8504_42f7264ba83f"],
]

# concept_id, v3 kind, target prefLabel, relation, source file, rationale
ROWS = [
    ("capacity", "quantity", "Capacity", "exact",
     "edo_0.39.0_reference_electrochemistry-quantities.ttl",
     "Dung lượng đo được; là base quantity cho SoH D2 (D3-1) và Tier A/B."),
    ("capacity_fade_delta", "quantity", "CapacityFade", "exact",
     "edo_0.39.0_reference_electrochemistry-reference.ttl",
     "Fade tuyệt đối (dung lượng đạt được < BOL); v3 dùng delta giữa hai mốc nên map exact."),
    ("capacity_fade", "quantity", "CapacityFadeRate", "close",
     "edo_0.39.0_reference_electrochemistry-quantities.ttl",
     "Fade là tốc độ/thay đổi của capacity; dùng CapacityFadeRate làm term gần nhất, không tuyên bố exact vì v3 dùng cả delta tuyệt đối."),
    ("internal_resistance", "quantity", "InternalResistance", "exact",
     "edo_0.39.0_reference_electrochemistry-quantities.ttl",
     "Điện trở trong; dùng cho claim điện trở (D3-7: cần pulse/EIS)."),
    ("dc_internal_resistance", "quantity", "DCInternalResistance", "exact",
     "edo_0.39.0_reference_electrochemistry-quantities.ttl",
     "Điện trở DC; ISU-ILCC nhóm 30-64 có pulse test (DCIR) nên term này dùng được."),
    ("degradation", "process", "ElectrochemicalDegradationPhenomenon", "close",
     "edo_0.39.0_reference_electrochemistry-reference.ttl",
     "Hiện tượng lão hóa; D3-5 chỉ cho ghi knee_observed, không gán cơ chế LLI/LAM/SEI."),
    ("electrode", "entity", "Electrode", "exact",
     "edo_0.39.0_reference_electrochemistry-reference.ttl",
     "Điện cực; cần cho mô tả cell nhưng KHÔNG dùng để suy cell->pack."),
    ("battery", "entity", "Battery", "exact",
     "bdo_0.21.0_modules/battery-reference.ttl",
     "Thiết bị lưu điện tổng quát."),
    ("cell", "entity", "BatteryCell", "exact",
     "bdo_0.21.0_modules/battery-reference.ttl",
     "Đơn vị thử nghiệm thấp nhất; mọi dữ liệu v3 hiện có là cell-level."),
    ("module", "entity", "BatteryModule", "exact",
     "bdo_0.21.0_modules/battery-reference.ttl",
     "Cấp module; chỉ khai báo, KHÔNG suy từ cell (W2.4)."),
    ("pack", "entity", "BatteryPack", "exact",
     "bdo_0.21.0_modules/battery-reference.ttl",
     "Cấp pack; không có dữ liệu đo pack trong v3."),
    ("system", "entity", "BatterySystem", "exact",
     "bdo_0.21.0_modules/battery-reference.ttl",
     "Cấp hệ thống/BESS; không có dữ liệu đo."),
    ("cycling", "activity", "BatteryCycling", "exact",
     "bdo_0.21.0_modules/battery-testing.ttl",
     "Chuỗi sạc/xả; biểu diễn trajectory cycling ở mức lớp."),
    ("measurement", "activity", "BatteryMeasurement", "exact",
     "bdo_0.21.0_modules/battery-testing.ttl",
     "Phép đo trên pin; gắn với measurement_v2 của v2 khi cần."),
    ("measurement_result", "activity", "BatteryMeasurementResult", "exact",
     "bdo_0.21.0_modules/battery-testing.ttl",
     "Kết quả đo; nơi gắn value/unit/uncertainty."),
    ("reference_performance_test", "activity", "BatteryTest", "close",
     "bdo_0.21.0_modules/battery-testing.ttl",
     "RPT không có lớp riêng trong pin: biểu diễn bằng BatteryCycling/BatteryTest + trường context (V2). Không tự chế IRI."),
]

LOCAL_FIELDS = [
    ("referenceCycle", "D3-2", "chu kỳ tham chiếu cho Q_ref", "không có term nguồn; là trường dữ liệu, không phải ontology term"),
    ("sohDefinition", "D3-1", "ghi D1/D2", "SoH là tỉ lệ theo D3-1, không dùng lớp StateOfHealth (RQ3.2 đóng)"),
    ("stage", "D3-4", "BOL/MOL/EOL theo %SoH", "không có term nguồn; là nhãn suy ra, không phải lớp"),
    ("kneeObserved", "D3-5", "cờ knee + phương pháp", "không có term nguồn; cấm gán cơ chế"),
    ("evidenceTier", "D3-7", "A/B", "khái niệm của v3, không có term nguồn"),
    ("measurementRate", "D3-6/D3-8", "C-rate của phép đo", "thuộc tính của context, không tự chế quantity class"),
    ("temperatureBasis", "D3-6", "nhiệt độ cell/buồng", "như trên"),
    ("socBasis", "D3-8", "cơ sở tham chiếu SOC", "RQ3.2 đóng; chỉ ghi cơ sở, không tạo SoC class"),
    ("socWindowAchieved", "D3-6", "cửa sổ SOC thực đạt", "như trên"),
    ("eolThreshold", "D3-3", "80%", "config, không phải ontology term"),
    ("definitionId", "provenance", "trỏ DEC-V3-002", "provenance, không phải term"),
]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def find_term(g: Graph, label: str):
    for pred in (SKOS.prefLabel, RDFS.label):
        for s, o in g.subject_objects(pred):
            if str(o).strip().lower() == label.lower() and (s, None, OWL.Class) in g:
                return s
    return None


def evidence(g: Graph, term) -> str:
    parts = []
    for o in list(g.objects(term, SKOS.prefLabel))[:1]:
        parts.append(f'skos:prefLabel "{o}"')
    for o in list(g.objects(term, RDFS.subClassOf))[:2]:
        parts.append(f"rdfs:subClassOf {o.n3() if isinstance(o, URIRef) else '[restriction]'}")
    for p in DEF_PREDS:
        for o in list(g.objects(term, p))[:1]:
            text = re.sub(r"\s+", " ", str(o))[:180]
            parts.append(f"definition: {text}")
    return " | ".join(parts)


def mapping_id(concept: str, relation: str, target: str) -> str:
    return "M3-" + hashlib.sha1(f"{concept}|{relation}|{target}".encode()).hexdigest()[:10]


def main() -> int:
    subset = Graph()
    subset.parse(TBOX / "subset_v3.ttl")
    pins = json.loads((TBOX / "onto_pins_v3.json").read_text(encoding="utf-8"))
    sha_by_file = {s["file"]: s["sha256"] for s in pins["sources"]}
    graphs: dict[str, Graph] = {}
    rows = []
    for concept, kind, label, relation, source, note in ROWS:
        if source not in graphs:
            g = Graph()
            g.parse(UP / source)
            graphs[source] = g
        term = find_term(subset, label) or find_term(graphs[source], label)
        if term is None:
            raise SystemExit(f"missing target term: {label} in {source}")
        rows.append({
            "mapping_id": mapping_id(concept, relation, str(term)),
            "concept_id": concept, "concept_kind": kind,
            "target_iri": str(term), "target_label": label,
            "relation": relation, "stack": "BDO" if "bdo_" in source else "EDO",
            "source_file": source, "source_sha256": sha_by_file[source],
            "evidence": evidence(graphs[source], term),
            "mapping_basis": "label+definition (no asserted axiom)",
            "review_status": "technical-audit-passed (no human IR)",
            "notes": note,
        })

    fields = list(rows[0].keys())
    with (TBOX / "mapping_v3.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

    with (TBOX / "local_fields_v3.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["field", "decision", "purpose", "reasonNoOntologyTerm"])
        w.writerows(LOCAL_FIELDS)

    manifest = {
        "mapping": "v3/tbox/mapping_v3.csv",
        "localFields": "v3/tbox/local_fields_v3.csv",
        "rows": len(rows),
        "byStack": {s: sum(1 for r in rows if r["stack"] == s) for s in ("BDO", "EDO")},
        "byRelation": {rel: sum(1 for r in rows if r["relation"] == rel) for rel in ("exact", "close")},
        "byBasis": {"label+definition": sum(1 for r in rows if "label+definition" in r["mapping_basis"]),
                    "asserted-axiom": sum(1 for r in rows if "asserted" in r["mapping_basis"])},
        "outOfScope": {
            "knee": "no sourced class; declared as local field kneeObserved (D3-5)",
            "rpt-as-class": "no sourced class; mapped close to BatteryCycling/BatteryTest + context",
            "units": "QUDT units deferred to V2 measurement schema (not aging terms)",
        },
        "localFieldCount": len(LOCAL_FIELDS),
    }
    (TBOX / "mapping_v3_manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"rows={len(rows)} stacks={manifest['byStack']} relations={manifest['byRelation']} localFields={len(LOCAL_FIELDS)}")
    print(f"wrote {TBOX / 'mapping_v3.csv'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
