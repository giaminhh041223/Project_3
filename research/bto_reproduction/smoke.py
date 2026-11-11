"""Offline BTO source audit and query smoke test; not Stardog/OWL DL reproduction."""
import csv
import hashlib
import importlib.metadata
import json
import platform
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

from rdflib import Graph, Literal, OWL, RDF
from owlrl import DeductiveClosure, RDFS_Semantics

ROOT = Path(__file__).resolve().parents[2]
REPO = ROOT / 'external' / 'bto'
HERE = Path(__file__).resolve().parent
OUT = HERE / 'results'
GIT = Path(r'C:\Users\ADMIN\.cache\codex-runtimes\codex-primary-runtime\dependencies\native\git\cmd\git.exe')

def dump(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def term(value):
    if value is None:
        return None
    result = {'value': str(value), 'kind': 'literal' if isinstance(value, Literal) else 'resource'}
    if isinstance(value, Literal):
        result.update(datatype=str(value.datatype) if value.datatype else None, language=value.language)
    return result

def main():
    if not REPO.is_dir():
        raise SystemExit('Missing checkout; run Setup.ps1 first.')
    OUT.mkdir(parents=True, exist_ok=True)
    inventory, iri_index, graphs = [], {}, {}
    paths = sorted(REPO.glob('*.ttl')) + sorted((REPO / 'ontologies').glob('*.ttl'))
    for path in paths:
        relative = path.relative_to(REPO).as_posix()
        record = {'path': relative, 'sha256': sha(path), 'bytes': path.stat().st_size}
        graph = Graph()
        try:
            graph.parse(path, format='turtle')
            record.update(parse='ok', triples=len(graph))
            ids = set(graph.subjects(RDF.type, OWL.Ontology)) | set(graph.objects(None, OWL.versionIRI))
            record['ontology_ids'] = sorted(map(str, ids))
            record['imports'] = sorted(set(map(str, graph.objects(None, OWL.imports))))
            for iri in record['ontology_ids']:
                iri_index.setdefault(iri, []).append(relative)
            if relative in ['battery-testing-ontology-individuals.ttl', 'battery-testing-ontology-schema-and-individuals.ttl', 'battery-testing-ontology.ttl']:
                graphs[relative] = graph
        except Exception as exc:
            record.update(parse='error', error=f'{type(exc).__name__}: {exc}')
        inventory.append(record)
        print(f"parse {relative}: {record['parse']}", flush=True)
    for record in inventory:
        record['import_candidates'] = [
            {'iri': iri, 'exact_local_candidates': iri_index.get(iri, []),
             'status': 'missing' if not iri_index.get(iri) else 'unique' if len(iri_index[iri]) == 1 else 'ambiguous'}
            for iri in record.get('imports', [])
        ]
    dump(OUT / 'source_inventory.json', inventory)

    combined = graphs['battery-testing-ontology-schema-and-individuals.ttl']
    mixed = Graph()
    for name in ['battery-testing-ontology.ttl', 'battery-testing-ontology-individuals.ttl']:
        mixed += graphs[name]
    datasets = {
        'individuals_only': graphs['battery-testing-ontology-individuals.ttl'],
        'paper_era_combined': combined,
        'current_root_plus_individuals': mixed,
    }
    # Expected counts read manually from the supplied PDF screenshots, not inferred from runs.
    paper_counts = {'figure09_environment': 3, 'figure10_sample': 8, 'figure11_hardware': 6}
    runs = []
    for name, asserted in datasets.items():
        for inference in ['asserted', 'rdfs_local_only']:
            if name == 'individuals_only' and inference != 'asserted':
                continue
            graph = Graph()
            graph += asserted
            if inference == 'rdfs_local_only':
                DeductiveClosure(RDFS_Semantics, axiomatic_triples=False, datatype_axioms=False).expand(graph)
            folder = OUT / name / inference
            folder.mkdir(parents=True, exist_ok=True)
            for query in sorted((HERE / 'queries').glob('*.rq')):
                result = graph.query(query.read_text(encoding='utf-8'))
                columns = [str(v) for v in result.vars]
                rows = [{key: term(value) for key, value in zip(columns, row)} for row in result]
                dump(folder / f'{query.stem}.json', {'columns': columns, 'rows': rows})
                with (folder / f'{query.stem}.csv').open('w', encoding='utf-8-sig', newline='') as stream:
                    writer = csv.DictWriter(stream, fieldnames=columns)
                    writer.writeheader()
                    writer.writerows({k: v['value'] if v else '' for k, v in row.items()} for row in rows)
                run = {'dataset': name, 'inference': inference, 'triples': len(graph), 'query': query.stem,
                       'rows': len(rows), 'screenshot_expected_rows': paper_counts[query.stem],
                       'row_count_matches': len(rows) == paper_counts[query.stem],
                       'query_sha256': sha(query)}
                runs.append(run)
                print(f"query {name}/{inference}/{query.stem}: {len(rows)} rows", flush=True)

    clean = subprocess.check_output([str(GIT), '-C', str(REPO), 'status', '--porcelain'], text=True).strip() == ''
    commit = subprocess.check_output([str(GIT), '-C', str(REPO), 'rev-parse', 'HEAD'], text=True).strip()
    env = {'executed_at_utc': datetime.now(timezone.utc).isoformat(), 'python': sys.version,
           'platform': platform.platform(), 'repo_commit': commit, 'upstream_checkout_clean': clean,
           'packages': {name: importlib.metadata.version(name) for name in ['rdflib', 'owlrl', 'pyshacl']},
           'network_import_loading': False, 'full_import_closure_verified': False,
           'inference_limit': 'Only RDFS on selected local graphs; not Stardog SL, OWL RL or OWL DL.',
           'comparison_limit': 'Screenshot row counts only; binding/type equivalence and OWL consistency not certified.'}
    dump(OUT / 'environment.json', env)
    dump(OUT / 'query_summary.json', runs)
    problems = [rec['path'] for rec in inventory if rec['parse'] != 'ok']
    lines = ['# Kiểm tra môi trường BTO', '', f'Commit: `{commit}`', '',
             f'TTL parse được: {len(inventory)-len(problems)}/{len(inventory)}; checkout upstream sạch: {clean}.', '',
             '| Đầu vào | Chế độ | Hình 9 | Hình 10 | Hình 11 |', '|---|---|---:|---:|---:|']
    for name in datasets:
        for inference in ['asserted', 'rdfs_local_only']:
            subset = [x for x in runs if x['dataset'] == name and x['inference'] == inference]
            if subset:
                values = [str(next(x['rows'] for x in subset if x['query'] == q)) for q in paper_counts]
                lines.append(f"| {name} | {inference} | {' | '.join(values)} |")
    lines += ['', 'Số dòng trong hình bài gốc: 3, 8, 6. Số dòng khớp chưa chứng minh các binding hay ngữ nghĩa khớp.', '',
              'Không tự tải imports, không sửa namespace hay dữ liệu upstream. Full import closure và reasoning SL còn chưa được xác minh.', '',
              'Xem CSV/JSON, source_inventory.json và environment.json để kiểm tra dữ liệu, kiểu literal và nguồn.']
    (OUT / 'SUMMARY.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    if problems:
        raise SystemExit(f'TTL parse errors: {problems}')

if __name__ == '__main__':
    main()
