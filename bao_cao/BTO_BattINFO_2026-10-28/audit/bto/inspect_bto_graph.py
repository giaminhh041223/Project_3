"""Inspect the pinned B file without mutating it or loading imports."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
from rdflib import Graph, RDF, RDFS, OWL, Namespace

OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[3]
SOURCE=ROOT/"external/bto/battery-testing-ontology-schema-and-individuals.ttl"
g=Graph().parse(SOURCE,format="turtle")
bto=Namespace("http://w3id.org/emmo-bto/bto#")
emmo=Namespace("https://w3id.org/emmo#")
chameo=Namespace("http://w3id.org/emmo-chameo/chameo#")
battery=Namespace("https://w3id.org/emmo/domain/battery#")
namespace=str(bto)
named=lambda t:sorted(str(s) for s in g.subjects(RDF.type,t) if str(s).startswith(namespace))
restrictions=[]
for r in g.objects(bto.BatteryMeasurementProcess,RDFS.subClassOf):
    if (r,RDF.type,OWL.Restriction) in g:
        restrictions.append({
            "onProperty":str(g.value(r,OWL.onProperty)),
            "qualifiedCardinality":str(g.value(r,OWL.qualifiedCardinality)) if g.value(r,OWL.qualifiedCardinality) is not None else None,
            "onClass":str(g.value(r,OWL.onClass)) if g.value(r,OWL.onClass) is not None else None,
            "someValuesFrom":str(g.value(r,OWL.someValuesFrom)) if g.value(r,OWL.someValuesFrom) is not None else None,
        })
report={
    "checked_utc":datetime.now(timezone.utc).isoformat(),"source":str(SOURCE),
    "sha256":hashlib.sha256(SOURCE.read_bytes()).hexdigest(),"triples":len(g),
    "namespace_count_policy":"Only explicit rdf:type declarations in B; no import closure and no inference.",
    "bto_classes":named(OWL.Class),"bto_object_properties":named(OWL.ObjectProperty),
    "bto_datatype_properties":named(OWL.DatatypeProperty),
    "all_restriction_nodes":len(set(g.subjects(RDF.type,OWL.Restriction))),
    "named_individuals":len(set(g.subjects(RDF.type,OWL.NamedIndividual))),
    "measurement_restrictions":restrictions,
    "measurement_equivalent_class_triples":[str(v) for v in g.objects(bto.BatteryMeasurementProcess,OWL.equivalentClass)],
    "measurement_named_superclasses":[str(v) for v in g.objects(bto.BatteryMeasurementProcess,RDFS.subClassOf) if not str(v).startswith("n")],
    "named_calibration_instances":[str(v) for v in g.subjects(RDF.type,bto.CalibrationForBatteryCharacterization)],
    "named_max_voltage_instances":[str(v) for v in g.subjects(RDF.type,bto.MaxVoltage)],
    "named_end_time_instances":[str(v) for v in g.subjects(RDF.type,bto.EndTime)],
    "trace_dataset_assertions":{name:[str(v) for v in g.objects(bto[name],chameo.hasDataset)] for name in ["CurrentData1","VoltageData1","TimeData1"]},
    "acceptance":"Structural inspection of public artifact only; no consistency, full reproduction or physical acceptance."
}
(OUT/"graph_audit.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(json.dumps({"triples":len(g),"classes":len(report["bto_classes"]),"object_properties":len(report["bto_object_properties"]),"datatype_properties":len(report["bto_datatype_properties"]),"restrictions":report["all_restriction_nodes"],"measurement_restrictions":len(restrictions),"individuals":report["named_individuals"]}))
