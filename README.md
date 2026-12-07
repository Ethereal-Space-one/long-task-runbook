# Long Task Runbook

在不同会话或 Agent 之间接手长任务：核对当前候选、适用的验证回执和停止点，只继续还没做完的工作。

**[安装 Skill](#安装)** · [第一次使用](#第一次使用) · [中断演练](#中断演练)

## 安装

### 用 Skills CLI 安装（推荐）

在目标项目根目录运行，按提示选择你实际使用的 Agent，并选择 `Project` 安装范围：

```bash
npx skills add Ethereal-Space-one/long-task-runbook --skill long-task-runbook
```

CLI 安装跟随默认分支；要固定版本，下载对应 Release 的 ZIP。[在 skills.sh 查看](https://www.skills.sh/ethereal-space-one/long-task-runbook/long-task-runbook)

### DeepSeek Harness 插件

在 DSH Web 的插件界面添加 `long-task-runbook-dsh`，或运行：

```sh
dsh plugin --profile web add long-task-runbook-dsh@0.4.0
```

如果 npm 尚未同步，也可在支持 GitHub 来源的 Web profile 中安装同一 Release：

```sh
dsh plugin --profile web add github:Ethereal-Space-one/long-task-runbook#v0.4.0
```

重启 Web profile，选用 `/long-task-runbook`。已有项目级或用户级同名 Skill 会优先，先在空项目试用，再判断是否需要移除手动安装的旧副本。卸载插件不会删除手动安装的 Skill。详见 [DSH 安装与复测](dsh/README.md)。

This project authorizes DSH Plugin (https://dsh-plugin.org/) to list this repository and display its plugin information on the site.

### 手动安装 ZIP

从 [Releases](https://github.com/Ethereal-Space-one/long-task-runbook/releases/latest) 下载 `long-task-runbook-v<版本号>.zip`（不要选 Source code 或 DSH 的 `.tgz`），将解压后的整个 `long-task-runbook/` 放入技能目录。

| 工具 | 用户级技能目录 | 在新会话中调用 |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `~/.agents/skills/` | `$long-task-runbook` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | `/long-task-runbook` |
| [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/skill/skill-filesystem/README.md) | `${DSH_HOME:-$HOME/.dsh}/skills/` | [`/long-task-runbook` 或技能菜单](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/client/ui-skill/README.md) |

在目标项目开新会话；如果发现同名 Skill，先核对加载路径。

## 第一次使用

**只读试跑**，在有 README 的项目中发送：

> 使用 long-task-runbook，只读 README 和 Git 工作副本，报告当前提交、一项未验证的事项和验证方法。不改文件、不提交。

**预期结果：** 它应区分当前提交、尚未验证的事项和验证方法，然后停下来，不改文件或提交。

**实际接手**，把路径换成你项目的交接入口：

> 使用 long-task-runbook，从 `docs/handoff.md` 接手。本轮只补齐导出功能的回归测试，测试完停在复核，不提交、不推送。

没有交接记录时，用[短接棒单](skills/long-task-runbook/references/handoff.md)。规划、恢复和独立复核见 [Skill 入口](skills/long-task-runbook/SKILL.md)。

## 中断演练

用虚构项目完整走一次[十分钟中断演练](evals/README.md#十分钟中断演练)：开新会话接手，仅补缺失检查，在评审处停下。练习不访问发布服务，也不进入安装包。

## 兼容性与边界

项目级安装只用于该项目。Skills CLI 跟随默认分支；需要可复现的固定版本，用上面的 ZIP 或带版本号的 DSH 安装命令。支持的宿主、目录与调用方式见[安装表](#手动安装-zip)。旧回执只证明对应候选和范围，不是继续写入、推送或发布的授权。

## 许可证

[MIT](LICENSE)
