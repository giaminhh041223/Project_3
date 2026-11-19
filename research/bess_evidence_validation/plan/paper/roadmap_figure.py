"""Six-month roadmap poster of the paper track (Nov 2026 - Apr 2027), template-style.

    python plan/paper/roadmap_figure.py      # writes plan/paper/roadmap_6_months.png

Content: PAPER_PLAN_2026-11-11.md (phases, gates, journals), PREREG_DRAFT.md (hypotheses,
data roles, metrics), reports/R1 sections 7-8, STATUS.md 11-15 Nov 2026.
Data panels: admissible_sources.csv (via count_admissible.py logic, "any" count) and
v3_spike/out/cells_summary.csv (Severson cell 0). AI-assisted; no human review.
"""
from __future__ import annotations

import csv
import statistics
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Polygon, Rectangle, Wedge  # noqa: E402

HERE = Path(__file__).resolve().parent
BRANCH = HERE.parents[1]
OUT = HERE / "roadmap_6_months.png"

PHASE = ["#1f5fbf", "#1f9bd6", "#1a9a4b", "#f0b000", "#f26b1d", "#d7263d"]
PHASE_TINT = ["#e8effa", "#e5f4fb", "#e6f5ec", "#fdf5dc", "#fdeee4", "#fbe7ea"]
NAVY, INK, INK2, MUTED, PAGE, LINE = "#14306b", "#111111", "#4d4c48", "#8a8984", "#ffffff", "#d9d8d3"

plt.rcParams.update({"font.family": "Segoe UI", "font.size": 10.5, "text.color": INK})
W, H = 22.0, 14.6
fig = plt.figure(figsize=(W, H), dpi=150, facecolor=PAGE)
R = fig.add_axes([0, 0, 1, 1])
R.set_xlim(0, W)
R.set_ylim(0, H)
R.axis("off")


def rbox(ax, x, y, w, h, fc, ec="none", lw=1.2, r=0.12, z=1, alpha=1):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", facecolor=fc,
                                edgecolor=ec, linewidth=lw, zorder=z, alpha=alpha))


FS = 1.15  # global text scale: every label is drawn this much larger


def t(ax, x, y, s, size=10.5, color=INK, weight="normal", ha="left", va="center", z=6, **kw):
    ax.text(x, y, s, fontsize=size * FS, color=color, fontweight=weight, ha=ha, va=va, zorder=z, **kw)


def bullets(ax, x, y, items, size=10, gap=0.27, color=INK):
    row = 0
    for s in items:
        parts = s.split("\n")
        ax.add_patch(Circle((x + 0.05, y - row * gap), 0.035, color=INK2, zorder=6))
        for k, p in enumerate(parts):
            t(ax, x + 0.18, y - (row + k) * gap, p, size=size, color=color)
        row += len(parts)
    return row


def arrow(ax, a, b, color=INK2, lw=1.4, z=4, style="-|>", ms=11):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle=style, mutation_scale=ms, color=color, linewidth=lw, zorder=z))


# ---------------- icons (drawn in inch coordinates on axis R) ----------------
def battery(x, y, s, color, level=0.7):
    rbox(R, x, y, s * 0.55, s, "white", color, lw=1.6, r=0.05, z=7)
    R.add_patch(Rectangle((x + s * 0.17, y + s), s * 0.21, s * 0.1, color=color, zorder=7))
    R.add_patch(Rectangle((x + s * 0.08, y + s * 0.07), s * 0.39, s * 0.86 * level, color=color, zorder=8))


def doc(x, y, s, color, lines=3):
    R.add_patch(Polygon([(x, y), (x + s * 0.75, y), (x + s * 0.75, y + s * 0.78), (x + s * 0.53, y + s),
                         (x, y + s)], closed=True, facecolor="white", edgecolor=color, linewidth=1.5, zorder=7))
    for k in range(lines):
        R.plot([x + s * 0.12, x + s * 0.6], [y + s * (0.72 - k * 0.2)] * 2, color=color, linewidth=1.3, zorder=8)


def lock(x, y, s, color):
    R.add_patch(Wedge((x + s * 0.4, y + s * 0.6), s * 0.27, 0, 180, width=s * 0.09, color=color, zorder=7))
    rbox(R, x, y, s * 0.8, s * 0.62, color, r=0.05, z=8)
    R.add_patch(Circle((x + s * 0.4, y + s * 0.33), s * 0.08, color="white", zorder=9))


