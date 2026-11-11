"""v3 trajectory model (V2.1 + DEC-V3-007): per-cycle and checkpoint trajectories.

Definitions (DEC-V3-002 + DEC-V3-007):
- per-cycle: Q_ref = mean of the first three valid cycles (method mean-3-cycles);
- checkpoint: Q_ref = capacity at the first valid checkpoint (method first-checkpoint).
SoH: D2 = Q/Q_ref (default), D1 = Q/1.1 Ah only for direct cycle-life comparison.

The model never repairs, interpolates, or invents a reference: invalid records raise
TrajectoryError with a machine-readable code.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import jsonschema

SCHEMA_PATH = Path(__file__).resolve().parents[1] / "schema" / "trajectory.v1.json"
D1_NOMINAL_AH = 1.1
KIND_METHOD = {"per-cycle": "mean-3-cycles", "checkpoint": "first-checkpoint"}


class TrajectoryError(Exception):
    def __init__(self, code: str, message: str):
        super().__init__(f"{code}: {message}")
        self.code = code
        self.message = message


def _schema() -> dict:
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))


def point_key(point: dict, kind: str) -> int:
    if kind == "per-cycle":
        if "cycle" not in point:
            raise TrajectoryError("POINT_KIND", "per-cycle point needs cycle")
        return point["cycle"]
    if "checkpointIndex" not in point:
        raise TrajectoryError("POINT_KIND", "checkpoint point needs checkpointIndex")
    return point["checkpointIndex"]


def validate_record(record: dict) -> dict:
    try:
        jsonschema.validate(record, _schema())
    except jsonschema.ValidationError as exc:
        raise TrajectoryError("SCHEMA", exc.message) from exc

    kind = record["trajectoryKind"]
    method = record["referenceCycle"]["method"]
    if KIND_METHOD[kind] != method:
        raise TrajectoryError("REFERENCE_METHOD", f"{kind} requires {KIND_METHOD[kind]}")
    if kind == "checkpoint" and record.get("amendmentId") != "DEC-V3-007":
        raise TrajectoryError("AMENDMENT_MISSING", "checkpoint trajectory must cite DEC-V3-007")

    points = record["points"]
    keys = [point_key(p, kind) for p in points]
    if keys != sorted(keys) or len(set(keys)) != len(keys):
        raise TrajectoryError("POINT_ORDER", "points must be strictly increasing")

    ref = record["referenceCycle"]
    expected = build_reference(points, kind)
    if ref["indexes"] != expected["indexes"]:
        raise TrajectoryError("REFERENCE_NOT_FIRST", f"reference indexes must be {expected['indexes']} (D3-2)")
    if not math.isclose(ref["value"], expected["value"], rel_tol=1e-6):
        raise TrajectoryError("REFERENCE_MISMATCH", "referenceCycle.value != mean of the required reference points")

    for p in points:
        expected = p["capacityAh"] / ref["value"]
        if not math.isclose(expected, p["soh"], rel_tol=1e-6):
            raise TrajectoryError("SOH_MISMATCH", f"soh inconsistent at {point_key(p, kind)}")

    knee = record.get("knee")
    if knee is not None:
        if knee.get("mechanism") is not None:
            raise TrajectoryError("KNEE_MECHANISM", "mechanism must not be assigned (D3-5)")
        if not knee.get("method"):
            raise TrajectoryError("KNEE_METHOD", "knee.method is required")
    return record


def build_reference(points: list[dict], kind: str = "per-cycle") -> dict:
    if kind == "per-cycle":
        ordered = sorted(points, key=lambda p: p["cycle"])
        chosen = ordered[:3]
        method = "mean-3-cycles"
    elif kind == "checkpoint":
        ordered = sorted(points, key=lambda p: p["checkpointIndex"])
        chosen = ordered[:1]
        method = "first-checkpoint"
    else:
        raise TrajectoryError("TRAJECTORY_KIND", f"unknown kind: {kind}")
    if not chosen:
        raise TrajectoryError("NO_POINTS", "trajectory has no points")
    return {
        "method": method,
        "indexes": [point_key(p, kind) for p in chosen],
        "value": sum(p["capacityAh"] for p in chosen) / len(chosen),
    }


def soh(capacity_ah: float, reference_ah: float | None = None, definition: str = "D2") -> float:
    if definition == "D1":
        return capacity_ah / D1_NOMINAL_AH
    if definition != "D2":
        raise TrajectoryError("SOH_DEFINITION", f"unknown definition: {definition}")
    if not reference_ah:
        raise TrajectoryError("REFERENCE_REQUIRED", "D2 requires a reference capacity")
    return capacity_ah / reference_ah


def validate_fade_claim(claim: dict) -> dict:
    """Fade/comparability claims are internal benchmark objects, not v2 claims."""
    if not str(claim.get("claimId", "")).strip():
        raise TrajectoryError("CLAIM_SCHEMA", "claimId missing")
    if "window" not in claim or "fromCycle" not in claim["window"] or "toCycle" not in claim["window"]:
        raise TrajectoryError("CLAIM_SCHEMA", "window.fromCycle/toCycle missing")
    if claim["window"]["fromCycle"] > claim["window"]["toCycle"]:
        raise TrajectoryError("WINDOW_ORDER", "fromCycle > toCycle")
    if claim.get("kind", "fade") == "fade" and "claimedFadePct" not in claim:
        raise TrajectoryError("CLAIM_SCHEMA", "claimedFadePct missing")
    return claim


def validate_claim(claim: dict, record: dict) -> dict:
    if claim["trajectoryId"] != record["trajectoryId"]:
        raise TrajectoryError("CLAIM_TRAJECTORY", "claim points to another trajectory")
    kind = record["trajectoryKind"]
    last = point_key(record["points"][-1], kind)
    if claim["window"]["toCycle"] > last:
        raise TrajectoryError("WINDOW_OUT_OF_RANGE", f"toCycle > last point {last}")
    if claim["window"]["fromCycle"] > claim["window"]["toCycle"]:
        raise TrajectoryError("WINDOW_ORDER", "fromCycle > toCycle")
    if "stageAtCycle" not in claim:
        raise TrajectoryError("CLAIM_SCHEMA", "stageAtCycle missing")
    target = claim["stageAtCycle"]["cycle"]
    point = next((p for p in record["points"]
                  if p.get("cycle") == target or p.get("checkpointIndex") == target), None)
    if point is None:
        raise TrajectoryError("STAGE_CYCLE", "stage cycle is not a trajectory point")
    from .stage import classify_stage
    if classify_stage(point["soh"]) != claim["stageAtCycle"]["stage"]:
        raise TrajectoryError("STAGE_MISMATCH", "claimed stage differs from frozen SoH rule")
    return claim
