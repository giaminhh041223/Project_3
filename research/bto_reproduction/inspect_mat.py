"""T11: tóm tắt cấu trúc tệp MAT v5 và kiểm đơn vị t/i/q bằng tích phân dòng; không sửa dữ liệu.

Chạy: python -I inspect_mat.py <file.mat> [out.json]
      python -I inspect_mat.py --demo
"""
import hashlib
import json
import sys
import tempfile
from pathlib import Path

import numpy as np
import scipy.io as sio


def leaves(obj, path):
    names = getattr(obj, '_fieldnames', None)
    if names is None:
        yield path, np.asarray(obj)
        return
    for name in names:
        yield from leaves(getattr(obj, name), f'{path}.{name}')


def summary(arr):
    a = arr.astype(float).ravel()
    d = np.diff(a)
    out = {'dtype': str(arr.dtype), 'n': int(a.size), 'nan': int(np.isnan(a).sum()),
           'min': float(a.min()), 'max': float(a.max()), 'first': float(a[0]), 'last': float(a[-1]),
           'median': float(np.median(a))}
    if d.size:
        out.update(step_min=float(d.min()), step_median=float(np.median(d)), step_max=float(d.max()),
                   zero_steps=int((d == 0).sum()))
    return out


def coulomb_check(struct):
    """q [mAh] so với tích phân i [mA] theo t [s] (hình thang), cùng gốc q[0]."""
    t, i, q = (np.asarray(getattr(struct, k), dtype=float) for k in ('t', 'i', 'q'))
    q_int = q[0] + np.concatenate([[0], np.cumsum(np.diff(t) * (i[1:] + i[:-1]) / 2)]) / 3600
    return {'q_last': float(q[-1]), 'q_integrated_last': float(q_int[-1]),
            'max_abs_diff_mAh': float(np.abs(q_int - q).max())}


def inspect(path):
    path = Path(path)
    m = sio.loadmat(path, squeeze_me=True, struct_as_record=False)
    out = {'file': path.as_posix(), 'sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
           'header': m['__header__'].decode('ascii', 'replace').strip(), 'variables': {}, 'coulomb_check': {}}
    for name, value in m.items():
        if name.startswith('__'):
            continue
        stack = [(name, value)]
        while stack:
            p, obj = stack.pop()
            fields = getattr(obj, '_fieldnames', None) or []
            if {'t', 'i', 'q'} <= set(fields):
                out['coulomb_check'][p] = coulomb_check(obj)
            stack += [(f'{p}.{f}', getattr(obj, f)) for f in fields]
        out['variables'].update((p, summary(a)) for p, a in leaves(value, name))
    return out


def demo():
    with tempfile.TemporaryDirectory() as tmp:
        f = Path(tmp) / 'x.mat'
        # 3600 mA trong 2 s = 2 mAh; q ghi đúng nên sai lệch phải bằng 0.
        sio.savemat(f, {'S': {'ch': {'t': np.array([0, 1, 2]), 'i': np.array([3600.0] * 3),
                                     'q': np.array([0.0, 1.0, 2.0])}}})
        r = inspect(f)
    assert set(r['variables']) == {'S.ch.t', 'S.ch.i', 'S.ch.q'}, r['variables']
    assert r['variables']['S.ch.t']['step_max'] == 1
    assert r['coulomb_check']['S.ch']['max_abs_diff_mAh'] < 1e-9, r['coulomb_check']
    print('demo ok')


if __name__ == '__main__':
    if sys.argv[1:] == ['--demo']:
        demo()
    else:
        result = json.dumps(inspect(sys.argv[1]), ensure_ascii=False, indent=2)
        if len(sys.argv) > 2:
            Path(sys.argv[2]).write_text(result + '\n', encoding='utf-8')
        print(result)