def gear(x, y, s, color):
    import math
    pts = []
    for k in range(16):
        ang = k * math.pi / 8
        rr = s * (0.5 if k % 2 == 0 else 0.38)
        pts.append((x + rr * math.cos(ang), y + rr * math.sin(ang)))
    R.add_patch(Polygon(pts, closed=True, color=color, zorder=7))
    R.add_patch(Circle((x, y), s * 0.17, color="white", zorder=8))


def check(x, y, s, color):
    R.add_patch(Circle((x, y), s * 0.5, color=color, zorder=7))
    R.plot([x - s * 0.22, x - s * 0.04, x + s * 0.25], [y, y - s * 0.18, y + s * 0.18], color="white",
           linewidth=2.2, solid_capstyle="round", zorder=8)


def bars_icon(x, y, s, color):
    for k, hh in enumerate((0.45, 0.7, 1.0)):
        R.add_patch(Rectangle((x + k * s * 0.32, y), s * 0.24, s * hh, color=color, zorder=7))


# ---------------- header ----------------
t(R, 0.35, 14.12, "Definition Sensitivity of Battery End-of-Life", size=27, weight="bold", color=NAVY)
t(R, 0.35, 13.52, "6-Month Research Roadmap  (Nov 2026 to Apr 2027)  |  cell level, public datasets", size=16,
  color="#5a6f99")
rbox(R, 13.55, 13.2, 8.2, 1.2, "#e8effa", r=0.12)
t(R, 13.8, 13.95, "Goal", size=15, weight="bold", color=NAVY)
t(R, 13.8, 13.52, "(6 months)", size=12.5, weight="bold", color=NAVY)
R.plot([15.05, 15.05], [13.35, 14.25], color="#9fb3d6", linewidth=1)
t(R, 15.25, 13.8, "Measure how much end-of-life estimates and claim verdicts\n"
  "change across admissible definitions on several datasets,\n"
  "compare it with replicate-cell noise, and confirm the\n"
  "result on a held-out dataset.", size=10.6, color=INK)

