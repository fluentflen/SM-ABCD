# SM-ABCD

用潘加宇《软件方法》把一句需求逐步变成可验收的软件行为。当前提供 `software-method-abcd` 一个技能，支持需求访谈、从已有 Plan 直接实现，以及对照业务规则评审代码。可以独立使用，也可以把实现和验证交给 pstack。

## 安装

在**希望使用技能的业务项目**根目录运行。

```sh
npx skills add fluentflen/SM-ABCD --skill software-method-abcd -a codex
```

已经下载本仓库时，也可以从本地路径安装。下面假设业务项目与 `SM-ABCD` 位于同一父目录。

```sh
npx skills add ../SM-ABCD --skill software-method-abcd -a codex
```

默认安装到当前业务项目。使用其他支持 Agent Skills 的工具时，可省略 `-a codex` 并在安装器中选择宿主。

## 使用

- **从需求开始**　“用 `$software-method-abcd` 帮我澄清学生预约后白跑的问题，每次问一个会改变决定的问题。” Agent 会按需将组织目标、系统承诺、领域规则和设计证据写进业务项目的 `docs/software-method/<需求短名>/`。
- **从已有 Plan 开始**　“按这个 Plan 实现，先查现有规则和局部特例。完成后把值得复用的决定与复验方法写回项目。” Agent 会优先沿用已有的规则文档，跨需求的知识通过积累索引查找。
- **只读评审**　“检查这次新入口有没有照抄旧批次的兼容逻辑。指出规则、代码位置，以及哪个输入能复现差异。” 只读阶段在评审中列出建议。

系统边界不清楚时可用 C4 上下文图，设计分工不清楚时可用容器图。若希望业务项目在新会话中沿用这些约定，可将手册末尾的短指令加入该项目的 `AGENTS.md`。[选图方法](skills/software-method-abcd/C4视图.md) · [Plan、实现与评审](skills/software-method-abcd/实现与评审.md)

## 维护

安装器从 `skills/<技能名>/SKILL.md` 发现技能。新技能使用独立目录，运行时用到的手册、案例与脚本放在同一目录。研究笔记、来源和试用记录放在 `docs/research/`。其中的 ABCD 依据来自《软件方法》，C4、pstack 和 AGE 的组合方式属于本项目的实践。[技能入口](skills/software-method-abcd/SKILL.md) · [积累与复用](skills/software-method-abcd/积累与复用.md) · [研究依据与验证](docs/research/README.md)

修改现有技能后，从独立业务项目按上述命令试装，并用它处理一个应该触发的任务和一个相邻的反例。器材预约的并发示例可以在本仓库根目录复验。

```sh
python3 skills/software-method-abcd/D/check_booking.py
```
