"""End-to-end figure of the paper-track research plan (English), status 19 Nov 2026.

    python plan/paper/end_to_end_figure.py      # writes plan/paper/end_to_end_plan.png

Content comes from PAPER_PLAN_2026-11-11.md (design, experiments, gates, journals),
PREREG_DRAFT.md (hypotheses, data roles, definition set, metrics, freeze rules),
reports/R1 sections 7-8 (prior work), admissible_sources.csv counts and the
STATUS.md entries of 11-15 Nov 2026. AI-assisted; no human review.
"""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Polygon  # noqa: E402

OUT = Path(__file__).resolve().parent / "end_to_end_plan.png"

BLUE, ORANGE, AQUA, YELLOW, MAGENTA, GREEN, VIOLET, RED = (
    "#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300", "#6250d6", "#e34948")
INK, INK2, MUTED, PAGE = "#0b0b0b", "#52514e", "#8a8984", "#fbfaf7"
TINT = {BLUE: "#eaf1fb", ORANGE: "#fdeee7", AQUA: "#e6f6f0", VIOLET: "#efedfb", YELLOW: "#fdf4e0",
        RED: "#fbeaea", GREEN: "#e6f3e6", MAGENTA: "#fcedf3"}
DONE, DOING, TODO = GREEN, YELLOW, MUTED

plt.rcParams.update({"font.family": "Segoe UI", "font.size": 10.5, "text.color": INK})

W, H = 24.0, 16.0
fig = plt.figure(figsize=(W, H), dpi=140, facecolor=PAGE)
root = fig.add_axes([0, 0, 1, 1])
root.set_xlim(0, W)
root.set_ylim(0, H)
root.axis("off")


def rbox(x, y, w, h, edge, fill="white", lw=1.5, r=0.14, z=1):
    root.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}",
                                  facecolor=fill, edgecolor=edge, linewidth=lw, zorder=z))


def txt(x, y, s, size=10.5, color=INK, weight="normal", ha="left", va="center", z=5, **kw):
    root.text(x, y, s, fontsize=size, color=color, fontweight=weight, ha=ha, va=va, zorder=z, **kw)


def bullets(x, y, items, size=10, gap=0.3, dot=INK2, color=INK):
    for i, s in enumerate(items):
        if s.startswith("  "):
            txt(x + 0.17, y - i * gap, s.strip(), size=size, color=color)
        else:
            root.add_patch(plt.Circle((x + 0.04, y - i * gap), 0.04, color=dot, zorder=5))
            txt(x + 0.17, y - i * gap, s, size=size, color=color)


def chip(x, y, label, color):
    w = 0.12 * len(label) + 0.3
    rbox(x, y - 0.14, w, 0.28, color, fill=color, lw=0, r=0.12, z=4)
    txt(x + w / 2, y, label, size=8.6, color="white", weight="bold", ha="center")
    return w


def arrow(x0, y0, x1, y1, color=INK2, lw=1.6, style="-|>"):
    root.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle=style, mutation_scale=14, color=color,
                                   linewidth=lw, zorder=3))


def gate(x, y, name, color, size=0.32):
    root.add_patch(Polygon([(x, y + size), (x + size, y), (x, y - size), (x - size, y)], closed=True,
                           facecolor=color, edgecolor="white", linewidth=1.5, zorder=6))
    txt(x, y, name, size=8.6, color="white", weight="bold", ha="center", z=7)


# ------------------------------------------------------------------ title band
root.add_patch(plt.Rectangle((0, H - 1.35), W, 1.35, color=BLUE, zorder=0))
txt(0.4, H - 0.5, "Definition sensitivity of lithium-ion battery end-of-life: end-to-end research plan", size=23,
    color="white", weight="bold")
txt(0.4, H - 1.0, "Multi-dataset empirical study  |  cell level only  |  target: Journal of Energy Storage or "
    "Batteries & Supercaps, submission April 2027  |  status 19 Nov 2026: preparation phase, main analysis not run",
    size=12.5, color="white")

# ------------------------------------------------------------------ objectives + hypotheses
oy, oh = H - 4.15, 2.6
rbox(0.3, oy, 12.0, oh, BLUE)
rbox(0.3, oy + oh - 0.45, 12.0, 0.45, BLUE, fill=TINT[BLUE], lw=0)
txt(0.5, oy + oh - 0.23, "Research question and objectives", size=13.5, color=BLUE, weight="bold")
txt(0.5, oy + oh - 0.72, "When the definition of \"end of life\" changes, how far does the cycle-life estimate move, and does a "
    "claim verdict flip?", size=10.8, weight="bold")
