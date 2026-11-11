"""T16: explicit, local-only package allowlist; no credentials or Git directories."""
import hashlib
import json
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / 'research/bto_reproduction'
STAGE = ROOT / 'tmp/t16_stage_2026-10-28'
ARCHIVE = ROOT / 'bao_cao/BTO/Project3_BTO_pilot_2026-10-28.zip'
if STAGE.exists() or ARCHIVE.exists():
    raise FileExistsError('Do not overwrite an existing stage/archive; review or version a new package first.')
STAGE.mkdir(parents=True)
paths = set()
for folder in ['results', 'queries', 'protege', 'pilot', 'source_documents']:
    for p in (BASE / folder).rglob('*'):
        if p.is_file() and '__pycache__' not in p.parts and p.suffix.lower() in {'.md', '.json', '.csv', '.ttl', '.rq', '.xml', '.txt', '.log', '.py', '.pdf'}:
            paths.add(p)
for name in ['README.md', 'PACKAGE_README.md', 'GHI_CHEP_GIAI_DOAN.md', 'GAPS.md', 'requirements.lock.txt',
             'paper_expected.json', 'cq_register.csv', 'data_sources.csv', 'Run.ps1', 'smoke.py',
             'snapshot_scan.py', 'import_closure.py', 'inspect_mat.py', 'protege_catalog.py', 'ProtegeCheck.java',
             'replay_saved_baseline.py', 'verify_stage_package.py', 'build_stage_package.py']:
    paths.add(BASE / name)
paths.add(ROOT / 'STATUS.md')
paths.add(ROOT / 'Battery testing ontology.pdf')
paths.update((ROOT / 'ke_hoach').glob('*.md'))
paths.update((ROOT / 'bao_cao/BTO').glob('*.md'))
paths.add(ROOT / 'external/bto/README.md')
paths.update((ROOT / 'external/bto').glob('*.ttl'))
paths.update((ROOT / 'external/bto/ontologies').glob('*.ttl'))
paths.update([ROOT / 'external/data_src/oxford_v1/readme/Readme.txt',
              ROOT / 'external/data_src/oxford_v1/exampledc_c1/ExampleDC_C1.mat'])

for p in sorted(paths):
    if not p.is_file():
        raise FileNotFoundError(p)
    rel = p.relative_to(ROOT)
    if any(s in p.name.lower() for s in ['api-key', 'api_key', 'credential', 'secret']):
        raise ValueError('Unexpected sensitive filename in allowlist')
    dst = STAGE / rel
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(p, dst)
shutil.copy2(BASE / 'PACKAGE_README.md', STAGE / 'PACKAGE_README.md')
entries = []
for p in sorted(STAGE.rglob('*')):
    if p.is_file():
        entries.append({'path': p.relative_to(STAGE).as_posix(), 'bytes': p.stat().st_size,
                        'sha256': hashlib.sha256(p.read_bytes()).hexdigest()})
manifest = {
    'created_date': '2026-10-28', 'task': 'T16',
    'scope': 'Functional BTO baseline, provenance-aware Oxford metadata pilot and stage report.',
    'manifest_excludes_itself': True,
    'runtime_not_bundled': ['Python environment', 'SciPy', 'HermiT/Protege jars', 'Git history'],
    'limits': ['Known incomplete imports; no author-identical snapshot or Stardog SL.',
               'Original source licences retained; internal package is not a new public redistribution licence.',
               'No BESS physical validation, benchmark/oracle acceptance, validator or LLM evaluation.'],
    'files': entries
}
(STAGE / 'PACKAGE_MANIFEST.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
with zipfile.ZipFile(ARCHIVE, 'x', compression=zipfile.ZIP_DEFLATED, compresslevel=6) as z:
    for p in sorted(STAGE.rglob('*')):
        if p.is_file():
            z.write(p, p.relative_to(STAGE).as_posix())
with zipfile.ZipFile(ARCHIVE) as z:
    if z.testzip() is not None:
        raise ValueError('ZIP CRC failed')
print(json.dumps({'archive': str(ARCHIVE), 'manifest_files': len(entries), 'zip_files': len(entries) + 1,
                  'zip_bytes': ARCHIVE.stat().st_size, 'zip_sha256': hashlib.sha256(ARCHIVE.read_bytes()).hexdigest()}))
