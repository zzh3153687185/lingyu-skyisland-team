# -*- coding: utf-8 -*-
"""按《存储系统策划案》格式生成《玩家操作》《地形设计》Word 文档。"""
from __future__ import annotations

from pathlib import Path

from docx import Document
from docx.enum.text import WD_LINE_SPACING
from docx.oxml.ns import qn
from docx.shared import Pt, Cm

ROOT = Path(__file__).resolve().parents[2]
TEMPLATE = ROOT / "存储系统" / "存储系统.docx"

SZ_TITLE = Pt(26)
SZ_H1 = Pt(16)
SZ_BODY = Pt(12)
SZ_TOC = Pt(16)


def set_east_asia_font(run, name: str = "宋体"):
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)


def apply_para_format(para, line_spacing=1.5, space_after=Pt(6)):
    pf = para.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    pf.line_spacing = line_spacing
    pf.space_after = space_after
    pf.first_line_indent = Cm(0)


def add_run_para(doc, text: str, style: str = "Normal", bold: bool = False, size=SZ_BODY, indent_cm=0):
    p = doc.add_paragraph(style=style)
    apply_para_format(p)
    if indent_cm:
        p.paragraph_format.left_indent = Cm(indent_cm)
    run = p.add_run(text)
    run.bold = bold
    run.font.size = size
    set_east_asia_font(run)
    return p


def add_title(doc, text: str):
    p = add_run_para(doc, text, size=SZ_TITLE, bold=True)
    p.paragraph_format.space_after = Pt(12)
    return p


def add_h1(doc, text: str):
    p = add_run_para(doc, text, size=SZ_H1, bold=True)
    p.paragraph_format.space_before = Pt(12)
    return p


def add_label(doc, text: str):
    return add_run_para(doc, text, bold=True)


def add_list_item(doc, text: str, indent_cm: float = 0.74):
    p = doc.add_paragraph(style="List Paragraph")
    apply_para_format(p)
    p.paragraph_format.left_indent = Cm(indent_cm)
    run = p.add_run(text)
    run.font.size = SZ_BODY
    set_east_asia_font(run)
    return p


def clear_document_body(doc: Document):
    body = doc.element.body
    for child in list(body):
        if child.tag.endswith("}p") or child.tag.endswith("}tbl"):
            body.remove(child)


def load_template(path: Path) -> Document:
    doc = Document(str(path))
    clear_document_body(doc)
    return doc


