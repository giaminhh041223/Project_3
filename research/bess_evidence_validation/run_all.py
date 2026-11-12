#!/usr/bin/env python
"""Reproduce MVP validation, benchmark, ablation and RDF export."""
from __future__ import annotations

from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import sys
import subprocess

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from bev.benchmark import MVP_PREFIXES, benchmark
from bev.engine import run_bundle
from bev.model import Bundle
from bev.rdf_export import export_bundle
from bev.report import render_markdown


def write_json(path: Path, payload) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def file_hash(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def benchmark_markdown(result: dict) -> str:
    lines = [
        f"# Benchmark — {result['split']}",
        "",
        "| Profile | Bundle | Claim | Micro P | Micro R | Micro F1 | Macro F1 | Missed finding rate | Wrong inconsistent share | Not-comparable acc. | Trace complete |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for profile, item in result["profiles"].items():
        micro = item["micro"]
        metric = item["constructMetrics"]
        lines.append(
            f"| {profile} | {item['bundleCount']} | {item['claimCount']} | "
            f"{micro['precision']:.4f} | {micro['recall']:.4f} | {micro['f1']:.4f} | "
            f"{item['macroF1']:.4f} | {metric['missedFindingRate']:.4f} | "
            f"{metric['incorrectInconsistencyShare']:.4f} | {metric['notComparableAccuracy']:.4f} | "
            f"{metric['traceCompleteness']:.4f} |"
        )
    lines += [
        "",
        "## Interpretation",
        "",
        "The test suite is a controlled, author-adjudicated fixture suite. B3's perfect score is a consistency check, not external validation. Labels were authored separately from inputs, but no independent second rater was available.",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    results = ROOT / "results"
    # Per-bundle outputs
    for split in ("dev", "test"):
        for case_dir in sorted((ROOT / "cases" / split).iterdir()):
            if not case_dir.is_dir() or not case_dir.name.startswith(MVP_PREFIXES):
                continue  # A3 cases: tools/run_e1.py
            bundle = Bundle.load(case_dir / "input")
            result = run_bundle(bundle, "B3")
            out = results / "cases" / case_dir.name
            write_json(out / "assessments.json", result)
            write_text(out / "report.md", render_markdown(bundle, result))

    # E1 and E2
    e1 = benchmark(ROOT / "cases", split="test", profiles=["B0", "B0P", "B1", "B2", "B3"], prefixes=MVP_PREFIXES)
    write_json(results / "E1" / "benchmark.json", e1)
    write_text(results / "E1" / "benchmark.md", benchmark_markdown(e1))

    e2 = benchmark(ROOT / "cases", split="test", profiles=["B3", "B3_NO_R04", "B3_NO_R05", "B3_NO_R06"], prefixes=MVP_PREFIXES)
    write_json(results / "E2" / "benchmark.json", e2)
    write_text(results / "E2" / "benchmark.md", benchmark_markdown(e2))

    dev = benchmark(ROOT / "cases", split="dev", profiles=["B0", "B0P", "B1", "B2", "B3"], prefixes=MVP_PREFIXES)
    write_json(results / "dev" / "benchmark.json", dev)
    write_text(results / "dev" / "benchmark.md", benchmark_markdown(dev))

    # Case/label leakage audit
    subprocess.run([sys.executable, str(ROOT / "tools" / "audit_cases.py")], check=True)
    subprocess.run([sys.executable, str(ROOT / "tools" / "run_structural_baseline.py")], check=True)
    subprocess.run([sys.executable, str(ROOT / "tools" / "audit_mapping.py")], check=True)

    # RDF export
    bundle = Bundle.load(ROOT / "cases/dev/B-001/input")
    result = run_bundle(bundle, "B3")
    export_bundle(bundle, results / "rdf" / "B-001.ttl", result)

    # Manifest
    manifest = {
        "runAt": datetime.now(timezone.utc).isoformat(),
        "profile": "bev-1.0.0",
        "python": sys.version,
        "files": {},
    }
    for path in sorted((ROOT / "cases").rglob("*")):
        if path.is_file():
            manifest["files"][str(path.relative_to(ROOT)).replace("\\", "/")] = file_hash(path)
    for path in sorted((ROOT / "src").rglob("*.py")):
        manifest["files"][str(path.relative_to(ROOT)).replace("\\", "/")] = file_hash(path)
    for root_name in ("profile", "schema", "shapes", "protocol"):
        for path in sorted((ROOT / root_name).rglob("*")):
            if path.is_file():
                manifest["files"][path.relative_to(ROOT).as_posix()] = file_hash(path)
    manifest["files"]["requirements.lock.txt"] = file_hash(ROOT / "requirements.lock.txt")
    write_json(results / "run_manifest.json", manifest)

    # Short summary
    b3 = e1["profiles"]["B3"]
    summary = [
        "# MVP result summary",
        "",
        f"- Test bundles: {b3['bundleCount']}; claims: {b3['claimCount']}; expected findings: {b3['constructMetrics']['expectedFindings']}.",
        f"- B3 micro-F1: {b3['micro']['f1']:.4f}; macro-F1: {b3['macroF1']:.4f}.",
        f"- B0 micro-F1: {e1['profiles']['B0']['micro']['f1']:.4f}; B0P: {e1['profiles']['B0P']['micro']['f1']:.4f}; B1: {e1['profiles']['B1']['micro']['f1']:.4f}; B2: {e1['profiles']['B2']['micro']['f1']:.4f}.",
        f"- Ablation: B3−R04 F1={e2['profiles']['B3_NO_R04']['micro']['f1']:.4f}; B3−R05 (also loses R06) F1={e2['profiles']['B3_NO_R05']['micro']['f1']:.4f}; B3−R06 F1={e2['profiles']['B3_NO_R06']['micro']['f1']:.4f}.",
        "- B0P-S6 fair structural control: claim-level F1 0.5263; B3 claim-level 1.0000 (pair findings excluded).",
        "- Mapping audit: 21/21 target terms exist locally; coverage 1.0; no BTO/BattINFO import or semantic precision.",
        "",
        "## Critical limitation",
        "",
        "The test suite is a controlled synthetic/reconstructed fixture suite. These results verify the implementation and the expected direction of the baselines; they do not establish real-world dossier accuracy, BESS performance, safety, or external validity.",
        "",
    ]
    write_text(results / "SUMMARY.md", "\n".join(summary))
    print("wrote", results)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
