"""CLI entry points for the BEV-BESS MVP."""
from __future__ import annotations

import argparse
from pathlib import Path
import json
import sys

from .benchmark import benchmark
from .engine import PROFILES, run_bundle
from .model import Bundle
from .rdf_export import export_bundle
from .report import render_markdown


def _write_json(path: Path, payload: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def cmd_validate(args: argparse.Namespace) -> int:
    bundle = Bundle.load(args.bundle)
    result = run_bundle(bundle, profile=args.profile)
    out = Path(args.out)
    _write_json(out / "assessments.json", result)
    _write_text(out / "report.md", render_markdown(bundle, result))
    if args.rdf:
        export_bundle(bundle, out / "bundle.ttl", result)
    print(f"{bundle.bundle_id}: {result['counts']} -> {out}")
    return 0


def cmd_benchmark(args: argparse.Namespace) -> int:
    result = benchmark(args.cases, split=args.split, profiles=args.profiles)
    out = Path(args.out)
    _write_json(out / "benchmark.json", result)
    lines = [
        f"# Benchmark — {args.split}",
        "",
        "| Profile | Micro P | Micro R | Micro F1 | Macro F1 | Missed finding rate | Wrong inconsistent share | Not-comparable acc. | Trace complete |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for profile, item in result["profiles"].items():
        micro = item["micro"]
        metric = item["constructMetrics"]
        lines.append(
            f"| {profile} | {micro['precision']:.4f} | {micro['recall']:.4f} | "
            f"{micro['f1']:.4f} | {item['macroF1']:.4f} | "
            f"{metric['missedFindingRate']:.4f} | {metric['incorrectInconsistencyShare']:.4f} | "
            f"{metric['notComparableAccuracy']:.4f} | {metric['traceCompleteness']:.4f} |"
        )
    _write_text(out / "benchmark.md", "\n".join(lines) + "\n")
    print(f"benchmark {args.split} -> {out}")
    return 0


def cmd_export_rdf(args: argparse.Namespace) -> int:
    bundle = Bundle.load(args.bundle)
    result = run_bundle(bundle, profile=args.profile)
    path = export_bundle(bundle, args.out, result)
    print(path)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="bev")
    sub = parser.add_subparsers(dest="command", required=True)

    validate = sub.add_parser("validate", help="validate one structured claim bundle")
    validate.add_argument("--bundle", required=True)
    validate.add_argument("--out", required=True)
    validate.add_argument("--profile", choices=sorted(PROFILES), default="B3")
    validate.add_argument("--rdf", action="store_true")
    validate.set_defaults(func=cmd_validate)

    bench = sub.add_parser("benchmark", help="evaluate a split against labels")
    bench.add_argument("--cases", required=True)
    bench.add_argument("--split", choices=["dev", "test"], default="test")
    bench.add_argument("--out", required=True)
    bench.add_argument("--profiles", nargs="+", choices=sorted(PROFILES), default=list(PROFILES))
    bench.set_defaults(func=cmd_benchmark)

    rdf = sub.add_parser("export-rdf", help="export a bundle and assessments to Turtle")
    rdf.add_argument("--bundle", required=True)
    rdf.add_argument("--out", required=True)
    rdf.add_argument("--profile", choices=sorted(PROFILES), default="B3")
    rdf.set_defaults(func=cmd_export_rdf)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except FileNotFoundError as exc:
        print(f"input error: {exc}", file=sys.stderr)
        return 2
    except Exception as exc:  # internal error is distinct from invalid input
        print(f"internal error: {exc}", file=sys.stderr)
        return 3
