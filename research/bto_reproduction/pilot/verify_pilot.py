"""Offline RDF/query/source-integrity check; no owl imports or inference.

Run with the project RDFLib environment. Optional --out changes the output folder.
The graph is manually transcribed; expected.json was authored separately.
"""
import argparse
import hashlib
import importlib.metadata
import json
from collections import Counter
from decimal import Decimal
from pathlib import Path

from rdflib import Graph, Literal, Namespace, OWL, RDF, URIRef, XSD

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
P = Namespace('urn:project3:oxford-pilot:')
EX = Namespace('urn:project3:oxford-pilot:data:')
PROV = Namespace('http://www.w3.org/ns/prov#')
EXPECTED = json.loads((HERE / 'expected.json').read_text(encoding='utf-8'))
QUERY = (HERE / 'inspect_record.rq').read_text(encoding='utf-8')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_graph(graph):
    require(not list(graph.triples((None, OWL.imports, None))), 'Unexpected import')
    require(len(set(graph.subjects(RDF.type, P.Record))) == 1, 'Record count')
    require(len(set(graph.subjects(RDF.type, P.Assertion))) == 6, 'Assertion count')
    require(len(set(graph.objects(EX.record, P.assertion))) == 5, 'MAT record must have five readings')
    require(set(graph.objects(EX.subjects, P.assertion)) == {EX.studyCapacity}, 'Study capacity must remain separate')
    require(not list(graph.objects(EX.subjects, PROV.wasDerivedFrom)), 'Physical subject description is not manufactured from file')
    require(not list(graph.triples((None, OWL.sameAs, None))), 'Unjustified identity')
    require(not list(graph.triples((None, OWL.equivalentClass, None))), 'Unjustified class equivalence')
    require(not list(graph.triples((None, URIRef('https://w3id.org/emmo#hasMeasurementUnit'), None))), 'No shared unit instance model')
    result = graph.query(QUERY)
    rows = []
    for binding in result:
        r = {str(v): binding[i] for i, v in enumerate(result.vars)}
        require(str(r['recordId']) == EXPECTED['record_id'], 'Record ID')
        require(r['subject'] == EX.subjects, 'Subject scope must be a description, not cell serial')
        require(str(r['subjectKind']) == EXPECTED['subject_kind'], 'Subject kind')
        require(str(r['identityStatus']) == EXPECTED['identity_status'], 'Unknown identity must remain explicit')
        require(r['rawValue'].datatype == XSD.decimal, 'Numeric transcription must retain datatype')
        tag = 'MAT' if r['source'] == EX.mat else 'README' if r['source'] == EX.readme else None
        require(tag is not None, 'Unknown source entity')
        require(str(r['sourceHash']) == EXPECTED['mat_sha256' if tag == 'MAT' else 'readme_sha256'], 'Source hash')
        rows.append({
            'field': str(r['field']), 'rawValue': str(r['rawValue']), 'rawUnit': str(r['rawUnit']),
            'origin': str(r['origin']), 'status': str(r['status']),
            'kind': str(r['kind']) if r['kind'] is not None else None,
            'unitClass': str(r['unitClass']) if r['unitClass'] is not None else None,
            'source': tag, 'sourceLocator': str(r['sourceLocator'])
        })
    def key(row):
        return tuple((k, str(Decimal(v)) if k == 'rawValue' else v) for k, v in sorted(row.items()))
    require(Counter(map(key, rows)) == Counter(map(key, EXPECTED['rows'])), 'Query rows differ from independent expected')
    for assertion in graph.subjects(RDF.type, P.Assertion):
        require(set(graph.objects(assertion, P.definitionSource)) == {EX.readme}, 'Missing field-definition provenance')
    require(str(graph.value(EX.context, P.reportedChamberTemperature)) == '40', 'Study chamber context')
    require(str(graph.value(EX.temperature, P.rawValue)) == '40.663', 'Measured T must not be replaced by chamber setting')
    require(not list(graph.objects(EX.temperature, P.quantityKind)), 'Temperature interpretation is unresolved')
    require(not list(graph.objects(EX.studyCapacity, P.quantityKind)), 'RatedCapacity is not established')
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=HERE / 'results')
    args = parser.parse_args()
    source_paths = {
        'MAT': ROOT / 'external/data_src/oxford_v1/exampledc_c1/ExampleDC_C1.mat',
        'README': ROOT / 'external/data_src/oxford_v1/readme/Readme.txt'
    }
    require(sha(source_paths['MAT']) == EXPECTED['mat_sha256'], 'Local MAT hash')
    require(sha(source_paths['README']) == EXPECTED['readme_sha256'], 'Local README hash')
    require(EXPECTED['rows'][3]['sourceLocator'] in source_paths['README'].read_text(encoding='utf-8'), 'README capacity evidence')
    graph = Graph().parse(HERE / 'oxford_sample.ttl', format='turtle')
    term_pins = json.loads((HERE / 'term_sources.json').read_text(encoding='utf-8'))
    definitions = Graph()
    for pin in term_pins['sources']:
        path = HERE / pin['file']
        require(sha(path) == pin['sha256'], 'Term source hash: ' + pin['file'])
        definitions.parse(path, format='turtle')  # RDFLib does not load imports.
    referenced = set(graph.objects(None, P.quantityKind)) | set(graph.objects(None, P.unitClass)) | set(graph.objects(None, P.subjectKind))
    for iri in referenced:
        require((iri, RDF.type, OWL.Class) in definitions, 'Missing pinned ontology class: ' + str(iri))
    rows = verify_graph(graph)
    # Three meaningful copy-only negative checks: incorrect semantics, lost source,
    # and falsely resolved sensor interpretation must be rejected.
    rejected = []
    for name in ['q_as_rated_capacity', 'missing_source', 'resolved_temperature']:
        changed = Graph()
        changed += graph
        if name == 'q_as_rated_capacity':
            changed.set((EX.charge, P.quantityKind, URIRef('https://w3id.org/emmo/domain/electrochemistry#electrochemistry_9b3b4668_0795_4a35_9965_2af383497a26')))
        elif name == 'missing_source':
            changed.remove((EX.voltage, PROV.wasDerivedFrom, None))
        else:
            changed.set((EX.temperature, P.status, Literal('resolved')))
        try:
            verify_graph(changed)
        except ValueError:
            rejected.append(name)
        else:
            raise ValueError(f'Negative check was not rejected: {name}')
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / 'query_rows.json').write_text(json.dumps(rows, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    report = {
        'task': 'T15', 'status': 'PASS_PILOT_CHECKS', 'triples': len(graph),
        'records': 1, 'subject_scope': 'study_subject_description; physical cell ID unknown',
        'query_rows': len(rows), 'mat_readings': 5, 'study_reported_statements': 1,
        'unresolved_assertions': ['study_capacity', 'T'],
        'independent_expected': 'expected.json; hand-authored separately from TTL/query',
        'negative_checks_rejected': rejected,
        'referenced_classes_verified': len(referenced),
        'term_source_files_checked': len(term_pins['sources']),
        'runtime': {'rdflib': importlib.metadata.version('rdflib'), 'reasoning': 'none', 'network': False},
        'input_sha256': {name: sha(HERE / name) for name in ['oxford_sample.ttl', 'inspect_record.rq', 'expected.json', 'verify_pilot.py', 'term_sources.json']},
        'source_hashes': {k: sha(p) for k, p in source_paths.items()},
        'limits': ['Application metadata referencing ontology classes; not full EMMO instance modeling.',
                   'Checks of one manually transcribed record are not a benchmark or a BESS validator.',
                   'No OWL consistency, physical safety, manufacturer-rated capacity, SoH or LLM result established.']
    }
    (args.out / 'verification.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({k: report[k] for k in ['status', 'triples', 'query_rows', 'negative_checks_rejected']}, ensure_ascii=False))


if __name__ == '__main__':
    main()
