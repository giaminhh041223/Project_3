"""v3 stage model (V2.2): BOL/MOL/EOL from frozen SoH, knee flag without mechanism.

D3-4 (DEC-V3-002): stage is %SoH, never absolute cycle: BOL > 0.90, MOL 0.80–0.90,
EOL < 0.80; boundaries 0.90 and 0.80 belong to MOL.  `cycle_life`, charge time or
outcome must never be an input (RK-V3-02).
"""

from __future__ import annotations

import statistics

BOL_ABOVE = 0.90
EOL_BELOW = 0.80
FORBIDDEN_INPUTS = {"cycleLife", "cycle_life", "cycleLifeDataset", "chargetime", "outcome"}


class StageError(Exception):
    def __init__(self, code: str, message: str):
        super().__init__(f"{code}: {message}")
        self.code = code
        self.message = message


def classify_stage(soh: float) -> str:
    if soh > BOL_ABOVE:
        return "BOL"
    if soh >= EOL_BELOW:
        return "MOL"
    return "EOL"


def stage_at(points: list[dict], cycle: int, kind: str = "per-cycle") -> dict:
    key = "cycle" if kind == "per-cycle" else "checkpointIndex"
    point = next((p for p in points if p.get(key) == cycle), None)
    if point is None:
        raise StageError("CYCLE_NOT_IN_TRAJECTORY", f"cycle {cycle} not measured")
    return {"cycle": cycle, "soh": point["soh"], "stage": classify_stage(point["soh"])}


def guard_inputs(fields: dict) -> None:
    banned = FORBIDDEN_INPUTS & set(fields)
    if banned:
        raise StageError("STAGE_INPUT_FORBIDDEN", f"stage must not use {sorted(banned)}")


def _slope(points: list[dict]) -> float:
    xs = [p["cycle"] for p in points]
    ys = [p["soh"] for p in points]
    mx, my = statistics.fmean(xs), statistics.fmean(ys)
    denom = sum((x - mx) ** 2 for x in xs)
    if denom == 0:
        raise StageError("KNEE_DATA", "degenerate cycle range")
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / denom


def knee_flag(points: list[dict], early_cycles: int = 100, late_cycles: int = 100,
              ratio_threshold: float = 3.0) -> dict:
    """Declared-parameter knee detector; returns only observed/method/params.

    No mechanism is returned: D3-5 forbids LLI/LAM/SEI labels without type-specific
    evidence (half-cell, dQ/dV, EIS, post-mortem).
    """
    ordered = sorted(points, key=lambda p: p["cycle"])
    if len(ordered) < 6:
        raise StageError("KNEE_DATA", "need at least 6 points")
    early = ordered[:early_cycles]
    late = ordered[-late_cycles:]
    s_early, s_late = abs(_slope(early)), abs(_slope(late))
    ratio = s_late / max(s_early, 1e-6)
    return {
        "observed": ratio > ratio_threshold,
        "method": "slope-ratio",
        "params": {
            "earlyPoints": len(early), "latePoints": len(late),
            "ratioThreshold": ratio_threshold,
            "earlySlope": round(s_early, 8), "lateSlope": round(s_late, 8),
            "ratio": round(ratio, 3),
        },
        "mechanism": None,
    }
