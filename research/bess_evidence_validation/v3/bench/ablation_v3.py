"""V5.2 — Ablation: D1 vs D2, stage-aware vs stage-blind.

Two questions, both on the frozen V4 benchmark (no new claims, no new labels):

1. D1 vs D2: recompute Severson per-cycle SoH with D1 (Q/1.1 Ah) and re-run the
   same fade claims; count how many statuses flip relative to D2.  D1 is only
   meaningful where 1.1 Ah is the nominal capacity (Severson), so the ablation is
   restricted to those bundles and that limitation is reported.
2. Stage-aware vs stage-blind: compare all record pairs with and without the
   stage-overlap requirement; count pairs whose comparability changes.  This is
   the axis the stage-aware rule adds — if it changes nothing, it is dead weight.

Outputs: v3/results/ablation/{ablation.json,ablation.md}
"""

from __future__ import annotations

import copy
import json
from pathlib import Path

from v3.model.stage import classify_stage
from v3.rules import comparability_v3, fade_v3, policy

ROOT = Path(__file__).resolve().parents[2]
CASES = ROOT / "v3" / "cases"
OUT = ROOT / "v3" / "results" / "ablation"


def load_bundles() -> list[dict]:
    out = []
    for bdir in sorted(CASES.iterdir()):
        if not bdir.is_dir():
            continue
        rec = json.loads((bdir / "input" / "trajectory.json").read_text(encoding="utf-8"))
        claims = json.loads((bdir / "input" / "claims.json").read_text(encoding="utf-8"))
        exp = {e["claimId"]: e["status"] for e in
               json.loads((bdir / "labels" / "expected.json").read_text(encoding="utf-8"))}
        out.append({"id": bdir.name, "rec": rec, "claims": claims, "expected": exp})
    return out


def to_d1(rec: dict) -> dict:
    """Recompute SoH with D1 = Q/1.1 Ah, keeping the same points."""
    out = copy.deepcopy(rec)
    out["sohDefinition"] = "D1"
    for p in out["points"]:
        p["soh"] = round(p["capacityAh"] / 1.1, 6)
    out["referenceCycle"]["value"] = 1.1
    return out


def fade_status(rec: dict, claim: dict) -> str:
    return fade_v3.evaluate(rec, claim)["status"]


def main() -> int:
    bundles = load_bundles()
    pol = policy.load_policy()
    blind = copy.deepcopy(pol)
    blind["comparability"]["requireStageOverlap"] = False

    # 1) D1 vs D2 on per-cycle Severson bundles
    d1_rows = []
    for b in bundles:
        rec = b["rec"]
        if rec["trajectoryKind"] != "per-cycle":
            continue
        rec_d1 = to_d1(rec)
        for c in b["claims"]:
            if c.get("kind", "fade") != "fade":
                continue
            s2 = fade_status(rec, c)
            s1 = fade_status(rec_d1, c)
            d1_rows.append({"bundle": b["id"], "claimId": c["claimId"],
                            "d2": s2, "d1": s1, "flip": s1 != s2})
    flips = sum(1 for r in d1_rows if r["flip"])

    # 2) stage-aware vs stage-blind over all record pairs
    records = [b["rec"] for b in bundles]
    pair_rows = []
    for i in range(len(records)):
        for j in range(i + 1, len(records)):
            a, b = records[i], records[j]
            aware = comparability_v3.compare(a, b, pol)["status"]
            blind_out = comparability_v3.compare(a, b, blind)["status"]
            stages_a = {classify_stage(p["soh"]) for p in a["points"]}
            stages_b = {classify_stage(p["soh"]) for p in b["points"]}
            pair_rows.append({
                "a": a["trajectoryId"], "b": b["trajectoryId"],
                "stageA": sorted(stages_a), "stageB": sorted(stages_b),
                "aware": aware, "blind": blind_out,
                "changed": aware != blind_out,
            })
    changed = [p for p in pair_rows if p["changed"]]

    OUT.mkdir(parents=True, exist_ok=True)
    result = {
        "policyVersion": pol["version"],
        "d1d2": {
            "scope": "Severson per-cycle bundles only (D1 nominal 1.1 Ah)",
            "claims": len(d1_rows), "flips": flips,
            "rows": d1_rows,
        },
        "stageAware": {
            "pairs": len(pair_rows),
            "changed": len(changed),
            "changedRows": changed,
        },
    }
    (OUT / "ablation.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    md = ["# V5.2 — Ablation (policy v" + pol["version"] + ")", "",
          f"## D1 vs D2 (Severson per-cycle, {len(d1_rows)} claim)",
          f"- Số claim đổi trạng thái: **{flips}/{len(d1_rows)}**",
          "- Giới hạn: D1 chỉ có nghĩa khi 1,1 Ah là dung lượng danh định (Severson); không áp cho Oxford/ISU.", "",
          f"## Stage-aware vs stage-blind ({len(pair_rows)} cặp)",
          f"- Số cặp đổi trạng thái khi bỏ trục stage: **{len(changed)}/{len(pair_rows)}**"]
    for row in changed:
        md.append(f"  - {row['a']} vs {row['b']}: aware={row['aware']} -> blind={row['blind']} (stage {row['stageA']} vs {row['stageB']})")
    (OUT / "ablation.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"d1_claims={len(d1_rows)} flips={flips} pairs={len(pair_rows)} stage_changed={len(changed)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
