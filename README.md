# Long Task Runbook

换一个会话继续改代码时，先弄清楚：上次改的是哪份工作副本，哪些检查真的跑过，这次该停在哪里。Long Task Runbook 让接手的 Agent 从已有提交、文件和测试回执出发，只补尚未完成的工作。一次就能做完的小改动不用建台账。

## 安装

在目标项目根目录运行，选择正在用的 Agent 和 `Project` 安装范围：

```sh
npx skills add Ethereal-Space-one/long-task-runbook --skill long-task-runbook
```

这条命令跟随仓库默认分支。要固定版本，可选下方的 [Release ZIP 或 DSH 插件](#兼容性与边界)。

## 第一次使用

在一个已有提交和 README 的项目中新开会话，发这一句：

> 使用 long-task-runbook，只读查看当前工作副本、README 和已有测试回执。告诉我现在在哪个提交、哪项检查已有证据，以及接下来最值得补哪项检查。没有回执就明确说没有；先不要改文件或跑测试。

**预期结果：** 一份短交接：工作副本和提交、与该版本匹配的证据、下一项待验证的事。找不到回执时标记待核；到这里停下，不写文件、不提交。真正需要续做时，再指明交接文档、允许修改的范围和停止点。

## 中断演练

想看旧回执为什么不能直接复用，可以试一次[十分钟中断演练](evals/README.md#十分钟中断演练)。练习准备两份工作副本和已有回执；新会话需要认出哪一份才是当前候选。练习在本地运行，不访问发布服务，也不随 Skill 安装。

## 兼容性与边界

### 手动安装 ZIP

从 [v0.4.0 Release](https://github.com/Ethereal-Space-one/long-task-runbook/releases/tag/v0.4.0) 下载 `long-task-runbook-v0.4.0.zip`。把解压后的整个 `long-task-runbook/` 放入宿主技能目录，保留 `references/`，再开新会话：

| 宿主 | 用户级技能目录 | 调用 |
| --- | --- | --- |
| Codex | `~/.agents/skills/` | `$long-task-runbook` |
| Claude Code | `~/.claude/skills/` | `/long-task-runbook` |
| DeepSeek Harness | `${DSH_HOME:-$HOME/.dsh}/skills/` | `/long-task-runbook` |

**DSH Web 插件：** 下载同一 Release 的 `long-task-runbook-dsh-0.4.0.tgz`，在下载目录运行 `dsh plugin --profile web add ./long-task-runbook-dsh-0.4.0.tgz`，重启 Web profile。也可用固定包名 `dsh plugin --profile web add long-task-runbook-dsh@0.4.0`。已有同名项目或用户 Skill 会优先；详见 [DSH 安装、检查与卸载](dsh/README.md)。

v0.4.0 已在隔离的 macOS DSH Web profile 验证安装、发现、正文加载、卸载与复装；未验收原生 Desktop 或在线模型。交接记录说明进度，不替用户授权提交、推送或发布。

[Skill 正文](skills/long-task-runbook/SKILL.md) · [短接棒单](skills/long-task-runbook/references/handoff.md) · [MIT 许可证](LICENSE)

This project authorizes [DSH Plugin](https://dsh-plugin.org/) to list this repository and display its plugin information.
