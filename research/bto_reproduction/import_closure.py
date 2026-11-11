"""T08: resolve the owl:imports closure of baseline B, pinned by date; writes results/t08_import_manifest.json.

Rule: follow the live w3id redirect only to learn repo/ref/path. A branch ref (master/main) is replaced by the last
commit on that branch at or before PIN_DATE (B's last change, 95934b3); a tag ref is kept. IRIs are never rewritten.
Downloaded repos live in external/imports_src (partial clones); TTL content is only parsed, never executed.
"""
import hashlib
import json
import re
import subprocess
import urllib.error
import urllib.request
from pathlib import Path

from rdflib import OWL, RDF, Graph

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / 'external' / 'imports_src'
HERE = Path(__file__).resolve().parent
OUT = HERE / 'results'
CACHE = OUT / 't08_w3id_redirects.json'
PIN_DATE = '2024-06-05T23:59:59+02:00'
BASELINE = ROOT / 'external' / 'bto' / 'battery-testing-ontology-schema-and-individuals.ttl'
RAW = re.compile(r'^https://raw\.githubusercontent\.com/([^/]+)/([^/]+)/([^/]+)/(.+)$')
EMMO_INFO = re.compile(r'^http://emmo\.info/emmo/([^/]+)/(.+)$')


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


_opener = urllib.request.build_opener(_NoRedirect)


def redirect_chain(iri, cache):
    """Server-side redirect chain while still on w3id.org (cached so reruns are offline)."""
    if iri in cache:
        return cache[iri]
    chain, url = [], iri
    for _ in range(5):
        try:
            _opener.open(urllib.request.Request(url, method='HEAD', headers={'Accept': 'text/turtle'}), timeout=30)
            break
        except urllib.error.HTTPError as exc:
            if exc.code not in (301, 302, 303, 307, 308):
                chain.append(f'HTTP {exc.code}')
                break
            url = exc.headers['Location']
            chain.append(url)
            if 'w3id.org/' not in url:
                break
    cache[iri] = chain
    return chain


def git(repo, *args, binary=False):
    out = subprocess.check_output(['git', '-C', str(repo), *args], stderr=subprocess.DEVNULL)
    return out if binary else out.decode().strip()


def pinned_commit(repo, ref):
    try:
        return git(repo, 'rev-parse', f'refs/tags/{ref}^{{commit}}'), 'tag_kept'
    except subprocess.CalledProcessError:  # any branch, incl. version-named ones like 1.0.0-beta3
        return git(repo, 'rev-list', '-1', f'--before={PIN_DATE}', f'origin/{ref}'), 'branch_pinned_by_date'


def describe(data):
    graph = Graph()
    graph.parse(data=data, format='turtle')
    ontologies = sorted(map(str, graph.subjects(RDF.type, OWL.Ontology)))
    versions = sorted(map(str, graph.objects(None, OWL.versionIRI)))
    imports = sorted(map(str, graph.objects(None, OWL.imports)))
    return graph, ontologies, versions, imports


def resolve(iri, cache):
    entry = {'import_iri': iri}
    chain = redirect_chain(iri, cache)
    entry['w3id_redirect_chain_observed_2026_10_16'] = chain
    match = RAW.match(chain[-1]) if chain else None
    info = EMMO_INFO.match(iri)
    if not match and info:
        entry['fallback'] = ('https://emmo.info TLS certificate expired (curl, 2026-10-16); path guessed in emmo-repo/EMMO '
                             'at the same tag, accepted only if the file declares this exact IRI')
        match = RAW.match(f'https://raw.githubusercontent.com/emmo-repo/EMMO/{info[1]}/{info[2]}.ttl')
    if not match:
        entry['status'] = 'unresolved_no_github_raw_target'
        return entry, []
    org, repo_name, ref, path = match.groups()
    repo = SRC / repo_name
    entry.update(repo=f'{org}/{repo_name}', redirect_ref=ref, path=path)
    if not repo.is_dir():
        entry['status'] = 'unresolved_repo_not_cloned'
        return entry, []
    paths = [path]
    if 'fallback' in entry:  # EMMO keeps some modules in a same-named folder, e.g. mereocausality/mereocausality.ttl
        paths.append(f"{path[:-4]}/{path.rsplit('/', 1)[-1]}")
    data = None
    try:
        commit, rule = pinned_commit(repo, ref)
        for candidate in paths:
            try:
                data = git(repo, 'show', f'{commit}:{candidate}', binary=True)
                entry['path'] = candidate
                break
            except subprocess.CalledProcessError:
                pass
    except subprocess.CalledProcessError:
        pass
    if data is None:
        entry['status'] = 'unresolved_ref_or_path_absent'
        return entry, []
    _, ontologies, versions, imports = describe(data.decode('utf-8'))
    entry.update(commit=commit, pin_rule=rule,
                 commit_date=git(repo, 'log', '-1', '--format=%aI', commit),
                 sha256=hashlib.sha256(data).hexdigest(), bytes=len(data),
                 declared_ontology_iris=ontologies, declared_version_iris=versions, imports=imports)
    if iri in ontologies:
        entry['status'] = 'resolved_exact_ontology_iri'
    elif iri in versions:
        entry['status'] = 'resolved_exact_version_iri'
    elif 'fallback' in entry:
        entry['status'] = 'unresolved_fallback_iri_mismatch'
        return entry, []
    else:
        entry['status'] = 'resolved_file_but_declared_iri_differs'
    return entry, imports


def main():
    cache = json.loads(CACHE.read_text(encoding='utf-8')) if CACHE.exists() else {}
    _, b_ontologies, b_versions, b_imports = describe(BASELINE.read_text(encoding='utf-8'))
    entries, seen, queue = [], set(), [(iri, 1, 'B') for iri in b_imports]
    while queue:
        iri, depth, parent = queue.pop(0)
        if iri in seen:
            continue
        seen.add(iri)
        entry, imports = resolve(iri, cache)
        entry.update(depth=depth, first_imported_by=parent)
        entries.append(entry)
        print(f"{depth} {entry['status']:<42} {iri}", flush=True)
        queue += [(child, depth + 1, iri) for child in imports]
    CACHE.write_text(json.dumps(cache, indent=2), encoding='utf-8')
    statuses = {}
    for entry in entries:
        statuses[entry['status']] = statuses.get(entry['status'], 0) + 1
    manifest = {
        'task': 'T08', 'baseline': 'B = battery-testing-ontology-schema-and-individuals.ttl @ c4bcc82 (last changed 95934b3)',
        'baseline_sha256': hashlib.sha256(BASELINE.read_bytes()).hexdigest(),
        'baseline_ontology_iris': b_ontologies, 'baseline_version_iris': b_versions,
        'pin_date': PIN_DATE,
        'pin_rule': 'branch refs from w3id redirect pinned to last commit <= pin_date; tag refs kept; IRIs not rewritten',
        'limits': ['w3id redirect rules observed 2026-10-16, historical redirect rules not verified',
                   'pin date is B last-change date, not a confirmed snapshot of the authors Stardog database'],
        'direct_imports_of_B': b_imports, 'status_counts': statuses, 'entries': entries,
    }
    (OUT / 't08_import_manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
    print(statuses)


if __name__ == '__main__':
    main()
