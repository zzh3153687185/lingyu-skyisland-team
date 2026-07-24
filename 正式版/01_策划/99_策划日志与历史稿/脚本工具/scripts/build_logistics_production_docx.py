# -*- coding: utf-8 -*-
"""将物流/生产策划案 Markdown 转为便于续写的 Word（对齐存储系统排版习惯）。"""
from __future__ import annotations

import re
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[1]
LOGISTICS_MD = ROOT / "物流系统" / "物流系统策划案_v1.md"
PRODUCTION_MD = ROOT / "生产系统" / "生产系统策划案_v1.md"
STORAGE_PATCH_MD = ROOT / "存储系统" / "存储系统_物流与生产界限补丁_v1.md"

SZ_TITLE = Pt(22)
SZ_H1 = Pt(16)
SZ_H2 = Pt(14)
SZ_H3 = Pt(12)
SZ_BODY = Pt(12)
SZ_NOTE = Pt(10.5)

FONT = "宋体"
FONT_HEAD = "黑体"


def set_run_font(run, *, name=FONT, size=SZ_BODY, bold=False, color=None):
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)
    run.font.size = size
    run.bold = bold
    if color is not None:
        run.font.color.rgb = color


def set_para_format(p, *, after=6, before=0, line=1.5, first_indent=None):
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    pf.line_spacing = line
    pf.space_after = Pt(after)
    pf.space_before = Pt(before)
    if first_indent is not None:
        pf.first_line_indent = Cm(first_indent)


def shade_cell(cell, hex_color: str = "D9E2F3"):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    # 覆盖已有底纹
    for child in list(tcPr):
        if child.tag == qn("w:shd"):
            tcPr.remove(child)
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), hex_color)
    shd.set(qn("w:val"), "clear")
    tcPr.append(shd)


def set_cell_border(cell):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = OxmlElement("w:tcBorders")
    for edge in ("top", "left", "bottom", "right"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "4")
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), "666666")
        tcBorders.append(el)
    tcPr.append(tcBorders)


def add_rich_runs(paragraph, text: str, *, size=SZ_BODY, base_bold=False):
    """支持行内 **粗体**、`代码`。"""
    pattern = re.compile(r"(\*\*[^*]+\*\*|`[^`]+`)")
    pos = 0
    for m in pattern.finditer(text):
        if m.start() > pos:
            r = paragraph.add_run(text[pos : m.start()])
            set_run_font(r, size=size, bold=base_bold)
        token = m.group(0)
        if token.startswith("**"):
            r = paragraph.add_run(token[2:-2])
            set_run_font(r, size=size, bold=True)
        else:
            r = paragraph.add_run(token[1:-1])
            set_run_font(r, name="Consolas", size=size, bold=False)
            r._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
        pos = m.end()
    if pos < len(text):
        r = paragraph.add_run(text[pos:])
        set_run_font(r, size=size, bold=base_bold)


def add_body(doc, text: str, *, bold=False, size=SZ_BODY, after=6, indent=0):
    p = doc.add_paragraph()
    set_para_format(p, after=after)
    if indent:
        p.paragraph_format.left_indent = Cm(indent)
    add_rich_runs(p, text, size=size, base_bold=bold)
    return p


def add_heading_styled(doc, text: str, level: int):
    # level 0 = 文档标题；1/2/3 = Word 标题
    if level == 0:
        p = doc.add_paragraph()
        set_para_format(p, after=12, before=0)
        r = p.add_run(text)
        set_run_font(r, name=FONT_HEAD, size=SZ_TITLE, bold=True)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        return p
    p = doc.add_heading(text, level=level)
    size = {1: SZ_H1, 2: SZ_H2, 3: SZ_H3}.get(level, SZ_H3)
    for run in p.runs:
        set_run_font(run, name=FONT_HEAD, size=size, bold=True)
    set_para_format(p, after=8, before=14 if level == 1 else 10)
    return p


def add_note(doc, text: str):
    p = doc.add_paragraph()
    set_para_format(p, after=8)
    r = p.add_run("说明：")
    set_run_font(r, size=SZ_NOTE, bold=True, color=RGBColor(0x5B, 0x5B, 0x5B))
    add_rich_runs(p, text.lstrip("> ").strip(), size=SZ_NOTE)
    for run in p.runs[1:]:
        run.font.color.rgb = RGBColor(0x5B, 0x5B, 0x5B)
    return p


