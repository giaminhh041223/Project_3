"""T09/T10: Fig 9-11 queries over historical BTO snapshots x reasoning modes, compared with paper_expected.json.

Reads upstream files only through `git show` (checkout untouched). Display comparison policy (separate from T04):
IRIs shown as bto:/chameo:/emmo:/foaf: prefixed names; numeric/dateTime literals bare; other literals quoted, with
@lang when tagged; truncated cells ("...") match by prefix; no unicode/number normalisation.
Usage: python snapshot_scan.py [--closure]   (--closure adds B@95934b3 + T08 import closure; slow)
"""
import csv
import hashlib
import json
import subprocess
import sys
from pathlib import Path

from owlrl import DeductiveClosure, OWLRL_Semantics, RDFS_Semantics
from rdflib import XSD, Graph, Literal, Namespace, URIRef

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
REPO = ROOT / 'external' / 'bto'
OUT = HERE / 'results'
PREFIXES = {'bto': 'http://w3id.org/emmo-bto/bto#', 'chameo': 'http://w3id.org/emmo-chameo/chameo#',
            'emmo': 'https://w3id.org/emmo#', 'foaf': 'http://xmlns.com/foaf/0.1/'}
BARE = {XSD.integer, XSD.decimal, XSD.double, XSD.float, XSD.dateTime, XSD.boolean}
COMMITS = ['76c278e', 'b354227', '9587aa6', '3a9af93', '135c2bf', '95934b3', 'd9709c6', 'c3d3d3f', '02ea225']
DATASETS = {'combined': ['battery-testing-ontology-schema-and-individuals.ttl'],
            'root+individuals': ['battery-testing-ontology.ttl', 'battery-testing-ontology-individuals.ttl']}
QUERIES = {9: 'queries/figure09_environment.rq', 10: 'queries/figure10_sample.rq', 11: 'queries/figure11_hardware.rq',
           '11_image': 'queries/variants/figure11_hardware_image_distinct_order.rq'}


class StrictRDFS(RDFS_Semantics):
    """owlrl RDFS minus the hidden literal sameAs across language tags (RDF 1.1: "x" and "x"@en are different)."""

    @staticmethod
    def _literals_same_as(lt1, lt2):
        # ponytail: inherits owlrl's O(n^2) literal pairing; group by (value, lang) if closure runs get too slow
        return lt1.language == lt2.language and RDFS_Semantics._literals_same_as(lt1, lt2)


MODES = {'asserted': None, 'rdfs': RDFS_Semantics, 'rdfs_strict_literals': StrictRDFS, 'owl_rl': OWLRL_Semantics}


def git_show(repo, rev, path):
    return subprocess.check_output(['git', '-C', str(repo), 'show', f'{rev}:{path}'], stderr=subprocess.DEVNULL)


def show(term):
    if term is None:
        return ''
    if isinstance(term, URIRef):
        for prefix, ns in PREFIXES.items():
            if term.startswith(ns):
                return f'{prefix}:{term[len(ns):]}'
        return str(term)
    if term.language:
        return f'"{term}"@{term.language}'
    return str(term) if term.datatype in BARE else f'"{term}"'


def compare(expected, columns, rows):
    """Greedy multiset match of displayed rows; returns (matched, missing expected rows, extra actual rows)."""
    def ok(cell, got):
        text = cell['display_text']
        return got.startswith(text.rstrip('.')) if cell['visibility'] == 'truncated' else got == text
    left, missing = list(rows), []
    for row in expected['rows']:
        hit = next((r for r in left if all(ok(row['cells'][c], r[c]) for c in expected['columns'])), None)
        if hit is None:
            missing.append(' | '.join(row['cells'][c]['display_text'] for c in expected['columns']))
        else:
            left.remove(hit)
    return len(expected['rows']) - len(missing), missing, [' | '.join(r[c] for c in columns) for r in left]


