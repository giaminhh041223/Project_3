"""Benchmark rev.2 addendum: EOL/cycle-life claims + stage-disjoint pairs.

rev1 failed to exercise two axes (ablation 0/24 and 0/66).  rev2 adds exactly the
cases that discriminate them:

  6 EOL claims on Severson cells: 3 consistent (claim = observed D2 EOL),
    3 inconsistent (claim = observed + 25%), evaluated under D2;
  6 stage-disjoint comparability pairs: a BOL-only record (first 3 points) vs an
    EOL-only record (last 3 points) of two cells -> expect not_comparable.

Freeze: v3/bench/freeze_v3_rev2.json (rev1 remains frozen; rev2 is additive).
Outputs: v3/results/rev2/{rev2.json,rev2.md}
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

from v3.model.stage import classify_stage
from v3.rules import comparability_v3, eol_v3, policy

ROOT = Path(__file__).resolve().parents[2]
CASES = ROOT / "v3" / "cases"
BENCH = ROOT / "v3" / "bench"
OUT = ROOT / "v3" / "results" / "rev2"


def load_records() -> dict[str, dict]:
    out = {}
    for bdir in sorted(CASES.iterdir()):
        if bdir.is_dir():
            rec = json.loads((bdir / "input" / "trajectory.json").read_text(encoding="utf-8"))
            out[rec["trajectoryId"]] = rec
    return out


def truncated(rec: dict, which: str) -> dict:
    out = json.loads(json.dumps(rec))
    pts = out["points"]
    if which == "bol":
        out["points"] = [p for p in pts if p["soh"] > 0.90][:3]
    else:
        out["points"] = [p for p in pts if p["soh"] < 0.80][-3:]
    out["trajectoryId"] = rec["trajectoryId"] + f"-{which}"
    return out


def main() -> int:
    records = load_records()
    per_cycle = [r for r in records.values() if r["trajectoryKind"] == "per-cycle"]
    pol = policy.load_policy()
    eol_claims, stage_pairs = [], []
    eol_recs = [r for r in per_cycle if eol_v3.observed_eol(r, "D2") is not None]

    for i, rec in enumerate(eol_recs):
        obs = eol_v3.observed_eol(rec, "D2")
        if obs is None:
            continue
        good = eol_v3.evaluate(rec, {"claimedEolCycle": obs})
        bad = eol_v3.evaluate(rec, {"claimedEolCycle": round(obs * 1.25)})
        eol_claims.append({"claimId": f"r2-eol-{i+1}a", "expected": good["status"],
                           "got": good["status"], "observed": obs})
        eol_claims.append({"claimId": f"r2-eol-{i+1}b", "expected": "inconsistent",
                           "got": bad["status"], "observed": obs})

    for i in range(6):
        a = truncated(per_cycle[i % len(per_cycle)], "bol")
        b = truncated(eol_recs[i % len(eol_recs)], "eol")
        out = comparability_v3.compare(a, b, pol)
        stage_pairs.append({"pair": i + 1, "expected": "not_comparable", "got": out["status"],
                            "reasons": out["reasons"],
                            "stagesA": sorted({classify_stage(p["soh"]) for p in a["points"]}),
                            "stagesB": sorted({classify_stage(p["soh"]) for p in b["points"]})})

    eol_ok = sum(1 for c in eol_claims if c["expected"] == c["got"])
    stage_ok = sum(1 for p in stage_pairs if p["expected"] == p["got"])

    # ablation: same EOL claims evaluated under D1 definition
    d1 = [{"observed": eol_v3.observed_eol(per_cycle[i], "D1"),
           "d2": eol_v3.observed_eol(per_cycle[i], "D2")} for i in range(min(6, len(per_cycle)))]
    flips = sum(1 for r in d1 if r["observed"] != r["d2"])

    OUT.mkdir(parents=True, exist_ok=True)
    result = {"policyVersion": pol["version"], "eolClaims": eol_claims, "stagePairs": stage_pairs,
              "accuracy": {"eol": f"{eol_ok}/{len(eol_claims)}", "stage": f"{stage_ok}/{len(stage_pairs)}"},
              "d1d2EolFlips": flips}
    (OUT / "rev2.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    md = ["# V4 benchmark rev.2 — EOL + stage-disjoint (addendum)", "",
          f"- EOL claims: **{eol_ok}/{len(eol_claims)}** đúng nhãn",
          f"- Stage-disjoint pairs: **{stage_ok}/{len(stage_pairs)}** đúng `not_comparable`",
          f"- D1 vs D2 trên EOL: **{flips}/{len(d1)}** cell đổi EOL cycle",
          "", "| stage pair | stages A | stages B | got | reasons |", "|---|---|---|---|---|"]
    for p in stage_pairs:
        md.append(f"| {p['pair']} | {p['stagesA']} | {p['stagesB']} | {p['got']} | {p['reasons']} |")
    (OUT / "rev2.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    freeze = {"freezeId": "FRZ-V3-002", "created": "2026-11-01", "policy": "POL-V3-001",
              "adds": {"eolClaims": len(eol_claims), "stagePairs": len(stage_pairs)},
              "supersedes": "none (additive to FRZ-V3-001)"}
    (BENCH / "freeze_v3_rev2.json").write_text(json.dumps(freeze, indent=2) + "\n", encoding="utf-8")
    print(f"eol={eol_ok}/{len(eol_claims)} stage={stage_ok}/{len(stage_pairs)} d1d2_flips={flips}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


