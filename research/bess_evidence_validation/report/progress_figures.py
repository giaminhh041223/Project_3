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


if __name__ == "__main__":
    out_dir = Path(sys.argv[1])
    for draw, name in ((f1_chart, "bieu_do_f1.png"), (process_diagram, "so_do_quy_trinh.png"),
                       (pipeline_diagram, "so_do_kiem_tra.png"), (model_diagram, "so_do_mo_hinh.png")):
        draw(out_dir / name)
        print("written:", out_dir / name)