objs = [
    ("O1", "Quantify the EOL shift caused by each admissible definition choice, per axis and per dataset."),
    ("O2", "Compare that shift with the natural spread between replicate cells tested under the same condition."),
    ("O3", "Show when a claim verdict flips as tolerance varies, separating certain flips from possible ones."),
    ("O4", "Confirm on a held-out dataset after freezing the plan; release a reporting checklist and label tables."),
]
for i, (k, s) in enumerate(objs):
    yy = oy + oh - 1.15 - i * 0.37
    rbox(0.5, yy - 0.14, 0.48, 0.28, BLUE, fill=BLUE, lw=0, r=0.08, z=4)
    txt(0.74, yy, k, size=9.5, color="white", weight="bold", ha="center")
    txt(1.12, yy, s, size=10.3)

rbox(12.5, oy, 11.2, oh, VIOLET)
rbox(12.5, oy + oh - 0.45, 11.2, 0.45, VIOLET, fill=TINT[VIOLET], lw=0)
txt(12.7, oy + oh - 0.23, "Pre-registered hypotheses (draft, frozen before the main analysis)", size=13.5,
    color=VIOLET, weight="bold")
hyps = [
    ("H1", "Definition width matters: excluding the EOL threshold axis, the 90th percentile of the relative EOL",
     "width (max - min) / median is at least 5% in at least 2 of the 3 development datasets."),
    ("H2", "Beyond noise: for at least one non-threshold axis, the shift divided by the replicate-cell spread has",
     "a median above 1 with the 95% CI lower bound above 1, in at least 2 datasets."),
    ("H3", "EOL threshold: descriptive only (EOL-versus-threshold curves, censoring changes, Kendall rank tau);",
     "not claimed as a finding because the effect is expected."),
    ("H4", "Confirmation: per-axis widths on the held-out dataset fall inside the prediction region registered",
     "from the development data."),
]
for i, (k, a, b) in enumerate(hyps):
    yy = oy + oh - 0.8 - i * 0.44
    rbox(12.7, yy - 0.3, 0.48, 0.28, VIOLET, fill=VIOLET, lw=0, r=0.08, z=4)
    txt(12.94, yy - 0.16, k, size=9.5, color="white", weight="bold", ha="center")
    txt(13.32, yy - 0.06, a, size=9.6)
    txt(13.32, yy - 0.27, b, size=9.6, color=INK2)

# ------------------------------------------------------------------ pipeline stages
sy, sh = 4.15, 7.35
stages = [
    ("1  Inputs", AQUA, 0.3, 3.55),
    ("2  Data foundation", BLUE, 4.05, 3.55),
    ("3  Definition set", ORANGE, 7.8, 4.0),
    ("4  Analysis on development data", VIOLET, 12.0, 4.25),
    ("5  Freeze and confirm", MAGENTA, 16.45, 3.45),
    ("6  Outputs", GREEN, 20.1, 3.6),
]
for name, col, x, w in stages:
    rbox(x, sy, w, sh, col)
    rbox(x, sy + sh - 0.5, w, 0.5, col, fill=col, lw=0)
    txt(x + 0.2, sy + sh - 0.25, name, size=12.5, color="white", weight="bold")
for (_, _, x, w), (_, _, nx, _) in zip(stages, stages[1:]):
    arrow(x + w + 0.02, sy + sh / 2, nx - 0.02, sy + sh / 2, lw=2.2)

top = sy + sh - 0.85

# 1 inputs
x = 0.5
txt(x, top, "Development datasets", size=11, weight="bold", color=AQUA)
bullets(x, top - 0.35, ["Severson 2019: A123 LFP 1.1 Ah,", "  131 cells read from raw files;",
                        "  batch 3 file incomplete", "ISU-ILCC: 251 NMC cells,", "  63 test conditions, 30 C",
                        "Oxford: 8 Kokam cells, 40 C"], size=9.6, gap=0.27, dot=AQUA)
txt(x, top - 2.15, "Confirmation dataset (sealed)", size=11, weight="bold", color=AQUA)
bullets(x, top - 2.5, ["Samsung INR18650-25R, 28 cells,", "  CC BY 4.0; downloaded and", "  opened only after freeze"],
        size=9.6, gap=0.27, dot=AQUA)
txt(x, top - 3.5, "Literature", size=11, weight="bold", color=AQUA)
bullets(x, top - 3.85, ["59 source rows for 28 levels", "Prior work read in full:", "  Preger 2026 (one axis,",
                        "  12 datasets); Lecu 2026", "  (one cell model, A123)"], size=9.6, gap=0.27, dot=AQUA)
chip(x, sy + 0.35, "partly done", DOING)

