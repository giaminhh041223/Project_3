"""Policy loader + parsers for the v3 rule engine (V3).

Tolerances are declared once in `policy_v3.json` before any rule runs; rules read
them from here and never hard-code a threshold. Unknown rate/temperature strings
must abstain (`not_comparable` / `insufficient_evidence`) rather than be guessed.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

POLICY_PATH = Path(__file__).resolve().parent / "policy_v3.json"
_NUM = r"[-+]?\d+(?:[.,]\d+)?"


def load_policy() -> dict:
    pol = json.loads(POLICY_PATH.read_text(encoding="utf-8"))
    for section in ("comparability", "fade", "conflict"):
        if section not in pol:
            raise ValueError(f"policy missing section {section}")
    return pol


def parse_crate(text: str) -> float | None:
    """'4C' -> 4.0, 'C/5' -> 0.2, '0.5C' -> 0.5; unknown -> None."""
    if not text:
        return None
    t = text.strip().lower().replace(" ", "")
    m = re.fullmatch(r"(c)/(\d+(?:[.,]\d+)?)", t)
    if m:
        return 1.0 / float(m.group(2).replace(",", "."))
    m = re.fullmatch(r"(\d+(?:[.,]\d+)?)c", t)
    if m:
        return float(m.group(1).replace(",", "."))
    return None


def parse_temperature(text: str) -> float | None:
    """Mean of temperatures like 'cell 29.0-34.6 C', '30 C chamber', '40 °C'."""
    if not text:
        return None
    values = [float(v.replace(",", ".")) for v in re.findall(_NUM, text)]
    return sum(values) / len(values) if values else None


def rate_comparable(a: str, b: str, tolerance: float) -> tuple[bool, str]:
    ra, rb = parse_crate(a), parse_crate(b)
    if ra is None or rb is None:
        return False, "RATE_UNKNOWN"
    if ra == 0 and rb == 0:
        return True, "RATE_EQUAL"
    diff = abs(ra - rb) / max(ra, rb)
    return (diff <= tolerance), ("RATE_EQUAL" if diff == 0 else "RATE_MISMATCH")


def temperature_comparable(a: str, b: str, tolerance_c: float) -> tuple[bool, str]:
    ta, tb = parse_temperature(a), parse_temperature(b)
    if ta is None or tb is None:
        return False, "TEMP_UNKNOWN"
    return abs(ta - tb) <= tolerance_c, ("TEMP_EQUAL" if ta == tb else "TEMP_MISMATCH")