# ---------------- phase chevrons + columns ----------------
phases = [
    ("Month 1 · Nov 2026", "Data Foundation &\nPositioning"),
    ("Month 2 · Dec 2026", "Admissible\nDefinition Set"),
    ("Month 3 · Jan 2027", "EOL Engine &\nDevelopment Analysis"),
    ("Month 4 · Feb 2027", "Freeze &\nConfirmation"),
    ("Month 5 · Mar 2027", "Reproducibility\nPackage & Writing"),
    ("Month 6 · Apr 2027", "Finalise &\nJournal Submission"),
]
tasks = [
    ["Fix ISU parser, lock env. (done)", "SHA-checked Severson reader\n(131 cells)", "ISU table: 63 groups, 251 cells",
     "Read Lecu and Preger 2026 in full;\ndefine the remaining gap", "Re-download Severson batch 3"],
    ["Source table: 2+ independent\nsources per level (target 70%)", "Core/extended set, negative controls",
     "Exclusion rules for ISU, Oxford", "Draft pre-registration", "Battery expert signs the set (G2)"],
    ["New parameterised EOL engine", "EOL interval width per dataset\nand axis", "Cluster bootstrap (B = 2000)",
     "Shift vs replicate-cell spread", "Flip-tolerance curves (0 to 20%)", "Decide H1 and H2 (gate G4)"],
    ["Freeze: one commit (pre-reg-\nistration, code, SHA manifest)", "Open sealed Samsung 25R data\n(28 cells)",
     "Test H4 vs registered region", "Log changes as deviations (G5)"],
    ["Package: scripts, hashes, freeze", "Reporting checklist", "Per-variant EOL label tables",
     "Decide case study after Lecu (G6)", "Write the manuscript"],
    ["Clean re-run, fresh env. (G7)", "Expert and supervisor review", "Submit to journal + preprint",
     "Fallback: short communication\nor Data in Brief"],
]
resources = [
    ["Student (max 1/3 time to 31 Dec)", "Public datasets (CC BY, ODbL)"],
    ["Student researcher", "Battery expert (sign-off)", "Full-text literature access"],
    ["Student researcher", "Development datasets", "Laptop compute (no GPU)"],
    ["Student researcher", "Confirmation data (permission)", "Git + SHA-256 manifest"],
    ["Student researcher", "Second rater (if case study kept)", "Writing time"],
    ["Student researcher", "Supervisor / co-author review", "Journal submission system"],
]
CW, GAP, X0 = 3.55, 0.06, 0.25
top_chev, chev_h = 12.15, 0.95
for i, ((mon, title), col) in enumerate(zip(phases, PHASE)):
    x = X0 + i * (CW + GAP)
    tip = 0.32
    R.add_patch(Polygon([(x, top_chev), (x + CW - 0.02, top_chev), (x + CW + tip - 0.02, top_chev + chev_h / 2),
                         (x + CW - 0.02, top_chev + chev_h), (x, top_chev + chev_h)] if i < 5 else
                        [(x, top_chev), (x + CW, top_chev), (x + CW, top_chev + chev_h), (x, top_chev + chev_h)],
                        closed=True, color=col, zorder=3 + i))
    R.add_patch(Circle((x + 0.42, top_chev + chev_h / 2), 0.28, color="white", zorder=12))
    t(R, x + 0.42, top_chev + chev_h / 2, str(i + 1), size=16, weight="bold", color=col, ha="center", z=13)
    t(R, x + 0.82, top_chev + chev_h - 0.22, mon, size=11.5, weight="bold", color="white", z=13)
    t(R, x + 0.82, top_chev + 0.32, title, size=10.6, color="white", z=13, linespacing=1.05)
    # column body
    rbox(R, x, 4.75, CW, top_chev - 4.85, PHASE_TINT[i], r=0.08, z=0, alpha=0.55)
    t(R, x + 0.15, 11.88, "Key Tasks", size=11.5, weight="bold")
    bullets(R, x + 0.12, 11.55, tasks[i], size=9.6, gap=0.285)
    t(R, x + 0.15, 9.32, "Example Output", size=11.5, weight="bold")
    rbox(R, x + 0.1, 6.35, CW - 0.2, 2.75, "white", ec=LINE, lw=1, r=0.08, z=2)
    t(R, x + 0.15, 6.05, "Key Resources", size=11.5, weight="bold")
    bullets(R, x + 0.12, 5.72, resources[i], size=9.6, gap=0.285)

ox = [X0 + i * (CW + GAP) + 0.1 for i in range(6)]
OY, OW, OH = 6.35, CW - 0.2, 2.75

# ---- panel 1: real photos (Wikimedia Commons, see photos/CREDITS.md) -> readers
c = PHASE[0]
PHOTOS = HERE / "photos"