# 2 data foundation
x = 4.25
txt(x, top, "Experiment E0", size=11, weight="bold", color=BLUE)
bullets(x, top - 0.35, ["Readers check SHA-256 before", "  reading any raw file", "ISU group-to-condition table",
                        "  (63 groups, all 251 cells)", "Cell exclusion rules written", "  before analysis",
                        "Bootstrap clusters: Severson", "  (batch, policy); ISU 63 groups;", "  Oxford descriptive only",
                        "No pooling across datasets;", "  cycles not compared across", "  datasets"],
        size=9.6, gap=0.27, dot=BLUE)
txt(x, top - 3.75, "Already in place", size=10.5, weight="bold", color=BLUE)
bullets(x, top - 4.1, ["ISU parser fixed (11 Nov)", "Severson raw reader (14 Nov)", "ISU table (13 Nov)"],
        size=9.6, gap=0.27, dot=DONE)
chip(x, sy + 0.35, "mostly done", DONE)

# 3 definition set
x = 8.0
txt(x, top, "Experiment E1: admissible levels", size=11, weight="bold", color=ORANGE)
axes_groups = [
    (ORANGE, "Definition axes", ["SoH denominator: nominal or measured", "reference cycle rule",
                                 "EOL threshold (only if a claim", "  states none)", "capacity or energy"]),
    (VIOLET, "Measurement condition (reported apart)", ["RPT rate C/5 vs C/2", "temperature"]),
    (AQUA, "Estimation axes", ["crossing interpolation, smoothing", "checkpoint resolution",
                               "cells stopping at the threshold"]),
]
yy = top - 0.4
for col, name, items in axes_groups:
    n = len(items)
    rbox(x, yy - 0.3 - n * 0.25, 3.6, 0.42 + n * 0.25, col, fill=TINT[col], lw=1, r=0.08, z=2)
    txt(x + 0.12, yy - 0.08, name, size=9.8, weight="bold", color=col)
    for k, s in enumerate(items):
        txt(x + (0.3 if s.startswith("  ") else 0.15), yy - 0.34 - k * 0.25, s.strip(), size=9.3)
    yy -= 0.62 + n * 0.25
bullets(x, yy - 0.05, ["A level is admissible only with 2 or more", "  independent sources",
                       "Core set (expert accepted) and extended set", "Negative controls: last-cycle reference,",
                       "  threshold 0.50"], size=9.4, gap=0.26, dot=ORANGE)
cw = chip(x, sy + 0.35, "in progress", DOING)
txt(x + cw + 0.15, sy + 0.35, "18/28 sourced (64%), target 70%", size=9.2, weight="bold", color=ORANGE)

# 4 analysis
x = 12.2
txt(x, top, "New parameterised EOL engine", size=11, weight="bold", color=VIOLET)
txt(x, top - 0.3, "written from scratch in January 2027", size=9.5, color=INK2)
blocks = [
    ("E2  EOL interval per dataset x axis", ["relative width w, one axis at a time and all", "combinations",
                                             "cluster bootstrap, B = 2000, fixed seed",
                                             "effect sizes, no p-values"]),
    ("E3  Against replicate-cell noise", ["ratio r = EOL shift / replicate spread",
                                          "flip-tolerance curves: tolerance 0 to 20%,", "claim/EOL grid 0.5 to 1.5",
                                          "censor changes; Kendall tau;", "check dN = dSoH / slope"]),
    ("E5  Optional interval gate", ["leave-one-definition-out gate versus a", "random gate with the same coverage"]),
]
yy = top - 0.65
for name, items in blocks:
    n = len(items)
    rbox(x, yy - 0.32 - n * 0.25, 3.85, 0.44 + n * 0.25, VIOLET, fill=TINT[VIOLET], lw=1, r=0.08, z=2)
    txt(x + 0.12, yy - 0.08, name, size=9.8, weight="bold", color=VIOLET)
    for k, s in enumerate(items):
        txt(x + 0.15, yy - 0.34 - k * 0.25, s, size=9.3)
    yy -= 0.68 + n * 0.25
chip(x, sy + 0.35, "not started", TODO)

# 5 freeze + confirm
x = 16.65
txt(x, top, "Freeze = one commit", size=11, weight="bold", color=MAGENTA)
bullets(x, top - 0.35, ["final pre-registration", "definition source table", "analysis code",
                        "SHA-256 manifest of all", "  development and", "  confirmation files"],
        size=9.6, gap=0.27, dot=MAGENTA)
txt(x, top - 2.2, "E4  Confirmation", size=11, weight="bold", color=MAGENTA)
bullets(x, top - 2.55, ["open the sealed dataset", "  only now", "test H4 against the", "  registered region",
                        "every later change is", "  logged as a deviation;", "  report before and after"],
        size=9.6, gap=0.27, dot=MAGENTA)
chip(x, sy + 0.35, "not started", TODO)

