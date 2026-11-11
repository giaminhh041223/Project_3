"""Evaluate the V4 benchmark with the v3 rule engine and write coverage results.

Reads the frozen benchmark (v3/bench/freeze_v3.json + v3/cases), runs the same
engine the report will use, and compares against the author-adjudicated labels.
Also audits dev/test cell overlap (leakage) before any number is reported.
"""

from __future__ import annotations

import json
from pathlib import Path

from v3.model import trajectory
from v3.report import trace_v3
from v3.rules import abstain_v3, comparability_v3, conflict_v3, fade_v3

ROOT = Path(__file__).resolve().parents[2]
CASES = ROOT / "v3" / "cases"
BENCH = ROOT / "v3" / "bench"
RES = ROOT / "v3" / "results" / "coverage"


def load_records() -> dict[str, dict]:
    out = {}
    for bdir in sorted(CASES.iterdir()):
        if not bdir.is_dir():
            continue
        rec = json.loads((bdir / "input" / "trajectory.json").read_text(encoding="utf-8"))
        out[rec["trajectoryId"]] = rec
    return out


def evaluate_claim(claim: dict, records: dict[str, dict]) -> dict:
    kind = claim.get("kind", "fade")
    if kind == "fade":
        trajectory.validate_fade_claim(claim)
        return fade_v3.evaluate(records[claim["trajectoryId"]], claim)
    if kind == "comparability":
        return comparability_v3.compare(records[claim["trajectoryA"]], records[claim["trajectoryB"]])
    if kind == "conflict":
        a = records[claim["trajectoryA"]]
        b = records[claim["trajectoryB"]]
        ra = {"status": "consistent", "measuredFadePct": _fade(a)}
        rb = {"status": "consistent", "measuredFadePct": _fade(b)}
        return conflict_v3.resolve(ra, rb, same_cell=(a["cellId"] == b["cellId"]))
    raise ValueError(f"unknown claim kind {kind}")


def _fade(rec: dict) -> float:
    first, last = rec["points"][0], rec["points"][-1]
    return (first["soh"] - last["soh"]) / first["soh"] * 100



def _slot_baseline(results: list[dict]) -> dict:
    """A classifier that only reads the claimId suffix (c1..c4) and kind."""
    pred = []
    for r in results:
        cid = r["claimId"].rsplit("-", 1)[-1]
        mapping = {"c1": "consistent", "c2": "inconsistent", "c3": "comparable", "c4": "insufficient_evidence"}
        pred.append(mapping.get(cid, "insufficient_evidence"))
    ok = sum(1 for p, r in zip(pred, results) if p == r["expected"])
    return {"description": "reads claimId suffix only", "correct": ok, "rate": round(ok / len(results), 4) if results else 0}

def main() -> int:
    freeze = json.loads((BENCH / "freeze_v3.json").read_text(encoding="utf-8"))
    records = load_records()
    results = []
    correct = 0
    total = 0
    per_status: dict[str, dict[str, int]] = {}
    for bdir in sorted(CASES.iterdir()):
        if not bdir.is_dir():
            continue
        claims = json.loads((bdir / "input" / "claims.json").read_text(encoding="utf-8"))
        expected = {e["claimId"]: e["status"] for e in
                    json.loads((bdir / "labels" / "expected.json").read_text(encoding="utf-8"))}
        for claim in claims:
            out = evaluate_claim(claim, records)
            exp = expected[claim["claimId"]]
            ok = out.get("status") == exp
            total += 1
            correct += int(ok)
            per_status.setdefault(exp, {"n": 0, "correct": 0})
            per_status[exp]["n"] += 1
            per_status[exp]["correct"] += int(ok)
            tr = None
            if claim.get("kind", "fade") == "fade":
                tr = trace_v3.build(out, records[claim["trajectoryId"]], claim)
            results.append({"bundle": bdir.name, "claimId": claim["claimId"], "kind": claim.get("kind", "fade"),
                            "expected": exp, "got": out.get("status"), "match": ok,
                            "reason": out.get("reason") or out.get("reasons"), "trace": tr})

    dev_cells = {s["cell"] for s in freeze["split"] if s["part"] == "dev"}
    test_cells = {s["cell"] for s in freeze["split"] if s["part"] == "test"}
    overlap = dev_cells & test_cells
    ids = [r["claimId"] for r in results]
    dup = len(ids) != len(set(ids))

    cov = abstain_v3.coverage([{"status": r["got"], "reason": r["reason"]} for r in results])
    metrics = {
        "freezeId": freeze["freezeId"],
        "bundles": freeze["bundles"],
        "claims": total,
        "conformanceRate": round(correct / total, 4) if total else 0,
        "labelOrigin": "constructed (not independent)",
        "slotBaseline": _slot_baseline(results),
        "perStatus": per_status,
        "coverage": cov,
        "leakage": {"devCells": len(dev_cells), "testCells": len(test_cells),
                    "overlap": sorted(overlap), "duplicateClaimIds": dup},
        "labels": "author-adjudicated; no IAA",
    }
    RES.mkdir(parents=True, exist_ok=True)
    (RES / "conformance.json").write_text(json.dumps(metrics, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (RES / "claims.jsonl").write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in results) + "\n", encoding="utf-8")

    md = [f"# V4 benchmark — CONFORMANCE (nhãn tự dựng, không độc lập)", "",
          f"- Freeze: `{metrics['freezeId']}` — {metrics['bundles']} bundle / {metrics['claims']} claim",
          f"- Conformance với nhãn tự dựng: **{metrics['conformanceRate']:.4f}** — KHÔNG phải accuracy",
          f"- Slot-classifier baseline (chỉ đọc claimId): **{metrics['slotBaseline']['rate']:.4f}** → bằng engine nghĩa là benchmark không phân biệt năng lực",
          f"- Coverage: `{json.dumps(cov, ensure_ascii=False)}`",
          f"- Leakage: dev {len(dev_cells)} cell / test {len(test_cells)} cell, overlap = {sorted(overlap) or 'none'}, duplicate claim = {dup}", "",
          "| Expected | n | correct |", "|---|---:|---:|"]
    for k, v in sorted(per_status.items()):
        md.append(f"| {k} | {v['n']} | {v['correct']} |")
    (RES / "benchmark.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"claims={total} conformance={metrics['conformanceRate']} slotBaseline={metrics['slotBaseline']['rate']} overlap={sorted(overlap)} dup={dup}")
    print(json.dumps(per_status, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
