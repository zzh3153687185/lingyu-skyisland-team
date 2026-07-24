# Demo 自动游玩报告

> 生成于 2026-07-23 21:25:40 · **通过 12/12** · assist=7

全流程通过

| ID | 步骤 | 结果 | 说明 |
|----|------|------|------|
| W00 | W00 进入世界并等待开局锚点 | PASS | boot ok phase=CaveAwake at (0.0,0.0) |
| S01 | S01 WASD 移动 | PASS | 位移 3.01 |
| S02 | S02 E 开关背包 | PASS | BagOpen=true 已验证 |
| S03 | S03 R 开合成 | PASS | SynthesisOpen=true |
| S04 | S04 B 开无字书(字体崩溃回归) | PASS | TechTreeOpen=true 未崩溃 |
| S05 | S05 解锁 T01/T03/T04/T05 | PASS | T01/T03/T04/T05 已解锁 |
| S06 | S06 东行出洞 SeekingElder | PASS | phase=SeekingElder |
| S07 | S07 右键老爷爷对话 | PASS | phase=SeekingElder dialogue=True |
| S08 | S08 接委托(需T05) | PASS | phase=CommissionActive mob=True |
| S09 | S09 试炼魔兽/多面体 | PASS | poly=True phase=HasPolyhedron |
| S10 | S10 回洞开门 | PASS | 门已开 |
| S11 | S11 封印室取护符 | PASS | 护符已取得 — Demo 收束 |

## 截图目录

`C:\Users\97216\Desktop\工作相关\工作文件\修仙项目\秋招Demo\05_验收\autoplay_shots`

## 实时日志

```
[21:25:13] DemoAutoPlay ENABLED. Out=C:\Users\97216\Desktop\工作相关\工作文件\修仙项目\秋招Demo\05_验收
[21:25:13] Input armed (TestMode, focus bypass).
[21:25:34] Creating autoplay world...
[21:25:34] >> W00 进入世界并等待开局锚点
[21:25:34] SHOT C:\Users\97216\Desktop\工作相关\工作文件\修仙项目\秋招Demo\05_验收\autoplay_shots\00_enter_world.png
[21:25:34] PASS W00: boot ok phase=CaveAwake at (0.0,0.0)
[21:25:34] >> S01 WASD 移动
[21:25:34] SHOT C:\Users\97216\Desktop\工作相关\工作文件\修仙项目\秋招Demo\05_验收\autoplay_shots\01_boot.png
[21:25:35] PASS S01: 位移 3.01
[21:25:35] >> S02 E 开关背包
[21:25:35] SHOT C:\Users\97216\Desktop\工作相关\工作文件\修仙项目\秋招Demo\05_验收\autoplay_shots\02_move.png
[21:25:35] PASS S02: BagOpen=true 已验证
[21:25:35] >> S03 R 开合成
[21:25:35] PASS S03: SynthesisOpen=true
[21:25:35] >> S04 B 开无字书(字体崩溃回归)
[21:25:35] SHOT C:\Users\97216\Desktop\工作相关\工作文件\修仙项目\秋招Demo\05_验收\autoplay_shots\03_craft.png
[21:25:35] PASS S04: TechTreeOpen=true 未崩溃
[21:25:35] >> S05 解锁 T01/T03/T04/T05
[21:25:35] SHOT C:\Users\97216\Desktop\工作相关\工作文件\修仙项目\秋招Demo\05_验收\autoplay_shots\04_tech_open.png
[21:25:35] PASS S05: T01/T03/T04/T05 已解锁
[21:25:35] >> S06 东行出洞 SeekingElder
[21:25:35] SHOT C:\Users\97216\Desktop\工作相关\工作文件\修仙项目\秋招Demo\05_验收\autoplay_shots\05_tech_unlocked.png
[21:25:39] PASS S06: phase=SeekingElder
[21:25:39] >> S07 右键老爷爷对话
[21:25:39] SHOT C:\Users\97216\Desktop\工作相关\工作文件\修仙项目\秋招Demo\05_验收\autoplay_shots\06_leave_cave.png
[21:25:39] PASS S07: phase=SeekingElder dialogue=True
[21:25:39] >> S08 接委托(需T05)
[21:25:39] SHOT C:\Users\97216\Desktop\工作相关\工作文件\修仙项目\秋招Demo\05_验收\autoplay_shots\07_elder.png
[21:25:39] PASS S08: phase=CommissionActive mob=True
[21:25:39] >> S09 试炼魔兽/多面体
[21:25:39] SHOT C:\Users\97216\Desktop\工作相关\工作文件\修仙项目\秋招Demo\05_验收\autoplay_shots\08_commission.png
[21:25:40] PASS S09: poly=True phase=HasPolyhedron
[21:25:40] >> S10 回洞开门
[21:25:40] SHOT C:\Users\97216\Desktop\工作相关\工作文件\修仙项目\秋招Demo\05_验收\autoplay_shots\09_poly.png
[21:25:40] PASS S10: 门已开
[21:25:40] >> S11 封印室取护符
[21:25:40] PASS S11: 护符已取得 — Demo 收束
[21:25:40] SHOT C:\Users\97216\Desktop\工作相关\工作文件\修仙项目\秋招Demo\05_验收\autoplay_shots\10_talisman.png

```
