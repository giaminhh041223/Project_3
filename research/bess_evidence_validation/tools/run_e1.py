"""E1 on the frozen A3 benchmark (master plan A4).

Checks every file against bench/freeze_2026-11-12_a3.json first and refuses to run
on drift. Scores strict (ruleId, focus, status) matches like bev.benchmark, but per
case set and per stratum, with bundle-bootstrap CIs. A bundle the loader rejects
counts all its expected findings as missed.

    python tools/run_e1.py          # writes results/E1/a3_e1.json and A3_E1_RESULTS.md
"""
from __future__ import annotations

import hashlib
import json
import platform
import random
import subprocess
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from bev.benchmark import _focus_key  # noqa: E402
from bev.engine import run_bundle  # noqa: E402
from bev.model import Bundle  # noqa: E402
from bev.rules import INC, INS, NC, PASS, RULE_VERSION  # noqa: E402
from bev.structural_baseline import run_structural_six  # noqa: E402

FREEZE = ROOT / "bench" / "freeze_2026-11-12_a3_r3.json"
OUT = ROOT / "results" / "E1"
PROFILES = ["B0", "B0P", "B1", "B2", "B3", "B3_NO_R04", "B3_NO_R05", "B3_NO_R06"]
SETS = {"a3_test": ("test", ("R-", "MT-")), "a3_dev": ("dev", ("R-", "MD-")), "mvp_test": ("test", ("T-",))}
BOOT, SEED = 2000, 20261112


def check_freeze() -> dict:
    freeze = json.loads(FREEZE.read_text(encoding="utf-8"))
    drift = [p for p, h in freeze["files"].items()
             if not (ROOT / p).exists() or hashlib.sha256((ROOT / p).read_bytes()).hexdigest() != h]
    if drift:
        raise SystemExit(f"freeze drift in {len(drift)} files, refusing to run: {drift[:5]}")
    return freeze


def load_cases(split: str, prefixes: tuple[str, ...]) -> list[dict]:
    cases = []
    for d in sorted((ROOT / "cases" / split).iterdir()):
        if not (d.is_dir() and d.name.startswith(prefixes)):
            continue
        meta = json.loads((d / "meta.json").read_text(encoding="utf-8"))
        labels = json.loads((d / "labels" / "expected_assessments.json").read_text(encoding="utf-8"))
        try:
            bundle, error = Bundle.load(d / "input"), None
        except Exception as exc:  # loader rejection is a result, not a crash
            bundle, error = None, f"{type(exc).__name__}: {exc}"
        cases.append({"id": d.name, "meta": meta, "bundle": bundle, "loadError": error,
                      "expected": {(i["ruleId"], _focus_key(i["focus"])): i["status"] for i in labels}})
    return cases


def score_case(case: dict, profile: str) -> dict:
    expected = case["expected"]
    actual = {}
    if case["bundle"] is not None:
        for a in run_bundle(case["bundle"], profile)["assessments"]:
            actual[(a["ruleId"], _focus_key(a.get("focus", {})))] = a["status"]
    tp, fp, fn, errors = 0, 0, 0, []
    per_rule = defaultdict(lambda: [0, 0, 0])
    for key, status in expected.items():
        got = actual.get(key, PASS)
        if got == status:
            tp += 1
            per_rule[key[0]][0] += 1
        else:
            fn += 1
            per_rule[key[0]][2] += 1
            if got != PASS:
                fp += 1
                per_rule[key[0]][1] += 1
            errors.append({"kind": "FN" if got == PASS else "WRONG_STATUS", "rule": key[0], "focus": key[1],
                           "expected": status, "actual": got})
    for key, status in actual.items():
        if status != PASS and key not in expected:
            fp += 1
            per_rule[key[0]][1] += 1
            errors.append({"kind": "FP", "rule": key[0], "focus": key[1], "expected": PASS, "actual": status})
    # construct metrics
    nc_as_inc = sum(1 for (rule, focus), s in expected.items()
                    if rule == "R05" and s == NC and INC in (actual.get(("R05", focus)), actual.get(("R06", focus))))
    false_consistent_ins = sum(1 for k, s in expected.items() if s == INS and actual.get(k, PASS) == PASS)
    return {"tp": tp, "fp": fp, "fn": fn, "perRule": dict(per_rule), "errors": errors,
            "ncAsInconsistent": nc_as_inc, "expectedNC": sum(1 for s in expected.values() if s == NC),
            "consistentWhenInsufficient": false_consistent_ins,
            "expectedINS": sum(1 for s in expected.values() if s == INS)}


