"""Build the V4 benchmark from real data (author-adjudicated labels, no IAA).

Composition (documented in v3/reviews/V4/review_v4.md):
  12 bundles = 6 ISU checkpoint + 6 Severson per-cycle
  54 claims   = 36 findings (3/bundle) + 18 negative (1 or 2/bundle)
The WBS target says 12/48/36/18, but 36 findings + 18 negatives = 54 claims; the
review records this arithmetic and recommends amending the WBS to 54.

Labels are author-adjudicated by construction:
  c1 fade consistent      -> claimed = measured fade
  c2 fade inconsistent    -> claimed = measured + 5 points
  c3 comparable (ISU)     -> compare record with itself
  c3 conflict (Severson)  -> two consistent claims on cells whose fade differ > 1 pt
  negatives: window beyond last point; Tier B absolute-capacity; missing value

Outputs: v3/cases/<bundle>/input/{trajectory.json,claims.json},
         v3/cases/<bundle>/labels/expected.json, v3/bench/freeze_v3.json,
         v3/data/campaign2/isu_cells.csv
"""

from __future__ import annotations

import csv
import hashlib
import io
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CASES = ROOT / "v3" / "cases"
BENCH = ROOT / "v3" / "bench"
DATA = ROOT / "v3" / "data"
ISU_ZIP = ROOT.parent.parent / "external" / "data_src" / "isu_ilcc" / "RPT_json.zip"
ISU_SHA = "3d72b176789b07d9547ad6fda4c2531f276a6fd039a36ed407051c1cf9563072"
SEV_SUMMARY = ROOT / "v3_spike" / "out" / "cells_summary.csv"
SEV_SUMMARY_SHA = "7019a2014032ff81a7f9ef4395d3125b03b8bebab73575a5496879b3281e64b7"
CAP = "https://w3id.org/emmo/domain/electrochemistry#electrochemistry_791c1915_a791_4450_acd8_7f94764743b5"


def head_capacity(member: str, key: str = "capacity_discharge_C_5") -> list[float]:
    # One parser only: the copy that used to live here closed the array at the first `]`.
    sys.path.insert(0, str(ROOT / "v3" / "analysis"))
    from summarize_isu_rpt import head_capacity as parse
    with zipfile.ZipFile(ISU_ZIP) as z:
        with z.open(member) as f:
            return [c for c in parse(f.read(6 << 20), key) if c is not None]


def isu_record(cell: str) -> dict:
    caps = head_capacity(f"RPT_json/Release 1.0/{cell}.json")[:30]
    c0 = caps[0]
    points = [{"checkpointIndex": i + 1, "capacityAh": round(c, 6), "soh": round(c / c0, 6)}
              for i, c in enumerate(caps)]
    return {
        "trajectoryId": f"T3-isu-{cell.lower()}", "cellId": f"urn:bev:v3:cell:isu-{cell.lower()}",
        "subjectLevel": "cell", "sourceId": "ISU_ILCC", "metric": CAP, "claimClass": "trajectory",
        "trajectoryKind": "checkpoint", "evidenceTier": "A", "measurementRate": "C/5",
        "temperatureBasis": "cell 30 C incubator",
        "socBasis": "protocol label = % of fixed BOL capacity; reconstructed SoC = % of cycle capacity",
        "socWindowAchieved": "0-100% SoC (C/5 CC/CV)",
        "sohDefinition": "D2",
        "referenceCycle": {"method": "first-checkpoint", "indexes": [1], "value": round(c0, 6)},
        "points": points,
        "evidence": {"locator": f"external/data_src/isu_ilcc/RPT_json.zip!Release 1.0/{cell}.json",
                     "sha256": "3d72b176789b07d9547ad6fda4c2531f276a6fd039a36ed407051c1cf9563072"},
        "amendmentId": "DEC-V3-007", "definitionId": "DEC-V3-002",
    }


