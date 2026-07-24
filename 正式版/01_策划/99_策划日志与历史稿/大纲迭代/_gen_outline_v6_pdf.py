# -*- coding: utf-8 -*-
"""生成《灵域天空岛》指导性大纲 PDF（可转发、可附图）。"""
from __future__ import annotations

import base64
import subprocess
import tempfile
from pathlib import Path

BASE = Path(r"C:\Users\97216\Desktop\工作相关\工作文件\修仙项目\策划案\策划文档\策划日志")
IMG = BASE / "核心玩法循环-美化版.png"
OUT_PDF = BASE / "灵域天空岛游戏大纲_指导版_v6.pdf"
OUT_HTML = BASE / "_outline_v6_preview.html"
EDGE = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")


def img_data_uri(path: Path) -> str:
    data = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{data}"


def build_html(img_uri: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8" />
<title>灵域天空岛 · 游戏大纲（指导版）</title>
<style>
  @page {{
    size: A4;
    margin: 14mm 14mm 14mm 14mm;
  }}
  * {{ box-sizing: border-box; }}
  html, body {{
    margin: 0;
    padding: 0;
    color: #1f2937;
    font-family: "Microsoft YaHei", "微软雅黑", "PingFang SC", sans-serif;
    font-size: 10pt;
    line-height: 1.55;
    background: #fff;
  }}
  .page {{
    max-width: 182mm;
    margin: 0 auto;
  }}
  .cover {{
    text-align: center;
    padding: 14pt 6pt 12pt;
    border-bottom: 2px solid #0f3d4c;
    margin-bottom: 12pt;
  }}
  .cover .eyebrow {{
    font-size: 8.5pt;
    letter-spacing: 0.28em;
    color: #5b6b73;
    margin-bottom: 6pt;
  }}
  .cover h1 {{
    margin: 0 0 4pt;
    font-size: 20pt;
    font-weight: 700;
    color: #0f3d4c;
    letter-spacing: 0.06em;
  }}
  .cover .sub {{
    margin: 0;
    font-size: 10.5pt;
    color: #4b5563;
  }}
  .meta {{
    margin-top: 8pt;
    font-size: 8.5pt;
    color: #6b7280;
  }}
  .note {{
    background: #f4f7f8;
    border-left: 3px solid #0f3d4c;
    padding: 6pt 9pt;
    margin: 0 0 10pt;
    font-size: 9pt;
    color: #374151;
  }}
  h2 {{
    margin: 12pt 0 6pt;
    padding: 2pt 0 2pt 7pt;
    border-left: 4px solid #0f3d4c;
    font-size: 12.5pt;
    color: #0f3d4c;
    page-break-after: avoid;
  }}
  h3 {{
    margin: 9pt 0 4pt;
    font-size: 10.5pt;
    color: #1e4a57;
    page-break-after: avoid;
  }}
  p {{ margin: 0 0 5pt; }}
  ul {{
    margin: 0 0 6pt;
    padding-left: 1.15em;
  }}
  li {{ margin: 0 0 2pt; }}
  .loop {{
    text-align: center;
    margin: 4pt 0 3pt;
  }}
  .loop img {{
    width: 100%;
    max-width: 130mm;
    height: auto;
  }}
  .caption {{
    text-align: center;
    font-size: 8pt;
    color: #6b7280;
    margin: 0 0 5pt;
  }}
  .rings {{
    margin: 0 0 6pt;
    padding: 6pt 8pt;
    background: #f4f7f8;
    border: 1px solid #d7e2e6;
  }}
  .rings p {{
    margin: 0;
    font-size: 9pt;
    line-height: 1.7;
  }}
  .rings strong {{ color: #0f3d4c; }}
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 0 0 7pt;
    font-size: 9pt;
    page-break-inside: avoid;
  }}
  th, td {{
    border: 1px solid #d1d5db;
    padding: 3.5pt 6pt;
    vertical-align: top;
    text-align: left;
  }}
  th {{
    background: #e8f0f2;
    color: #0f3d4c;
    font-weight: 700;
  }}
  tr:nth-child(even) td {{ background: #fafbfc; }}
  .muted {{ color: #6b7280; font-size: 8.5pt; }}
  .footer {{
    margin-top: 12pt;
    padding-top: 6pt;
    border-top: 1px solid #d1d5db;
    font-size: 8pt;
    color: #6b7280;
    text-align: center;
  }}
  .section-break {{ page-break-before: auto; }}
</style>
</head>
<body>
<div class="page">

  <div class="cover">
    <div class="eyebrow">GAME DESIGN OUTLINE</div>
    <h1>灵域天空岛</h1>
    <p class="sub">游戏大纲 · 指导版</p>
    <p class="meta">版本 v6 · 由修改版 v5 结构重整 · 沙盒 / 工业自动化</p>
  </div>

  <div class="note">
    本文档为<strong>项目级指导性大纲</strong>，用于统一方向与边界。过细的数值、节点与实现规格见对应专题文档，不在此展开。
  </div>

  <h2>一、项目定位</h2>
  <table>
    <tr><th style="width:22%">项</th><th>内容</th></tr>
    <tr><td>暂定名</td><td>灵域天空岛 / 灵械天空岛</td></tr>
    <tr><td>类型</td><td>沙盒 · 工业自动化（2D），延伸战斗、经营与轻量 RPG</td></tr>
    <tr><td>核心卖点</td><td>在破碎的天空岛世界中，以「探索—收集—建造—发展—调控」闭环，用产线与灵力驱动完成补天</td></tr>
    <tr><td>体验关键词</td><td>孤岛探索 · 资源驱动科技 · 产线自动化 · 灵力布局决策 · 阶段式世界推进</td></tr>
  </table>

  <h2>二、核心玩法循环</h2>
  <div class="loop"><img src="{img_uri}" alt="核心玩法循环" /></div>
  <p class="caption">图：核心玩法循环</p>

  <div class="rings">
    <p><strong>探索</strong> 发现岛屿与通行条件 → <strong>收集</strong> 获取原料与关键资源 → <strong>建造</strong> 落位产线与灵力连通 → <strong>发展</strong> 解锁科技与通行能力 → <strong>调控</strong> 优化布局与配方，再驱动下一轮探索</p>
  </div>
  <p>玩家直接行为（行走、采集、建造操作本身）不消耗灵力；灵力由器械与产线在运转时消耗。</p>

  <h2>三、世界与叙事框架</h2>

  <h3>3.1 灵力与角色前提</h3>
  <ul>
    <li><strong>灵力</strong>是世界通用能源，驱动器械与产线；从环境汲取灵力依赖大型设备。</li>
    <li>多数人可吸收环境灵力；<strong>灵绝</strong>无法吸收。主角为极端灵绝：无本体灵力槽，依赖<strong>随身灵力存储装置</strong>供能。</li>
    <li><strong>无字书</strong>：开局关键物；打开即科技树；角色死亡后于无字书附近重生。</li>
  </ul>

  <h3>3.2 世界结构</h3>
  <ul>
    <li>世界分<strong>四大界域</strong>，每界含主岛与若干小岛；岛间为虚空，不可直接步行通行。</li>
    <li>天道破碎为<strong>天道碎片</strong>，维系周围岛屿；岛屿具<strong>灵力值</strong>，并按地形生态权重分配为<strong>区域灵力浓度</strong>，影响大型产线效率。</li>
    <li>后期可解锁<strong>灵力输送</strong>：高浓度覆盖目标区域（多路并存取最高，不叠加）。</li>
  </ul>

  <h3>3.3 通行规则</h3>
  <table>
    <tr><th>范围</th><th>方式</th><th>约束</th></tr>
    <tr><td>同界岛屿</td><td>飞行器等</td><td>科技提升扩大航程与载重</td></tr>
    <tr><td>同界物资转运</td><td>仙台等设施</td><td>接入产线网络，实现分布式生产</td></tr>
    <tr><td>跨界域</td><td>古代遗迹界域传送阵</td><td>每次消耗一枚稀缺的古代传送护符</td></tr>
  </table>

  <h3>3.4 主线推进（四界行程）</h3>
  <p>目标：收集并归位天道碎片，推进补天进度。</p>
  <table>
    <tr><th style="width:12%">顺序</th><th style="width:28%">界域</th><th>关键节点</th></tr>
    <tr><td>1</td><td>自然界（妖精界）</td><td>开局；本阶段不与饕餮正面决战</td></tr>
    <tr><td>2</td><td>玄黄界（人界）</td><td>对阵梼杌残魂，取得首枚碎片，明确补天方向</td></tr>
    <tr><td>3</td><td>阴阳界（精怪界）</td><td>参与围剿混沌，取得第二枚碎片</td></tr>
    <tr><td>4</td><td>昔时界（机械界）</td><td>战胜穷奇，取得第三枚碎片</td></tr>
    <tr><td>回归</td><td>自然界</td><td>饕餮因其他凶兽之死苏醒变强，终局决战</td></tr>
  </table>
  <p class="muted">凶兽被击败后，相关界域与已探索岛屿可发生世界变化（新怪、新矿等）。</p>

  <h2 class="section-break">四、系统大纲</h2>

  <h3>4.1 物品与系统归属</h3>
  <table>
    <tr><th>大类</th><th>示例</th><th>主要关联系统</th></tr>
    <tr><td>装备</td><td>防具、用具、储物袋、随身灵力存储装置</td><td>角色装备、战斗、灵力供能</td></tr>
    <tr><td>食物</td><td>普通食物、丹药</td><td>回血、Buff（不回本体灵力）</td></tr>
    <tr><td>材料</td><td>采集物、加工原料、提纯物</td><td>制作、产线、科技</td></tr>
    <tr><td>建筑</td><td>地面可放置单元与装饰</td><td>建造、物流、家园</td></tr>
  </table>

  <h3>4.2 探索</h3>
  <ul>
    <li><strong>岛屿生态差异化</strong>：岛类决定资源/生物/地形种类；同类岛在区间内随机分布。</li>
    <li><strong>灵力值定级</strong>：先定灵力值再匹配岛类；值越高，资源越丰、生物越强，并决定岛内总灵力与区域浓度。</li>
    <li><strong>通行成长</strong>：同界靠飞行器阶梯解锁；跨界走遗迹传送规则（见 3.3）。</li>
  </ul>

  <h3>4.3 收集</h3>
  <ul>
    <li><strong>途径</strong>：采集、狩猎/战斗（含镇守 BOSS 的关键资源）。</li>
    <li><strong>分布</strong>：高灵力岛总量更丰；特定资源绑定岛类。</li>
    <li><strong>工具循环</strong>：资源 → 更好工具 → 更高效率/新资源，形成正向成长。</li>
  </ul>

  <h3>4.4 建造</h3>
  <p class="muted">以下为指导原则；细则见建造/物流专题。</p>
  <ul>
    <li><strong>模块化单元</strong>：完整功能节点，有明确速率与输入输出；持续运转产生磨损。</li>
    <li><strong>可视化连接</strong>：拖拽端口自动生成物流通路；灵力管道可输送区域灵力。</li>
    <li><strong>产能匹配优先</strong>：物流本身不另设瓶颈，策略重心在上下游匹配与分流/合并规则。</li>
    <li><strong>跨岛物流</strong>：仙台作为特殊单元接入网络；与跨界遗迹传送区分。</li>
    <li><strong>维护与家园</strong>：负荷/损坏需维护，后期可自动化减负；另提供装饰向建造。</li>
  </ul>

  <h3>4.5 发展</h3>
  <ul>
    <li><strong>双轨成长</strong>：行为积累经验升级获科技点；首次关键成就触发里程碑加速。</li>
    <li><strong>无字书科技树</strong>：科技点可缓慢积累、无总量上限；前中期按岛屿禀赋选择阶段重心，终局可全开。</li>
    <li><strong>分支结构</strong>：金（金属/维修/高效设备）· 木（灵植/丹药）· 水（提纯/再加工）· 火（能源/爆炸物）· 土（增产/地形改造）· 古代科技（遗迹与跨界相关）。</li>
    <li><strong>环境提示、自由选择</strong>：岛上生态提示适宜方向；高阶科技常需跨分支材料，驱动跨岛产线。</li>
  </ul>

  <h3>4.6 调控</h3>
  <p class="muted">以下为指导原则；细则见调控/五行客制化专题。</p>
  <ul>
    <li><strong>全局监控</strong>：库存净产、设备负荷/损坏、关键瓶颈提示。</li>
    <li><strong>计划与布局</strong>：按目标分配产线优先级；选址兼顾区域灵力与后期输送。</li>
    <li><strong>配方决策</strong>：主配方定物，辅料按五行微调；后期提纯提高可控性。</li>
    <li><strong>效率与减负</strong>：在性能、成本、速度、稀缺度间取舍；后期降低管理复杂度。</li>
    <li><strong>交易补充</strong>：灵石经济可买卖冗余与稀缺物；核心高性能器物仍依赖自研科技与产线。</li>
  </ul>

  <h2>五、玩家成长阶段</h2>
  <table>
    <tr>
      <th style="width:14%">阶段</th>
      <th style="width:16%">界域重心</th>
      <th>核心目标（摘要）</th>
      <th style="width:28%">结束标志</th>
    </tr>
    <tr>
      <td>一 · 启程</td>
      <td>自然界</td>
      <td>掌握五环与基础自动化；学会灵力选址；造出初级飞行器</td>
      <td>基础资源自动循环 + 离岛 + 取得护符并首次跨界</td>
    </tr>
    <tr>
      <td>二 · 探索</td>
      <td>玄黄界</td>
      <td>多岛早期据点；同界仙台物流；取得首枚碎片</td>
      <td>综合产线 + 进阶飞行器 + 碎片到手</td>
    </tr>
    <tr>
      <td>三 · 扩张</td>
      <td>阴阳界</td>
      <td>专业化产线集群与跨岛网络；围剿混沌取第二碎片</td>
      <td>稳定高级产出 + 第二碎片</td>
    </tr>
    <tr>
      <td>四 · 集成</td>
      <td>昔时界</td>
      <td>高灵力岛集成、减负优化；战胜穷奇取第三碎片</td>
      <td>集中化高效网络 + 第三碎片</td>
    </tr>
    <tr>
      <td>五 · 创造</td>
      <td>回归终局</td>
      <td>终局决战饕餮；地脉改造与全科技深度玩法</td>
      <td>补天收束后进入创意沙盒 / 自定目标</td>
    </tr>
  </table>
  <p><strong>各阶段成长逻辑：</strong>启程全面接触 → 探索让资源影响规划优先级 → 扩张由需求驱动寻岛 → 集成数据反馈下减负优化 → 创造收束于决战与补天。</p>

  <h2>六、文档边界与后续深化</h2>
  <p>本大纲只定方向与边界，下列内容应另立专题，避免在大纲中过度展开：</p>
  <ul>
    <li>五行客制化与配方数值</li>
    <li>产线端口、物流路径与维护数值</li>
    <li>科技树节点与平衡表</li>
    <li>战斗与 BOSS 战细则</li>
    <li>Demo 范围裁剪与关卡脚本</li>
  </ul>

  <div class="footer">灵域天空岛 · 游戏大纲指导版 v6</div>

</div>
</body>
</html>
"""


def html_to_pdf(html_path: Path, pdf_path: Path) -> None:
    # Edge headless print-to-pdf needs file:/// URL
    url = html_path.resolve().as_uri()
    cmd = [
        str(EDGE),
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path.resolve()}",
        url,
    ]
    subprocess.run(cmd, check=True, capture_output=True)


def main() -> None:
    if not IMG.exists():
        raise SystemExit(f"missing image: {IMG}")
    if not EDGE.exists():
        raise SystemExit(f"missing Edge: {EDGE}")

    html = build_html(img_data_uri(IMG))
    OUT_HTML.write_text(html, encoding="utf-8")

    # Use a temp copy as well for print stability
    with tempfile.TemporaryDirectory() as td:
        tmp_html = Path(td) / "outline.html"
        tmp_html.write_text(html, encoding="utf-8")
        html_to_pdf(tmp_html, OUT_PDF)

    print("saved", OUT_PDF)
    print("size", OUT_PDF.stat().st_size)


if __name__ == "__main__":
    main()
