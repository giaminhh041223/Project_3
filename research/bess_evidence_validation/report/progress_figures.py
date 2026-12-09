"""Draw the figures of the progress and final reports (the F1 chart from the evaluation results).

    python tools/run_e1.py                              # writes results/E1/a3_e1_rules-1.1.1.json
    python report/progress_figures.py report/figures    # writes the four PNGs of the final report

Static, light-mode images for a printed Word report. One series per panel (one hue);
two measures of different scale go in two panels, never on a shared or dual axis.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results" / "E1" / "a3_e1_rules-1.1.1.json"

SERIES = "#2a78d6"   # reference palette, categorical slot 1 (light)
INK = "#0b0b0b"      # text primary
INK_2 = "#52514e"    # text secondary
GRID = "#e4e3df"
SURFACE = "#ffffff"

LEVELS = [  # (profile in the results file, label shown)
    ("B0P", "Chỉ kiểm\ncấu trúc"),
    ("B1", "Thêm đơn vị,\nđối tượng"),
    ("B2", "Thêm điều\nkiện so sánh"),
    ("B3", "Đầy đủ\nsáu quy tắc"),
]

plt.rcParams.update({"font.family": "Times New Roman", "font.size": 10, "text.color": INK,
                     "axes.labelcolor": INK_2, "xtick.color": INK_2, "ytick.color": INK_2})


def style(ax):
    ax.set_facecolor(SURFACE)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(INK_2)
    ax.yaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0)


def f1_chart(out: Path) -> None:
    prof = json.loads(RESULTS.read_text(encoding="utf-8"))["sets"]["a3_test"]["profiles"]
    x = range(len(LEVELS))
    f1 = [prof[p]["micro"]["f1"] for p, _ in LEVELS]
    lo = [prof[p]["f1CI95"][0] for p, _ in LEVELS]
    hi = [prof[p]["f1CI95"][1] for p, _ in LEVELS]
    wrong = [prof[p]["consistentWhenInsufficient"] for p, _ in LEVELS]
    total = prof["B3"]["expectedINS"]

    fig, (a, b) = plt.subplots(1, 2, figsize=(6.3, 2.9), dpi=220, facecolor=SURFACE)
    for ax in (a, b):
        style(ax)
        ax.set_xticks(list(x), [lab for _, lab in LEVELS], fontsize=8)

    a.bar(x, f1, width=0.55, color=SERIES, zorder=2)
    a.errorbar(x, f1, yerr=[[v - l for v, l in zip(f1, lo)], [h - v for v, h in zip(f1, hi)]],
               fmt="none", ecolor=INK_2, elinewidth=1, capsize=3, zorder=3)
    for i, v in enumerate(f1):
        a.text(i, hi[i] + 0.03, f"{v:.2f}".replace(".", ","), ha="center", va="bottom", fontsize=9, color=INK)
    a.set_ylim(0, 1.18)
    a.set_yticks([0, 0.25, 0.5, 0.75, 1.0], ["0", "0,25", "0,5", "0,75", "1"])
    a.set_title("F1 trên tập kiểm tra\n(vạch đen: khoảng tin cậy 95%)", fontsize=10, color=INK)

    b.bar(x, wrong, width=0.55, color=SERIES, zorder=2)
    for i, v in enumerate(wrong):
        b.text(i, v + 0.4, f"{v}/{total}", ha="center", va="bottom", fontsize=9, color=INK)
    b.set_ylim(0, total + 2.5)
    b.set_title(f"Kết luận \"nhất quán\" sai khi hồ sơ\nthực ra thiếu bằng chứng (trên {total} trường hợp)",
                fontsize=10, color=INK)

    fig.tight_layout(w_pad=2.5)
    fig.savefig(out, facecolor=SURFACE)
    plt.close(fig)


STEPS = [
    "Viết giao thức\nvà bộ tiêu chí\ngán nhãn",
    "Tạo dữ liệu\nđầu vào hồ sơ\n(chưa có nhãn)",
    "Viết nhãn\nkỳ vọng theo\nbộ tiêu chí",
    "Khóa dữ liệu,\nnhãn, mã nguồn\nbằng mã băm",
    "Chạy hệ thống\nvà tính kết quả\nđánh giá",
]


def process_diagram(out: Path) -> None:
    fig, ax = plt.subplots(figsize=(6.3, 1.85), dpi=220, facecolor=SURFACE)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 2.55)
    ax.axis("off")
    w, h, gap, y = 1.58, 1.5, 0.45, 0.9
    for i, text in enumerate(STEPS):
        x0 = 0.12 + i * (w + gap)
        last = i == len(STEPS) - 1
        ax.add_patch(FancyBboxPatch((x0, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                    facecolor=SERIES if last else "#eaf1fb", edgecolor=SERIES, linewidth=1))
        ax.text(x0 + w / 2, y + h - 0.12, f"Bước {i + 1}", ha="center", va="top", fontsize=8.5,
                color="#ffffff" if last else INK_2, fontweight="bold")
        ax.text(x0 + w / 2, y + h / 2 - 0.2, text, ha="center", va="center", fontsize=8,
                color="#ffffff" if last else INK, linespacing=1.15)
        if not last:
            ax.add_patch(FancyArrowPatch((x0 + w + 0.04, y + h / 2), (x0 + w + gap - 0.04, y + h / 2),
                                         arrowstyle="-|>", mutation_scale=10, color=INK_2, linewidth=1))
    ax.text(5, 0.5, "Mỗi bước được lưu thành một phiên bản riêng trong lịch sử mã nguồn, nên kiểm tra lại được thứ tự.",
            ha="center", va="center", fontsize=8.5, color=INK_2)
    ax.text(5, 0.15, "Ở bước 5, chương trình đánh giá kiểm lại mã băm và từ chối chạy nếu có file bị sửa sau khi khóa.",
            ha="center", va="center", fontsize=8.5, color=INK_2)
    fig.savefig(out, facecolor=SURFACE, bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


def _box(ax, x, y, w, h, title, body="", fill="#eaf1fb", ink=INK, edge=SERIES):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                facecolor=fill, edgecolor=edge, linewidth=1))
    if body:
        ax.text(x + w / 2, y + h - 0.1, title, ha="center", va="top", fontsize=8.5, color=ink, fontweight="bold")
        ax.text(x + w / 2, y + (h - 0.3) / 2, body, ha="center", va="center", fontsize=7.8, color=ink, linespacing=1.2)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center", fontsize=8.5, color=ink, fontweight="bold")


def _arrow(ax, start, end, label="", dx=0.0, dy=0.08, ha="center"):
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=9, color=INK_2, linewidth=0.9,
                                 shrinkA=0, shrinkB=0))
    if label:
        ax.text((start[0] + end[0]) / 2 + dx, (start[1] + end[1]) / 2 + dy, label, ha=ha, va="bottom",
                fontsize=7.5, color=INK_2, style="italic")


def pipeline_diagram(out: Path) -> None:
    fig, ax = plt.subplots(figsize=(6.3, 2.75), dpi=220, facecolor=SURFACE)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4.35)
    ax.axis("off")
    _box(ax, 0.1, 2.4, 2.0, 1.8, "Hồ sơ đầu vào", "đối tượng, claim,\nngữ cảnh,\nbằng chứng, nhóm\nso sánh, dung sai")
    _box(ax, 2.6, 2.4, 2.4, 1.8, "Từng claim", "R01 trường bắt buộc\nR02 đơn vị, định nghĩa\nR03 đối tượng, cấp\nR04 mức bằng chứng")
    _box(ax, 5.5, 2.4, 1.85, 1.8, "Từng cặp claim", "R05 hai claim có\nđủ điều kiện\nso sánh không?")
    _box(ax, 8.0, 2.4, 1.85, 1.8, "Cặp so được", "R06 giá trị lệch\nquá dung sai\nkhông?")
    _arrow(ax, (2.14, 3.3), (2.56, 3.3))
    _arrow(ax, (5.04, 3.3), (5.46, 3.3))
    _arrow(ax, (7.39, 3.3), (7.96, 3.3), "có")
    _box(ax, 2.6, 0.15, 7.25, 1.35, "Kết luận cho mỗi lần kiểm",
         "nhất quán  |  mâu thuẫn  |  thiếu bằng chứng  |  không so sánh được\n"
         "kèm mã quy tắc, lý do, phần còn thiếu và vị trí bằng chứng trong tài liệu gốc", fill="#ffffff")
    for x in (3.8, 6.42, 8.92):
        _arrow(ax, (x, 2.36), (x, 1.54))
    _box(ax, 0.1, 0.15, 2.0, 1.35, "Đồ thị RDF", "truy vấn SPARQL\ncho ECQ1–ECQ6", fill="#ffffff")
    _arrow(ax, (1.1, 2.36), (1.1, 1.54))
    _arrow(ax, (2.56, 0.8), (2.14, 0.8))
    fig.savefig(out, facecolor=SURFACE, bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


def model_diagram(out: Path) -> None:
    """Case R-001: the nominal capacity on the datasheet vs the capacity measured by Severson et al."""
    fig, ax = plt.subplots(figsize=(6.3, 3.5), dpi=220, facecolor=SURFACE)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.55)
    ax.axis("off")
    _box(ax, 3.75, 4.4, 2.5, 1.0, "Đối tượng", "cell A123 (cấp: cell)", fill="#ffffff")
    _box(ax, 0.1, 2.35, 3.1, 1.35, "Claim r1-nom-cap", "dung lượng = 1,1 Ah\nđịnh nghĩa: nominal\nloại: published")
    _box(ax, 6.8, 2.35, 3.1, 1.35, "Claim r1-meas-cap", "dung lượng = 1,1000807 Ah\nđịnh nghĩa: test-reference\nloại: measured")
    _box(ax, 0.1, 0.15, 3.1, 1.2, "Tài liệu công bố", "datasheet A123 MD100009\nvị trí: trang 1", fill="#ffffff")
    _box(ax, 6.8, 0.15, 3.1, 1.2, "Bản ghi đo", "Severson 2019, cell 0, chu kỳ 1\nvị trí: summary[0]/QDischarge[0]", fill="#ffffff")
    _box(ax, 3.75, 2.35, 2.5, 1.35, "R05", "không so sánh được:\nkhác định nghĩa\n(nominal và test-reference)", fill=SERIES, ink="#ffffff")
    _arrow(ax, (1.65, 3.74), (3.71, 4.75), "subject", dx=-0.2, dy=0.05, ha="right")
    _arrow(ax, (8.35, 3.74), (6.29, 4.75), "subject", dx=0.2, dy=0.05, ha="left")
    _arrow(ax, (1.65, 2.31), (1.65, 1.39), "sourceEvidence", dx=0.08, dy=-0.1, ha="left")
    _arrow(ax, (8.35, 2.31), (8.35, 1.39), "sourceEvidence", dx=-0.08, dy=-0.1, ha="right")
    _arrow(ax, (3.71, 3.0), (3.24, 3.0))
    _arrow(ax, (6.29, 3.0), (6.76, 3.0))
    fig.savefig(out, facecolor=SURFACE, bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


# --- Knowledge graph figures: drawn from the RDF that bev.rdf_export writes, not from a hand-made list ---

KG_TYPES = [  # (class in urn:bev:, label, colour = categorical slots 1-6, validated for light mode)
    ("Asset", "Đối tượng", "#257de0"), ("TechnicalClaim", "Phát biểu", "#f47230"),
    ("ComparisonContext", "Ngữ cảnh", "#00b894"), ("EvidenceItem", "Bằng chứng", "#f2a600"),
    ("ComparisonGroup", "Nhóm so sánh", "#ee7fac"), ("Assessment", "Kết luận", "#008a17"),
]


def _kg_graphs():
    """One RDF graph per evaluation bundle (42), each with the B3 conclusions, as run_cq.py builds them."""
    sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
    from run_cq import graph_for
    cases = sorted(p.parent.relative_to(ROOT / "cases").as_posix() for p in (ROOT / "cases").glob("*/*/input")
                   if p.parent.name.split("-")[0] in ("R", "MD", "MT"))
    return {c: graph_for(c) for c in cases}


def _local(term) -> str:
    return str(term).replace("#", "/").rsplit("/", 1)[-1].rsplit(":", 1)[-1]


def kg_stats(graphs) -> dict:
    from collections import Counter
    from rdflib import RDF, URIRef
    classes, links, status = Counter(), Counter(), Counter()
    for g in graphs.values():
        kind = {s: _local(o) for s, o in g.subject_objects(RDF.type)}
        classes.update(kind.values())
        status.update(str(o) for o in g.objects(None, URIRef("urn:bev:status")))
        for s, p, o in g:
            if p != RDF.type and isinstance(o, URIRef) and s in kind:
                links[(kind[s], _local(p), kind.get(o, "QUDT" if "qudt.org" in str(o) else "?"))] += 1
    sizes = [len(g) for g in graphs.values()]
    return {"graphs": len(graphs), "triples": sum(sizes), "minTriples": min(sizes), "maxTriples": max(sizes),
            "classes": dict(classes), "status": dict(status),
            "links": {" ".join(k): v for k, v in sorted(links.items())}}


def kg_schema(out: Path, stats: dict) -> None:
    """Classes and links of the exported graphs, with instance and link counts over the 42 bundles."""
    n, link = stats["classes"], stats["links"]
    fig, ax = plt.subplots(figsize=(6.3, 4.1), dpi=220, facecolor=SURFACE)
    ax.set_xlim(-1.4, 10.15)
    ax.set_ylim(-0.25, 6.3)
    ax.axis("off")
    w, h = 2.4, 0.95
    X, Y = (0.0, 3.8, 7.6), (0.3, 2.75, 5.2)
    pos = {"ComparisonGroup": (X[0], Y[2]), "Assessment": (X[1], Y[2]), "QUDT": (X[0], Y[1]), "TechnicalClaim": (X[1], Y[1]),
           "ComparisonPolicy": (X[2], Y[1]), "Asset": (X[0], Y[0]), "EvidenceItem": (X[1], Y[0]), "ComparisonContext": (X[2], Y[0])}
    names = {"ComparisonGroup": "Nhóm so sánh", "Assessment": "Kết luận", "TechnicalClaim": "Phát biểu",
             "ComparisonPolicy": "Chính sách so sánh", "Asset": "Đối tượng", "EvidenceItem": "Bằng chứng",
             "ComparisonContext": "Ngữ cảnh"}
    for key, (x, y) in pos.items():
        if key == "QUDT":
            _box(ax, x, y, w, h, "QUDT", "từ vựng đại lượng,\nđơn vị (bên ngoài)", fill="#ffffff", edge=INK_2)
        else:
            _box(ax, x, y, w, h, names[key], f"bev:{key}\n{n[key]} nút", fill="#ffffff" if key != "TechnicalClaim" else "#eaf1fb")
    C, A, E = "TechnicalClaim", "Assessment", "EvidenceItem"
    mid, lo, hi = X[1] + w / 2, Y[1] - 0.04, Y[1] + h + 0.04
    note = {"fontsize": 7.5, "color": INK_2, "style": "italic"}
    focus = link[f"{A} focusClaim {C}"] + link[f"{A} leftClaim {C}"] + link[f"{A} rightClaim {C}"]
    _arrow(ax, (mid, Y[2] - 0.04), (mid, hi))
    ax.text(mid + 0.1, (Y[2] + hi) / 2, f"focusClaim,\nleftClaim,\nrightClaim ({focus})", ha="left", va="center", **note)
    _arrow(ax, (mid, lo), (mid, Y[0] + h + 0.04))
    ax.text(mid - 0.1, Y[0] + h + 0.2, f"sourceEvidence\n({link[f'{C} sourceEvidence {E}']})", ha="right", va="bottom", **note)
    _arrow(ax, (X[1] - 0.04, Y[1] + h / 2), (X[0] + w + 0.04, Y[1] + h / 2))
    ax.text((X[0] + w + X[1]) / 2, Y[1] + h / 2 + 0.08, f"quantityKind,\nunitIri ({link[f'{C} quantityKind QUDT'] + link[f'{C} unitIri QUDT']})",
            ha="center", va="bottom", fontsize=6.6, color=INK_2, style="italic")
    _arrow(ax, (X[1] + 0.1, lo), (X[0] + w - 0.1, Y[0] + h + 0.04))
    ax.text((X[0] + w + X[1]) / 2 - 0.25, (lo + Y[0] + h) / 2 + 0.05, f"subject\n({link[f'{C} subject Asset']})", ha="right", va="bottom", **note)
    _arrow(ax, (X[1] + w - 0.1, lo), (X[2] + 0.1, Y[0] + h + 0.04))
    ax.text((X[1] + w + X[2]) / 2 + 0.25, (lo + Y[0] + h) / 2 + 0.05, f"context\n({link[f'{C} context ComparisonContext']})", ha="left", va="bottom", **note)
    _arrow(ax, (X[0] + w - 0.1, Y[2] - 0.04), (X[1] + 0.7, hi))
    ax.text((X[0] + w + X[1]) / 2 + 0.55, (Y[2] + hi) / 2 + 0.05, f"claim ({link[f'ComparisonGroup claim {C}']})", ha="left", va="bottom", **note)
    _arrow(ax, (X[0] + w + 0.04, Y[0] + h / 2), (X[1] - 0.04, Y[0] + h / 2))
    ax.text((X[0] + w + X[1]) / 2, Y[0] + h / 2 - 0.16, f"sourceEvidence\n({link[f'Asset sourceEvidence {E}']})", ha="center", va="top",
            fontsize=6.6, color=INK_2, style="italic")
    ax.add_patch(FancyArrowPatch((X[1] + w + 0.04, Y[2] + 0.55), (X[1] + w + 0.04, Y[0] + 0.6), connectionstyle="arc3,rad=-0.3",
                                 arrowstyle="-|>", mutation_scale=9, color=INK_2, linewidth=0.9))
    ax.text(X[2] + 0.05, Y[2] + 0.35, f"sourceEvidence ({link[f'{A} sourceEvidence {E}']}):\nbằng chứng mà kết luận dựa vào", ha="left", va="center", **note)
    ax.add_patch(FancyArrowPatch((X[0] - 0.04, Y[2] + 0.45), (X[0] - 0.04, Y[0] + 0.5), connectionstyle="arc3,rad=0.2",
                                 arrowstyle="-|>", mutation_scale=9, color=INK_2, linewidth=0.9))
    ax.text(-1.35, Y[1] + h / 2, f"subject\n({link['ComparisonGroup subject Asset']})", ha="left", va="center", **note)
    ax.text(X[0] + w / 2, Y[0] - 0.08, f"partOf: Đối tượng → Đối tượng ({link.get('Asset partOf Asset', 0)})", ha="center", va="top", **note)
    ax.plot([X[2] + w / 2] * 2, [Y[0] + h + 0.04, lo], color=INK_2, linewidth=0.9, linestyle=(0, (3, 2)))
    ax.text(X[2] + w / 2 + 0.1, (Y[0] + h + lo) / 2 + 0.25, "policyId\n(ghi bằng mã,\nchưa là cạnh)", ha="left", va="center", **note)
    fig.savefig(out, facecolor=SURFACE, bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


def kg_instance(out: Path, g) -> None:
    """Node-link drawing of one exported graph (case test/R-001). Layout is fixed; nodes and edges come from the RDF."""
    import math
    from rdflib import RDF, URIRef
    kind = {s: _local(o) for s, o in g.subject_objects(RDF.type)}
    val = lambda s, p: next((str(o) for o in g.objects(s, URIRef("urn:bev:" + p))), "")  # noqa: E731
    colour = {k: c for k, _, c in KG_TYPES}
    order = ["r1-charge-volt", "r1-cutoff-volt", "r1-nom-volt", "r1-nom-cap", "r1-meas-cap"]  # layout only
    claims = {s: 90 + 72 * order.index(_local(s)) for s in kind if kind[s] == "TechnicalClaim"}
    polar = lambda r, deg: (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))  # noqa: E731

    def mean_angle(nodes):
        return math.degrees(math.atan2(sum(math.sin(math.radians(claims[c])) for c in nodes),
                                       sum(math.cos(math.radians(claims[c])) for c in nodes)))

    pos, label, fan = {}, {}, {}
    for s, k in kind.items():
        linked = [o for o in g.objects(s) if o in claims] + [c for c in claims if (c, None, s) in g]
        if k == "Asset":
            pos[s], label[s] = (0, 0), f"{_local(s).replace('-cell', chr(10) + 'cell')}\n({val(s, 'entityLevel')})"
        elif k == "TechnicalClaim":
            pos[s] = polar(2.9, claims[s])
            label[s] = f"{_local(s)}\n{val(s, 'rawValue').replace('.', ',')} {val(s, 'rawUnitText')}\n{val(s, 'quantityDefinition')}"
        elif k == "Assessment" and len(linked) == 1:
            fan.setdefault(linked[0], []).append(s)
            label[s] = val(s, "ruleId")
        elif k == "Assessment":
            pos[s], label[s] = polar(4.0, mean_angle(linked)), f"{val(s, 'ruleId')}: không\nso sánh được"
        elif k == "ComparisonGroup":
            pos[s], label[s] = polar(1.6, mean_angle(linked)), _local(s)
        elif k in ("ComparisonContext", "EvidenceItem") and linked:
            inner = k == "EvidenceItem"  # evidence sits between the asset and the claims, contexts outside
            pos[s] = polar(1.6 if inner else 3.8, mean_angle(linked) + (36 if len(linked) == 1 else 0))
            label[s] = _local(s) + (f"\n{val(s, 'evidenceType')}" if inner else "")
    for claim, nodes in fan.items():
        for j, s in enumerate(sorted(nodes, key=lambda x: val(x, "ruleId"))):
            pos[s] = polar(4.7, claims[claim] + (j - (len(nodes) - 1) / 2) * 12)
    edges = [(s, _local(p), o) for s, p, o in g if s in pos and o in pos and p != RDF.type
             and not (kind[s] == "Assessment" and _local(p) == "sourceEvidence")]

    fig, ax = plt.subplots(figsize=(6.3, 6.6), dpi=220, facecolor=SURFACE)
    ax.set_xlim(-5.6, 5.6)
    ax.set_ylim(-6.5, 5.3)
    ax.set_aspect("equal")
    ax.axis("off")
    size = {"Asset": 0.62, "TechnicalClaim": 0.3, "Assessment": 0.16}
    pt = 6.3 * 72 / 11.2  # points per data unit, for arrow shrink
    length = lambda e: math.dist(pos[e[0]], pos[e[2]])  # noqa: E731
    labelled = {}
    for e in edges:  # one label per (source class, property): on its longest edge
        key = (kind[e[0]], e[1])
        if key not in labelled or length(e) > length(labelled[key]):
            labelled[key] = e
    for e in edges:
        s, p, o = e
        (x0, y0), (x1, y1) = pos[s], pos[o]
        ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=7, color="#8a8984", linewidth=0.7,
                                     shrinkA=size.get(kind[s], 0.22) * pt, shrinkB=size.get(kind[o], 0.22) * pt, zorder=1))
        if labelled[(kind[s], p)] == e:
            d, ra, rb = length(e), size.get(kind[s], 0.22), size.get(kind[o], 0.22)
            t = (ra + (d - ra - rb) / 2) / d  # middle of the visible part of the edge
            ax.text(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, p, fontsize=6, color=INK_2, style="italic", ha="center", va="center",
                    bbox={"facecolor": SURFACE, "edgecolor": "none", "pad": 0.5}, zorder=2)
    for s, (x, y) in pos.items():
        k, r = kind[s], size.get(kind[s], 0.22)
        flagged = k == "Assessment" and val(s, "status") != "consistent_with_checked_rules"
        ax.add_patch(plt.Circle((x, y), r + (0.1 if flagged else 0), facecolor=colour[k], edgecolor=INK if flagged else SURFACE,
                                linewidth=1.6 if flagged else 1.2, zorder=3))
        if k == "Asset":
            ax.text(x, y, label[s], fontsize=5.8, color="#ffffff", fontweight="bold", ha="center", va="center", linespacing=1.1, zorder=4)
            continue
        ang = math.atan2(y, x)
        if k == "TechnicalClaim":  # above or below the node
            ux, uy = 0, (1 if y > 0 else -1)
        elif k == "EvidenceItem":
            ux, uy = 0, (1 if y > 0 else -1)
        else:  # pushed away from the centre
            ux, uy = math.cos(ang), math.sin(ang)
        gap = r + (0.22 if flagged else 0.1)
        ax.text(x + ux * gap, y + uy * gap, label[s], fontsize=6.4 if k != "Assessment" or flagged else 5.8, color=INK,
                ha="left" if ux > 0.35 else "right" if ux < -0.35 else "center",
                va="bottom" if uy > 0.35 else "top" if uy < -0.35 else "center", linespacing=1.15, zorder=4,
                fontweight="bold" if k == "TechnicalClaim" else "normal",
                bbox={"facecolor": SURFACE, "edgecolor": "none", "pad": 0.3, "alpha": 0.85})
    for i, (k, name, c) in enumerate(KG_TYPES):
        x, y = -5.3 + (i % 2) * 5.4, -5.55 - (i // 2) * 0.38
        ax.add_patch(plt.Circle((x, y), 0.13, facecolor=c, edgecolor=SURFACE))
        ax.text(x + 0.25, y, f"{name} (bev:{k})", fontsize=7, color=INK, va="center")
    fig.savefig(out, facecolor=SURFACE, bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


if __name__ == "__main__":
    out_dir = Path(sys.argv[1])
    out_dir.mkdir(parents=True, exist_ok=True)
    graphs = _kg_graphs()
    stats = kg_stats(graphs)
    (out_dir / "kg_stats.json").write_text(json.dumps(stats, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    kg_schema(out_dir / "kg_luoc_do.png", stats)
    kg_instance(out_dir / "kg_ho_so_r001.png", graphs["test/R-001"])
    print(out_dir / "kg_stats.json")
    for draw, name in ((f1_chart, "bieu_do_f1.png"), (process_diagram, "so_do_quy_trinh.png"),
                       (pipeline_diagram, "so_do_kiem_tra.png"), (model_diagram, "so_do_mo_hinh.png")):
        draw(out_dir / name)
        print("written:", out_dir / name)