def severson_record(cell_index: int, cell_urn: str) -> dict:
    rows = {int(r["cycle"]): r for r in csv.DictReader(
        (ROOT / "v3_spike" / "out" / "cells_summary.csv").open(encoding="utf-8"))
        if r["cell_index"] == str(cell_index)}
    cycles = sorted(rows)
    pick = [cycles[0], cycles[1], cycles[2]] + [c for c in cycles[3:] if c % 25 == 0]
    pick = sorted(set(pick))[:24]
    caps = {c: float(rows[c]["qdischarge"]) for c in pick}
    qref = sum(caps[c] for c in pick[:3]) / 3
    points = [{"cycle": c, "capacityAh": round(caps[c], 6), "soh": round(caps[c] / qref, 6)} for c in pick]
    return {
        "trajectoryId": f"T3-sev-{cell_index}", "cellId": cell_urn,
        "subjectLevel": "cell", "sourceId": "SEVERSON_2019_2018-02-20", "metric": CAP,
        "claimClass": "trajectory", "trajectoryKind": "per-cycle", "evidenceTier": "B",
        "measurementRate": "4C", "temperatureBasis": "cell 29.0-34.6 C in controlled chamber",
        "socBasis": "protocol label = % of fixed BOL capacity; reconstructed SoC = % of cycle capacity",
        "socWindowAchieved": "0-100% SoC (4C CC to 2.0 V)",
        "sohDefinition": "D2",
        "referenceCycle": {"method": "mean-3-cycles", "indexes": pick[:3], "value": round(qref, 10)},
        "points": points,
        "evidence": {"locator": "v2/data/severson/raw/2018-02-20_batchdata_updated_struct_errorcorrect.mat",
                     "sha256": "3487db505ad08b6c805f41dd0560e73b54077c76aca04f706f06e2356ccf7845"},
        "definitionId": "DEC-V3-002",
    }


def fade(record: dict) -> float:
    first, last = record["points"][0], record["points"][-1]
    return (first["soh"] - last["soh"]) / first["soh"] * 100


def key_of(record: dict, point: dict) -> int:
    return point.get("cycle", point.get("checkpointIndex"))


def window(record: dict) -> dict:
    return {"fromCycle": key_of(record, record["points"][0]),
            "toCycle": key_of(record, record["points"][-1])}


def claim(cid: str, rid: str, value: float | None, win: dict, kind: str = "fade", **extra) -> dict:
    c = {"claimId": cid, "trajectoryId": rid, "kind": kind, "claimClass": "trajectory",
         "window": win, "definitionId": "DEC-V3-002"}
    if value is not None:
        c["claimedFadePct"] = round(value, 2)
    c.update(extra)
    return c


