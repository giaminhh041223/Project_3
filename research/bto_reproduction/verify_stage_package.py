"""Verify a T16 package manifest without executing inference or downloading imports."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
manifest = json.loads((ROOT / 'PACKAGE_MANIFEST.json').read_text(encoding='utf-8'))
for item in manifest['files']:
    path = (ROOT / item['path']).resolve()
    if not path.is_relative_to(ROOT.resolve()):
        raise ValueError('Manifest path escapes package')
    if not path.is_file() or path.stat().st_size != item['bytes']:
        raise ValueError('Missing file or size mismatch: ' + item['path'])
    if hashlib.sha256(path.read_bytes()).hexdigest() != item['sha256']:
        raise ValueError('SHA-256 mismatch: ' + item['path'])
print(json.dumps({'status': 'PASS_PACKAGE_HASHES', 'files': len(manifest['files']),
                  'limit': 'Integrity only. Run pilot/replay explicitly; no physical or full reproduction claim.'}))