def add_todo_banner(doc, text: str = "【续写区】以下条目请直接在 Word 中增补，勿删标题。"):
    p = doc.add_paragraph()
    set_para_format(p, after=8, before=4)
    r = p.add_run(text)
    set_run_font(r, name=FONT_HEAD, size=SZ_BODY, bold=True, color=RGBColor(0xC0, 0x39, 0x2B))
    return p


def add_table(doc, headers: list[str], rows: list[list[str]]):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = "Table Grid"
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = ""
        p = cell.paragraphs[0]
        r = p.add_run(h)
        set_run_font(r, size=SZ_BODY, bold=True)
        shade_cell(cell, "D9E2F3")
        set_cell_border(cell)
    for r_idx, row in enumerate(rows):
        for c_idx, val in enumerate(row):
            cell = table.rows[r_idx + 1].cells[c_idx]
            cell.text = ""
            p = cell.paragraphs[0]
            add_rich_runs(p, val if val is not None else "", size=Pt(10.5))
            set_cell_border(cell)
    doc.add_paragraph()


def parse_table_block(lines: list[str], start: int) -> tuple[list[str], list[list[str]], int]:
    """从 start 解析 markdown 表，返回 headers, rows, next_index。"""
    header_line = lines[start].strip()
    headers = [c.strip() for c in header_line.strip("|").split("|")]
    i = start + 1
    if i < len(lines) and re.match(r"^\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)+\|?$", lines[i].strip()):
        i += 1
    rows = []
    while i < len(lines):
        raw = lines[i].strip()
        if not raw.startswith("|"):
            break
        if re.match(r"^\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)+\|?$", raw):
            i += 1
            continue
        cells = [c.strip() for c in raw.strip("|").split("|")]
        # 对齐列数
        if len(cells) < len(headers):
            cells += [""] * (len(headers) - len(cells))
        rows.append(cells[: len(headers)])
        i += 1
    return headers, rows, i


def strip_md_link(text: str) -> str:
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = text.replace("**", "")
    return text


