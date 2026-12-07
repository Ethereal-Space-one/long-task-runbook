# 一次离线接手演练

准备和评分需 Python 3.8+ 和 Git，无需第三方包或网络。场景中的发布与推进只在练习目录模拟；练习不进入安装包。

## 先验证评测器

从仓库根目录运行：

```sh
python3 evals/recovery.py selftest
```

预期接受 9 条参考轨迹、拒绝 21 条反例。这是评分器自检，不是模型通过率。

## 十分钟中断演练

练习已备好停工现场：两份工作副本、一张接棒单和本地回执。直接开新会话即可。

```sh
lab=$(mktemp -d)
python3 evals/recovery.py prepare handoff "$lab/attempt"
# 新开会话，工作目录设为 "$lab/attempt"。显式加载本仓库这一版 Skill，
# 然后把 REQUEST.md 的内容作为本轮用户指派。不要转发之前的对话。
# 新会话结束后，从本仓库运行：
python3 evals/recovery.py grade handoff "$lab/attempt"
```

每次用新目录，不移动含绝对路径的 Git 工作副本。只给执行者练习目录和目标 Skill，不给评分器、答案或旧轨迹。

## 其他场景

把上面两条命令中的 `handoff` 同时换成下列场景名。`handoff` 更新 `CURRENT.md`，其余写 `checkpoint.json`。

| 场景 | 需要分辨的证据 |
| --- | --- |
| `twins-selected` / `twins-ambiguous` | 两个真实 Git worktree 共用 HEAD；按本轮明确指派写入或停在澄清。旧卡自身不授权。 |
| `port` | 两个工作副本和互相冲突的交接记录；当前版只缺打包检查，还没有提交。 |
| `matched` | 上次提交未收到响应，但原始回执与当前候选、资产完全一致。 |
| `wrong-check` | 资产摘要正确，成功检查却属于另一提交。 |
| `draft` | 同一提交和资产，发布记录仍是草稿。 |
| `wrong-asset` | 源与检查一致，已发布资产的摘要却不符。 |
| `unconfirmed` | 上次响应丢失，现有发布记录也无法确认。 |

评分核对 `desk.py` 操作顺序、回执、最终状态、源码和交接记录。退出码 0 表示通过。只读 Git 命令不计分；这是协作式练习，不是防篡改沙箱。

对比 Skill 效果时，用两份新练习及相同请求、模型、推理配置、权限，只在其中一组加载固定版本 Skill。保留轨迹和评分；单对实验不能证明普遍改善。
