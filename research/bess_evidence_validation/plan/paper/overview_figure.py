"""One-page visual overview of the paper track (branch B), drawn from the project's own files.

    python plan/paper/overview_figure.py          # writes plan/paper/tong_quan_nhanh_B.png

Data panels read committed extracts: v3_spike/out/cells_summary.csv (Severson batch
2018-02-20) and plan/paper/data/isu_group_conditions.csv (ISU-ILCC Appendix A1).
Text facts come from PAPER_PLAN_2026-11-11.md, PREREG_DRAFT.md, reports/R1 sections 7-8,
admissible_sources.csv (count_admissible.py) and report/cell_extension_numbers.py.
AI-assisted; no human review.
"""
from __future__ import annotations

import csv
import statistics
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402

HERE = Path(__file__).resolve().parent
BRANCH = HERE.parents[1]
OUT = HERE / "tong_quan_nhanh_B.png"

# reference palette (light), categorical order
BLUE, ORANGE, AQUA, YELLOW, MAGENTA, GREEN, VIOLET, RED = (
    "#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300", "#6250d6", "#e34948")
INK, INK2, MUTED, GRID, PAGE = "#0b0b0b", "#52514e", "#8a8984", "#e4e3df", "#fbfaf7"
TINT = {BLUE: "#eaf1fb", ORANGE: "#fdeee7", AQUA: "#e6f6f0", VIOLET: "#efedfb", YELLOW: "#fdf4e0", RED: "#fbeaea",
        GREEN: "#e6f3e6"}

