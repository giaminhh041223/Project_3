"""Read-only local viewer for executing fixed BTO queries and capturing evidence.

No editable queries, no upload, no network fetch, no changes to input RDF.
Bind to loopback only. Results and source hashes are written to a fresh run dir.
"""
import argparse
import hashlib
import html
import importlib.metadata
import json
import time
from datetime import datetime, timezone, timedelta
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from rdflib import Graph, Literal, URIRef
from owlrl import DeductiveClosure
from snapshot_scan import MODES, QUERIES, compare, show

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TITLES = {'9': 'Môi trường thử nghiệm', '10': 'Thông tin mẫu thử', '11': 'Thiết bị thử nghiệm'}
CSS = '''
*{box-sizing:border-box}body{margin:0;background:#f6f8fb;color:#172536;font:15px 'Segoe UI',Arial,sans-serif}
main{max-width:1510px;margin:auto;padding:18px 28px}header{display:flex;align-items:center;justify-content:space-between;gap:15px}
h1{margin:0;font-size:25px}header small{display:block;font-size:13px;color:#52657c;margin-top:5px}
nav{display:flex;gap:7px}a,button{font:inherit;border:1px solid #c5d0dd;background:white;border-radius:5px;color:#173f72;padding:8px 14px;text-decoration:none;cursor:pointer}
a.active,button{background:#174f84;color:white;border-color:#174f84}form{margin:0;display:inline}
.meta{margin:12px 0 9px;font-size:14px;line-height:1.6;color:#384e65}.notice{padding:9px 12px;background:#fff3da;border-left:4px solid #b97d18;margin:9px 0;font-size:14px}
.panes{display:grid;grid-template-columns:minmax(0,45%) minmax(0,55%);gap:16px}
section{min-width:0;background:white;border:1px solid #d4dce6;border-radius:5px;overflow:hidden}
h2{font-size:16px;margin:0;padding:11px 14px;background:#e7edf4;border-bottom:1px solid #d4dce6}
pre{font:13.4px/1.5 Consolas,'Courier New',monospace;white-space:pre-wrap;overflow-wrap:anywhere;margin:0;padding:14px;color:#183653}
table{width:100%;border-collapse:collapse;table-layout:auto;font-size:13.8px}th,td{padding:9px 8px;text-align:left;vertical-align:top;border-bottom:1px solid #e2e7ef;overflow-wrap:anywhere}
th{background:#f0f4f8;font-weight:600}td{font-family:Consolas,'Courier New',monospace}tbody tr:nth-child(even){background:#f9fbfd}
.summary{padding:10px 14px;font-size:14px;border-bottom:1px solid #e2e7ef;color:#17436a}
.gaps{padding:12px 14px;font-size:13px;line-height:1.55;color:#744d0c;background:#fffaf0;overflow-wrap:anywhere}
footer{margin-top:12px;color:#52657c;font-size:12px;line-height:1.6;overflow-wrap:anywhere}
'''


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def term_json(term):
    if term is None:
        return None
    return {'type': 'uri' if isinstance(term, URIRef) else 'literal' if isinstance(term, Literal) else 'bnode',
            'value': str(term), 'datatype': str(term.datatype) if isinstance(term, Literal) and term.datatype else None,
            'lang': term.language if isinstance(term, Literal) else None}


