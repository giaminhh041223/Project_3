"""One-page overview of the research direction as of 19 Nov 2026 (English), for the supervisor.

    python plan/paper/direction_figure.py      # writes plan/paper/direction_overview.png

Content: RESEARCH_DIRECTION_2026-11-19.md (objectives, verification, validation, necessary and
sufficient conditions, resources, timeline), which summarises PAPER_PLAN and PREREG_DRAFT.
AI-assisted; no human review.
"""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Circle, FancyBboxPatch, Polygon  # noqa: E402

OUT = Path(__file__).resolve().parent / "direction_overview.png"
BLUE, SKY, GREEN, YELLOW, ORANGE, RED, VIOLET = ("#1f5fbf", "#1f9bd6", "#1a9a4b", "#e0a400", "#f26b1d",
                                                 "#d7263d", "#6250d6")
TINT = {BLUE: "#e8effa", SKY: "#e5f4fb", GREEN: "#e6f5ec", YELLOW: "#fdf5dc", ORANGE: "#fdeee4",
        RED: "#fbe7ea", VIOLET: "#efedfb"}
NAVY, INK, INK2, MUTED = "#14306b", "#111111", "#4d4c48", "#8a8984"

plt.rcParams.update({"font.family": "Segoe UI", "text.color": INK})
W, H = 22.0, 14.2
fig = plt.figure(figsize=(W, H), dpi=150, facecolor="white")
R = fig.add_axes([0, 0, 1, 1])
R.set_xlim(0, W)
R.set_ylim(0, H)
R.axis("off")


def box(x, y, w, h, fc, ec="none", lw=1.3, r=0.12, z=1):
    R.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", facecolor=fc,
                               edgecolor=ec, linewidth=lw, zorder=z))


def t(x, y, s, size=12, color=INK, weight="normal", ha="left", va="center", z=6):
    R.text(x, y, s, fontsize=size, color=color, fontweight=weight, ha=ha, va=va, zorder=z)


def panel(x, y, w, h, col, title, items, size=11.3, gap=0.36, mark="dot"):
    box(x, y, w, h, TINT[col], r=0.12, z=1)
    box(x, y + h - 0.55, w, 0.55, col, r=0.12, z=2)
    t(x + 0.22, y + h - 0.28, title, size=14, weight="bold", color="white", z=3)
    yy = y + h - 0.9
    for s in items:
        lines = s.split("\n")
        if mark == "check":
            R.add_patch(Circle((x + 0.3, yy), 0.11, color=col, zorder=4))
            R.plot([x + 0.24, x + 0.29, x + 0.37], [yy, yy - 0.05, yy + 0.06], color="white", linewidth=1.8,
                   zorder=5)
        else:
            R.add_patch(Circle((x + 0.3, yy), 0.05, color=col, zorder=4))
        for k, ln in enumerate(lines):
            t(x + 0.52, yy - k * gap * 0.85, ln, size=size)
        yy -= gap * (1 + 0.85 * (len(lines) - 1)) + 0.06


# ---------------- header ----------------
t(0.35, 13.7, "Definition Sensitivity of Battery End-of-Life Across Life Stages and Operating Regimes",
  size=25, weight="bold", color=NAVY)
t(0.35, 13.18, "Multi-dataset, pre-registered study at cell level  |  Nov 2026 to Apr 2027  |  research direction "
  "as of 19 Nov 2026, for supervisor review  |  all items are plans unless marked (done)", size=14, color="#5a6f99")
box(0.3, 11.75, 21.4, 1.0, "#e8effa", r=0.12)
t(0.6, 12.25, "Goal", size=16, weight="bold", color=NAVY)
t(1.75, 12.25, "Show how much end-of-life (EOL) estimates and claim verdicts change across admissible definitions, "
  "whether this exceeds\nreplicate-cell noise, where it is largest (life stage, operating regime), and confirm it on a "
  "sealed held-out dataset.", size=13)

# ---------------- objectives ----------------
objs = [
    (BLUE, "O1  Quantify", "EOL shift per definition\naxis and dataset", "H1 · main"),
    (SKY, "O2  Beyond noise", "compare with spread of\nidentical replicate cells", "H2 · main, core novelty"),
    (GREEN, "O3  Where", "life stage (slope, knee)\nand regime (charge rate, DoD)", "H5, H6 · exploratory"),
    (ORANGE, "O4  Verdicts", "flip-tolerance curves:\ncertain vs possible flips", "descriptive"),
    (RED, "O5  Confirm & release", "sealed dataset; checklist,\nEOL labels, re-run package", "H4 · main"),
]
ow = (21.4 - 4 * 0.15) / 5
for i, (col, title, body, tag) in enumerate(objs):
    x = 0.3 + i * (ow + 0.15)
    box(x, 9.75, ow, 1.75, "white", ec=col, lw=2, r=0.12)
    box(x, 10.98, ow, 0.52, col, r=0.12, z=2)
    t(x + 0.2, 11.24, title, size=14, weight="bold", color="white", z=3)
    t(x + 0.2, 10.5, body, size=12)
    t(x + 0.2, 9.98, tag, size=11, color=col, weight="bold")