def build_player_ops() -> Document:
    doc = load_template(TEMPLATE)

    add_title(doc, "玩家操作策划案")

    add_run_para(doc, "目录", size=SZ_TOC, bold=True)
    for line in [
        "1. 玩家操作概述",
        "   1.1 设计目的",
        "   1.2 设计概述",
        "   1.3 系统流程",
        "2. 玩家操作名词解释",
        "   2.1 操作类",
        "   2.2 状态类",
        "   2.3 消耗类",
        "3. 玩家操作规则",
        "   3.1 系统定义",
        "   3.2 系统规则",
        "   3.3 界面规则",
    ]:
        add_run_para(doc, line)

    add_h1(doc, "一、玩家操作概述")
    add_label(doc, "1.设计目的：")
    add_list_item(doc, "目的1：使玩家能够在游戏场景内自由移动并与场景物体交互")
    add_list_item(doc, "支撑规则1：玩家可通过方向键在场景内上下左右移动，镜头跟随玩家移动")
    add_list_item(doc, "支撑规则2：玩家可通过鼠标左键对地块进行点击操作，对可破坏覆盖层进行挖掘")
    add_list_item(doc, "支撑规则3：玩家进行移动、采集等基础操作时，均会持续消耗灵力")
    add_list_item(doc, "目的2：使玩家能够使用手持物品并切换当前使用的物品")
    add_list_item(doc, "支撑规则1：玩家拥有9格操作栏，可通过数字键1-9切换当前手持物品")
    add_list_item(doc, "支撑规则2：玩家静止时，在角色身旁显示当前手持物品图标")
    add_list_item(doc, "支撑规则3：角色因穿戴装备（手持物品也算穿戴）导致形象发生变化")
    add_list_item(doc, "目的3：使玩家能够通过破坏场景物体获取物品")
    add_list_item(doc, "支撑规则1：覆盖层被破坏后，在地块处产生掉落物")
    add_list_item(doc, "支撑规则2：玩家在靠近掉落物时自动拾取到操作栏；操作栏已满则拾取到储物袋；储物袋已满或无储物袋则无法拾取")
    add_list_item(doc, "支撑规则3：覆盖层根据硬度需要多次点击方可破坏完成")

    add_label(doc, "2.设计概述：")
    add_list_item(doc, "移动操作：方向键控制四方向移动，移动时播放四方向行走动画；遇水域时无法向水域内移动")
    add_list_item(doc, "挖掘操作：左键点击地块触发挖掘，角色进入挖掘准备与挖掘状态，并产生指向目标地块的动作和特效")
    add_list_item(doc, "工具使用：使用稿子、斧头等工具时播放对应挥舞动作；食用物品时播放对应动作")
    add_list_item(doc, "物品获取：覆盖层破坏完成后在地块处产生掉落物，玩家靠近后自动拾取")
    add_list_item(doc, "灵力消耗：移动、采集、建造等基础操作持续消耗灵力")
    add_list_item(doc, "操作栏：屏幕下方显示9格操作栏，当前手持格高亮显示")

    add_label(doc, "3.系统流程")
    add_run_para(doc, "（流程图占位：制作阶段补充）")

    add_h1(doc, "二、玩家操作名词解释")
    add_label(doc, "1.操作类")
    add_list_item(doc, "移动：玩家通过方向键在场景内改变角色位置")
    add_list_item(doc, "挖掘：玩家对地块左键点击，对覆盖层方块造成伤害直至破坏")
    add_list_item(doc, "切换手持物品：玩家通过数字键1-9选择操作栏中某一格作为当前手持物品")
    add_list_item(doc, "交互：玩家与NPC、容器、建筑等实体或地块进行特定操作")
    add_label(doc, "2.状态类")
    add_list_item(doc, "空闲：玩家未移动且未进行挖掘")
    add_list_item(doc, "行走：玩家按住方向键移动，播放对应方向行走动画")
    add_list_item(doc, "挖掘准备：玩家发起挖掘后，生成指向目标地块的动作和特效")
    add_list_item(doc, "挖掘中：挖掘准备结束后进入挖掘中，期间角色位置固定，直至挖掘冷却结束")
    add_label(doc, "3.消耗类")
    add_list_item(doc, "灵力消耗：玩家进行移动、采集、建造等基础操作时，从角色灵力中扣除相应数值")

    add_h1(doc, "三、玩家操作规则")
    add_label(doc, "1.系统定义")
    add_list_item(doc, "定义：玩家在游戏场景内控制角色移动、使用手持物品、与场景物体交互、破坏覆盖层并获取物品的交互系统。")

    add_label(doc, "2.系统规则：")
    add_list_item(doc, "逻辑：玩家进入游戏场景后，可通过方向键移动角色，通过数字键切换手持物品，通过鼠标左键对地块进行挖掘或与场景交互。覆盖层被破坏后在地块处产生掉落物，玩家靠近后自动拾取。玩家进行移动、采集等基础操作时持续消耗灵力。")

    add_list_item(doc, "移动：")
    add_list_item(doc, "按住方向键上/下/左/右：角色向对应方向移动，并播放对应方向行走动画。", indent_cm=1.48)
    add_list_item(doc, "镜头跟随角色移动。", indent_cm=1.48)
    add_list_item(doc, "遇水域时无法向水域内移动。", indent_cm=1.48)
    add_list_item(doc, "移动时持续消耗灵力。", indent_cm=1.48)

    add_list_item(doc, "玩家形象：")
    add_list_item(doc, "角色使用四方向行走精灵图显示。", indent_cm=1.48)
    add_list_item(doc, "角色静止时，在角色身旁显示当前手持物品图标。", indent_cm=1.48)
    add_list_item(doc, "角色因穿戴装备（手持物品也算穿戴）导致形象发生变化。", indent_cm=1.48)

    add_list_item(doc, "使用：")
    add_list_item(doc, "对地块左键点击且手持物品具有挖掘行为时，角色进入挖掘准备与挖掘状态，并产生指向目标地块的动作和特效。", indent_cm=1.48)
    add_list_item(doc, "手持稿子对石头类覆盖层、手持斧头对树木类覆盖层进行差异化采集。", indent_cm=1.48)
    add_list_item(doc, "使用稿子、斧头等工具时播放对应挥舞动作。", indent_cm=1.48)
    add_list_item(doc, "食用物品时播放对应动作。", indent_cm=1.48)
    add_list_item(doc, "采集时持续消耗灵力。", indent_cm=1.48)

    add_list_item(doc, "交互：")
    add_list_item(doc, "覆盖层被破坏时播放破碎特效与对应音效。", indent_cm=1.48)
    add_list_item(doc, "树木被砍伐时播放掉渣等相关特效。", indent_cm=1.48)
    add_list_item(doc, "箱子被打开时播放对应交互特效。", indent_cm=1.48)

    add_list_item(doc, "破坏：")
    add_list_item(doc, "对覆盖层方块左键点击可进行破坏。", indent_cm=1.48)
    add_list_item(doc, "根据方块硬度需要多次点击方可破坏完成。", indent_cm=1.48)
    add_list_item(doc, "破坏完成后覆盖层消失，并播放破碎特效。", indent_cm=1.48)
    add_list_item(doc, "裸地形（无覆盖层）左键点击不产生破坏效果。", indent_cm=1.48)

    add_list_item(doc, "掉落：")
    add_list_item(doc, "覆盖层被破坏后，在被破坏物品所在地块处产生掉落物。", indent_cm=1.48)

    add_list_item(doc, "拾取：")
    add_list_item(doc, "玩家在靠近掉落物时，自动拾取掉落物到操作栏。", indent_cm=1.48)
    add_list_item(doc, "若操作栏已满，则拾取到储物袋。", indent_cm=1.48)
    add_list_item(doc, "若储物袋已满或无储物袋，则无法拾取。", indent_cm=1.48)

    add_label(doc, "3.界面规则")
    add_run_para(doc, "【操作栏】玩家在游戏场景下方显示9格操作栏。")
    add_list_item(doc, "单元格：每格显示物品图标；物品数量大于1时，在单元格右下角显示数量。")
    add_list_item(doc, "手持高亮：当前手持格边框高亮显示。")
    add_list_item(doc, "切换：按数字键1-9切换手持格。")

    return doc


