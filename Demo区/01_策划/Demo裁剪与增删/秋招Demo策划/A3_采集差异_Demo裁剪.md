# 采集差异 Demo 裁剪（A3）

## 规则

| 项 | 规格 |
|----|------|
| 徒手 | BreakingLevel=0；可采 BreakLevel≤0 的覆盖物；强度 0.35 |
| 基础斧 | HarvestTool=Axe；对树木强度 2.0，对碎石 0.5 |
| 基础镐 | HarvestTool=Pickaxe；对碎石强度 2.0，对树木 0.5 |
| 错工具 | 仍可采但慢（0.5）；BreakLevel 过高则 Invalid |
| 掉落 | Demo 仍直进背包；满栏时丢弃多余并提示（不抛异常） |

## 不做

地面掉落实体、水域阻挡（可后续补）。