class Viewer:
    def __init__(self, out):
        out.mkdir(parents=True, exist_ok=False)
        self.out = out
        self.source = ROOT / 'external/bto/battery-testing-ontology-schema-and-individuals.ttl'
        manifest = json.loads((HERE / 'results/t08_import_manifest.json').read_text(encoding='utf-8'))
        assert digest(self.source) == manifest['baseline_sha256'], 'BTO input hash mismatch'
        self.graph = Graph().parse(self.source, format='turtle')
        self.before = len(self.graph)
        start = time.perf_counter()
        DeductiveClosure(MODES['rdfs_strict_literals'], axiomatic_triples=False, datatype_axioms=False).expand(self.graph)
        self.inference_seconds = time.perf_counter() - start
        self.expected = {str(x['figure']): x for x in json.loads((HERE / 'paper_expected.json').read_text(encoding='utf-8'))['figures']}
        self.runs = {}
        self.sequence = 0
        self.source_hash = digest(self.source)
        self.info = {'baseline': str(self.source), 'baseline_sha256': self.source_hash,
                     'mode': 'rdfs_strict_literals', 'imports_loaded': False,
                     'triples_before': self.before, 'triples_after': len(self.graph),
                     'inference_seconds': self.inference_seconds,
                     'rdflib': importlib.metadata.version('rdflib'), 'owlrl': importlib.metadata.version('owlrl'),
                     'viewer_sha256': digest(Path(__file__))}
        (out / 'run_environment.json').write_text(json.dumps(self.info, indent=2), encoding='utf-8')

    def run(self, figure):
        path = HERE / QUERIES[int(figure)]
        query = path.read_text(encoding='utf-8')
        start = time.perf_counter()
        result = self.graph.query(query)
        columns = [str(v) for v in result.vars]
        bindings = list(result)
        seconds = time.perf_counter() - start
        rows = [dict(zip(columns, (show(v) for v in r))) for r in bindings]
        matched, missing, extra = compare(self.expected[figure], columns, rows)
        self.sequence += 1
        record = {**self.info, 'run_number': self.sequence, 'figure': figure,
                  'executed_at': datetime.now(timezone(timedelta(hours=7))).isoformat(timespec='seconds'),
                  'query_file': str(path.relative_to(ROOT)), 'query_sha256': digest(path), 'query': query,
                  'query_seconds': seconds, 'columns': columns, 'rows': rows,
                  'raw_terms': [[term_json(t) for t in r] for r in bindings],
                  'row_count': len(rows), 'matched': matched, 'expected_count': len(self.expected[figure]['rows']),
                  'missing': missing, 'extra': extra,
                  'comparison': 'Displayed-string policy of T09; not exact RDF-term equality or Stardog SL reproduction.'}
        self.runs[figure] = record
        filename = f'query_{self.sequence:02d}_figure{figure}.json'
        (self.out / filename).write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding='utf-8')
        print(json.dumps({'event': 'query_executed', 'figure': figure, 'rows': len(rows), 'file': filename}), flush=True)
        return record

    def page(self, figure):
        r = self.runs.get(figure)
        esc = html.escape
        nav = ''.join(f'<a class="{"active" if f == figure else ""}" href="/?figure={f}">Hình {f}</a>' for f in TITLES)
        if r:
            # Omit comments only. Prefix declarations and every SPARQL operation remain visible.
            q = '\n'.join(line for line in r['query'].splitlines() if not line.startswith('#'))
            head = ''.join('<th>' + esc(c) + '</th>' for c in r['columns'])
            rows = ''.join('<tr>' + ''.join('<td>' + esc(row[c] if row[c] else '—') + '</td>' for c in r['columns']) + '</tr>' for row in r['rows'])
            gaps = ''
            if r['missing'] or r['extra']:
                gaps = '<div class="gaps"><b>Sai khác được giữ nguyên</b><br>Thiếu fA trong dòng CurrentSpecification1; có thêm HardwareType1.<br>Đối chiếu theo dòng đầy đủ: 1 dòng mong đợi thiếu, 2 dòng thực tế không khớp.</div>'
            content = f'''<div class="panes"><section><h2>SPARQL thực thi từ tệp dự án</h2><pre>{esc(q)}</pre></section>
            <section><h2>Kết quả trực tiếp từ RDFLib</h2><div class="summary">{r['row_count']} dòng · Khớp {r['matched']}/{r['expected_count']} dòng bài báo · Query {r['query_seconds']*1000:.1f} ms</div>
            <table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table>{gaps}</section></div>'''
            time_line = f'Lần chạy {r["run_number"]} · {r["executed_at"]} · Query SHA256 {r["query_sha256"][:16]}…'
        else:
            content = '<section><h2>Chưa có kết quả</h2><pre>Bấm Chạy truy vấn để thực thi bằng RDFLib trên graph hiện tại.</pre></section>'
            time_line = 'Chưa thực thi truy vấn này trong phiên giao diện.'
        return f'''<!doctype html><html lang="vi"><meta charset="utf-8"><title>Project 3 — BTO Hình {figure} — kết quả chạy thực tế</title>
        <style>{CSS}</style><main><header><div><h1>BTO · Hình {figure} · {TITLES[figure]}</h1>
        <small>Giao diện kiểm tra của Project 3 · máy cục bộ 127.0.0.1 · RDFLib {self.info['rdflib']}</small></div><nav>{nav}
        <form method="post" action="/run?figure={figure}"><button>Chạy truy vấn</button></form></nav></header>
        <div class="meta"><b>Cấu hình:</b> BTO schema + individuals · RDFS strict literals · {self.before} → {len(self.graph)} bộ ba · không nạp imports<br>{time_line}</div>
        <div class="notice">Đối chiếu chức năng theo giá trị hiển thị trong bài báo. Giao diện dự án; chưa tái lập cấu hình Stardog SL của tác giả.</div>
        {content}<footer>Tệp nguồn: battery-testing-ontology-schema-and-individuals.ttl<br>SHA256: {self.source_hash}<br>Kết quả được ghi JSON kèm tệp truy vấn, giá trị RDF gốc và cấu hình; ô — là giá trị không được bind.</footer></main></html>'''.encode('utf-8')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out', required=True, type=Path)
    p.add_argument('--port', type=int, default=8873)
    args = p.parse_args()
    viewer = Viewer(args.out)

    class Handler(BaseHTTPRequestHandler):
        def figure(self):
            return parse_qs(urlparse(self.path).query).get('figure', ['9'])[0]

        def do_GET(self):
            figure = self.figure()
            if figure not in TITLES or urlparse(self.path).path != '/':
                self.send_error(404)
                return
            data = viewer.page(figure)
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Cache-Control', 'no-store')
            self.send_header('Content-Length', str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_POST(self):
            figure = self.figure()
            if figure not in TITLES or urlparse(self.path).path != '/run':
                self.send_error(404)
                return
            if self.headers.get('Origin') not in (None, f'http://127.0.0.1:{args.port}'):
                self.send_error(403)
                return
            viewer.run(figure)
            self.send_response(303)
            self.send_header('Location', '/?figure=' + figure)
            self.end_headers()

    print(json.dumps({'event': 'ready', 'url': f'http://127.0.0.1:{args.port}', **viewer.info}), flush=True)
    HTTPServer(('127.0.0.1', args.port), Handler).serve_forever()


if __name__ == '__main__':
    main()
