# -*- coding: utf-8 -*-
"""核心玩法循环：连续线段 + 白底 --n-- 叠在线上，避免拆线割裂。"""
from __future__ import annotations

import math
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
from matplotlib.font_manager import FontProperties
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt

OUT_DIR = Path(__file__).resolve().parent
OUT_PNG = OUT_DIR / "核心玩法循环图.png"
OUT_DOCX = OUT_DIR / "核心玩法循环图.docx"
FONT_PATH = next(
    p
    for p in [
        r"C:\Windows\Fonts\msyh.ttc",
        r"C:\Windows\Fonts\simhei.ttf",
        r"C:\Windows\Fonts\simsun.ttc",
    ]
    if Path(p).exists()
)
FP = FontProperties(fname=FONT_PATH)


def main() -> None:
    fig, ax = plt.subplots(figsize=(12.2, 9.4), dpi=150)
    ax.set_xlim(0, 1220)
    ax.set_ylim(0, 940)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.patch.set_facecolor("white")

    # 布局：上三同高；发展居中；调控偏左下，右侧留给 9/11
    N = {
        "explore": (210, 700, 140, 68),
        "gather": (610, 700, 140, 68),
        "produce": (1010, 700, 140, 68),
        "develop": (610, 470, 140, 68),
        "regulate": (280, 220, 200, 80),
    }

    black, blue, orange, gray = "#111827", "#1D4ED8", "#C2410C", "#4B5563"

    def edge(k, side, outset=5.0, along=0.5):
        cx, cy, w, h = N[k]
        along = max(0.12, min(0.88, along))
        if side == "L":
            return (cx - w / 2 - outset, cy - h / 2 + h * along)
        if side == "R":
            return (cx + w / 2 + outset, cy - h / 2 + h * along)
        if side == "T":
            return (cx - w / 2 + w * along, cy + h / 2 + outset)
        if side == "B":
            return (cx - w / 2 + w * along, cy - h / 2 - outset)
        raise ValueError(side)

    def draw_box(k, label, fill="#fff", ec="#111", lw=2.0, sub=None):
        cx, cy, w, h = N[k]
        ax.add_patch(
            FancyBboxPatch(
                (cx - w / 2, cy - h / 2),
                w,
                h,
                boxstyle="square,pad=0",
                linewidth=lw,
                edgecolor=ec,
                facecolor=fill,
                zorder=5,
            )
        )
        if sub:
            ax.text(cx, cy + 11, label, ha="center", va="center", fontsize=14, fontproperties=FP, zorder=6)
            ax.text(cx, cy - 13, sub, ha="center", va="center", fontsize=8, fontproperties=FP, color=ec, zorder=6)
        else:
            ax.text(cx, cy, label, ha="center", va="center", fontsize=14, fontproperties=FP, zorder=6)

    def sample_arc(p0, p1, rad, n=96):
        x0, y0 = p0
        x1, y1 = p1
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        dx, dy = x1 - x0, y1 - y0
        length = math.hypot(dx, dy) or 1
        nx, ny = -dy / length, dx / length
        c = (mx + nx * rad * length * 0.85, my + ny * rad * length * 0.85)
        pts = []
        for i in range(n + 1):
            t = i / n
            u = 1 - t
            pts.append(
                (
                    u * u * x0 + 2 * u * t * c[0] + t * t * x1,
                    u * u * y0 + 2 * u * t * c[1] + t * t * y1,
                )
            )
        return pts

    def arrowhead(p_from, p_to, color, size=9):
        x1, y1 = p_from
        x2, y2 = p_to
        ang = math.atan2(y2 - y1, x2 - x1)
        a1, a2 = ang + math.radians(155), ang - math.radians(155)
        ax.fill(
            [x2, x2 + size * math.cos(a1), x2 + size * math.cos(a2)],
            [y2, y2 + size * math.sin(a1), y2 + size * math.sin(a2)],
            color=color,
            zorder=4,
        )

    def link(
        num,
        a_side,
        b_side,
        a,
        b,
        color,
        rad=0.0,
        lw=1.8,
        ls="-",
        mark_t=0.5,
        a_along=0.5,
        b_along=0.5,
    ):
        p0 = edge(a, a_side, along=a_along)
        p1 = edge(b, b_side, along=b_along)
        pts = sample_arc(p0, p1, rad, n=100)

        # 整条连续线，不拆段
        xs, ys = zip(*pts)
        ax.plot(xs, ys, color=color, lw=lw, ls=ls, solid_capstyle="round", zorder=2)
        arrowhead(pts[-4], pts[-1], color)

        # 白底编号叠在线中点，遮住一小段线，视觉上像 --n-- 嵌在线上
        i = int(round(mark_t * (len(pts) - 1)))
        i = max(3, min(len(pts) - 4, i))
        mx, my = pts[i]
        tx0, ty0 = pts[i - 2]
        tx1, ty1 = pts[i + 2]
        ang = math.degrees(math.atan2(ty1 - ty0, tx1 - tx0))
        if ang > 90:
            ang -= 180
        elif ang < -90:
            ang += 180

        ax.text(
            mx,
            my,
            f"--{num}--",
            ha="center",
            va="center",
            fontsize=7.5,
            fontproperties=FP,
            color=color,
            fontweight="bold",
            rotation=ang,
            rotation_mode="anchor",
            # 紧贴文字的白底，只盖住线宽，避免大块空白造成“割裂感”
            bbox=dict(boxstyle="square,pad=0.02", fc="white", ec="none"),
            zorder=8,
        )

    draw_box("explore", "探索")
    draw_box("gather", "采集")
    draw_box("produce", "生产")
    draw_box("develop", "发展")
    draw_box("regulate", "调控", fill="#FFF7ED", ec=orange, lw=2.5, sub="速度 · 布局 · 客制化")

    # 1-2 资源
    link(1, "R", "L", "explore", "gather", black, 0, 2.2)
    link(2, "R", "L", "gather", "produce", black, 0, 2.2)

    # 3-5 经验
    link(3, "B", "L", "explore", "develop", gray, 0.22, 1.55, a_along=0.28, b_along=0.6)
    # 4 靠右竖直，给左侧留给 13
    link(4, "B", "T", "gather", "develop", gray, 0, 1.55, a_along=0.86, b_along=0.86)
    # 5 进发展右侧偏上；6 从发展右侧偏下出，避免贴在一起
    link(5, "B", "R", "produce", "develop", gray, -0.22, 1.55, a_along=0.3, b_along=0.32)
    link(6, "R", "B", "develop", "produce", blue, -0.34, 1.9, a_along=0.72, b_along=0.45)

    # 7-8 上方
    link(7, "T", "T", "produce", "explore", blue, -0.42, 1.6, mark_t=0.4, a_along=0.28, b_along=0.55)
    link(8, "T", "T", "produce", "gather", blue, -0.2, 1.6, mark_t=0.5, a_along=0.75, b_along=0.75)

    # 9/11 右侧外通道，rad 不同
    link(9, "B", "R", "produce", "regulate", orange, -0.5, 1.55, mark_t=0.38, a_along=0.82, b_along=0.35)
    link(11, "R", "B", "regulate", "produce", orange, -0.58, 1.55, mark_t=0.62, a_along=0.75, b_along=0.92)

    # 10 偏右
    link(10, "B", "T", "develop", "regulate", orange, -0.28, 1.5, a_along=0.88, b_along=0.9)

    # 12 最左
    link(12, "L", "B", "regulate", "explore", gray, 0.12, 1.35, ls="--", mark_t=0.42, a_along=0.5, b_along=0.22)

    # 13 接到采集左侧中部，整条走中轴左侧，不碰 4
    link(13, "T", "L", "regulate", "gather", gray, 0.08, 1.35, ls="--", mark_t=0.48, a_along=0.22, b_along=0.45)

    ax.text(610, 880, "核心玩法循环", ha="center", va="center", fontsize=17, fontproperties=FP)

    ax.add_patch(Rectangle((40, 20), 1140, 145, linewidth=1, edgecolor="#E5E7EB", facecolor="#FAFAFA", zorder=1))
    ax.text(55, 148, "编号说明（线上 --n-- 对应下表）", ha="left", va="center", fontsize=11, fontproperties=FP)

    legend = [
        (1, "探索→采集：发现可采的资源与生物", black),
        (2, "采集→生产：交出原材料", black),
        (3, "探索→发展：探索获得经验", gray),
        (4, "采集→发展：采集获得经验", gray),
        (5, "生产→发展：生产获得经验与关键产物", gray),
        (6, "发展→生产：解锁更多可制造内容", blue),
        (7, "生产→探索：装备提升战斗/行动力", blue),
        (8, "生产→采集：工具提升采集能力", blue),
        (9, "生产→调控：产出调控用辅助物", orange),
        (10, "发展→调控：科技扩大可调控空间", orange),
        (11, "调控→生产：调节速度与布局，提高效率", orange),
        (12, "调控→探索：客制化装备，影响探索表现", gray),
        (13, "调控→采集：客制化工具，影响采集表现", gray),
    ]
    for i, (num, text, color) in enumerate(legend):
        col = 0 if i < 7 else 1
        row = i if i < 7 else i - 7
        x = 60 + col * 560
        y = 128 - row * 15
        ax.text(x, y, f"--{num}--", ha="left", va="center", fontsize=8, fontproperties=FP, color=color, fontweight="bold")
        ax.text(x + 50, y, text, ha="left", va="center", fontsize=8, fontproperties=FP, color="#374151")

    fig.savefig(OUT_PNG, dpi=150, bbox_inches="tight", facecolor="white", pad_inches=0.12)
    plt.close(fig)
    print("saved", OUT_PNG)

    doc = Document()
    p = doc.add_paragraph("核心玩法循环")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.runs[0].bold = True
    p.runs[0].font.size = Pt(16)
    pic = doc.add_paragraph()
    pic.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pic.add_run().add_picture(str(OUT_PNG), width=Inches(6.2))
    doc.add_paragraph("线上编号形如 --1--（白底叠在连续线上），含义见底部说明。")
    doc.save(OUT_DOCX)
    print("saved", OUT_DOCX)


if __name__ == "__main__":
    main()
