"""A8: build the submission zip from a checkout whose results were just regenerated.

Contents: every git-tracked file under research/bess_evidence_validation and
research/bto_reproduction, plus the regenerated v1 results/ folder and the report
.docx if it exists. Raw datasets are not included (see the data registers).
Writes MANIFEST.sha256 and PACKAGE_INFO.txt inside the zip; prints the zip SHA-256.

    python tools/build_submission.py <out.zip>
Run it in a fresh clone after run_all.py, tools/run_e1.py and report/build_docx.py
(procedure: report/FINAL_REPORT_DRAFT.md, Phu luc A).
"""
from __future__ import annotations

import hashlib
import subprocess
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path

BRANCH = Path(__file__).resolve().parents[1]
REPO = BRANCH.parents[1]
TRACKED_DIRS = ["research/bess_evidence_validation", "research/bto_reproduction"]
GENERATED = [BRANCH / "results", BRANCH / "report" / "FINAL_REPORT_DRAFT.docx"]


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(REPO), *args], check=True, capture_output=True, text=True).stdout


def files() -> list[Path]:
    out = {REPO / p for p in git("ls-files", "-z", *TRACKED_DIRS).split("\0") if p}
    for g in GENERATED:
        out |= {g} if g.is_file() else set(g.rglob("*")) if g.is_dir() else set()
    return sorted(p for p in out if p.is_file() and p.suffix != ".zip" and "__pycache__" not in p.parts)


def main(dest: Path) -> None:
    paths = files()
    manifest = []
    with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED) as z:
        for p in paths:
            data = p.read_bytes()
            rel = p.relative_to(REPO).as_posix()
            manifest.append(f"{hashlib.sha256(data).hexdigest()}  {rel}")
            z.writestr(rel, data)
        z.writestr("MANIFEST.sha256", "\n".join(manifest) + "\n")
        dirty = git("status", "--porcelain", *TRACKED_DIRS).strip()
        z.writestr("PACKAGE_INFO.txt", "\n".join([
            f"commit: {git('rev-parse', 'HEAD').strip()}{' (working tree not clean)' if dirty else ''}",
            f"built: {datetime.now(timezone.utc).isoformat(timespec='seconds')}",
            f"files: {len(paths)}",
            "Raw datasets are not included. Sources, URLs and SHA-256: research/bess_evidence_validation/"
            "v2/data/data_register.csv, v3/data/register_v3.csv, and the evidence of each case bundle.",
            "Reproduce: research/bess_evidence_validation/report/FINAL_REPORT_DRAFT.md, Phu luc A.",
        ]) + "\n")
    print(f"{dest}  files={len(paths)}  sha256={hashlib.sha256(dest.read_bytes()).hexdigest()}")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
