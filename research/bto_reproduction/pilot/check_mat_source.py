"""Read the already-downloaded MAT only; requires scipy, never downloads data."""
import hashlib
import importlib.metadata
import json
import sys
import warnings
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
expected = json.loads((HERE / 'expected.json').read_text(encoding='utf-8'))
path = ROOT / 'external/data_src/oxford_v1/exampledc_c1/ExampleDC_C1.mat'
if hashlib.sha256(path.read_bytes()).hexdigest() != expected['mat_sha256']:
    raise ValueError('MAT hash does not match the source pin')
with warnings.catch_warnings(record=True) as caught:
    warnings.simplefilter('always')
    import scipy.io
    data = scipy.io.loadmat(path, squeeze_me=True, struct_as_record=False)['ExampleDC_C1'].ch
values = {k: float(getattr(data, k)[839]) for k in ['t', 'v', 'i', 'q', 'T']}
for row in expected['rows']:
    if row['source'] == 'MAT':
        actual = Decimal(str(values[row['field']]))
        if abs(actual - Decimal(row['rawValue'])) > Decimal('0.000000001'):
            raise ValueError(f"Independent MAT value mismatch: {row['field']}")
print(json.dumps({
    'task': 'T15', 'status': 'PASS_SOURCE_VALUES',
    'method': 'scipy.io.loadmat; actual MAT branch ch; zero-based index 839',
    'source_sha256': expected['mat_sha256'], 'branch_samples': len(data.t),
    'source_values': values, 'expected_values_checked': 5,
    'python': sys.version.split()[0],
    'packages': {k: importlib.metadata.version(k) for k in ['scipy', 'numpy']},
    'warnings': [str(w.message) for w in caught],
    'limit': 'Reader comparison, not physical validation or independent domain approval.'
}, ensure_ascii=False, indent=2))
