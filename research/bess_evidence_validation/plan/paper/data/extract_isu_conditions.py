"""B1c: ISU-ILCC group -> cycling condition table, from README_V2.0.pdf Appendix A1 (pp. 10-11).

AI-assisted; no human review. Checks the PDF SHA-256 first, parses the text layer
(PyMuPDF), and cross-checks the group set against the cell IDs in v3/data/isu_rpt_summary.csv.

    python plan/paper/data/extract_isu_conditions.py      # writes isu_group_conditions.csv next to this file

Needs PyMuPDF, which is NOT in requirements.v3.lock.txt: run it with a Python that has
`fitz` (the 13/11 run used the system Python). Only needed to regenerate the CSV.
"""
from __future__ import annotations

import csv
import hashlib
import os
import re
from pathlib import Path

import fitz  # PyMuPDF

HERE = Path(__file__).resolve().parent
BRANCH = HERE.parents[2]  # research/bess_evidence_validation
PDF = Path(os.environ.get("BEV_DATA_ROOT", BRANCH.parents[1])) / "external/data_src/isu_ilcc/README_V2.0.pdf"
PDF_SHA = "46fb983297a4590c9fa3274172fbfe60a23e19242ecae21f2fee9fa424c85a57"
ROW = re.compile(r"(?<![\d.])(\d{1,2})\s+(\d\.\d{3})\s+(\d\.\d{3})\s+(\d{1,3}\.\d{2})%")


def main() -> None:
    if hashlib.sha256(PDF.read_bytes()).hexdigest() != PDF_SHA:
        raise SystemExit(f"SHA-256 mismatch for {PDF}")
    doc = fitz.open(PDF)
    rows = {}
    for page in (9, 10):  # 0-based: pp. 10-11
        for g, ch, dis, dod in ROW.findall(doc[page].get_text()):
            assert int(g) not in rows, f"group {g} twice"
            rows[int(g)] = (ch, dis, dod, page + 1)
    with (BRANCH / "v3/data/isu_rpt_summary.csv").open(encoding="utf-8-sig") as f:
        cell_groups = {int(re.match(r"G(\d+)C", r["cell"]).group(1)) for r in csv.DictReader(f)}
    missing_in_table = sorted(cell_groups - rows.keys())
    without_cells = sorted(rows.keys() - cell_groups)
    out = HERE / "isu_group_conditions.csv"
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["group", "charge_c_rate", "discharge_c_rate", "mean_dod_pct", "source_locator", "source_sha256"])
        for g in sorted(rows):
            ch, dis, dod, page = rows[g]
            w.writerow([g, ch, dis, dod, f"README_V2.0.pdf Appendix A1, p.{page}", PDF_SHA])
    print(f"{len(rows)} groups -> {out.name}; groups with cells but no table row: {missing_in_table}; "
          f"table rows without cells: {without_cells}")


if __name__ == "__main__":
    main()