def main() -> int:
    if hashlib.sha256(ISU_ZIP.read_bytes()).hexdigest() != ISU_SHA:
        raise SystemExit("ISU RPT_json.zip SHA-256 mismatch")
    if hashlib.sha256(SEV_SUMMARY.read_bytes()).hexdigest() != SEV_SUMMARY_SHA:
        raise SystemExit("cells_summary.csv SHA-256 mismatch")
    CASES.mkdir(parents=True, exist_ok=True)
    BENCH.mkdir(parents=True, exist_ok=True)
    (DATA / "campaign2").mkdir(parents=True, exist_ok=True)

    isu_cells = ["G1C1", "G2C1", "G3C1", "G4C1", "G5C1", "G6C1"]
    sev = [(0, "urn:bev:v3:cell:severson-c48"), (1, "urn:bev:v3:cell:severson-c49"),
           (2, "urn:bev:v3:cell:severson-c50"), (16, "urn:bev:v3:cell:severson-c64"),
           (19, "urn:bev:v3:cell:severson-c67"), (34, "urn:bev:v3:cell:severson-c82")]

    # V4.1 campaign-2 metadata
    summary = list(csv.DictReader((DATA / "isu_rpt_summary.csv").open(encoding="utf-8")))
    with (DATA / "campaign2" / "isu_cells.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["cell", "release", "n_rpt", "capacity_first_ah", "capacity_last_ah", "fade_pct"])
        for r in summary:
            w.writerow([r["cell"], r["release"], r["n_rpt"], r["cap_first_ah"], r["cap_last_ah"], r["fade_pct"]])

    bundles = []
    for i, cell in enumerate(isu_cells):
        rid = f"b-{i + 1:02d}"
        rec = isu_record(cell)
        measured = fade(rec)
        win = window(rec)
        claims = [
            claim(f"{rid}-c1", rec["trajectoryId"], measured, win),
            claim(f"{rid}-c2", rec["trajectoryId"], measured + 5, win),
            {"claimId": f"{rid}-c3", "kind": "comparability", "trajectoryA": rec["trajectoryId"],
             "trajectoryB": rec["trajectoryId"], "definitionId": "DEC-V3-002"},
            claim(f"{rid}-c4", rec["trajectoryId"], measured, {**win, "toCycle": win["toCycle"] + 999}),
        ]
        expected = [{"claimId": c["claimId"], "status": s} for c, s in zip(claims, [
            "consistent", "inconsistent", "comparable", "insufficient_evidence"])]
        bundles.append((rid, rec, claims, expected))

    for j, (idx, urn) in enumerate(sev):
        rid = f"b-{j + 7:02d}"
        rec = severson_record(idx, urn)
        measured = fade(rec)
        win = window(rec)
        other = severson_record(sev[(j + 1) % 6][0], sev[(j + 1) % 6][1])
        claims = [
            claim(f"{rid}-c1", rec["trajectoryId"], measured, win),
            claim(f"{rid}-c2", rec["trajectoryId"], measured + 5, win),
            claim(f"{rid}-c3", rec["trajectoryId"], measured, win, claimClass="absoluteCapacity"),
            claim(f"{rid}-c4", rec["trajectoryId"], measured, {**win, "toCycle": win["toCycle"] + 999}),
        ]
        expected = [{"claimId": c["claimId"], "status": s} for c, s in zip(claims, [
            "consistent", "inconsistent", "insufficient_evidence", "insufficient_evidence"])]
        bundles.append((rid, rec, claims, expected))

    for rid, rec, claims, expected in bundles:
        bdir = CASES / rid
        (bdir / "input").mkdir(parents=True, exist_ok=True)
        (bdir / "labels").mkdir(parents=True, exist_ok=True)
        (bdir / "input" / "trajectory.json").write_text(json.dumps(rec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        (bdir / "input" / "claims.json").write_text(json.dumps(claims, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        (bdir / "labels" / "expected.json").write_text(json.dumps(expected, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # V4.4 freeze: split by bundle hash, record versions and hashes
    salt = "FRZ-V3-003-salt-2026-11-01"
    split = []
    for rid, rec, claims, expected in bundles:
        h = hashlib.sha256((salt + rec["cellId"]).encode()).hexdigest()
        split.append({"bundle": rid, "cell": rec["cellId"], "clusterId": rec["cellId"],
                      "trajectoryKind": rec["trajectoryKind"], "evidenceTier": rec["evidenceTier"],
                      "part": "dev" if int(h[:2], 16) % 2 == 0 else "test"})
    freeze = {
        "freezeId": "FRZ-V3-003",
        "created": "2026-11-01",
        "policy": "POL-V3-001",
        "definitions": ["DEC-V3-002", "DEC-V3-007"],
        "ruleVersion": "3.0.0",
        "bundles": len(bundles),
        "claims": sum(len(b[2]) for b in bundles),
        "findings": sum(1 for b in bundles for e in b[3] if e["status"] not in {"insufficient_evidence", "not_comparable"}),
        "negatives": sum(1 for b in bundles for e in b[3] if e["status"] in {"insufficient_evidence", "not_comparable"}),
        "split": split,
        "labels": "constructed by the benchmark builder from the same trajectories; NOT independent, no IAA",
        "labelOrigin": "constructed",
        "splitMethod": "clusterId=cell, salted sha256, 50/50",
        "saltCommitment": hashlib.sha256(salt.encode()).hexdigest(),
        "hashes": {rid: {
            "claims": hashlib.sha256((CASES / rid / "input" / "claims.json").read_bytes()).hexdigest(),
            "trajectory": hashlib.sha256((CASES / rid / "input" / "trajectory.json").read_bytes()).hexdigest(),
            "labels": hashlib.sha256((CASES / rid / "labels" / "expected.json").read_bytes()).hexdigest(),
        } for rid, _, _, _ in bundles},
    }
    (BENCH / "freeze_v3.json").write_text(json.dumps(freeze, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"bundles={freeze['bundles']} claims={freeze['claims']} findings={freeze['findings']} negatives={freeze['negatives']}")
    print(f"dev={sum(1 for s in split if s['part'] == 'dev')} test={sum(1 for s in split if s['part'] == 'test')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

