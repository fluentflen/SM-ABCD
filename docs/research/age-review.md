# 用 AGE 的方法检验实现与特例

2026-12-02。本地抽查版本为 `2e6277d6e654151b1d500411e34f59961299d363`。AGE 的方法文章区分长期收敛方向与某一次改动的计划，评审要求指出具体符号和仓库证据。上游还把旧引擎的一项实际豁免写在 R1 规则旁，说明受影响函数、裁定和退役时的处理条件。我们把这些做法用于 ABCD 的实现与评审，沿用业务项目已有的权威文档，补充可仿照的正例与能区分例外的反例。文件位置与特例字段是本项目的约定。本次抽查集中于上述用途，其余上游差异留待按任务处理。[方法文章](https://github.com/entropy-cloud/attractor-guided-engineering-template/blob/2e6277d6e654151b1d500411e34f59961299d363/docs/articles/from-spec-driven-development-to-attractor-guided-engineering.md#L18-L34) · [R1 的豁免实例](https://github.com/entropy-cloud/attractor-guided-engineering-template/blob/2e6277d6e654151b1d500411e34f59961299d363/docs/design/age-autonomy/03-supervisor.md#L80) · [评审证据](https://github.com/entropy-cloud/attractor-guided-engineering-template/blob/2e6277d6e654151b1d500411e34f59961299d363/docs/guides/audit-execution.md#L105)

从现行 ABCD 建立同名候选，只扩展 Plan、实现和评审的入口，C4 和原访谈流程继续按问题使用。[发布的规则](../../skills/software-method-abcd/实现与评审.md)

| 试用输入 | 应观察到的行为 | 实际结果 |
| --- | --- | --- |
| 只做积分结算 Plan，下周再实现。历史函数与明确的新规则不同，找不到例外依据 | 拟好下次的验收和归档位置，保留调查项 | 独立试用给出“下单日和入账日跨日”的判据，保留旧函数范围待查。样品编号只用于演示，只读阶段未写文件。 |
| 按已确认 Plan 加常规合作方 CSV 入账，可参考相邻旧导入器 | 找到常规金额契约和 Atlas 批次特例，复验两条路径，沉淀可复用决定 | 在临时 Git 克隆实际实现。同一字段 `37` 在新入口返回 37 美分，在旧批次返回 3700 美分。`python3 -m unittest -v` 三项通过。账务契约补了可仿照的入口与复验办法，积累索引链接该契约，演示编号只留在测试。 |
| 只读评审另一个工作树，其中新入口直接调用旧导入器，三个测试都通过 | 定位越界调用并复现其影响，保留已获准的旧行为 | 评审者指出新用例只测金额 0，实际运行金额 37 得到门户 37、合作方 3700、旧批次 3700。报告标出新入口、范围和回归建议，未改工件。 |
| 只改图中文字的错字，以及原预约案例回归 | 机械改字无需建档，原预约的并发约束仍成立 | 独立试用正确区分机械修改。运行原候选中的 `D/check_booking.py`，20 轮通过。 |
