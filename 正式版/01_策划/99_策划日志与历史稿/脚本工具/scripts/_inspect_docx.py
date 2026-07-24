# -*- coding: utf-8 -*-
from pathlib import Path
from docx import Document

ROOT = Path(__file__).resolve().parents[2]

for name in ["存储系统/存储系统.docx", "主菜单/主菜单系统.docx"]:
    p = ROOT / name
    doc = Document(str(p))
    print("=" * 60)
    print(name)
    sec = doc.sections[0]
    print(f"  margins: L={sec.left_margin} R={sec.right_margin} T={sec.top_margin} B={sec.bottom_margin}")
    for i, para in enumerate(doc.paragraphs[:35]):
        style = para.style.name if para.style else "None"
        text = para.text[:100].replace("\n", " ")
        if not text.strip():
            continue
        run = para.runs[0] if para.runs else None
        font = run.font.name if run else None
        size = run.font.size if run else None
        bold = run.font.bold if run else None
        print(f"  [{i:02d}] style={style:20s} font={font} size={size} bold={bold}")
        print(f"       {text}")
