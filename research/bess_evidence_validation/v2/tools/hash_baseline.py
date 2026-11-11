"""Baseline SHA-256 manifest for v2/ (closes the machine-checkable half of RK-V3-08).

The repository has no git, so "v2 was not modified" otherwise stays a self-attestation.
This script writes ``v2/MANIFEST_BASELINE.sha256`` over every tracked file under
``v2/`` and can re-verify it later:

    python v2/tools/hash_baseline.py            # write manifest
    python v2/tools/hash_baseline.py --verify   # compare, exit 1 on any drift

Excluded on purpose (too large for a text manifest, already hashed in v2/data):
  - v2/data/severson/raw/*.mat   (2.02 GB + 89 MB + 12 MB; hashes live in
    v2/data/data_register.csv and are re-checked by the extraction scripts)
  - __pycache__/, *.pyc
Two exceptions are not silent: the manifest header lists the excluded files with
their sizes, so a missing/changed exclusion is visible.
"""

from __future__ import annotations

import argparse
import hashlib
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]      # research/bess_evidence_validation
V2 = ROOT / "v2"
MANIFEST = V2 / "MANIFEST_BASELINE.sha256"
EXCLUDED_DIRS = {"__pycache__", ".pytest_cache"}
EXCLUDED_FILES = {"MANIFEST_BASELINE.sha256"}
EXCLUDED_RAW = ["data/severson/raw/2018-02-20_batchdata_updated_struct_errorcorrect.mat",
                "data/severson/raw/2018-04-03_varcharge_batchdata_updated_struct_errorcorrect.mat",
                "data/severson/raw/initialdata_all.mat"]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def tracked_files() -> list[Path]:
    out = []
    for p in sorted(V2.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(V2).as_posix()
        if p.suffix == ".pyc" or any(part in EXCLUDED_DIRS for part in p.parts) or rel in EXCLUDED_FILES:
            continue
        if any(rel == raw for raw in EXCLUDED_RAW):
            continue
        out.append(p)
    return out


def build() -> list[str]:
    lines = [f"# baseline v2 — {date.today().isoformat()} — {len(tracked_files())} files"]
    for raw in EXCLUDED_RAW:
        p = V2 / raw
        lines.append(f"# excluded raw: {raw} | bytes={p.stat().st_size if p.exists() else 'MISSING'}")
    lines.append("# format: sha256<2 spaces>relative/path")
    for p in tracked_files():
        lines.append(f"{sha256(p)}  {p.relative_to(V2).as_posix()}")
    return lines


def verify() -> int:
    stored = {}
    for line in MANIFEST.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        digest, rel = line.split("  ", 1)
        stored[rel] = digest
    current = {p.relative_to(V2).as_posix(): sha256(p) for p in tracked_files()}
    missing = sorted(set(stored) - set(current))
    added = sorted(set(current) - set(stored))
    changed = sorted(rel for rel in set(stored) & set(current) if stored[rel] != current[rel])
    print(f"stored={len(stored)} current={len(current)} changed={len(changed)} missing={len(missing)} added={len(added)}")
    for label, items in (("CHANGED", changed), ("MISSING", missing), ("ADDED", added)):
        for rel in items:
            print(f"  {label}: {rel}")
    return 1 if (changed or missing or added) else 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--verify", action="store_true")
    args = ap.parse_args()
    if args.verify:
        return verify()
    lines = build()
    MANIFEST.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {MANIFEST} ({len(lines)} lines)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
