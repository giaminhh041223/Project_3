"""Competency-question correctness (ECQ1-ECQ6) and runtime, on top of the frozen A3 benchmark.

Each question runs one SPARQL query from protocol/cq/ on the RDF export of a bundle plus its B3
result, and is compared with the hand-written rows in cases/cq_questions.json (exact set match).

    python tools/run_cq.py --freeze     # write bench/cq_freeze.json (hashes); do this before the first run
    python tools/run_cq.py              # refuses to run if questions or queries changed; writes results/CQ/
    python tools/run_cq.py --smoke      # run the queries on two MVP bundles (no question uses them), to debug syntax
"""
from __future__ import annotations

import hashlib
import json
import platform
import statistics
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]

from rdflib import Graph, Literal  # noqa: E402

from bev.engine import run_bundle  # noqa: E402
from bev.model import Bundle  # noqa: E402
from bev.rdf_export import export_bundle  # noqa: E402
from bev.rules import RULE_VERSION  # noqa: E402
from run_e1 import check_freeze  # noqa: E402

QUESTIONS = ROOT / "cases" / "cq_questions.json"
FREEZE = ROOT / "bench" / "cq_freeze.json"
OUT = ROOT / "results" / "CQ"
REPEATS = 20
SMOKE = [("test/T-003", "t3-a", "t3-b"), ("test/T-004", "t4-a", "t4-b")]


def hashes() -> dict[str, str]:
    files = [QUESTIONS, *sorted((ROOT / "protocol" / "cq").glob("*.rq"))]
    return {p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in files}


def cell(value) -> str:
    """Comparable text: numbers by value, evidence IRIs by ID, unbound as ''."""
    if value is None:
        return ""
    text = str(value).removeprefix("urn:bev:evidence:")
    try:
        return repr(float(text))
    except ValueError:
        return text


def graph_for(case: str) -> Graph:
    bundle = Bundle.load(ROOT / "cases" / case / "input")
    with tempfile.TemporaryDirectory() as tmp:  # through Turtle, so the answer comes from the stored graph
        return Graph().parse(export_bundle(bundle, Path(tmp) / "g.ttl", run_bundle(bundle, "B3")), format="turtle")


def ask(graph: Graph, cq: str, params: dict) -> set[tuple[str, ...]]:
    query = (ROOT / "protocol" / "cq" / f"{cq}.rq").read_text(encoding="utf-8")
    rows = graph.query(query, initBindings={k: Literal(v) for k, v in params.items()})
    return {tuple(cell(v) for v in row) for row in rows}


def runtime(cases: list[Path]) -> dict:
    check, full = [], []
    for d in cases:
        times = []
        for _ in range(REPEATS):
            t = time.perf_counter()
            run_bundle(Bundle.load(d / "input"), "B3")
            times.append((time.perf_counter() - t) * 1000)
        check.append(statistics.median(times))
        t = time.perf_counter()
        graph_for(d.relative_to(ROOT / "cases").as_posix())
        full.append((time.perf_counter() - t) * 1000)
    return {"bundles": len(cases), "repeats": REPEATS, "python": platform.python_version(), "machine": platform.machine(),
            "loadAndCheck_ms": {"median": statistics.median(check), "max": max(check)},
            "withRdfExportAndParse_ms": {"median": statistics.median(full), "max": max(full)}}


def main() -> None:
    if "--smoke" in sys.argv:
        for case, left, right in SMOKE:
            g = graph_for(case)
            for cq in ("ECQ1", "ECQ2", "ECQ3", "ECQ4", "ECQ5", "ECQ6"):
                params = {"ECQ1": {"claimId": left}, "ECQ2": {"claimId": left}, "ECQ4": {}, "ECQ6": {}}.get(cq, {"leftId": left, "rightId": right})
                print(case, cq, sorted(ask(g, cq, params)))
        return
    if "--freeze" in sys.argv:
        if FREEZE.exists():
            raise SystemExit(f"{FREEZE} exists; questions are already frozen")
        FREEZE.write_text(json.dumps({"frozenBeforeFirstRun": True, "files": hashes()}, indent=2) + "\n", encoding="utf-8", newline="\n")
        print(FREEZE)
        return
    check_freeze()
    if json.loads(FREEZE.read_text(encoding="utf-8"))["files"] != hashes():
        raise SystemExit("CQ questions or queries differ from bench/cq_freeze.json, refusing to run")
    questions, graphs, rows = json.loads(QUESTIONS.read_text(encoding="utf-8"))["questions"], {}, []
    for q in questions:
        g = graphs.setdefault(q["case"], None) or graph_for(q["case"])
        graphs[q["case"]] = g
        want = {tuple(cell(None if v == "" else v) for v in row) for row in q["expected"]}
        got = ask(g, q["cq"], q["params"])
        rows.append({"id": q["id"], "cq": q["cq"], "case": q["case"], "correct": got == want,
                     "missingRows": sorted(want - got), "extraRows": sorted(got - want)})
    perf = runtime([d for s in ("dev", "test") for d in sorted((ROOT / "cases" / s).iterdir()) if d.name.startswith(("R-", "MD-", "MT-"))])
    by_cq = {cq: [r["correct"] for r in rows if r["cq"] == cq] for cq in sorted({r["cq"] for r in rows})}
    md = [f"# Độ đúng CQ và thời gian chạy (rules {RULE_VERSION})", "", "| CQ | Đúng | Tổng |", "|---|---:|---:|",
          *[f"| {cq} | {sum(v)} | {len(v)} |" for cq, v in by_cq.items()],
          f"| Tổng | {sum(r['correct'] for r in rows)} | {len(rows)} |", "", "Câu sai:", "",
          *[f"- {r['id']} ({r['cq']}, {r['case']}): thiếu {r['missingRows']}; thừa {r['extraRows']}" for r in rows if not r["correct"]],
          "", f"Thời gian: `{json.dumps(perf, ensure_ascii=False)}`", ""]
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "cq_results.json").write_text(json.dumps({"ruleVersion": RULE_VERSION, "questions": rows, "runtime": perf}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (OUT / "CQ_RESULTS.md").write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