def photo(path, x, y, w, h):
    """Place an image at (x, y) inches with size (w, h), centre-cropped to that aspect ratio."""
    img = plt.imread(path)
    ih, iw = img.shape[:2]
    if iw / ih > w / h:
        cw = int(ih * w / h)
        img = img[:, (iw - cw) // 2:(iw - cw) // 2 + cw]
    else:
        ch = int(iw * h / w)
        img = img[(ih - ch) // 2:(ih - ch) // 2 + ch]
    a = fig.add_axes([x / W, y / H, w / W, h / H])
    a.imshow(img)
    a.set_xticks([])
    a.set_yticks([])
    for sp in a.spines.values():
        sp.set_edgecolor(c)
        sp.set_linewidth(1.2)


shots = [("inl_battery_lab.jpg", "Test lab"), ("cells_18650_21700.jpg", "Cylindrical"), ("pouch_cell.jpg", "Pouch")]
for k, (fname, name) in enumerate(shots):
    bx = ox[0] + 0.12 + k * 1.06
    photo(PHOTOS / fname, bx, OY + 1.5, 0.98, 0.98)
    t(R, bx + 0.49, OY + 1.36, name, size=9, weight="bold", ha="center")
    arrow(R, (bx + 0.49, OY + 0.97), (ox[0] + OW / 2, OY + 0.82), color=c, lw=1.2)
t(R, ox[0] + OW / 2, OY + 1.13, "Severson 131 · ISU-ILCC 251 · Oxford 8 cells", size=8.6, color=INK2, ha="center")
rbox(R, ox[0] + 0.45, OY + 0.2, OW - 0.9, 0.6, c, r=0.08, z=6)
t(R, ox[0] + OW / 2, OY + 0.5, "SHA-256 checked readers\n+ 63-group ISU table", size=9, color="white",
  weight="bold", ha="center", z=8)

# ---- panel 2: source coverage (real counts, any-source rule)
c = PHASE[1]
cov = [("Definition", 9, 13), ("Measurement", 7, 8), ("Estimation", 2, 7), ("All levels", 18, 28)]
t(R, ox[1] + 0.15, OY + OH - 0.22, "Levels with 2+ independent sources", size=9, weight="bold", color=INK2)
bx0, bw = ox[1] + 1.25, OW - 1.95
for k, (name, a, b) in enumerate(cov):
    yy = OY + OH - 0.62 - k * 0.5
    t(R, ox[1] + 0.15, yy, name, size=9, weight="bold" if k == 3 else "normal")
    rbox(R, bx0, yy - 0.12, bw, 0.24, "#edeff2", r=0.05, z=6)
    rbox(R, bx0, yy - 0.12, bw * a / b, 0.24, c if k < 3 else NAVY, r=0.05, z=7)
    t(R, bx0 + bw + 0.1, yy, f"{a}/{b}", size=8.8, color=INK2, weight="bold" if k == 3 else "normal", z=8)
R.plot([bx0 + bw * 0.7] * 2, [OY + 0.12, OY + OH - 0.42], color=PHASE[5], linewidth=1.3, linestyle=(0, (3, 2)),
       zorder=9)
t(R, bx0 + bw * 0.7, OY + 0.08, "target 70%", size=8.4, color=PHASE[5], ha="center", weight="bold", z=9)

# ---- panel 3: real EOL example (Severson cell 0)
c = PHASE[2]
rows = [r for r in csv.DictReader(open(BRANCH / "v3_spike/out/cells_summary.csv", encoding="utf-8"))
        if r["cell_index"] == "0"]
cell = sorted((int(r["cycle"]), float(r["qdischarge"])) for r in rows)
ref3 = statistics.mean(q for cc, q in cell if cc <= 3)
ax3 = fig.add_axes([(ox[2] + 0.45) / W, (OY + 0.42) / H, (OW - 0.6) / W, (OH - 0.85) / H])
ax3.plot(*zip(*cell), color=INK2, linewidth=1.1)
eols = []
for ref, thr, col, lab in [(1.1, 0.80, "#2a78d6", "80%"), (1.1, 0.85, "#eb6834", "85%")]:
    n = next(cc for cc, q in cell if q / ref < thr)
    ax3.scatter([n], [dict(cell)[n]], s=28, color=col, zorder=3, edgecolor="white", linewidth=0.8)
    ax3.axhline(ref * thr, color=col, linewidth=0.8, linestyle=(0, (3, 2)))
    eols.append((lab, n, col))
ax3.set_ylim(0.84, 1.13)
ax3.set_xlim(0, 510)
ax3.tick_params(labelsize=9.5, length=2)
for s in ("top", "right"):
    ax3.spines[s].set_visible(False)
ax3.set_xlabel("cycle", fontsize=10, labelpad=1)
ax3.set_ylabel("Ah", fontsize=10, labelpad=1)
t(R, ox[2] + 0.15, OY + OH - 0.22, "One Severson cell: EOL by threshold", size=9, weight="bold", color=INK2)
for k, (lab, n, col) in enumerate(eols):
    ax3.text(15, 0.885 + k * 0.03, f"EOL at {lab}: cycle {n}", fontsize=10.5, color=col, fontweight="bold")

# ---- panel 4: freeze -> open -> check
c = PHASE[3]
lock(ox[3] + 0.3, OY + 1.55, 0.62, "#b07f00")
t(R, ox[3] + 0.55, OY + 1.3, "freeze\ncommit", size=8.6, ha="center", weight="bold", color=INK)
arrow(R, (ox[3] + 0.95, OY + 1.85), (ox[3] + 1.35, OY + 1.85), color=INK2)
battery(ox[3] + 1.45, OY + 1.55, 0.6, c, 0.65)
t(R, ox[3] + 1.62, OY + 1.3, "open sealed\n25R data", size=8.6, ha="center", weight="bold")
arrow(R, (ox[3] + 2.02, OY + 1.85), (ox[3] + 2.42, OY + 1.85), color=INK2)
check(ox[3] + 2.75, OY + 1.85, 0.55, PHASE[2])
t(R, ox[3] + 2.75, OY + 1.3, "inside\nregion?", size=8.6, ha="center", weight="bold")
rbox(R, ox[3] + 0.2, OY + 0.2, OW - 0.4, 0.62, "#fff8e3", ec=c, lw=1, r=0.06, z=6)
t(R, ox[3] + OW / 2, OY + 0.51, "No peeking: confirmation data stays\nclosed until the plan is frozen",
  size=8.6, ha="center", color=INK, z=8)

# ---- panel 5: deliverable stack
c = PHASE[4]
items = [("Reporting\nchecklist", 0.3), ("EOL label\ntables", 1.32), ("Scripts +\nhashes", 2.34)]
for name, dx in items:
    doc(ox[4] + dx, OY + 1.35, 0.72, c)
    t(R, ox[4] + dx + 0.27, OY + 1.08, name, size=8.6, ha="center", weight="bold")
rbox(R, ox[4] + 0.2, OY + 0.2, OW - 0.4, 0.55, "#fdeee4", ec=c, lw=1, r=0.06, z=6)
t(R, ox[4] + OW / 2, OY + 0.47, "Claim case study: under review\n(Lecu 2026 already reports A123)", size=8.4,
  ha="center", z=8)

# ---- panel 6: manuscript + journals
c = PHASE[5]
doc(ox[5] + 0.3, OY + 1.0, 1.25, c, lines=5)
t(R, ox[5] + 0.77, OY + 0.78, "Manuscript", size=9, ha="center", weight="bold")
t(R, ox[5] + 1.75, OY + 2.25, "Target journals", size=9, weight="bold", color=c)
bullets(R, ox[5] + 1.7, OY + 1.95, ["J. Energy Storage", "Batteries &\nSupercaps"], size=8.6, gap=0.24)
t(R, ox[5] + 1.75, OY + 0.95, "Fallback", size=9, weight="bold", color=INK2)
bullets(R, ox[5] + 1.7, OY + 0.67, ["arXiv + Data\nin Brief"], size=8.6, gap=0.24)

# ---------------- scientific contributions ----------------
cy, ch = 2.72, 1.82
rbox(R, 0.25, cy, 2.05, ch, NAVY, r=0.08, z=2)
t(R, 0.45, cy + ch / 2, "Scientific\nContributions", size=15, weight="bold", color="white", z=3)
contribs = [
    ("C1.  Sourced Definition Set", PHASE[0],
     "Every admissible EOL definition backed by 2+\nindependent sources and signed by a battery\nexpert; core and extended sets."),
    ("C2.  Multi-axis, Multi-dataset Decomposition", PHASE[2],
     "EOL sensitivity split into definition, measure-\nment and estimation axes on Severson, ISU and\nOxford, never pooled across datasets."),
    ("C3.  Definition Shift vs Replicate Noise", PHASE[4],
     "Shifts compared with spread between identical\ncells; flip-tolerance curves show when a claim\nverdict really changes."),
    ("C4.  Pre-registered, Reproducible Release", PHASE[5],
     "Confirmation on a sealed dataset, reporting\nchecklist, per-variant EOL labels and a clean\nre-run package."),
]
cw = (W - 0.25 - 2.4 - 3 * 0.1) / 4
for k, (title, col, body) in enumerate(contribs):
    x = 2.4 + k * (cw + 0.1)
    rbox(R, x, cy, cw, ch, PHASE_TINT[[0, 2, 4, 5][k]], r=0.08, z=2)
    t(R, x + 0.15, cy + ch - 0.3, title, size=11.5, weight="bold", color=col, z=3)
    ix, iy = x + 0.55, cy + 0.7
    if k == 0:
        doc(ix - 0.35, iy - 0.4, 0.8, col)
    elif k == 1:
        bars_icon(ix - 0.42, iy - 0.4, 0.75, col)
    elif k == 2:
        gear(ix, iy, 0.85, col)
    else:
        lock(ix - 0.3, iy - 0.35, 0.75, col)
    t(R, x + 1.15, cy + 0.68, body, size=9.6, color=INK, z=3)

# ---------------- timeline ----------------
ty0, th = 0.2, 2.35
rbox(R, 0.25, ty0, W - 0.5, th, "#eef3fb", r=0.08, z=1)
t(R, 0.45, ty0 + th / 2 + 0.15, "6-Month\nTimeline", size=15, weight="bold", color=NAVY, z=3)
gx0, gx1 = 2.4, W - 0.35
mw = (gx1 - gx0) / 6
months = ["Nov 2026", "Dec 2026", "Jan 2027", "Feb 2027", "Mar 2027", "Apr 2027"]
for k, m in enumerate(months):
    x = gx0 + k * mw
    R.plot([x, x], [ty0 + 0.1, ty0 + th - 0.1], color="white", linewidth=1.5, zorder=2)
    t(R, x + mw / 2, ty0 + th - 0.22, m, size=10.5, weight="bold", ha="center", z=3)


def tx(month, frac):
    return gx0 + (month + frac) * mw


bars = [(0, 0.35, 1.05, "1. Data foundation & positioning"), (0, 0.85, 1.25, "2. Admissible definition set"),
        (2, 0.0, 1.0, "3. EOL engine & dev analysis"), (3, 0.0, 1.0, "4. Freeze & confirmation"),
        (4, 0.0, 1.15, "5. Package & writing"), (5, 0.1, 0.9, "6. Finalise & submit")]
for k, (m, f0, length, name) in enumerate(bars):
    yy = ty0 + th - 0.55 - (k % 3) * 0.3
    rbox(R, tx(m, f0), yy - 0.12, length * mw, 0.25, PHASE[k], r=0.05, z=4)
    t(R, tx(m, f0) + length * mw / 2, yy, name, size=8.8, color="white", weight="bold", ha="center", z=5)
miles = [("M1", tx(0, 0.35), "Data foundation ready", "G1 passed 11 Nov", "left"),
         ("M2", tx(1, 0.47), "Definition set signed", "G2, 15 Dec", "left"),
         ("M3", tx(2, 0.97), "Development results", "G4, 31 Jan", "left"),
         ("M4", tx(3, 0.93), "Confirmation done", "G5, 28 Feb", "right"),
         ("M5", tx(4, 0.03), "Case study decided", "G6, 1 Mar", "left"),
         ("M6", tx(5, 0.47), "Draft + clean re-run", "G7, 15 Apr", "left")]
for name, x, lab, sub, side in miles:
    R.add_patch(Polygon([(x, ty0 + 0.62), (x + 0.1, ty0 + 0.52), (x, ty0 + 0.42), (x - 0.1, ty0 + 0.52)],
                        closed=True, color=NAVY, zorder=6))
    lx, ha = (x + 0.17, "left") if side == "left" else (x - 0.17, "right")
    t(R, lx, ty0 + 0.55, name, size=10, weight="bold", ha=ha, z=6)
    t(R, lx, ty0 + 0.32, lab, size=8.8, color=INK2, ha=ha, z=6)
    t(R, lx, ty0 + 0.13, sub, size=8.2, color=MUTED, ha=ha, z=6)
star_x = tx(5, 0.92)
R.scatter([star_x], [ty0 + 0.86], marker="*", s=420, color=PHASE[5], zorder=7)
t(R, star_x - 0.2, ty0 + 0.86, "Journal submission (end of Apr 2027)", size=8.8, color=PHASE[5], weight="bold",
  ha="right", z=7)
t(R, tx(0, 0.02), ty0 + 1.0, "Nov-Dec: at most 1/3 of\nproject hours (course first)", size=8.4, color=INK2, z=6)

R.text(W - 0.3, 0.07, "Photos (illustrative, not the study's own cells): Idaho National Laboratory, CC BY 2.0; "
       "Sevenethics, CC0; Shagett, CC BY-SA 4.0; via Wikimedia Commons.", fontsize=8.5, color=MUTED, ha="right",
       va="center")
fig.savefig(OUT, facecolor=PAGE)
print(OUT)