# 6 outputs
x = 20.3
txt(x, top, "Deliverables", size=11, weight="bold", color=GREEN)
bullets(x, top - 0.35, ["journal paper on cell-level", "  definition sensitivity",
                        "E8: reporting checklist and", "  per-variant EOL label tables",
                        "reproducibility package:", "  scripts, hashes, freeze", "  manifest (raw data by URL)",
                        "E6 claim case study:", "  under review, Lecu 2026", "  already reports the A123", "  result"],
        size=9.6, gap=0.27, dot=GREEN)
txt(x, top - 3.65, "Not claimed", size=10.5, weight="bold", color=RED)
bullets(x, top - 4.0, ["accuracy or F1", "\"first\" or tolerance \"per IEC\"", "ageing mechanisms",
                       "inference from cell to pack"], size=9.4, gap=0.26, dot=RED)
chip(x, sy + 0.35, "not started", TODO)

# gate markers on the pipeline arrows
gate(7.92, sy + sh / 2 + 0.75, "G2", ORANGE)
gate(16.36, sy + sh / 2 + 0.75, "G4", VIOLET)
gate(20.02, sy + sh / 2 + 0.75, "G5", MAGENTA)

# ------------------------------------------------------------------ timeline with gates
ty = 2.3
rbox(0.3, 0.25, 16.1, 3.55, INK2, lw=1.2)
txt(0.5, 3.55, "Timeline and decision gates (fallback if a gate fails)", size=13, weight="bold", color=INK)
months = ["Nov 2026", "Dec", "Jan 2027", "Feb", "Mar", "Apr"]
x0, x1 = 1.0, 15.6
root.plot([x0, x1], [ty, ty], color=INK2, linewidth=2, zorder=2)
for i, m in enumerate(months):
    mx = x0 + i * (x1 - x0) / 6
    root.plot([mx, mx], [ty - 0.08, ty + 0.08], color=INK2, linewidth=1.5)
    txt(mx, ty + 0.52, m, size=10, color=INK2, ha="center", weight="bold")


def at(month_index, frac):
    return x0 + (month_index + frac) * (x1 - x0) / 6


gates = [
    ("G1", at(0, 0.35), DONE, "git, lock, ISU fix", "passed 11 Nov"),
    ("G2", at(1, 0.47), ORANGE, "70% sourced + expert", "15 Dec | else Data in Brief"),
    ("G3", at(1, 0.97), BLUE, "course done, <= 1/3 h", "31 Dec | else freeze paper"),
    ("G4", at(2, 0.97), VIOLET, "H1 and H2 hold", "31 Jan | else short comm."),
    ("G5", at(3, 0.82), MAGENTA, "effect replicates", "28 Feb | else 3-dataset case"),
    ("G6", at(4, 0.2), YELLOW, "E6 second rater", "1 Mar | else drop E6"),
    ("G7", at(5, 0.47), GREEN, "draft + clean rerun", "15 Apr | else arXiv + DiB"),
]
for k, (name, gx, col, cond, fb) in enumerate(gates):
    gate(gx, ty, name, col, size=0.3)
    yoff = -0.62 if k % 2 == 0 else -1.32
    txt(gx, ty + yoff, cond, size=9, ha="center", weight="bold")
    txt(gx, ty + yoff - 0.27, fb, size=8.6, ha="center", color=INK2)
root.plot([at(5, 0.8)] * 2, [ty, ty + 0.75], color=GREEN, linewidth=1.5)
txt(at(5, 0.8), ty + 0.9, "submit", size=9.5, ha="center", weight="bold", color=GREEN)
txt(0.5, 0.48, "Budget before 31 Dec 2026: at most one third of project hours (25-35 h). "
    "G4b (optional interval gate beats random) decides E5 on 31 Jan.", size=9.4, color=INK2)

# ------------------------------------------------------------------ risks / stop rules / owner actions
rbox(16.6, 0.25, 7.1, 3.55, RED, fill=TINT[RED], lw=1.2)
txt(16.8, 3.55, "Stop rules and open items", size=13, weight="bold", color=RED)
bullets(16.8, 3.1, ["Stop if an equivalent multi-dataset, multi-axis study appears",
                    "Stop if a second data error cannot be fixed within 15 hours",
                    "Stop if licences block release and script-only release is impossible",
                    "Open: battery expert to sign the definition set (by 15 Dec, latest 31 Jan)",
                    "Open: re-download Severson batch 3; permission for confirmation data",
                    "Open: decide the fate of the E6 claim case study after Lecu 2026",
                    "Open: exclusion rules for ISU and Oxford, H4 region coefficient"],
        size=9.4, gap=0.38, dot=RED)

fig.savefig(OUT, facecolor=PAGE)
print(OUT)