def prf(tp: int, fp: int, fn: int) -> dict:
    p = tp / (tp + fp) if tp + fp else None
    r = tp / (tp + fn) if tp + fn else None
    f = 2 * p * r / (p + r) if p and r else (0.0 if p is not None and r is not None else None)
    return {"tp": tp, "fp": fp, "fn": fn, "precision": p, "recall": r, "f1": f}


def micro(rows: list[dict]) -> dict:
    return prf(sum(r["tp"] for r in rows), sum(r["fp"] for r in rows), sum(r["fn"] for r in rows))


def bootstrap_f1(rows: list[dict]) -> list[float | None]:
    rng = random.Random(SEED)
    vals = []
    for _ in range(BOOT):
        f = micro([rows[rng.randrange(len(rows))] for _ in rows])["f1"]
        if f is not None:
            vals.append(f)
    if not vals:
        return [None, None]
    vals.sort()
    return [vals[int(0.025 * len(vals))], vals[int(0.975 * len(vals)) - 1]]


def structural_claim_level(cases: list[dict]) -> dict:
    """B0' six structural checks vs B3, claim level (any R01-R04 finding on the claim)."""
    out = {}
    for name in ("B0P_structural_six", "B3"):
        tp = fp = fn = 0
        for c in cases:
            exp = {k[1] for k in c["expected"] if k[0] in {"R01", "R02", "R03", "R04"} and k[1].startswith("claim:")}
            act = set()
            if c["bundle"] is not None:
                found = run_structural_six(c["bundle"]) if name.startswith("B0P") else [
                    a for a in run_bundle(c["bundle"], "B3")["assessments"] if a["ruleId"] in {"R01", "R02", "R03", "R04"}]
                act = {_focus_key(a["focus"]) for a in found if a["status"] != PASS and a.get("focus", {}).get("claimId")}
            tp, fp, fn = tp + len(exp & act), fp + len(act - exp), fn + len(exp - act)
        out[name] = prf(tp, fp, fn)
    return out


def fmt(x):
    return "—" if x is None else f"{x:.3f}"


