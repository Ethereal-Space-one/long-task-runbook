# DeepSeek Harness

插件只把本仓库的 `skills/long-task-runbook/` 注册为 DSH 内置可加载内容。无安装脚本、专用后台、独立网络请求或工作区写入。Codex、Claude Code 和其他客户端仍可用同一个 Skill ZIP。

- 安装：`dsh plugin --profile web add long-task-runbook-dsh@0.4.0`
- 调用：重启 Web profile，选用 `/long-task-runbook`
- 升级：已有插件用 `dsh plugin --profile web update long-task-runbook-dsh`，随后在应用里核对安装版本。需要固定旧版本时先卸载插件再安装显式版本。
- 卸载：`dsh plugin --profile web remove long-task-runbook-dsh`，然后重启。
- 排查同名项：先在没有本地副本的项目试用。本地项目/用户 Skill 的优先级高于插件包。不要为更新插件自动清理本地副本。
- 若尚未从 npm 获取，在支持 GitHub 来源的 Web profile 使用 `dsh plugin --profile web add github:Ethereal-Space-one/long-task-runbook#v0.4.0`。
- Desktop 的插件和运行环境由客户端管理；不能把 Web profile 的验证当作原生客户端验证。

## 发版检查

从固定候选提交 `npm pack --ignore-scripts`，检查 tarball 只有清单、补丁、DSH 入口、MIT 许可和原始 Skill。用空 DSH 目录安装该 tarball，核对原生目录中的 Skill 名称、路径和正文。再加一份项目级同名 Skill，确认它优先；卸载时保留项目文件；移走测试用副本后 catalog 应不再列出该 Skill。再用同一包复装确认能恢复。运行原有离线场景回归，Release 标签、npm 版本和市场收录的实际安装来源各自回读。