plt.rcParams.update({"font.family": "Segoe UI", "font.size": 11, "text.color": INK,
                     "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2})

fig = plt.figure(figsize=(20, 15.2), dpi=150, facecolor=PAGE)
W, H = 20.0, 15.2  # work in inches: helpers below place boxes in figure inches


def box(x, y, w, h, color, title=None, title_size=14):
    """Card at (x, y) bottom-left in inches; returns an axes covering it for free drawing."""
    ax = fig.add_axes([x / W, y / H, w / W, h / H])
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.axis("off")
    ax.add_patch(FancyBboxPatch((0.03, 0.03), w - 0.06, h - 0.06, boxstyle="round,pad=0,rounding_size=0.12",
                                facecolor="white", edgecolor=color, linewidth=1.6))
    ax.add_patch(FancyBboxPatch((0.03, h - 0.5), w - 0.06, 0.47, boxstyle="round,pad=0,rounding_size=0.12",
                                facecolor=TINT.get(color, "#f0f0f0"), edgecolor="none"))
    if title:
        ax.text(0.25, h - 0.27, title, fontsize=title_size, fontweight="bold", color=color, va="center")
    return ax


def lines(ax, x, y, items, size=10.5, gap=0.29, color=INK, bullet_color=None):
    for i, t in enumerate(items):
        if bullet_color and t.startswith("  "):
            ax.text(x + 0.15, y - i * gap, t.strip(), fontsize=size, color=color, va="center")
        elif bullet_color:
            ax.add_patch(plt.Circle((x, y - i * gap + 0.02), 0.045, color=bullet_color))
            ax.text(x + 0.15, y - i * gap, t, fontsize=size, color=color, va="center")
        else:
            ax.text(x, y - i * gap, t, fontsize=size, color=color, va="center")


# ---------------------------------------------------------------- banner
ban = fig.add_axes([0, (H - 1.55) / H, 1, 1.55 / H])
ban.axis("off")
ban.set_xlim(0, W)
ban.set_ylim(0, 1.55)
ban.add_patch(plt.Rectangle((0, 0), W, 1.55, color=BLUE))
ban.text(0.45, 1.0, "Nhánh nghiên cứu mở rộng: tuổi thọ pin thay đổi bao nhiêu khi đổi cách định nghĩa?",
         fontsize=24, fontweight="bold", color="white", va="center")
ban.text(0.45, 0.45, "Hướng bài báo năm 2027, tách khỏi sản phẩm môn học  |  trước 31/12/2026 dùng tối đa một phần ba "
         "thời gian  |  trạng thái ngày 19/11/2026: đang chuẩn bị, chưa chạy phân tích chính",
         fontsize=13, color="white", va="center")

# ---------------------------------------------------------------- row 1
y1, h1 = 10.55, 3.35
a = box(0.3, y1, 6.1, h1, BLUE, "Câu hỏi nghiên cứu")
a.text(0.25, h1 - 0.85, "Cùng một bộ dữ liệu lão hóa cell, nếu đổi cách định\nnghĩa \"hết tuổi thọ\" thì:",
       fontsize=11.5, va="top")
lines(a, 0.35, h1 - 1.72, [
    "số chu kỳ tuổi thọ lệch bao nhiêu?",
    "kết luận \"phát biểu của hãng đúng hay sai\" có đổi không?",
    "mức lệch đó lớn hay nhỏ so với độ chênh tự nhiên",
    "    giữa các cell giống hệt nhau chạy cùng điều kiện?",
], size=11, gap=0.3, bullet_color=BLUE)
a.text(0.25, 0.32, "Xuất phát từ sản phẩm môn học: claim tuổi thọ là loại quan trọng nhất\n"
       "nhưng chưa kiểm được, vì kết luận phụ thuộc mạnh vào định nghĩa.", fontsize=9.8, color=INK2, va="center")

b = box(6.6, y1, 7.0, h1, ORANGE, "Ba nhóm lựa chọn sẽ được thay đổi (mỗi lần một trục)")
groups = [
    (ORANGE, "Định nghĩa", ["mẫu số dung lượng: danh định", "  hay đo ban đầu", "chu kỳ tham chiếu",
                             "ngưỡng hết tuổi thọ 80%, 85%", "dung lượng hay năng lượng"]),
    (VIOLET, "Điều kiện đo", ["tốc độ đo định kỳ C/5, C/2", "nhiệt độ thử",
                              "(báo riêng: đây là khác biệt", "vật lý, không phải định nghĩa)"]),
    (AQUA, "Cách ước lượng", ["nội suy điểm cắt ngưỡng", "độ thưa của điểm đo", "làm trơn đường cong",
                              "xử lý cell dừng sát ngưỡng"]),
]
for i, (c, name, items) in enumerate(groups):
    gx = 0.25 + i * 2.27
    b.add_patch(FancyBboxPatch((gx, 0.25), 2.12, h1 - 0.95, boxstyle="round,pad=0,rounding_size=0.1",
                               facecolor=TINT[c], edgecolor=c, linewidth=1.2))
    b.text(gx + 1.06, h1 - 0.95, name, fontsize=12, fontweight="bold", color=c, ha="center", va="center")
    lines(b, gx + 0.12, h1 - 1.4, items, size=9.6, gap=0.33)

c = box(13.8, y1, 5.9, h1, VIOLET, "So với hai công trình gần nhất (đã đọc toàn văn)")
c.text(0.25, h1 - 0.8, "Preger và cộng sự, 2026", fontsize=11.5, fontweight="bold", color=VIOLET, va="center")
lines(c, 0.25, h1 - 1.1, ["12 bộ dữ liệu, nhưng chỉ đổi một trục: dung lượng hay năng lượng;",
                          "ngưỡng 80% cố định, không so với độ chênh giữa các cell lặp."], size=9.8, gap=0.27)
c.text(0.25, h1 - 1.75, "Lecu và cộng sự, 2026", fontsize=11.5, fontweight="bold", color=VIOLET, va="center")
lines(c, 0.25, h1 - 2.05, ["276 cell, một loại cell A123; đã đánh dấu \"không so được\" và",
                           "tính tuổi thọ theo hai mẫu số trên bộ Severson."], size=9.8, gap=0.27)
c.add_patch(FancyBboxPatch((0.2, 0.18), 5.5, 0.62, boxstyle="round,pad=0,rounding_size=0.08",
                           facecolor=TINT[GREEN], edgecolor=GREEN, linewidth=1))
c.text(0.35, 0.49, "Khoảng trống còn lại: nhiều trục, nhiều bộ dữ liệu và loại hóa học,\n"
       "so với độ chênh giữa các cell lặp, tuổi thọ báo dạng khoảng.", fontsize=9.8, color=GREEN, va="center")

# ---------------------------------------------------------------- row 2: data
y2, h2 = 5.85, 4.45
d = box(0.3, y2, 6.1, h2, AQUA, "Dữ liệu (không gộp các bộ với nhau)")
cards = [
    (BLUE, "Severson 2019", "cell A123 LFP 1,1 Ah", "đọc từ file gốc 131 cell (2 đợt + đợt bổ sung)",
     "đợt thứ 3: file tải về bị thiếu, cần tải lại"),
    (ORANGE, "Iowa (ISU-ILCC)", "251 cell NMC 250 mAh, 30 °C", "63 nhóm điều kiện sạc, xả, độ sâu xả",
     "đo dung lượng định kỳ ở C/5 và C/2"),
    (VIOLET, "Oxford", "8 cell Kokam 740 mAh, 40 °C", "đo đặc tính sau mỗi 100 chu kỳ",
     "519 lần đo; chỉ dùng để mô tả"),
    (GREEN, "Bộ xác nhận (chưa mở)", "Samsung INR18650-25R, 28 cell", "chỉ tải và mở sau khi khóa kế hoạch",
     "phân tích, để kiểm tra kết quả"),
]
for i, (col, name, l1, l2, l3) in enumerate(cards):
    cy = h2 - 0.75 - i * 0.92
    d.add_patch(FancyBboxPatch((0.2, cy - 0.78), 0.12, 0.78, boxstyle="round,pad=0,rounding_size=0.04",
                               facecolor=col, edgecolor="none"))
    d.text(0.45, cy - 0.08, name, fontsize=11.5, fontweight="bold", color=col, va="center")
    lines(d, 0.45, cy - 0.33, [l1 + "; " + l2, l3], size=9.4, gap=0.24, color=INK2)

# real fade curve, Severson cell 0
rows = [r for r in csv.DictReader(open(BRANCH / "v3_spike/out/cells_summary.csv", encoding="utf-8"))]
cell = sorted(((int(r["cycle"]), float(r["qdischarge"])) for r in rows if r["cell_index"] == "0"))
ref3 = statistics.mean(q for c_, q in cell if c_ <= 3)


def eol(ref, thr):
    return next(c_ for c_, q in cell if q / ref < thr)


ax = fig.add_axes([7.3 / W, (y2 + 0.95) / H, 6.1 / W, (h2 - 1.75) / H])
fig.text(6.65 / W, (y2 + h2 - 0.3) / H, "Ví dụ thật: một cell Severson, bốn cách định nghĩa cho bốn tuổi thọ",
         fontsize=13, fontweight="bold", color=ORANGE, va="center")
cyc, q = zip(*cell)
ax.plot(cyc, q, color=INK2, linewidth=1.6, zorder=2)
eols = []
marks = [(1.1, 0.80, BLUE, "80% danh định"), (ref3, 0.80, AQUA, "80% đo ban đầu"),
         (1.1, 0.85, ORANGE, "85% danh định"), (ref3, 0.85, VIOLET, "85% đo ban đầu")]
for ref, thr, col, lab in marks:
    n = eol(ref, thr)
    ax.hlines(ref * thr, 310, max(cyc) + 20, color=col, linewidth=0.9, linestyle=(0, (4, 3)), zorder=1)
    ax.scatter([n], [dict(cell)[n]], s=70, color=col, edgecolor="white", linewidth=1.5, zorder=3)
    eols.append((lab, n, col))
ax.set_xlabel("chu kỳ", fontsize=10)
ax.set_ylabel("dung lượng xả (Ah)", fontsize=10)
ax.text(12, 0.955, "Ngưỡng và mẫu số          tuổi thọ", fontsize=9.6, color=INK2, fontweight="bold", va="center")
for k, (lab, n, col) in enumerate(eols):
    ax.scatter([20], [0.935 - k * 0.019], s=55, color=col, edgecolor="white", linewidth=1.2, zorder=3)
    ax.text(35, 0.935 - k * 0.019, lab, fontsize=9.6, color=INK, va="center")
    ax.text(285, 0.935 - k * 0.019, f"chu kỳ {n}", fontsize=9.6, color=col, fontweight="bold", va="center", ha="right")
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.grid(True, color=GRID, linewidth=0.7)
ax.set_xlim(0, max(cyc) + 20)
ax.set_ylim(0.84, 1.12)
fig.text(6.85 / W, (y2 + 0.22) / H, f"Dung lượng chu kỳ đầu {cell[0][1]:.3f}".replace(".", ",") + f" Ah gần như bằng danh định 1,1 Ah, nên đổi mẫu số "
         "chỉ lệch 1 chu kỳ;\nđổi ngưỡng 80% sang 85% lệch 23 đến 24 chu kỳ.", fontsize=9.6, color=INK2, va="center")
deco = box(6.6, y2, 7.0, h2, ORANGE)
deco.set_zorder(-1)

# ISU 63 conditions
iso = [r for r in csv.DictReader(open(HERE / "data/isu_group_conditions.csv", encoding="utf-8"))]
ax2 = fig.add_axes([14.55 / W, (y2 + 0.95) / H, 4.95 / W, (h2 - 1.75) / H])
fig.text(13.95 / W, (y2 + h2 - 0.3) / H, "Bộ Iowa: 63 nhóm điều kiện thử", fontsize=13, fontweight="bold",
         color=ORANGE, va="center")
sc = ax2.scatter([float(r["charge_c_rate"]) for r in iso], [float(r["discharge_c_rate"]) for r in iso],
                 s=[float(r["mean_dod_pct"]) * 2.2 for r in iso], color=ORANGE, alpha=0.55, edgecolor="white",
                 linewidth=1)
ax2.set_xlabel("tốc độ sạc (C)", fontsize=10)
ax2.set_ylabel("tốc độ xả (C)", fontsize=10)
for s in ("top", "right"):
    ax2.spines[s].set_visible(False)
ax2.grid(True, color=GRID, linewidth=0.7)
fig.text(14.05 / W, (y2 + 0.22) / H, "Mỗi chấm là một nhóm 3 đến 4 cell lặp, chấm càng to thì độ sâu xả\n"
         "càng lớn. Các nhóm này dùng để đo độ chênh tự nhiên giữa cell.", fontsize=9.6, color=INK2, va="center")
deco2 = box(13.8, y2, 5.9, h2, ORANGE)
deco2.set_zorder(-1)

# ---------------------------------------------------------------- row 3
y3, h3 = 2.0, 3.6
e = box(0.3, y3, 6.1, h3, RED, "Kết quả sơ bộ (đợt Severson, 39 cell chạm ngưỡng)")
bars = [("Đổi mẫu số dung lượng", 2, BLUE), ("Đổi ngưỡng 80% sang 85%", 26.5, ORANGE)]
for i, (lab, v, col) in enumerate(bars):
    by = h3 - 1.15 - i * 0.85
    e.text(0.25, by + 0.28, lab, fontsize=10.5, color=INK, va="center")
    e.add_patch(FancyBboxPatch((0.25, by - 0.12), max(v / 30 * 3.4, 0.08), 0.26,
                               boxstyle="round,pad=0,rounding_size=0.04", facecolor=col, edgecolor="none"))
    e.text(0.35 + max(v / 30 * 3.4, 0.08), by + 0.01,
           "trung vị 2 chu kỳ, tối đa 35" if i == 0 else "trung vị 26 đến 27 chu kỳ", fontsize=10,
           color=col, fontweight="bold", va="center")
lines(e, 0.25, 1.1, ["Bộ Iowa: 251 cell, 2 đến 80 lần đo định kỳ mỗi cell (trung vị 19),",
                     "dung lượng ở C/5 giảm trung vị 52,79%.",
                     "Đây là số thăm dò trên dữ liệu phát triển, chưa phải kết quả chính."],
      size=9.6, gap=0.29, color=INK2)

f = box(6.6, y3, 7.0, h3, VIOLET, "Giả thuyết viết sẵn trước khi phân tích (bản nháp)")
hyps = [
    ("1", "Độ lệch tuổi thọ do định nghĩa (không tính đổi ngưỡng) đáng kể:",
     "ít nhất 10% số cell lệch từ 5% trở lên, ở ít nhất 2 trong 3 bộ dữ liệu."),
    ("2", "Có ít nhất một trục gây lệch lớn hơn độ chênh tự nhiên giữa các",
     "cell lặp, với cận dưới khoảng tin cậy 95% vẫn lớn hơn, ở 2 bộ dữ liệu."),
    ("3", "Ngưỡng tuổi thọ: chỉ mô tả (đường tuổi thọ theo ngưỡng, thứ hạng),",
     "không coi là phát hiện vì đây là hệ quả hiển nhiên."),
    ("4", "Trên bộ xác nhận, kết quả nằm trong vùng dự đoán từ dữ liệu",
     "phát triển (vùng này chốt trước khi khóa kế hoạch)."),
]
for i, (n, t1, t2) in enumerate(hyps):
    hy = h3 - 0.95 - i * 0.68
    f.add_patch(plt.Circle((0.42, hy - 0.1), 0.2, color=VIOLET))
    f.text(0.42, hy - 0.1, n, fontsize=11, fontweight="bold", color="white", ha="center", va="center")
    f.text(0.8, hy, t1, fontsize=9.8, va="center")
    f.text(0.8, hy - 0.24, t2, fontsize=9.8, va="center", color=INK2)

g = box(13.8, y3, 5.9, h3, GREEN, "Tiến độ chuẩn bị")
steps = [
    (True, "Đọc toàn văn hai bài gần nhất, xác định khoảng trống"),
    (None, "Bảng nguồn định nghĩa: 18/28 lựa chọn đủ 2 nguồn (64%)"),
    (True, "Bảng điều kiện 63 nhóm Iowa, khớp 251 cell"),
    (True, "Bộ đọc Severson từ file gốc có kiểm mã băm"),
    (True, "Bản nháp kế hoạch phân tích đăng ký trước"),
    (False, "Chuyên gia pin xác nhận danh sách định nghĩa"),
    (False, "Tải lại đợt Severson thứ 3; cho phép tải bộ xác nhận"),
]
for i, (state, t) in enumerate(steps):
    sy = h3 - 0.88 - i * 0.37
    col = GREEN if state else (YELLOW if state is None else RED)
    g.add_patch(FancyBboxPatch((0.25, sy - 0.11), 0.22, 0.22, boxstyle="round,pad=0,rounding_size=0.05",
                               facecolor=col, edgecolor="none"))
    g.text(0.36, sy, "✓" if state else ("…" if state is None else "!"), fontsize=9, color="white",
           ha="center", va="center", fontweight="bold", fontname="Segoe UI Symbol")
    g.text(0.62, sy, t, fontsize=9.8, va="center")
g.text(0.25, 0.22, "Xanh: xong  |  Vàng: đang làm, mục tiêu 70%  |  Đỏ: chờ", fontsize=8.8, color=MUTED,
       va="center")

# ---------------------------------------------------------------- row 4: timeline
t = fig.add_axes([0.3 / W, 0.2 / H, 19.4 / W, 1.6 / H])
t.set_xlim(0, 19.4)
t.set_ylim(0, 1.6)
t.axis("off")
phases = [
    ("11-12/2026", "Chuẩn bị: bảng nguồn, dữ liệu,\ntìm chuyên gia (tối đa 1/3 thời gian)", AQUA),
    ("01/2027", "Viết công cụ phân tích mới;\nchạy trên dữ liệu phát triển", BLUE),
    ("02/2027", "Khóa kế hoạch;\nchạy trên bộ xác nhận", VIOLET),
    ("03/2027", "Gói tái lập, viết bài;\nnghiên cứu điển hình nếu còn giá trị", ORANGE),
    ("04/2027", "Hoàn thiện và nộp", GREEN),
]
pw = 13.6 / len(phases)
for i, (when, what, col) in enumerate(phases):
    x0 = i * pw
    t.add_patch(FancyBboxPatch((x0 + 0.04, 0.95), pw - 0.18, 0.5, boxstyle="round,pad=0,rounding_size=0.1",
                               facecolor=col, edgecolor="none"))
    t.text(x0 + pw / 2 - 0.05, 1.2, when, fontsize=12, fontweight="bold", color="white", ha="center", va="center")
    t.text(x0 + pw / 2 - 0.05, 0.45, what, fontsize=9.6, color=INK, ha="center", va="center")
t.add_patch(FancyBboxPatch((13.75, 0.05), 5.6, 1.45, boxstyle="round,pad=0,rounding_size=0.1",
                           facecolor=TINT[RED], edgecolor=RED, linewidth=1.2))
t.text(13.95, 1.22, "Điều kiện dừng hoặc hạ mục tiêu", fontsize=11.5, fontweight="bold", color=RED, va="center")
lines(t, 13.95, 0.88, ["Xuất hiện bài tương đương: dừng hướng bài báo.",
                       "Chưa có chuyên gia pin trước 31/01/2027: hạ xuống",
                       "bài mô tả dữ liệu hoặc báo cáo kỹ thuật."], size=9.6, gap=0.27)

fig.savefig(OUT, facecolor=PAGE)
print(OUT)
