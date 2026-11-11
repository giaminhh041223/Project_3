"""Verify pinned ontology snapshots: hash and RDF parse."""
from __future__ import annotations

from hashlib import sha256
from pathlib import Path
import json
import sys

from rdflib import Graph

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / "v2" / "tbox" / "upstream_manifest.json"


def main() -> int:
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    failures = []
    for item in data.values():
        path = ROOT / item["path"]
        if not path.exists():
            failures.append((item["path"], "missing"))
            continue
        digest = sha256(path.read_bytes()).hexdigest()
        if digest != item["sha256"]:
            failures.append((item["path"], "hash"))
            continue
        if path.stat().st_size != item.get("bytes"):
            failures.append((item["path"], "bytes"))
            continue
        try:
            graph = Graph().parse(path, format="turtle")
            if len(graph) != item.get("triples"):
                failures.append((item["path"], "triples"))
                continue
        except Exception as exc:
            failures.append((item["path"], f"parse:{exc}"))
            continue
        stack = item.get("stack")
        if stack == "bto_stack" and ("0.21.0" in str(path) or "0.39.0" in str(path)):
            failures.append((item["path"], "stack_guard:bto"))
        if stack == "battinfo_stack" and ("0.18.6" in str(path) or "0.31.1" in str(path)):
            failures.append((item["path"], "stack_guard:battinfo"))
    print(json.dumps({"files": len(data), "failures": failures}, ensure_ascii=False, indent=2))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
