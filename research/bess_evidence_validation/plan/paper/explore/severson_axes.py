"""Exploratory (NOT pre-registered, NOT frozen) definition-axis analysis on Severson 2019.

AI-assisted; no human review. Dev data only: these numbers may not be quoted as
confirmatory results, and the thresholds/specs here were chosen before looking at
outcomes but are not registered anywhere.

Stage 1 (extract): read the per-cycle summary of the three published batches
(124 cells after the authors' own cleaning, "Load Data.ipynb" of
rdbraatz/data-driven-prediction-of-battery-cycle-life-before-capacity-degradation)
plus the supplementary 2018-02-20 batch (47 cells, reported separately), checking
SHA-256 first. Cached to a JSON file.

Stage 2 (analyse): EOL per cell under one baseline spec and one-axis-at-a-time
variants (denominator, reference rule, threshold, estimator); compare each shift
with the spread between replicate cells of the same (batch, policy); test the
first-order formula dN ~ thr*(Qnom/Qref - 1) / |dSoH/dN| for the denominator axis.

Usage (venv can only write under D:\\Project_3\\.tmp):
  python severson_axes.py extract <cache.json>
  python severson_axes.py analyse <cache.json> > report.md
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

sys.modules["_wmi"] = None  # Python 3.13 _wmi delay-load crashes in sandbox when numpy/h5py calls platform.machine()

import numpy as np

ROOT = Path(__file__).resolve().parents[5]
NEW = ROOT / "external" / "data_src" / "severson_2019" / "raw"
OLD = ROOT / "research" / "bess_evidence_validation" / "v2" / "data" / "severson" / "raw"
# SHA-256 computed by us at download (data.matr.io publishes none); 2018-02-20 from v2 register.
FILES = {
    "b1": (NEW / "2017-05-12_batchdata_updated_struct_errorcorrect.mat",
           "9d928ab978f0e3c70b31cb833a749fedd35094d01af76475d69b40aa3497f5ba"),
    "b2": (NEW / "2017-06-30_batchdata_updated_struct_errorcorrect.mat",
           "63ab200d09ecb237fee5ef3a5c5db76e3212e3206a0bd92f769e1427fed338b8"),
    # b3 on disk is a truncated download (2,828,333,508 bytes; HDF5 superblock expects
    # 3,236,690,412 + 512). Its hash f65f9b4a... is the hash of the truncated file, so it is
    # NOT a reference value. Skipped until re-downloaded; then put the new SHA-256 here.
    "b3": (NEW / "2018-04-12_batchdata_updated_struct_errorcorrect.mat", None),
    "b4": (OLD / "2018-02-20_batchdata_updated_struct_errorcorrect.mat",
           "3487db505ad08b6c805f41dd0560e73b54077c76aca04f706f06e2356ccf7845"),
}
# Authors' cleaning ("Load Data.ipynb").
DROP = {"b1": [8, 10, 12, 13, 22], "b3": [37, 2, 23, 32, 42, 43]}
MERGE = [(7, 0), (8, 1), (9, 2), (15, 3), (16, 4)]  # b2 cell -> b1 cell (paused, resumed)
QNOM = 1.1
Q_OK = (0.5, 1.3)  # drop non-physical per-cycle discharge capacities (Ah)

BASE = {"den": "ref", "ref": "mean3", "thr": 0.80, "est": "interp"}
VARIANTS = {
    "denominator": [{"den": "nominal"}],
    "reference": [{"ref": "first"}, {"ref": "max10"}],
    "threshold": [{"thr": t} for t in (0.70, 0.75, 0.85, 0.90)],
    "estimator": [{"est": "first"}, {"est": "sustained5"}, {"est": "median5"}],
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()


def read_batch(path: Path) -> list[dict]:
    import h5py

    cells = []
    with h5py.File(path, "r") as f:
        b = f["batch"]
        for i in range(b["summary"].shape[0]):
            s = f[b["summary"][i, 0]]
            pol = np.asarray(f[b["policy_readable"][i, 0]]).tobytes().decode("utf-16-le").replace("\x00", "").strip()
            cl = float(np.asarray(f[b["cycle_life"][i, 0]]).ravel()[0])
            cells.append({
                "cycle": np.asarray(s["cycle"]).ravel().astype(float).tolist(),
                "q": np.asarray(s["QDischarge"]).ravel().astype(float).tolist(),
                "policy": pol, "cycle_life": None if np.isnan(cl) else cl,
            })
    return cells


def extract(out: Path) -> None:
    raw = {}
    for key, (path, expected) in FILES.items():
        if expected is None:
            print(f"{key}: SKIPPED (no reference SHA-256; see FILES)")
            continue
        got = sha256(path)
        if got != expected:
            sys.exit(f"{key}: sha256 {got} != expected {expected}")
        raw[key] = read_batch(path)
    b1, b2 = raw["b1"], raw["b2"]
    for j, i in MERGE:  # authors: shift b2 cycle numbers by len(b1) and concatenate
        n = len(b1[i]["cycle"])
        b1[i]["cycle"] += [c + n for c in b2[j]["cycle"]]
        b1[i]["q"] += b2[j]["q"]
    cells = {}
    for key, batch in raw.items():
        skip = set(DROP.get(key, [])) | ({j for j, _ in MERGE} if key == "b2" else set())
        for i, c in enumerate(batch):
            if i not in skip:
                cells[f"{key}c{i}"] = c
    out.write_text(json.dumps(cells))
    print(f"cells: {len(cells)} ({sum(k[:2] != 'b4' for k in cells)} main + "
          f"{sum(k[:2] == 'b4' for k in cells)} b4)")


def eol(cyc: np.ndarray, soh: np.ndarray, thr: float, est: str) -> float | None:
    """EOL in cycles, or None if right-censored (never below thr)."""
    if est == "median5":
        pad = np.pad(soh, 2, mode="edge")
        soh = np.array([np.median(pad[i:i + 5]) for i in range(len(soh))])
    below = soh < thr
    if est == "sustained5":
        run = np.convolve(below.astype(int), np.ones(5, int), "valid") == 5
        idx = np.flatnonzero(run)
    else:
        idx = np.flatnonzero(below)
    if idx.size == 0:
        return None
    k = int(idx[0])
    if est != "interp" or k == 0:
        return float(cyc[k])
    c0, c1, s0, s1 = cyc[k - 1], cyc[k], soh[k - 1], soh[k]
    return float(c0 + (s0 - thr) * (c1 - c0) / (s0 - s1))


def trajectory(cell: dict) -> tuple[np.ndarray, np.ndarray]:
    c, q = np.array(cell["cycle"]), np.array(cell["q"])
    ok = (q > Q_OK[0]) & (q < Q_OK[1])
    order = np.argsort(c[ok])
    return c[ok][order], q[ok][order]


def spec_eol(cyc, q, spec) -> float | None:
    qref = {"first": q[0], "mean3": q[:3].mean(), "max10": q[:10].max()}[spec["ref"]]
    den = QNOM if spec["den"] == "nominal" else qref
    return eol(cyc, q / den, spec["thr"], spec["est"])


def slope_at(cyc, soh, n0, half=50) -> float | None:
    m = (cyc >= n0 - half) & (cyc <= n0 + half)
    return float(np.polyfit(cyc[m], soh[m], 1)[0]) if m.sum() >= 10 else None


def boot_median_ci(values, groups, b=2000, seed=0):
    rng = np.random.default_rng(seed)
    ug = sorted(set(groups))
    by = {g: [v for v, gg in zip(values, groups) if gg == g] for g in ug}
    meds = [np.median(sum((by[g] for g in rng.choice(ug, len(ug))), [])) for _ in range(b)]
    return np.percentile(meds, [2.5, 97.5])


def analyse(cache: Path) -> None:
    cells = json.loads(cache.read_text())
    main = "+".join(sorted({k[:2] for k in cells} - {"b4"}))
    for part, keep in ((f"main ({main}; 124 cells only when b1+b2+b3)", lambda k: k[:2] != "b4"), ("supplementary b4 (2018-02-20)", lambda k: k[:2] == "b4")):
        sub = {k: v for k, v in cells.items() if keep(k)}
        tr = {k: trajectory(v) for k, v in sub.items()}
        base = {k: spec_eol(c, q, BASE) for k, (c, q) in tr.items()}
        print(f"\n## {part}: n={len(sub)}, baseline reached={sum(v is not None for v in base.values())}\n")
        # sanity: nominal + first crossing should reproduce the dataset's cycle_life
        chk = [(spec_eol(c, q, {**BASE, "den": "nominal", "est": "first"}), sub[k]["cycle_life"]) for k, (c, q) in tr.items()]
        both = [(a, b) for a, b in chk if a is not None and b is not None]
        print(f"sanity nominal/first vs cycle_life field: {sum(abs(a - b) <= 1 for a, b in both)}/{len(both)} within 1 cycle\n")
        # replicate spread per (batch, policy)
        grp = {k: f"{k[:2]}|{sub[k]['policy']}" for k in sub}
        sd = {}
        for g in set(grp.values()):
            v = [base[k] for k in sub if grp[k] == g and base[k] is not None]
            if len(v) >= 2:
                sd[g] = float(np.std(v, ddof=1))
        print(f"replicate groups (>=2 cells reaching EOL): {len(sd)}; median within-group SD = "
              f"{np.median(list(sd.values())) if sd else float('nan'):.1f} cycles\n")
        print("| axis | variant | both | censor flip | med abs dN | p90 | max | med rel | share abs dN > group SD | med abs dN / SD [95% CI, cluster=group] |")
        print("|---|---|---:|---:|---:|---:|---:|---:|---:|---|")
        for axis, vs in VARIANTS.items():
            for v in vs:
                spec = {**BASE, **v}
                alt = {k: spec_eol(c, q, spec) for k, (c, q) in tr.items()}
                pairs = [(k, base[k], alt[k]) for k in sub if base[k] is not None and alt[k] is not None]
                cflip = sum((base[k] is None) != (alt[k] is None) for k in sub)
                d = np.array([abs(a - b) for _, b, a in pairs])
                rel = np.array([abs(a - b) / b for _, b, a in pairs])
                r = [(abs(a - b) / sd[grp[k]], grp[k]) for k, b, a in pairs if grp[k] in sd and sd[grp[k]] > 0]
                share = np.mean([x > 1 for x, _ in r]) if r else float("nan")
                ci = boot_median_ci([x for x, _ in r], [g for _, g in r]) if len(r) > 5 else (float("nan"),) * 2
                lab = ",".join(f"{kk}={vv}" for kk, vv in v.items())
                if len(d) == 0:
                    print(f"| {axis} | {lab} | 0 | {cflip} | nan | nan | nan | nan | nan | nan [nan, nan] |")
                    continue
                print(f"| {axis} | {lab} | {len(pairs)} | {cflip} | {np.median(d):.1f} | {np.percentile(d, 90):.1f} | {d.max():.1f} | "
                      f"{100 * np.median(rel):.2f}% | {100 * share:.0f}% | {np.median([x for x, _ in r]) if r else float('nan'):.2f} [{ci[0]:.2f}, {ci[1]:.2f}] |")
        # first-order formula for the denominator axis
        pred, act = [], []
        for k, (c, q) in tr.items():
            b, a = base[k], spec_eol(c, q, {**BASE, "den": "nominal"})
            if b is None or a is None:
                continue
            qref = q[:3].mean()
            s = slope_at(c, q / qref, b)
            if s is None or s >= 0:
                continue
            pred.append(BASE["thr"] * (QNOM / qref - 1) / s)  # s<0: earlier crossing when qref<qnom
            act.append(a - b)
        pred, act = np.array(pred), np.array(act)
        if len(act) > 2:
            r2 = 1 - np.sum((act - pred) ** 2) / np.sum((act - act.mean()) ** 2)
            print(f"\nformula dN = -thr*(Qnom/Qref-1)/|slope|: n={len(act)}, R2={r2:.3f}, "
                  f"median |err|={np.median(np.abs(act - pred)):.1f} cycles, median |actual|={np.median(np.abs(act)):.1f}")
        q0 = np.array([trajectory(v)[1][:3].mean() for v in sub.values()])
        print(f"Qref/Qnom: median {np.median(q0 / QNOM):.4f}, range {q0.min() / QNOM:.4f}-{q0.max() / QNOM:.4f}")


def _selfcheck() -> None:
    cyc = np.arange(1, 101, dtype=float)
    soh = 1 - 0.004 * (cyc - 1)  # crosses 0.80 at cycle 51
    assert abs(eol(cyc, soh, 0.80, "interp") - 51.0) < 1e-9
    assert eol(cyc, soh, 0.80, "first") == 52.0
    assert eol(cyc, soh, 0.50, "interp") is None
    spike = soh.copy(); spike[10] = 0.1
    assert eol(cyc, spike, 0.80, "first") == 11.0 and eol(cyc, spike, 0.80, "sustained5") == 52.0


if __name__ == "__main__":
    _selfcheck()
    {"extract": extract, "analyse": analyse}[sys.argv[1]](Path(sys.argv[2]))