def run(graph, mode, expected, label, out_rows):
    g = Graph()
    g += graph
    if MODES[mode]:
        DeductiveClosure(MODES[mode], axiomatic_triples=False, datatype_axioms=False).expand(g)
    results = []
    for fig, rel in QUERIES.items():
        res = g.query((HERE / rel).read_text(encoding='utf-8'))
        columns = [str(v) for v in res.vars]
        rows = [dict(zip(columns, map(show, r))) for r in res]
        exp = expected[int(str(fig).split('_')[0])]
        matched, missing, extra = compare(exp, columns, rows)
        results.append({**label, 'mode': mode, 'triples_after': len(g), 'figure': str(fig), 'rows': len(rows),
                        'expected_rows': len(exp['rows']), 'matched': matched, 'missing': missing, 'extra': extra})
        out_rows.append({**label, 'mode': mode, 'figure': str(fig), 'columns': columns, 'rows': rows})
    print(label, mode, [(r['figure'], r['rows'], r['matched']) for r in results], flush=True)
    return results


def closure_graph():
    manifest = json.loads((OUT / 't08_import_manifest.json').read_text(encoding='utf-8'))
    graph = Graph()
    for entry in manifest['entries']:
        if 'sha256' in entry:
            data = git_show(ROOT / 'external' / 'imports_src' / entry['repo'].split('/')[1], entry['commit'], entry['path'])
            assert hashlib.sha256(data).hexdigest() == entry['sha256'], entry['import_iri']
            graph.parse(data=data.decode('utf-8'), format='turtle')
    return graph


def demo():
    ex = Namespace('urn:ex:')
    g = Graph()
    g.add((ex.a, ex.p, Literal('x')))
    g.add((ex.b, ex.q, Literal('x', lang='en')))
    for semantics, conflates in [(RDFS_Semantics, True), (StrictRDFS, False)]:
        h = Graph()
        h += g
        DeductiveClosure(semantics, axiomatic_triples=False, datatype_axioms=False).expand(h)
        assert ((ex.a, ex.p, Literal('x', lang='en')) in h) is conflates, semantics.__name__
    assert show(Literal('65', datatype=XSD.integer)) == '65' and show(Literal('x', lang='en')) == '"x"@en'


def main():
    demo()
    expected = {f['figure']: f for f in json.loads((HERE / 'paper_expected.json').read_text(encoding='utf-8'))['figures']}
    summary, out_rows = [], []
    for commit in COMMITS:
        date = subprocess.check_output(['git', '-C', str(REPO), 'log', '-1', '--format=%aI', commit], text=True).strip()
        for name, files in DATASETS.items():
            label = {'commit': commit, 'date': date[:10], 'dataset': name}
            graph = Graph()
            try:
                for f in files:
                    graph.parse(data=git_show(REPO, commit, f).decode('utf-8'), format='turtle')
            except subprocess.CalledProcessError:
                continue  # file absent at this commit
            except Exception as exc:  # historical files may not parse
                summary.append({**label, 'mode': 'parse_error', 'figure': '', 'missing': [f'{type(exc).__name__}: {exc}'[:200]]})
                continue
            label['triples'] = len(graph)
            for mode in MODES:
                summary += run(graph, mode, expected, label, out_rows)
    if '--closure' in sys.argv:
        graph = closure_graph()
        graph.parse(data=git_show(REPO, '95934b3', DATASETS['combined'][0]).decode('utf-8'), format='turtle')
        label = {'commit': '95934b3', 'date': '2024-06-05', 'dataset': 'combined+t08_closure', 'triples': len(graph)}
        for mode in MODES:
            summary += run(graph, mode, expected, label, out_rows)
    suffix = '_closure' if '--closure' in sys.argv else ''
    (OUT / f't09_snapshot_rows{suffix}.json').write_text(json.dumps(out_rows, ensure_ascii=False, indent=1), encoding='utf-8')
    with (OUT / f't09_snapshot_scan{suffix}.csv').open('w', encoding='utf-8-sig', newline='') as stream:
        fields = ['commit', 'date', 'dataset', 'triples', 'mode', 'triples_after', 'figure', 'rows', 'expected_rows',
                  'matched', 'missing', 'extra']
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for row in summary:
            writer.writerow({k: ' || '.join(v) if isinstance(v, list) else v for k, v in row.items()})


if __name__ == '__main__':
    main()