def add_change_log_table(doc: Document, rows: list[list[str]]):
    table = doc.add_table(rows=len(rows) + 1, cols=4)
    headers = ["版本号", "变更内容", "变更时间", "作者"]
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        p = cell.paragraphs[0]
        run = p.add_run(h)
        run.bold = True
        run.font.size = SZ_BODY
        set_east_asia_font(run)
    for r_idx, row in enumerate(rows, start=1):
        for c_idx, val in enumerate(row):
            cell = table.rows[r_idx].cells[c_idx]
            p = cell.paragraphs[0]
            run = p.add_run(val)
            run.font.size = SZ_BODY
            set_east_asia_font(run)
    doc.add_paragraph()


def build_terrain() -> Document:
    doc = load_template(TEMPLATE)

    add_title(doc, "地形设计策划案")

    add_change_log_table(doc, [
        ["", "新建文档", "2025/9/15", "张梓涵"],
        ["", "按游戏大纲重写全局地形规则", "2026/7/7", "张梓涵"],
    ])

    add_run_para(doc, "目录", size=SZ_TOC, bold=True)
    for line in [
        "1. 地形系统概述",
        "   1.1 设计目的",
        "   1.2 设计概述",
        "   1.3 系统流程",
        "2. 地形系统名词解释",
        "   2.1 空间类",
        "   2.2 地块类",
        "   2.3 属性类",
        "3. 地形生成规则",
        "   3.1 系统定义",
        "   3.2 系统规则",
        "   3.3 岛屿类型与生态",
        "4. 世界变化规则",
        "   4.1 系统定义",
        "   4.2 系统规则",
    ]:
        add_run_para(doc, line)

    add_h1(doc, "一、地形系统概述")
    add_label(doc, "1.设计目的：")
    add_list_item(doc, "目的1：构建多岛屿、多生态的探索世界，使玩家拥有丰富多变的探索体验")
    add_list_item(doc, "支撑规则1：游戏世界分为四大界域，每界域包含一个主岛与多个小岛，岛屿之间为虚空，不可直接通行")
    add_list_item(doc, "支撑规则2：不同种类的岛屿拥有不同的资源、生物与地形；同种类型的岛屿资源与生物种类相同，但具体分布存在差异")
    add_list_item(doc, "目的2：使岛屿等级与灵气值驱动玩家探索与发展策略")
    add_list_item(doc, "支撑规则1：每个岛屿具有灵气值，灵气值区间决定岛屿等级；灵气值越高，岛屿总资源越丰富，生物等级也越高")
    add_list_item(doc, "支撑规则2：生成岛屿时先确定灵气值，再匹配对应岛屿类型；当灵气值落入多种岛屿条件区间时，在这些类型中随机选取")
    add_list_item(doc, "目的3：使特定资源分布在特定岛屿与地形上，驱动玩家中后期跨区域探索")
    add_list_item(doc, "支撑规则1：特定资源仅出现在对应种类的岛屿或特定地形区域上")
    add_list_item(doc, "支撑规则2：玩家出生在低灵气区域，活动范围由初期移动能力限制，需根据附近岛屿与地形选择发展策略")
    add_list_item(doc, "目的4：使不同岛屿拥有不同的风格景观，保持中后期探索的新鲜感")
    add_list_item(doc, "支撑规则：同类型岛屿在资源种类一致的前提下，通过地形与生态分布差异形成不同景观")

    add_label(doc, "2.设计概述：")
    add_list_item(doc, "世界结构：四大界域，每界域含主岛与多个小岛，岛间为虚空")
    add_list_item(doc, "生成逻辑：以现实地形规则为基础进行模拟，再在此基础上进行想象变体，兼顾合理性与新鲜感")
    add_list_item(doc, "岛屿分级：按灵气值区间划分岛屿等级，等级越高资源越丰富、生物越强")
    add_list_item(doc, "地块结构：每个地块由地形层与覆盖层组成；地形层决定基础材质，覆盖层为可破坏的资源或装饰物体")
    add_list_item(doc, "特殊区域：岛屿上可存在矿洞、NPC居所、商店等特殊区域，与常规定形规则并存")

    add_label(doc, "3.系统流程")
    add_run_para(doc, "（流程图占位：制作阶段补充）")

    add_h1(doc, "二、地形系统名词解释")
    add_label(doc, "1.空间类")
    add_list_item(doc, "界域：游戏世界的顶级空间划分，共四大界域，界域之间不可直接通行")
    add_list_item(doc, "岛屿：界域内的可探索地块集合，分为一个主岛与多个小岛")
    add_list_item(doc, "主岛：界域内规模较大、资源与内容较集中的核心岛屿")
    add_list_item(doc, "虚空：岛屿之间的不可通行空间")
    add_label(doc, "2.地块类")
    add_list_item(doc, "地形层：地块的基础材质层，决定地表类型")
    add_list_item(doc, "覆盖层：位于地形层之上的可破坏资源或装饰层")
    add_list_item(doc, "特殊区域：矿洞、NPC居所、商店等具有独立生成与交互规则的区域")
    add_label(doc, "3.属性类")
    add_list_item(doc, "灵气值：岛屿固有属性，与岛屿种类相关，决定岛屿等级与资源丰富度")
    add_list_item(doc, "岛屿等级：由灵气值区间决定的岛屿层级，等级越高内部资源与生物等级越高")

    add_h1(doc, "三、地形生成规则")
    add_label(doc, "1.系统定义")
    add_list_item(doc, "定义：游戏世界创建与扩展时，按界域、岛屿、灵气值与生态规则生成可探索地形的系统。")

    add_label(doc, "2.系统规则：")
    add_list_item(doc, "逻辑：创建或发现新岛屿时，先生成灵气值，再匹配岛屿类型并生成对应地形、覆盖层、资源与生物分布。同类型岛屿的资源与生物种类保持一致，具体分布在一定区间内随机。")

    add_list_item(doc, "界域与岛屿：")
    add_list_item(doc, "每个界域包含一个主岛与多个小岛。", indent_cm=1.48)
    add_list_item(doc, "岛屿之间为虚空，玩家需借助飞行器、传送阵等道具跨岛通行。", indent_cm=1.48)
    add_list_item(doc, "玩家无法跨越界域，需借助对应道具或建筑实现界域间移动。", indent_cm=1.48)

    add_list_item(doc, "灵气值与岛屿匹配：")
    add_list_item(doc, "每个岛屿生成时先确定灵气值。", indent_cm=1.48)
    add_list_item(doc, "根据灵气值落入的区间匹配岛屿类型。", indent_cm=1.48)
    add_list_item(doc, "当灵气值同时满足多种岛屿条件时，在这些岛屿类型中随机产生。", indent_cm=1.48)

    add_list_item(doc, "地块生成：")
    add_list_item(doc, "每个地块包含地形层与覆盖层。", indent_cm=1.48)
    add_list_item(doc, "地形层决定地块基础材质；覆盖层决定可采集资源与装饰物。", indent_cm=1.48)
    add_list_item(doc, "特殊区域按独立规则生成，可与常规定形并存。", indent_cm=1.48)

    add_list_item(doc, "资源分布：")
    add_list_item(doc, "不同种类岛屿上的资源种类存在差异。", indent_cm=1.48)
    add_list_item(doc, "特定资源仅出现在对应种类的岛屿或特定地形区域。", indent_cm=1.48)
    add_list_item(doc, "灵气值越高的岛屿，资源总量越丰富。", indent_cm=1.48)

    add_label(doc, "3.岛屿类型与生态")
    add_list_item(doc, "低灵气出生区域：")
    add_list_item(doc, "玩家初始活动范围所在的低灵气岛屿及附近群岛。", indent_cm=1.48)
    add_list_item(doc, "以原木、铁块、原炭、石块、玉等低级资源为主。", indent_cm=1.48)
    add_list_item(doc, "适合玩家完成基础生存、采集与简单产线搭建。", indent_cm=1.48)
    add_list_item(doc, "通用规则：")
    add_list_item(doc, "同类型岛屿的地形、资源与生物种类相同。", indent_cm=1.48)
    add_list_item(doc, "同类型岛屿的具体资源分布、生态布局在一定区间内随机。", indent_cm=1.48)
    add_list_item(doc, "特定种类岛屿上可存在NPC及相关实体（商店、居所等）。", indent_cm=1.48)

    add_h1(doc, "四、世界变化规则")
    add_label(doc, "1.系统定义")
    add_list_item(doc, "定义：当世界中发生重大事件（如凶兽被击败）后，各岛屿地形、资源与生物分布随之发生变化的规则系统。")

    add_label(doc, "2.系统规则：")
    add_list_item(doc, "逻辑：当某一凶兽被击败后，其力量回归世界，所有相关界域与岛屿均会产生一定变化。")
    add_list_item(doc, "变化内容：")
    add_list_item(doc, "可出现新的怪物、新的矿物或新的地形改观。", indent_cm=1.48)
    add_list_item(doc, "变化作用于该凶兽关联的界域及玩家已探索的相关岛屿。", indent_cm=1.48)
    add_list_item(doc, "变化后岛屿仍保持原有灵气值与岛屿类型框架，但在资源、生物与外观上发生更新。", indent_cm=1.48)

    return doc


def doc_to_plain_text(doc: Document) -> str:
    return "\n".join(p.text for p in doc.paragraphs if p.text.strip())


def main():
    player_doc = build_player_ops()
    out_player = ROOT / "玩家操作" / "玩家操作.docx"
    player_doc.save(str(out_player))

    terrain_doc = build_terrain()
    out_terrain = ROOT / "地形设计.docx"
    terrain_doc.save(str(out_terrain))

    log_dir = ROOT / "策划文档" / "策划日志"
    (log_dir / "玩家操作_extracted.txt").write_text(doc_to_plain_text(player_doc), encoding="utf-8")
    (log_dir / "地形设计_extracted.txt").write_text(doc_to_plain_text(terrain_doc), encoding="utf-8")

    print("Saved:", out_player)
    print("Saved:", out_terrain)


if __name__ == "__main__":
    main()
