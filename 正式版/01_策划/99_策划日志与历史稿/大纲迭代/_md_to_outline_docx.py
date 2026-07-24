# -*- coding: utf-8 -*-
"""将大纲 v5 写入 Word，并在「核心玩法」插入美化版循环图。"""
from __future__ import annotations

from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

BASE = Path(r"C:\Users\97216\Desktop\工作相关\工作文件\修仙项目\策划案\策划文档\策划日志")
MD = BASE / "灵域天空岛游戏大纲_修改版_v5.md"
IMG = BASE / "核心玩法循环-美化版.png"
OUT = BASE / "灵域天空岛游戏大纲_修改版_v5.docx"


def set_run_font(run, name="微软雅黑", size=11, bold=False):
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)
    run.font.size = Pt(size)
    run.bold = bold


def add_para(doc, text, *, style=None, size=11, bold=False, space_after=6):
    p = doc.add_paragraph(style=style) if style else doc.add_paragraph()
    run = p.add_run(text)
    set_run_font(run, size=size, bold=bold)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    return p


def main() -> None:
    if not IMG.exists():
        raise SystemExit(f"missing image: {IMG}")

    lines = MD.read_text(encoding="utf-8").splitlines()
    doc = Document()

    # 默认正文字体
    style = doc.styles["Normal"]
    style.font.name = "微软雅黑"
    style._element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")
    style.font.size = Pt(11)

    i = 0
    while i < len(lines):
        line = lines[i]
        raw = line.rstrip()

        # 跳过旧的图引用与 Word 提示
        if raw.startswith("![核心玩法循环]"):
            i += 1
            continue
        if raw.startswith(">"):
            i += 1
            continue

        if raw.startswith("# "):
            p = doc.add_heading(raw[2:].strip(), level=0)
            for run in p.runs:
                set_run_font(run, size=18, bold=True)
            i += 1
            continue

        if raw.startswith("## "):
            title = raw[3:].strip()
            p = doc.add_heading(title, level=1)
            for run in p.runs:
                set_run_font(run, size=14, bold=True)

            # 在「核心玩法」标题后插入美化版图
            if title.rstrip("：") == "核心玩法" or title == "核心玩法：":
                pic = doc.add_paragraph()
                pic.alignment = WD_ALIGN_PARAGRAPH.CENTER
                pic.add_run().add_picture(str(IMG), width=Inches(6.3))
                cap = doc.add_paragraph()
                cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                r = cap.add_run("图：核心玩法循环（美化版）")
                set_run_font(r, size=9)
                r.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)
            i += 1
            continue

        if raw.startswith("### "):
            p = doc.add_heading(raw[4:].strip(), level=2)
            for run in p.runs:
                set_run_font(run, size=12, bold=True)
            i += 1
            continue

        if not raw.strip():
            i += 1
            continue

        # 粗体行 **xxx**
        if raw.startswith("**") and raw.endswith("**") and raw.count("**") == 2:
            add_para(doc, raw.strip("*"), size=11, bold=True, space_after=4)
            i += 1
            continue

        # 列表项
        if raw.startswith("- "):
            p = doc.add_paragraph(style="List Bullet")
            run = p.add_run(raw[2:])
            set_run_font(run, size=11)
            i += 1
            continue

        # 斜体注释
        if raw.startswith("*") and raw.endswith("*") and not raw.startswith("**"):
            add_para(doc, raw.strip("*"), size=10, space_after=6)
            i += 1
            continue

        add_para(doc, raw, size=11, space_after=6)
        i += 1

    doc.save(OUT)
    print("saved", OUT)


if __name__ == "__main__":
    main()
