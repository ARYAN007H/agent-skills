# agent-skills

一个持续增长的 Agent Skills 集合。第一个技能：**Receipts（完成回执）**。

> 简略版（布局与最新资产以英文 README 为准；技能本体 `agent-skills/receipts/SKILL.md` 为英文）。

[![skills.sh](https://skills.sh/b/ARYAN007H/agent-skills)](https://skills.sh/ARYAN007H/agent-skills)
[![GitHub stars](https://img.shields.io/github/stars/ARYAN007H/agent-skills?style=flat-square)](https://github.com/ARYAN007H/agent-skills/stargazers)

**你的 Agent 说“已完成 90%”。Receipts 让它拿出证据——或者证明它在吹牛。**

Vibecoding 的前 80% 又快又爽：快乐路径能跑，Demo 看起来很美。最后 20%——集成、故障模式、发布机制、没人截图的东西——才是项目卡住数周的地方，而 Agent 还在不断宣布胜利。

[English](README.md) | **简体中文**

<p align="center">
  <img src="examples/receipts/demo.gif" width="100%" alt="Receipts 演示：询问 Agent 一个项目完成了多少，得到有证据的回执">
</p>

Receipts 是一个 Agent Skill，它把“这到底完成了多少？”变成一份有依据的回执：

- **先定范围**——先与用户和仓库自身的承诺、路线图、非目标对齐“对谁、达到什么标准算完成”（自己用、公开版还是生产级？）。未来工作是背景，不是扣分项。
- **核验证据**——README 的承诺要对照代码、测试、CI、发布产物、截图，以及（Agent 有联网时）上游现状逐一核查。每条结论都注明实际获得的证据与日期。
- **Demo-ready 与真正完成分开报告**——注明分母，不藏权重。
- **剩余 Agent 时间**——用区间 + 最可能值表示，从实际剩余工作拆解而来；有真实耗时记录时按记录校准；签名、审核等外部等待时间不算作 Agent 工时。
- **Hell zone（最后 20% 的地狱区）**——按“影响 × 不确定性”排序的、本项目特有的高风险失败场景。
- **下一步建议**——按依赖与风险排序，每步都说明如何验证完成。

这里刻意**没有评分表**：没有分数、权重、罚分、体积档位，也没有强制的工具或脚本——清单只是起点，要因项目而异。现代的编码 Agent（Claude 级、Astra 级，或任何能用工具、能上网的 Agent）会阅读真实项目、用它自己的标准来判断。Skill 只提供方向与证据标准；调查由 Agent 完成。

## 试一试

在你的项目里问 Agent：

> 给这个仓库出一份诚实的回执。完成标准 = 可公开版质量。你可以联网查 CI 和发布，但不要编译任何东西。

——或者在接受“已完成”的说法之前直接问：*“这到底完成了多少？还剩多少 Agent 小时？下一步是什么？”*

## 技能列表

| 技能 | 作用 | 示例 |
|---|---|---|
| [`receipts`](agent-skills/receipts/SKILL.md) | 有证据的完成回执：完成了多少、还剩多少 Agent 小时、地狱区、下一步 | [Music0 回执](examples/receipts/music0-receipt.md) |

未来的技能会以同样的形式并列在本仓库中：`agent-skills/` 下一个文件夹一个技能，文件夹名即技能名。

## 安装

每个技能都是标准的 `SKILL.md` 文件夹：无需编译、零依赖。按技能名安装：

```bash
# 通过 skills CLI（默认装到当前项目；加 -g 装到全局）：
npx skills add ARYAN007H/agent-skills --skill receipts

# 手动安装（把技能文件夹拷到你的 Agent 的 skills 目录）：
git clone https://github.com/ARYAN007H/agent-skills.git
cd agent-skills
mkdir -p ~/.config/opencode/skills
cp -R agent-skills/receipts ~/.config/opencode/skills/
# Claude Code：  mkdir -p ~/.claude/skills && cp -R agent-skills/receipts ~/.claude/skills/
# agentskills：  mkdir -p ~/.agents/skills && cp -R agent-skills/receipts ~/.agents/skills/
# 按项目安装：  mkdir -p <your-project>/.opencode/skills && cp -R agent-skills/receipts <your-project>/.opencode/skills/
```

布局：

```text
agent-skills/
└── receipts/
    └── SKILL.md      # receipts 技能；未来的技能是它的兄弟文件夹
examples/
└── receipts/
    └── music0-receipt.md # 示例回执（对 Music0 v1.0.3 的静态审计）
```

## 设计原则

- **给方向，不硬编码。** 没有任何固定分类法能扛过真实项目的检验。Skill 只教“要确立什么”（范围、证据、缺口、校准、地狱区），其余由 Agent 推导。
- **证据优于叙述。** 代码存在 ≠ 能运行。截图只证明过去某一时刻。CI/发布产物证明的是某个具体提交。回执会写明每条结论背后的证据类型——静态审计就标明静态审计。
- **诚实的不确定性。** 估算以区间给出，并说明假设与校准依据。未知项是发现，不是难堪。
- **不许打假。** 缩小范围、把阻塞项藏进“不在范围内”、用平均数掩盖致命缺口，都会让结论注水。Skill 明令禁止，并用可见的范围行让作弊无所遁形。

## 局限

不同 Agent、不同会话的判断会不同——这是不使用固定评分表的代价。估算的精度取决于可用的校准数据。回执是一次审计而非保证：它无法核实自己没有权限或能力运行的东西，并且会明确说明这一点。

## 许可证

MIT —— 见 [LICENSE](LICENSE)。贡献方式见 [CONTRIBUTING.md](CONTRIBUTING.md)。
