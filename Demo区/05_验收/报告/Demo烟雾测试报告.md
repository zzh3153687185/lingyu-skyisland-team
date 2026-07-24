# Demo 烟雾测试报告

> 生成于 2026-07-23 21:01:39 · **通过 26/26**

对照：`Demo游玩流程_输入清单.md`

| ID | 用例 | 结果 | 说明 |
|----|------|------|------|
| W01 | 设置默认移动/交互键 WASD+E | PASS | Move*=WASD, Interact=E |
| W02 | KeyIdentity 含 WASD+方向键 | PASS | W,Up |
| I01a | 接收 W | PASS | OnPress+Hold |
| I01b | 接收 A | PASS | OnPress+Hold |
| I01c | 接收 S | PASS | OnPress+Hold |
| I01d | 接收 D | PASS | OnPress+Hold |
| I02a | 接收 Up | PASS | OnPress+Hold |
| I02b | 接收 Left | PASS | OnPress+Hold |
| I03a | 接收 D1 | PASS | OnPress+Hold |
| I03b | 接收 D5 | PASS | OnPress+Hold |
| I03c | 接收 D9 | PASS | OnPress+Hold |
| I04 | 接收 E | PASS | OnPress+Hold |
| I05 | 接收 Enter | PASS | OnPress+Hold |
| I06 | 接收 Tab | PASS | OnPress+Hold |
| I07 | 接收 Escape | PASS | OnPress+Hold |
| I10a | 接收 C | PASS | OnPress+Hold |
| I10b | 接收 V | PASS | OnPress+Hold |
| I10c | 接收 G | PASS | OnPress+Hold |
| I10d | 接收 X | PASS | OnPress+Hold |
| I03id | KeyIdentity ItemBar3←D3 | PASS | ok |
| I01hold | 按住 W 仅 Hold 不 OnPress | PASS | ok |
| I08 | 左键注入单次边沿 | PASS | one-shot |
| I09 | 右键注入单次边沿 | PASS | one-shot |
| E01 | 徒手挖掘回退依赖配置 | PASS | Void=Dig, None=0 |
| E02 | 科技 TryUnlock 效果 | PASS | pts=3 |
| E03 | VoidItem 徒手强度 0.35 | PASS | intensity=0.35 |

全部输入接收与核心效果 API 检查通过。

## 覆盖说明

- **已测**：流程所需键鼠的注入接收（OnPress/Hold/边沿）、WASD 设置与 KeyIdentity 接线、徒手挖配置、科技解锁 API。
- **未在本烟雾内跑完整 WorldScene 帧循环**：位移像素/掉落动画/镜头跟随仍需进游戏点按确认；接线层已覆盖「按键能被系统认到」。
