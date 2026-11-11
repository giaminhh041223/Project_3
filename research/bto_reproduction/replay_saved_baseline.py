"""Verify pinned local B/import files; optionally replay ONE named baseline mode.

Default does not run inference. --run requires a new --out directory and writes
there only, preserving historical results. No git, imports download or LLM call.
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path

from rdflib import Graph
from owlrl import DeductiveClosure
from snapshot_scan import MODES, QUERIES, compare, show

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', action='store_true')
    parser.add_argument('--dataset', choices=['combined', 'combined+t08_closure'], default='combined')
    parser.add_argument('--mode', choices=list(MODES), default='rdfs_strict_literals')
    parser.add_argument('--out', type=Path)
    args = parser.parse_args()
    manifest = json.loads((HERE / 'results/t08_import_manifest.json').read_text(encoding='utf-8'))
    baseline = ROOT / 'external/bto/battery-testing-ontology-schema-and-individuals.ttl'
    if hashlib.sha256(baseline.read_bytes()).hexdigest() != manifest['baseline_sha256']:
        raise ValueError('Baseline B differs from source pin')
    files = {}
    unresolved = []
    for e in manifest['entries']:
        if 'sha256' not in e:
            unresolved.append(e['import_iri'])
            continue
        p = HERE / 'protege/imports' / e['repo'].split('/')[1] / e['commit'][:10] / e['path']
        if hashlib.sha256(p.read_bytes()).hexdigest() != e['sha256']:
            raise ValueError(f'Import copy hash differs: {p}')
        files[p] = e['sha256']
    info = {'status': 'PASS_LOCAL_INPUT_PINS', 'unique_import_paths': len(files),
            'distinct_import_contents': len(set(files.values())), 'unresolved_imports': unresolved,
            'declared_iri_mismatches': manifest['status_counts']['resolved_file_but_declared_iri_differs'],
            'limit': 'Known incomplete/mismatched import set; not author-identical closure or Stardog SL.'}
    if not args.run:
        print(json.dumps(info, ensure_ascii=False))
        return
    if args.out is None or args.out.exists():
        raise ValueError('--run requires a new, non-existing --out directory')
    g = Graph().parse(baseline, format='turtle')
    if args.dataset == 'combined+t08_closure':
        for p in files:
            g.parse(p, format='turtle')
    before = len(g)
    if MODES[args.mode]:
        DeductiveClosure(MODES[args.mode], axiomatic_triples=False, datatype_axioms=False).expand(g)
    expected = {f['figure']: f for f in json.loads((HERE / 'paper_expected.json').read_text(encoding='utf-8'))['figures']}
    results = []
    details = []
    for figure, rel in QUERIES.items():
        query = g.query((HERE / rel).read_text(encoding='utf-8'))
        columns = [str(v) for v in query.vars]
        rows = [dict(zip(columns, map(show, r))) for r in query]
        matched, missing, extra = compare(expected[int(str(figure).split('_')[0])], columns, rows)
        results.append({'figure': str(figure), 'rows': len(rows), 'matched': matched,
                        'expected_rows': len(expected[int(str(figure).split('_')[0])]['rows']),
                        'missing': missing, 'extra': extra})
        details.append({'figure': str(figure), 'columns': columns, 'rows': rows})
    source_csv = 't09_snapshot_scan_closure.csv' if args.dataset.endswith('closure') else 't09_snapshot_scan.csv'
    with (HERE / 'results' / source_csv).open(encoding='utf-8-sig', newline='') as f:
        saved = [r for r in csv.DictReader(f) if r['commit'] == '95934b3' and r['dataset'] == args.dataset and r['mode'] == args.mode]
    for r in results:
        prior = next(s for s in saved if s['figure'] == r['figure'])
        if (r['rows'], r['matched']) != (int(prior['rows']), int(prior['matched'])):
            raise ValueError('Replay differs from saved baseline: ' + r['figure'])
    args.out.mkdir(parents=True)
    report = {**info, 'status': 'PASS_REPLAY_VS_SAVED_COUNTS', 'dataset': args.dataset, 'mode': args.mode,
              'triples_before': before, 'triples_after': len(g), 'results': results,
              'comparison': 'T09 displayed-string policy; not exact RDF-term equality.'}
    (args.out / 'verification.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    (args.out / 'query_rows.json').write_text(json.dumps(details, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'status': report['status'], 'dataset': args.dataset, 'mode': args.mode, 'figures': [(r['figure'], r['rows'], r['matched']) for r in results]}))


if __name__ == '__main__':
    main()
