# Demo 影院游玩报告

> 生成于 2026-07-23 21:41:47 · **通过 14/14** · assist=6 · cinema=True

全流程通过

## 视频

- 视频待合成；帧序列：`C:\Users\97216\Desktop\工作相关\工作文件\修仙项目\秋招Demo\05_验收\cinema_frames`（共 632 帧）

| ID | 步骤 | 结果 | 说明 |
|----|------|------|------|
| W00 | W00 进入世界 | PASS | boot phase=CaveAwake |
| INTRO | INTRO 开场对白 | PASS | 开场停留结束 |
| S01 | S01 WASD 移动探索 | PASS | 移动位移=5.51 |
| S02 | S02 E 打开背包查看 | PASS | 背包开合完成 |
| S03 | S03 R 打开近身合成 | PASS | 合成界面开合完成 |
| S04 | S04 B 打开无字书科技树 | PASS | 无字书打开且未崩溃 |
| S05 | S05 推科技 T01/T03/T04/T05 | PASS | T01/T03/T04/T05 已解锁 |
| S06 | S06 向东走出洞窟 | PASS | 已出洞 phase=SeekingElder |
| S07 | S07 右键与老爷爷对话 | PASS | 对话 phase=FreeDevelop dialogue=True |
| S08 | S08 回访接魔兽委托 | PASS | 委托 phase=CommissionActive |
| S09 | S09 讨伐试炼魔兽 | PASS | 获得多面体 |
| S10 | S10 归洞开门 | PASS | 锁门已开 |
| S11 | S11 封印室取得护符 | PASS | 取得古代传送护符 |
| OUTRO | OUTRO 收束留白 | PASS | 影院演示结束 |

## 实时日志

```
[21:38:13] DemoAutoPlay ENABLED cinema=True. Out=C:\Users\97216\Desktop\工作相关\工作文件\修仙项目\秋招Demo\05_验收
[21:38:13] Input armed (TestMode, focus bypass).
[21:39:19] Cinema: lingering on title menu...
[21:39:24] Creating cinema world...
[21:39:24] >> W00 进入世界
[21:39:24] PASS W00: boot phase=CaveAwake
[21:39:24] >> INTRO 开场对白
[21:39:24] SHOT C:\Users\97216\Desktop\工作相关\工作文件\修仙项目\秋招Demo\05_验收\cinema_shots\00_boot.png
[21:39:28] PASS INTRO: 开场停留结束
[21:39:28] >> S01 WASD 移动探索
[21:39:31] PASS S01: 移动位移=5.51
[21:39:31] SHOT C:\Users\97216\Desktop\工作相关\工作文件\修仙项目\秋招Demo\05_验收\cinema_shots\01_move.png
[21:39:34] >> S02 E 打开背包查看
[21:39:34] SHOT C:\Users\97216\Desktop\工作相关\工作文件\修仙项目\秋招Demo\05_验收\cinema_shots\02_bag_open.png
[21:39:38] PASS S02: 背包开合完成
[21:39:38] >> S03 R 打开近身合成
[21:39:41] SHOT C:\Users\97216\Desktop\工作相关\工作文件\修仙项目\秋招Demo\05_验收\cinema_shots\03_craft_open.png
[21:39:46] PASS S03: 合成界面开合完成
[21:39:46] >> S04 B 打开无字书科技树
[21:39:49] SHOT C:\Users\97216\Desktop\工作相关\工作文件\修仙项目\秋招Demo\05_验收\cinema_shots\04_tech_open.png
[21:39:55] PASS S04: 无字书打开且未崩溃
[21:39:55] >> S05 推科技 T01/T03/T04/T05
[21:39:58] SHOT C:\Users\97216\Desktop\工作相关\工作文件\修仙项目\秋招Demo\05_验收\cinema_shots\05_unlock_T01.png
[21:40:01] SHOT C:\Users\97216\Desktop\工作相关\工作文件\修仙项目\秋招Demo\05_验收\cinema_shots\06_unlock_T03.png
[21:40:04] SHOT C:\Users\97216\Desktop\工作相关\工作文件\修仙项目\秋招Demo\05_验收\cinema_shots\07_unlock_T04.png
[21:40:08] SHOT C:\Users\97216\Desktop\工作相关\工作文件\修仙项目\秋招Demo\05_验收\cinema_shots\08_unlock_T05.png
[21:40:11] PASS S05: T01/T03/T04/T05 已解锁
[21:40:11] >> S06 向东走出洞窟
[21:40:16] PASS S06: 已出洞 phase=SeekingElder
[21:40:16] >> S07 右键与老爷爷对话
[21:40:17] SHOT C:\Users\97216\Desktop\工作相关\工作文件\修仙项目\秋招Demo\05_验收\cinema_shots\09_leave_cave.png
[21:40:24] SHOT C:\Users\97216\Desktop\工作相关\工作文件\修仙项目\秋招Demo\05_验收\cinema_shots\10_elder_talk.png
[21:40:28] PASS S07: 对话 phase=FreeDevelop dialogue=True
[21:40:28] >> S08 回访接魔兽委托
[21:40:36] PASS S08: 委托 phase=CommissionActive
[21:40:36] >> S09 讨伐试炼魔兽
[21:40:36] SHOT C:\Users\97216\Desktop\工作相关\工作文件\修仙项目\秋招Demo\05_验收\cinema_shots\11_commission.png
[21:41:03] PASS S09: 获得多面体
[21:41:03] >> S10 归洞开门
[21:41:03] SHOT C:\Users\97216\Desktop\工作相关\工作文件\修仙项目\秋招Demo\05_验收\cinema_shots\12_poly.png
[21:41:32] PASS S10: 锁门已开
[21:41:32] >> S11 封印室取得护符
[21:41:32] SHOT C:\Users\97216\Desktop\工作相关\工作文件\修仙项目\秋招Demo\05_验收\cinema_shots\13_door.png
[21:41:39] PASS S11: 取得古代传送护符
[21:41:39] >> OUTRO 收束留白
[21:41:39] SHOT C:\Users\97216\Desktop\工作相关\工作文件\修仙项目\秋招Demo\05_验收\cinema_shots\14_talisman.png
[21:41:47] PASS OUTRO: 影院演示结束

```
