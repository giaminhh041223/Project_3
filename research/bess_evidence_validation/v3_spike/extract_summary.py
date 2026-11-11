"""Extract per-cycle scalar summary for all 47 cells of the Severson 2018-02-20 batch.

Reads the v7.3 MAT through h5py object references; only the summary group is touched
(~47 x 500-2300 scalars), not the per-cycle voltage/current curves.

Outputs:
  out/cells_summary.csv   long format, one row per (cell, cycle)
  out/meta.json           provenance, anchors, field semantics, caveats

Known anchors for cell index 0 (v2/data/severson/README.md): cycle_life=477,
QDischarge[0]=1.1000807 Ah, Tavg[0]=31.711 C, 496 summary rows, channel 48.
"""

from __future__ import annotations

import csv
import hashlib
import json
import platform
import sys
from datetime import datetime, timezone
from pathlib import Path

import h5py
import numpy as np

HERE = Path(__file__).resolve().parent
MAT = HERE.parent / "v2" / "data" / "severson" / "raw" / "2018-02-20_batchdata_updated_struct_errorcorrect.mat"
OUT = HERE / "out"
EXPECTED_SHA = "3487db505ad08b6c805f41dd0560e73b54077c76aca04f706f06e2356ccf7845"
ANCHOR = {"cycle_life": 477.0, "q1": 1.1000807, "tavg1": 31.71111685, "n_cycles": 496, "channel": 48}
FIELDS = ["QDischarge", "QCharge", "IR", "Tavg", "Tmin", "Tmax", "chargetime", "cycle"]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def decode_char(dataset) -> str:
    raw = np.asarray(dataset).tobytes()
    try:
        text = raw.decode("utf-16-le").replace("\x00", "").strip()
    except UnicodeDecodeError:
        return ""
    return text if all(32 <= ord(c) < 127 for c in text) else ""


def packed_uint(dataset, position: int = 4) -> int | None:
    # channel_id / barcode arrive as MATLAB-packed uint32; useful value sits at index 4
    arr = np.asarray(dataset).ravel()
    return int(arr[position]) if arr.size > position else None


def main() -> int:
    if not MAT.exists():
        print(f"missing {MAT}")
        return 1
    digest = sha256(MAT)
    if digest != EXPECTED_SHA:
        print(f"sha256 mismatch: {digest}")
        return 1
    OUT.mkdir(parents=True, exist_ok=True)

    rows = 0
    meta_cells = []
    with h5py.File(MAT, "r") as handle:
        batch = handle["batch"]
        n_cells = batch["summary"].shape[0]
        with (OUT / "cells_summary.csv").open("w", encoding="utf-8", newline="") as csv_handle:
            writer = csv.writer(csv_handle, quoting=csv.QUOTE_MINIMAL)
            writer.writerow(
                ["cell_index", "channel", "cell_seq", "policy", "cycle_life", "cycle", "qdischarge", "qcharge", "ir_ohm", "tavg_c", "tmin_c", "tmax_c", "chargetime_min"]
            )
            for index in range(n_cells):
                summary = handle[batch["summary"][index, 0]]
                data = {field: np.asarray(summary[field]).ravel().astype(float) for field in FIELDS}
                lengths = {len(values) for values in data.values()}
                if len(lengths) != 1:
                    print(f"cell {index}: ragged summary {sorted(lengths)}")
                    return 1
                cycle_life = float(np.asarray(handle[batch["cycle_life"][index, 0]]).ravel()[0])
                channel = packed_uint(handle[batch["channel_id"][index, 0]])
                cell_seq = packed_uint(handle[batch["barcode"][index, 0]])
                policy = decode_char(handle[batch["policy_readable"][index, 0]])
                for position in range(len(data["cycle"])):
                    writer.writerow(
                        [
                            index,
                            channel,
                            cell_seq,
                            policy,
                            cycle_life,
                            int(data["cycle"][position]),
                            f"{data['QDischarge'][position]:.7f}",
                            f"{data['QCharge'][position]:.7f}",
                            f"{data['IR'][position]:.8f}",
                            f"{data['Tavg'][position]:.5f}",
                            f"{data['Tmin'][position]:.5f}",
                            f"{data['Tmax'][position]:.5f}",
                            f"{data['chargetime'][position]:.5f}",
                        ]
                    )
                rows += len(data["cycle"])
                meta_cells.append(
                    {
                        "cell_index": index,
                        "channel": channel,
                        "cell_seq": cell_seq,
                        "policy": policy,
                        "cycle_life": cycle_life,
                        "summary_rows": int(len(data["cycle"])),
                        "qdischarge_first": float(data["QDischarge"][0]),
                        "qdischarge_last": float(data["QDischarge"][-1]),
                    }
                )

    first = meta_cells[0]
    first_row = next(csv.DictReader((OUT / "cells_summary.csv").open(encoding="utf-8")))
    checks = {
        "cycle_life": first["cycle_life"] == ANCHOR["cycle_life"],
        "q1": abs(first["qdischarge_first"] - ANCHOR["q1"]) < 1e-9,
        "n_cycles": first["summary_rows"] == ANCHOR["n_cycles"],
        "channel": first["channel"] == ANCHOR["channel"],
        "tavg1": abs(float(first_row["tavg_c"]) - round(ANCHOR["tavg1"], 5)) < 1e-4,
    }
    if not all(checks.values()):
        print(f"anchor mismatch: {checks}")
        return 1

    meta = {
        "spike": "v3.0 aging/SoH exploratory spike",
        "not": "not a benchmark, not validation, not a v3 claim set",
        "source": {
            "path": str(MAT.relative_to(HERE.parent)),
            "sha256": digest,
            "bytes": MAT.stat().st_size,
            "licence": "CC BY 4.0 (Severson et al. 2019, data.matr.io project page)",
        },
        "extraction": {
            "tool": "h5py object-reference read of batch/summary only; per-cycle curves not read",
            "python": platform.python_version(),
            "h5py": h5py.__version__,
            "numpy": np.__version__,
            "extracted_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "rows": rows,
            "cells": len(meta_cells),
            "fields": FIELDS,
        },
        "anchors": {"expected": ANCHOR, "checks": checks},
        "caveats": [
            "channel_id and barcode are MATLAB-packed uint32; only the numeric component at position 4 is reported, not a decoded string.",
            "summary values are per-cycle scalars; they cannot support dQ/dV or impedance-spectrum analysis.",
            "SoH computed downstream from QDischarge is a reference-cycle ratio, not a BMS SoH.",
        ],
        "cells": meta_cells,
    }
    (OUT / "meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({"cells": len(meta_cells), "rows": rows, "anchors": checks}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
