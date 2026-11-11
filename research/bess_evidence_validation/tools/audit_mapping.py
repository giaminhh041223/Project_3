"""Validate the local crosswalk against the profile vocabulary."""
from __future__ import annotations

from pathlib import Path
import csv
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from rdflib import Graph, URIRef


def main() -> None:
    graph = Graph()
    graph.parse(ROOT / "profile" / "bev.ttl", format="turtle")
    rows = []
    found = 0
    with (ROOT / "profile" / "mapping.csv").open("r", encoding="utf-8") as handle:
        for item in csv.DictReader(handle):
            target = item["target_term"].strip()
            node = URIRef("urn:bev:" + target.removeprefix("bev:"))
            exists = (node, None, None) in graph
            found += int(exists)
            rows.append(
                {
                    "source_term": item["source_term"],
                    "target_term": target,
                    "relation": item["relation"],
                    "target_in_profile": exists,
                    "version_note": item["version_note"],
                    "test": item["test"],
                }
            )
    payload = {
        "profile": "profile/bev.ttl",
        "mapping": "profile/mapping.csv",
        "rows": len(rows),
        "targets_in_profile": found,
        "coverage": round(found / len(rows), 4) if rows else 0.0,
        "rows_detail": rows,
        "limitations": [
            "Crosswalk maps source labels to local urn:bev terms; it does not import BTO/BattINFO/BDO closures.",
            "Coverage is local target existence, not semantic precision/recall.",
            "No independent domain reviewer verified the mapping.",
        ],
    }
    out = ROOT / "results" / "mapping_audit.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()