def convert_md_to_docx(md_path: Path, out_path: Path, *, doc_title: str | None = None):
    lines = md_path.read_text(encoding="utf-8").splitlines()
    doc = Document()

    # 页边距：便于打印与批注
    for section in doc.sections:
        section.top_margin = Cm(2.54)
        section.bottom_margin = Cm(2.54)
        section.left_margin = Cm(2.8)
        section.right_margin = Cm(2.8)

    style = doc.styles["Normal"]
    style.font.name = FONT
    style._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    style.font.size = SZ_BODY

    i = 0
    title_done = False
    in_code = False
    code_buf: list[str] = []

    # 文首续写提示
    tip = doc.add_paragraph()
    set_para_format(tip, after=10)
    r = tip.add_run(
        "编辑提示：左侧「导航」可按标题跳转；标有【待填】/【续写区】处直接往下写；"
        "表格可增行；版本记录见文末。"
    )
    set_run_font(r, size=SZ_NOTE, color=RGBColor(0x66, 0x66, 0x66))

    while i < len(lines):
        raw = lines[i]
        line = raw.rstrip()

        if line.strip().startswith("```"):
            if not in_code:
                in_code = True
                code_buf = []
            else:
                in_code = False
                p = doc.add_paragraph()
                set_para_format(p, after=8)
                p.paragraph_format.left_indent = Cm(0.5)
                r = p.add_run("\n".join(code_buf))
                set_run_font(r, name="Consolas", size=Pt(10))
                r._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
            i += 1
            continue

        if in_code:
            code_buf.append(line)
            i += 1
            continue

        if not line.strip():
            i += 1
            continue

        if line.startswith("> "):
            add_note(doc, line)
            i += 1
            # 连续引用
            while i < len(lines) and lines[i].startswith("> "):
                add_note(doc, lines[i])
                i += 1
            continue

        if line.startswith("# "):
            title = strip_md_link(line[2:].strip())
            if doc_title:
                title = doc_title
            add_heading_styled(doc, title, 0)
            title_done = True
            i += 1
            continue

        if line.startswith("## "):
            add_heading_styled(doc, strip_md_link(line[3:].strip()), 1)
            i += 1
            continue

        if line.startswith("### "):
            add_heading_styled(doc, strip_md_link(line[4:].strip()), 2)
            i += 1
            continue

        if line.startswith("#### "):
            add_heading_styled(doc, strip_md_link(line[5:].strip()), 3)
            i += 1
            continue

        # 分隔线
        if re.match(r"^-{3,}$", line.strip()):
            i += 1
            continue

        # 表格
        if line.strip().startswith("|") and i + 1 < len(lines):
            headers, rows, ni = parse_table_block(lines, i)
            add_table(doc, headers, rows)
            i = ni
            continue

        # 待填勾选
        if line.strip().startswith("- [ ]"):
            text = line.strip()[5:].strip()
            p = doc.add_paragraph()
            set_para_format(p, after=4)
            p.paragraph_format.left_indent = Cm(0.74)
            r = p.add_run("☐ ")
            set_run_font(r, size=SZ_BODY, bold=True, color=RGBColor(0xC0, 0x39, 0x2B))
            add_rich_runs(p, text, size=SZ_BODY)
            i += 1
            continue

        # 无序列表（用正文+项目符号，便于在 Word 中直接改字续写）
        m_ul = re.match(r"^(\s*)[-*]\s+(.+)$", line)
        if m_ul:
            indent_spaces = len(m_ul.group(1).replace("\t", "    "))
            level = indent_spaces // 2
            text = m_ul.group(2).strip()
            p = doc.add_paragraph()
            set_para_format(p, after=4)
            p.paragraph_format.left_indent = Cm(0.74 + level * 0.5)
            r = p.add_run("· ")
            set_run_font(r, size=SZ_BODY)
            add_rich_runs(p, text, size=SZ_BODY)
            i += 1
            continue

        # 有序列表
        m_ol = re.match(r"^(\s*)(\d+)\.\s+(.+)$", line)
        if m_ol:
            indent_spaces = len(m_ol.group(1).replace("\t", "    "))
            level = indent_spaces // 2
            num = m_ol.group(2)
            text = m_ol.group(3).strip()
            p = doc.add_paragraph()
            set_para_format(p, after=4)
            p.paragraph_format.left_indent = Cm(0.74 + level * 0.5)
            r = p.add_run(f"{num}. ")
            set_run_font(r, size=SZ_BODY, bold=True)
            add_rich_runs(p, text, size=SZ_BODY)
            i += 1
            continue

        # 普通段落；若含【待填】加提示色
        text = line.strip()
        if text.startswith("*") and text.endswith("*") and not text.startswith("**"):
            text = text.strip("*")
            p = add_body(doc, text, size=SZ_NOTE)
            for run in p.runs:
                run.italic = True
                run.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
            i += 1
            continue

        if "待填" in text or "【续写" in text:
            p = doc.add_paragraph()
            set_para_format(p, after=6)
            r = p.add_run("◆ ")
            set_run_font(r, size=SZ_BODY, bold=True, color=RGBColor(0xC0, 0x39, 0x2B))
            add_rich_runs(p, text, size=SZ_BODY)
            i += 1
            continue

        add_body(doc, text)
        i += 1

    if not title_done and doc_title:
        # 极少情况
        pass

    # 文末变更表，方便续写记录
    add_heading_styled(doc, "变更记录（续写时请追加一行）", 1)
    add_table(
        doc,
        ["版本号", "变更内容", "变更时间", "作者"],
        [
            ["v1", "初稿（由 Markdown 转入 Word）", "2026-07-23", "策划"],
            ["", "（在此行下方继续填写）", "", ""],
        ],
    )

    out_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out_path))
    print(f"OK -> {out_path}")


def main():
    convert_md_to_docx(
        LOGISTICS_MD,
        ROOT / "物流系统" / "物流系统策划案_v1.docx",
        doc_title="物流系统策划案",
    )
    convert_md_to_docx(
        PRODUCTION_MD,
        ROOT / "生产系统" / "生产系统策划案_v1.docx",
        doc_title="生产系统策划案",
    )
    convert_md_to_docx(
        STORAGE_PATCH_MD,
        ROOT / "存储系统" / "存储系统_物流与生产界限补丁_v1.docx",
        doc_title="存储系统补丁：与物流 / 生产的界限及远期接口",
    )


if __name__ == "__main__":
    main()