# ---------------- verification / validation ----------------
panel(0.3, 5.15, 10.6, 4.4, BLUE, "Verification: are we computing it right?", [
    "SHA-256 check before reading any raw data file",
    "Reader reproduces the dataset's own cycle life\n(43/43 and 39/39 cells, within 1 cycle)  (done)",
    "Synthetic trajectories with known EOL; check dN = dSoH / slope",
    "Negative controls must give large shifts\n(last-cycle reference, threshold 0.50)",
    "Knee found by 2+ methods; disagreement reported",
    "Clean re-run from a fresh environment; fixed seeds; freeze hashes",
])
panel(11.1, 5.15, 10.6, 4.4, GREEN, "Validation: are the conclusions true and general?", [
    "Hypotheses, thresholds and strata fixed before analysis (pre-registration)",
    "Battery expert signs the definition set",
    "Sealed confirmation dataset opened only after freeze:\nSamsung INR18650-25R, 28 cells (cannot test H5, H6)",
    "Consistency with prior work: Preger 2026, Dubarry 2026 (Joule),\nLecu 2026",
    "Journal peer review",
])

# ---------------- conditions / resources ----------------
panel(0.3, 1.55, 7.0, 3.4, RED, "Necessary conditions", [
    "Battery expert sign-off (15 Dec, latest 31 Jan)",
    "70% of levels with 2+ sources (now 64%)",
    "Re-download Severson batch 3; permission\nfor confirmation data",
    "Licences OK: Severson CC BY 4.0, ISU CC BY 4.0,\nOxford ODbL",
    "No equivalent study (checked 19 Nov)",
], size=11, gap=0.34)
panel(7.5, 1.55, 7.0, 3.4, YELLOW, "Sufficient conditions (gate: if pass / else)", [
    "G4, 31 Jan: H1 + H2 pass\n→ full paper / short communication",
    "G5, 28 Feb: H4 replicates\n→ general claim / 3-dataset case study",
    "G7, 15 Apr: draft + clean re-run\n→ submit / arXiv + Data in Brief",
], size=11, gap=0.34)
panel(14.7, 1.55, 7.0, 3.4, VIOLET, "Resources", [
    "People: student, battery expert, supervisor",
    "Time (estimate): core 106-192 h; with\nconfirmation 116-216 h; extension +15-25 h",
    "Data: Severson 131, ISU-ILCC 251,\nOxford 8 cells; confirmation 28 cells",
    "Laptop (no GPU); locked Python environment;\nnew EOL engine in Jan 2027",
], size=11, gap=0.34)

# ---------------- timeline ----------------
steps = [("Nov-Dec 2026", "Preparation", "G2, G3", GREEN), ("Jan 2027", "Engine + dev analysis", "G4", BLUE),
         ("Feb 2027", "Freeze + confirmation", "G5", VIOLET), ("Mar 2027", "Package + writing", "G6", ORANGE),
         ("Apr 2027", "Finalise + submit", "G7", RED)]
sw = 17.0 / 5
for i, (when, what, gate, col) in enumerate(steps):
    x = 0.3 + i * sw
    pts = [(x, 0.25), (x + sw - 0.12, 0.25), (x + sw + 0.18, 0.75), (x + sw - 0.12, 1.25), (x, 1.25)]
    if i:
        pts.append((x + 0.3, 0.75))
    R.add_patch(Polygon(pts, closed=True, color=col, zorder=2))
    t(x + (0.5 if i else 0.25), 0.95, when, size=12, weight="bold", color="white", z=3)
    t(x + (0.5 if i else 0.25), 0.55, f"{what}  ·  {gate}", size=11, color="white", z=3)
R.scatter([17.75], [0.75], marker="*", s=520, color=RED, zorder=4)
t(18.05, 0.98, "Journal submission", size=12, weight="bold", color=RED)
t(18.05, 0.55, "end of Apr 2027", size=11, color=RED)
t(21.7, 0.08, "Out of scope: SoC definitions · storage ageing at high SoC · SoH/RUL prediction · cell-to-pack inference.  "
  "AI-assisted; no human review.", size=9.5, color=MUTED, ha="right")

fig.savefig(OUT, facecolor="white")
print(OUT)