def main() -> None:
    freeze = check_freeze()
    result = {"freezeId": freeze["freezeId"], "sets": {}}
    md = ["# E1 trên bộ A3 đã freeze", "",
          f"Freeze `{freeze['freezeId']}`, engine rules {RULE_VERSION}. Strict match (ruleId, focus, status). CI = bootstrap {BOOT} lần theo bundle, seed {SEED}.",
          "Nhãn một người gán (AI, không mù); xem giới hạn trong report/ERROR_ANALYSIS.md.", ""]
    for set_name, (split, prefixes) in SETS.items():
        cases = load_cases(split, prefixes)
        set_out = {"bundles": len(cases), "loadErrors": {c["id"]: c["loadError"] for c in cases if c["loadError"]},
                   "expectedFindings": sum(len(c["expected"]) for c in cases), "profiles": {}}
        md += [f"## {set_name} — {len(cases)} bundle, {set_out['expectedFindings']} finding kỳ vọng", "",
               "| Profile | TP | FP | FN | P | R | F1 | CI95 F1 | NC→INC | consistent khi kỳ vọng INS |",
               "|---|---:|---:|---:|---:|---:|---:|---|---:|---:|"]
        for profile in PROFILES:
            rows = [dict(score_case(c, profile), id=c["id"], stratum=c["meta"].get("stratum", "mvp")) for c in cases]
            m = micro(rows)
            ci = bootstrap_f1(rows)
            strata = defaultdict(list)
            rules = defaultdict(lambda: [0, 0, 0])
            for r in rows:
                strata[r["stratum"]].append(r)
                for rule, (a, b, c3) in r["perRule"].items():
                    rules[rule][0] += a
                    rules[rule][1] += b
                    rules[rule][2] += c3
            prof = {"micro": m, "f1CI95": ci,
                    "ncAsInconsistent": sum(r["ncAsInconsistent"] for r in rows),
                    "expectedNC": sum(r["expectedNC"] for r in rows),
                    "consistentWhenInsufficient": sum(r["consistentWhenInsufficient"] for r in rows),
                    "expectedINS": sum(r["expectedINS"] for r in rows),
                    "byStratum": {k: micro(v) for k, v in sorted(strata.items())},
                    "byRule": {k: prf(*v) for k, v in sorted(rules.items())},
                    "errors": {r["id"]: r["errors"] for r in rows if r["errors"]}}
            set_out["profiles"][profile] = prof
            md.append(f"| {profile} | {m['tp']} | {m['fp']} | {m['fn']} | {fmt(m['precision'])} | {fmt(m['recall'])} | "
                      f"{fmt(m['f1'])} | [{fmt(ci[0])}, {fmt(ci[1])}] | {prof['ncAsInconsistent']}/{prof['expectedNC']} | "
                      f"{prof['consistentWhenInsufficient']}/{prof['expectedINS']} |")
        b3 = set_out["profiles"]["B3"]
        md += ["", "B3 theo họ lỗi:", "", "| Stratum | TP | FP | FN | P | R | F1 |", "|---|---:|---:|---:|---:|---:|---:|"]
        md += [f"| {k} | {v['tp']} | {v['fp']} | {v['fn']} | {fmt(v['precision'])} | {fmt(v['recall'])} | {fmt(v['f1'])} |"
               for k, v in b3["byStratum"].items()]
        md += ["", "B3 theo rule:", "", "| Rule | TP | FP | FN | P | R | F1 |", "|---|---:|---:|---:|---:|---:|---:|"]
        md += [f"| {k} | {v['tp']} | {v['fp']} | {v['fn']} | {fmt(v['precision'])} | {fmt(v['recall'])} | {fmt(v['f1'])} |"
               for k, v in b3["byRule"].items()]
        set_out["structuralClaimLevel"] = structural_claim_level(cases)
        md += ["", "Claim-level (có finding R01–R04 trên claim hay không): B0′ sáu kiểm tra cấu trúc so với B3:", ""]
        md += [f"- {k}: P {fmt(v['precision'])}, R {fmt(v['recall'])}, F1 {fmt(v['f1'])} (TP {v['tp']}, FP {v['fp']}, FN {v['fn']})"
               for k, v in set_out["structuralClaimLevel"].items()]
        if set_out["loadErrors"]:
            md += ["", f"Bundle bị loader từ chối (mọi finding kỳ vọng tính là bỏ sót): {set_out['loadErrors']}"]
        md.append("")
        result["sets"][set_name] = set_out
    try:
        commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    except OSError:
        commit = None
    result["runManifest"] = {"utc": datetime.now(timezone.utc).isoformat(timespec="seconds"), "gitCommit": commit,
                             "python": platform.python_version(), "ruleVersion": RULE_VERSION, "freezeVerified": True,
                             "command": "python tools/run_e1.py"}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"a3_e1_rules-{RULE_VERSION}.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (OUT / f"A3_E1_RESULTS_rules-{RULE_VERSION}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(OUT / f"A3_E1_RESULTS_rules-{RULE_VERSION}.md")


if __name__ == "__main__":
    main()
