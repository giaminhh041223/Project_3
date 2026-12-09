#!/usr/bin/env python
"""One-command demo (master plan A5): open a dossier, run the checks, print each finding
with rule ID, evidence locator and reason. Writes nothing.

    python demo.py                       # three sample dossiers: real NC, real insufficient, conflict
    python demo.py cases/test/R-008      # any case dir or its input/ dir
    python demo.py cases/test/MT-12 --profile B2
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from bev.engine import PROFILES, run_bundle  # noqa: E402
from bev.model import Bundle  # noqa: E402
from bev.rules import PASS  # noqa: E402

DEFAULT = ["cases/test/R-001", "cases/test/R-008", "cases/test/MT-12"]


def evidence_line(bundle: Bundle, eid: str) -> str:
    ev = bundle.evidence.get(eid)
    if ev is None:
        return f"{eid}: (không có trong hồ sơ)"
    where = ev.document or ev.source or ev.formula or ""
    return f"{eid} [{ev.type}] {where} | locator: {ev.source_locator or '—'}"


def show(path: Path, profile: str) -> None:
    input_dir = path / "input" if (path / "input").is_dir() else path
    print(f"\n=== Hồ sơ {input_dir.parent.name if input_dir.name == 'input' else input_dir.name} ({(input_dir.relative_to(ROOT) if input_dir.is_relative_to(ROOT) else input_dir).as_posix()})")
    try:
        bundle = Bundle.load(input_dir)
    except Exception as exc:  # the loader rejects some malformed dossiers outright
        print(f"  Loader từ chối hồ sơ: {exc}")
        return
    for a in bundle.assets.values():
        print(f"  asset {a.asset_id} (cấp {a.level}{', thuộc ' + a.part_of if a.part_of else ''})")
    for c in bundle.claims.values():
        print(f"  claim {c.claim_id}: {c.quantity_kind} {c.quantity_definition} = {c.raw_value} {c.raw_unit_text} "
              f"[{c.assertion_type}, {c.claim_use}] evidence {c.source_evidence}")
    result = run_bundle(bundle, profile=profile)
    findings = [a for a in result["assessments"] if a["status"] != PASS]
    print(f"  --> profile {profile}: {len(result['assessments'])} kiểm tra, {len(findings)} finding, đếm {result['counts']}")
    for f in findings:
        focus = f.get("focus", {})
        target = focus.get("claimId") or f"{focus.get('leftClaim')} <-> {focus.get('rightClaim')}"
        group = f" (nhóm {focus['comparisonGroupId']}, policy {f.get('policyId')})" if focus.get("comparisonGroupId") else ""
        print(f"\n  [{f['ruleId']} {f['status']}] {target}{group}")
        print(f"    Lý do: {f.get('explanation', '—')}")
        for chk in f.get("checks", []):
            if chk.get("result") not in (None, "match", "ok", "pass"):
                print(f"    Kiểm {chk.get('axis')}: kỳ vọng {chk.get('expected')}, thực tế {chk.get('actual')} -> {chk.get('result')}")
        if f.get("missing"):
            print(f"    Thiếu: {', '.join(f['missing'])}")
        for eid in f.get("evidence", []):
            print(f"    Bằng chứng: {evidence_line(bundle, eid)}")


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("paths", nargs="*", help="case dir or input dir (default: three sample dossiers)")
    ap.add_argument("--profile", choices=sorted(PROFILES), default="B3")
    args = ap.parse_args()
    for p in args.paths or DEFAULT:
        path = Path(p)
        show(path if path.is_absolute() else ROOT / path, args.profile)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
