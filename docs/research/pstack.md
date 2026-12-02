# pstack 的技能如何配合 ABCD

2026-12-01。以“设备送修后通知已预约学生”为讨论场景，按技能实际消费和交付的工件定位。此次检查本地提交 `70d15013bccb17560b00f4b05f7ed136ae463a3d` 的技能和功能开发流程，结论是文档分析。原版没有按潘加宇的 ABCD 给技能分类。

| 环节 | pstack 的覆盖与边界 |
| --- | --- |
| A 业务建模 | `sharpen` 会追问应看哪些一手材料、谁能独立检验结果。主功能流程从现有子系统入手。目标组织负责人、愿景指标、现状与改进的组织协作需要另行推导。 |
| B 需求 | `create-verification-skill` 将系统对外承诺变成可重放的真实操作，核对可见结果和副作用。适合验收已有规约；何时算通知成功、各涉众接受哪种权衡，仍由需求工作决定。 |
| C 分析 | `statechart` 可用状态与事件检验业务规则，输出违例路径。`principle-model-the-domain` 用状态机、类型和数据结构表达合法状态，跨 C/D。一个状态机属于哪一环，要看它描述的是预约的业务规则还是发送协议。 |
| D 设计与实现 | `poteto-mode` 的 feature 流程从追踪子系统、确定架构到实现、验证再到 PR。`architect` 的直接产物是类型、签名和模块结构；`blast-radius` 沿调用者核查改动风险；`tdd` 把适合局部复现的缺陷变成回归测试。 |
| 交付协作 | `babysit`、`fix-ci`、`fix-merge-conflicts` 面向 PR、检查和集成，独立于四个建模问题。 |

最直接的交接是把 B 的“学生出发前获知无法领取”逐步明确为可观察的成功条件。用 C 的反例区分有效预约与已取消预约，再让 D 实现、复验。pstack 能沉淀项目的操作入口、断言和复验命令；反复出现且可机械判定的工程错误还可固化为检查脚本或规则。实际送达与组织层面白跑次数的变化需分别取证。

[功能开发主流程](https://github.com/michael-denyer/pstack-claude/blob/70d15013bccb17560b00f4b05f7ed136ae463a3d/plugins/pstack/skills/poteto-mode/playbooks/feature.md) · [任务澄清](https://github.com/michael-denyer/pstack-claude/blob/70d15013bccb17560b00f4b05f7ed136ae463a3d/plugins/pstack/skills/sharpen/SKILL.md) · [验收技能](https://github.com/michael-denyer/pstack-claude/blob/70d15013bccb17560b00f4b05f7ed136ae463a3d/plugins/pstack/skills/create-verification-skill/SKILL.md) · [状态机](https://github.com/michael-denyer/pstack-claude/blob/70d15013bccb17560b00f4b05f7ed136ae463a3d/plugins/pstack/skills/statechart/SKILL.md) · [领域原则](https://github.com/michael-denyer/pstack-claude/blob/70d15013bccb17560b00f4b05f7ed136ae463a3d/plugins/pstack/skills/principle-model-the-domain/SKILL.md) · [将经验固化为检查](https://github.com/michael-denyer/pstack-claude/blob/70d15013bccb17560b00f4b05f7ed136ae463a3d/plugins/pstack/skills/principle-encode-lessons-in-structure/SKILL.md)
