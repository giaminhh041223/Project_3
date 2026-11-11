"""Run the v3 SHACL shapes against the V1.4 fixtures (V1.4 acceptance).

Expected:
  valid_trajectory.ttl          -> conforms
  invalid_missing_reference.ttl -> violates (missing referenceCycle)
  invalid_tierB_absolute.ttl    -> violates (Tier B for an absolute-capacity claim)
  invalid_stage_from_cyclelife.ttl -> violates (stage derived from cycle_life)
  invalid_soc_estimate.ttl      -> violates (RQ3.2 closed)

Usage: python v3/shapes/verify_shapes_v3.py
"""

from __future__ import annotations

from pathlib import Path

from pyshacl import validate
from rdflib import Graph

ROOT = Path(__file__).resolve().parents[2]
SHAPES = ROOT / "v3" / "shapes" / "v3.ttl"
PROFILE = ROOT / "v3" / "tbox" / "profile_v3.ttl"
FIXTURES = ROOT / "v3" / "shapes" / "fixtures"

EXPECTED = {
    "valid_trajectory.ttl": True,
    "invalid_missing_reference.ttl": False,
    "invalid_tierB_absolute.ttl": False,
    "invalid_stage_from_cyclelife.ttl": False,
    "invalid_soc_estimate.ttl": False,
    "invalid_tier_mismatch.ttl": False,
    "invalid_sohvalue_on_claim.ttl": False,
    "invalid_stage_no_reference.ttl": False,
}


def main() -> int:
    shapes = Graph()
    shapes.parse(SHAPES)
    shapes.parse(PROFILE)  # so sh:class targets resolve to declared profile classes
    failures = []
    for name, expected in EXPECTED.items():
        data = Graph()
        data.parse(FIXTURES / name)
        conforms, _, report = validate(data, shacl_graph=shapes, inference="none", abort_on_first=False)
        ok = bool(conforms) == expected
        print(f"{name}: conforms={bool(conforms)} expected={expected} -> {'OK' if ok else 'FAIL'}")
        if not ok:
            failures.append(name)
            print(report[:600])
    print(f"Failures: {len(failures)}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
