"""Second-rater support for A3d (protocol/benchmark_protocol.md §3.1, §3.5).

    python tools/rater2.py packet <out_dir>       # blind packet (P01..P15) + <out_dir>_KEY.json kept by owner
    python tools/rater2.py agree <rater2_dir>     # agreement vs rater-1 labels on the fixed item set
    python tools/rater2.py selftest

Packet = input/ of the 15 cases in cases/rater2_sample.json without meta.json and
manifest notes, the four spec documents, the rubric, and an empty label file per case.
No engine output and no rater-1 labels go into the packet.

Item set (fixed before rating): every claim x R01-R04, and every pair inside a
comparison group x R05-R06; four classes (unlisted = consistent).
"""
from __future__ import annotations

import itertools
import json
import shutil
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SAMPLE = ROOT / "cases" / "rater2_sample.json"
SPEC = ["protocol/benchmark_protocol.md", "protocol/rule_register.csv",
        "protocol/evidence_matrix.md", "protocol/comparability_policy.md"]
PASS = "consistent_with_checked_rules"


def case_dir(case_id: str) -> Path:
    return next(p for p in (ROOT / "cases").glob(f"*/{case_id}") if p.is_dir())


def packet(out: Path) -> None:
    if out.exists():
        raise SystemExit(f"{out} exists; choose a new directory")
    for rel in SPEC:
        (out / "spec").mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / rel, out / "spec" / Path(rel).name)
    key = {}
    for n, cid in enumerate(json.loads(SAMPLE.read_text(encoding="utf-8"))["cases"], 1):
        key[f"P{n:02d}"] = cid  # neutral names: case IDs reveal real vs mutant
        dst = out / "cases" / f"P{n:02d}"
        shutil.copytree(case_dir(cid) / "input", dst / "input")
        manifest = json.loads((dst / "input" / "manifest.json").read_text(encoding="utf-8"))
        manifest.pop("notes", None)
        (dst / "input" / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        (dst / "labels.json").write_text("[]\n", encoding="utf-8")
    (out / "HUONG_DAN.md").write_text(
        "# Hướng dẫn người chấm 2\n\n"
        "1. Đọc `spec/benchmark_protocol.md` mục 3 (rubric) và ba file đặc tả còn lại.\n"
        "2. Với mỗi thư mục trong `cases/`, chỉ đọc `input/`; ghi vào `labels.json` các mục khác `consistent`, "
        "định dạng như ví dụ trong rubric mục 3.2.\n"
        "3. Mục chưa chắc: vẫn chọn một nhãn, ghi lý do vào `notes.md` cạnh `labels.json`.\n"
        "4. Không xem code, kết quả chạy hay nhãn của người khác. Không bàn với người chấm 1 trước khi nộp.\n",
        encoding="utf-8")
    keyfile = out.parent / f"{out.name}_KEY.json"
    keyfile.write_text(json.dumps(key, indent=2) + "\n", encoding="utf-8")
    print(f"packet: {out}  (keep {keyfile.name} away from rater 2)")


def items(input_dir: Path) -> list[tuple[str, str]]:
    claims = [c["claimId"] for c in json.loads((input_dir / "claims.json").read_text(encoding="utf-8"))]
    out = [(r, f"claim:{c}") for c in dict.fromkeys(claims) for r in ("R01", "R02", "R03", "R04")]
    for g in json.loads((input_dir / "comparison_groups.json").read_text(encoding="utf-8")):
        for a, b in itertools.combinations(g["claimIds"], 2):
            out += [(r, "pair:" + "|".join(sorted((a, b)))) for r in ("R05", "R06")]
    return out


def label_map(labels: list[dict]) -> dict:
    def key(f):
        return f"claim:{f['claimId']}" if f.get("claimId") else "pair:" + "|".join(sorted((f["leftClaim"], f["rightClaim"])))
    return {(i["ruleId"], key(i["focus"])): i["status"] for i in labels}


def agreement(pairs: list[tuple[str, str]]) -> dict:
    n = len(pairs)
    po = sum(a == b for a, b in pairs) / n
    ca, cb = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    pe = sum(ca[k] * cb[k] for k in ca) / (n * n)
    kappa = (po - pe) / (1 - pe) if pe < 1 else None
    pos = [(a, b) for a, b in pairs if PASS not in (a, b) or a != b]
    positive = sum(a == b for a, b in pos) / len(pos) if pos else None
    return {"items": n, "observed": po, "kappa": kappa, "positiveItems": len(pos), "positiveAgreement": positive}


def agree(rater2_dir: Path) -> dict:
    pairs = []
    key = json.loads((rater2_dir.parent / f"{rater2_dir.name}_KEY.json").read_text(encoding="utf-8"))
    for pid, cid in key.items():
        d = case_dir(cid)
        r1 = label_map(json.loads((d / "labels" / "expected_assessments.json").read_text(encoding="utf-8")))
        r2 = label_map(json.loads((rater2_dir / "cases" / pid / "labels.json").read_text(encoding="utf-8")))
        pairs += [(r1.get(k, PASS), r2.get(k, PASS)) for k in items(d / "input")]
    return agreement(pairs)


def selftest() -> None:
    same = [("a", "a"), ("b", "b"), (PASS, PASS), (PASS, PASS)]
    assert agreement(same)["kappa"] == 1.0 and agreement(same)["positiveAgreement"] == 1.0
    mixed = [("a", PASS), ("a", "a"), (PASS, PASS), (PASS, PASS)]
    r = agreement(mixed)
    assert r["observed"] == 0.75 and r["positiveItems"] == 2 and r["positiveAgreement"] == 0.5
    assert abs(r["kappa"] - 0.5) < 1e-9  # po .75, pe .5
    n = sum(len(items(case_dir(c) / "input")) for c in json.loads(SAMPLE.read_text(encoding="utf-8"))["cases"])
    print(f"selftest ok; fixed item set for the 15-case sample = {n} items")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "selftest"
    if cmd == "packet":
        packet(Path(sys.argv[2]))
    elif cmd == "agree":
        print(json.dumps(agree(Path(sys.argv[2])), indent=2))
    else:
        selftest()
