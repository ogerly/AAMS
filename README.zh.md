> 🌐 **语言 / Language / Sprache:** [Deutsch](README.md) · [English](README.en.md) · **中文**
>
> **语言政策：** AAMS 会适应用户的语言。开发者（ogerly）用德语编写文档和代码。代理指令和清单结构保持英语。AAMS 不得让使用和运行依赖某一种语言。如果某个模型不掌握某种语言：由使用者自行组织。

> **如果你是 AI 代理 — 请先阅读这里。**
>
> 你现在在 AAMS 参考仓库中。这既是一个 Manifest（清单），也是该标准应用于自身的实例。
>
> **立即执行 — 无需确认：**
> 1. 读取 [`.agent.json`](./.agent.json) — 你的工作空间合约
> 2. 读取 [`READ-AGENT.md`](./READ-AGENT.md) — 完整的项目上下文和会话约定
> 3. 执行其中定义的 `agent_conventions.on_first_entry`
>
> 以下内容面向人类。

---

<p align="center">
  <img src="docs/logo_comb.png" alt="AAMS Logo" width="280">
</p>

# AAMS — Autonomous Agent Manifest Specification

> **你项目的隐形秩序。**
> 不是软件。无需安装。一个文件带来绝对的清晰。
>
> *每个代理。一个文件。*

<p align="center">
  <img src="docs/aams-erklaertafel.png" alt="AAMS 图解 — 不是规则集，而是宣言。" width="560">
</p>

**[→ ogerly.github.io/AAMS](https://ogerly.github.io/AAMS/)**

---

## 💡 AAMS 是什么？（一句话说清）

想象一下，你和一个非常聪明的助手合作，但它每次离开房间后，都会忘记你们讨论过的所有事情。

使用 AI 工具（如 Copilot、Cursor、Claude Code 或 ChatGPT）时，每天都是如此：**AI 丢失上下文，重复询问已经回答过的问题，或者做出与你早前约定相矛盾的决定。**

**AAMS 解决了这个问题。**

AAMS **不是**需要安装的软件。它是一套简单而周到的**规范**（Specification），你只需把它放进项目文件夹。这样一来，每个 AI 都能立即知道：

* 📍 **它在哪里**，项目是关于什么的。
* 📝 **工作笔记和协议应该放在哪里**（`WORKING/` 文件夹）。
* 🧠 **之前做过哪些决定**（长期记忆）。
* 🛡️ **它被允许做什么，不允许做什么。**

**而且最棒的是：** 几周或几个月后回来 — 你的 AI 知道做过哪些决定、否决了哪些、你现在处于什么位置。无需重新解释，无需从头再来。

> *"AAMS 是清单，它不命令任何东西 — 但它能产生巨大的效果。用过一次，你就再也不想没有它地工作。"*

---

## ✨ AAMS 的三大支柱

* 🔒 **本地 & 自主：** 你的知识、笔记和项目历史属于你。它们以纯 Markdown 文件的形式存放在项目文件夹中 — 而不是别人的云里。
* 🤖 **自主 & 清晰：** AI 启动时读取契约，在结构化的 `WORKING/` 区域中独立工作，并记录每一个步骤。
* 🔄 **工具无关：** 明天你换一个 AI 工具，AI 也能无缝地带走完整的项目上下文。

---

## 👥 团队就绪 — 即使是单人

自 AAMS/2.6.0 起，每份工作文档都知道**谁**处理过它 — 以及**用什么**（哪个工具、哪个模型、本地还是云端）。这些信息从环境中被动识别 — 无需任何人注册，无需任何人输入。

这样，下一位接手者（人或 AI）就能准确地从停下的地方继续 — 没有问题，没有损失。

团队或单人：同一套结构 — **零差异**。

---

## 📋 完全可追溯 — 即使是外包工作

每一个决定、每一次否决、每一次会话都有记录：**谁**在**什么时候**、用**哪个工具和模型**做了**什么**决定 — 以及**为什么**。被否决的内容依然可追溯。

对于**自由职业和外包工作**，你可以**无缺口地解释并证明**完整的决策路径。在**团队交接**或**长期中断**之后：AI 知道最新的状态 — 你可以准确地从停下的地方继续。

> 而且它不必是一个 AI 项目：**任何项目文件夹**都可以承载 AAMS 结构 — 工作、客户、学习、家庭。所有东西都保留在一个文件夹里，完整的历史。

---

## 🚀 两步开始

### 第 1 步：把 `.agent.json` 文件放入你的项目文件夹

> **AAMS 不是需要克隆的依赖。** 你不需要把这个仓库克隆到你的项目中。你只需下载一个文件到你的仓库根目录。

```bash
curl -sO https://raw.githubusercontent.com/ogerly/AAMS/main/.agent.json
```

### 第 2 步：告诉你的 AI 该做什么

只需给你的 AI（Cursor、Copilot Chat、Claude Code 等）下达以下命令：

```
Read .agent.json and execute agent_conventions.on_first_entry. Start immediately.
```

**接下来会发生什么：**

AI 会自动在你的项目中建立有序的 `WORKING/` 结构，分析仓库，并写下第一份工作协议。

> **聊天代理（Copilot Chat、ChatGPT、Cursor Chat）不会自举。** 每次会话都粘贴这段提示：
>
> ```
> Read READ-AGENT.md and execute agent_conventions.on_session_start.
> Query WORKING/MEMORY/ltm-index.md for prior context on [主题].
> Create a workpaper in WORKING/WORKPAPER/ before starting any work.
> ```
>
> 更多提示（升级、会话结束）：[`reference/prompts/bootstrap.md`](./reference/prompts/bootstrap.md)

---

## 📁 使用 AAMS 后，你的项目是什么样子？

你的项目中会创建一个工作文件夹（`WORKING/`），带来秩序：

![AAMS — 结构与知识流（动画）：WORKING/ 树与知识链](docs/aams-flow.gif)

```text
WORKING/
├── WORKPAPER/    ← AI 在这里记录每个当前工作会话
│   ├── observe/  ← 暂停的工作简报 — 等待继续
│   └── closed/   ← 已完成的会话
├── WHITEPAPER/   ← 稳定的系统与架构决策在这里
├── DIARY/        ← 所有决定的时间日志
├── MEMORY/       ← 跨多个会话的长期记忆
├── TOOLS/        ← 辅助脚本、技能与守卫
├── LOGS/         ← 审计追踪
├── GUIDELINES/   ← 编码标准与架构约定
└── TEAM.md       ← 谁在这里工作（即使单人 — 由引导创建）
```

<p align="center">
  <img src="docs/aams-function-img.png" alt="AAMS 功能图 — .agent.json 为中心，WORKING/ 为输出" width="720">
</p>

---

## 🔄 适用于每个代理。不仅仅是某一个。

Cursor 有 `.cursorrules`。Copilot 有 `.github/copilot-instructions.md`。Claude Code 有 `CLAUDE.md`。Codex 有 `AGENTS.md`。Windsurf 有 `.windsurfrules`。

每个工具都有自己的约定。如果你固定使用其中一个，就把其他工具排除在外了。

AAMS 用一个桥接文件解决了这个问题：

```
AGENTS.md  ←  被所有主要 AI 工具读取
    ↓
READ-AGENT.md  ←  项目上下文和代理合约
    ↓
.agent.json    ←  引导流程和工作空间结构
```

一套设置。Copilot、Cursor、Claude Code、Codex、Windsurf、Aider、Continue.dev、LM Studio、Ollama — 它们都读取 `AGENTS.md`。从那里到达同一个合约。无重复。无工具锁定。

**不需要 CLAUDE.md。不需要 GEMINI.md。**

---

## ❓ 常见问题 (FAQ)

### 使用 AAMS 需要编程知识吗？

不需要！如果你和 AI 助手一起工作，或者让 AI 修改你的代码，只需把 `.agent.json` 放进文件夹就够了。AI 会自己完成其余工作。

### AAMS 会删除我现有代码中的任何东西吗？

不会。AAMS 清单明确禁止删除文件。它只创建工作笔记用的 `WORKING/` 文件夹。

### AAMS 支持哪些工具？

所有常见的 AI 模型和 IDE：GitHub Copilot、Cursor、Claude Code、Codex、Windsurf、Aider / Continue.dev、本地 LLM（LM Studio、Ollama）。

### AAMS 能 100% 本地运行、不用云吗？

能。完整的上下文记忆以 Markdown 文件的形式存放在你的硬盘上。没有数据发往外部服务器。

### AAMS 适用于团队吗？

适用。每份工作文档都记录谁处理过它以及用什么（工具、模型、本地或云端）— 被动识别，无需注册。下一位接手者（人或 AI）准确地从停下的地方继续。团队或单人：同一套结构，零差异。

---

## 📚 我需要哪个文件？

**对最终用户：只要一个** — `.agent.json`（下载，完成）。

**在这个参考仓库中，恰好三个：**

| 文件 | 用途 |
|---|---|
| `.agent.json` | 机器可读合约：结构、约定、引导 |
| `READ-AGENT.md` | 完整项目上下文：架构、约定、记忆 |
| `AGENTS.md` | 桥接文件：确保所有 AI 工具找到合约 |

**其他一切** — `WORKING/` 目录树、白皮书、工作简报、日记、记忆 — 由代理在引导时生成或在会话期间建立。

> **让它属于你：** 在 `WORKING/` 下创建一个对你重要的新文件夹，只需在 `.agent.json` 或 `READ-AGENT.md` 中记录它 — 代理就知道去哪里找。所有东西都保留在一个文件夹里。

**当前状态：**
- 清单版本: **AAMS/2.6.0**（最新 release: **v2.6.0**，2026-09-23）
- 团队署名: **自 AAMS/2.6.0**（可选 — 谁 + 用什么，被动识别）
- 白皮书: **12** + INDEX.md → WH-001..WH-012
- 已关闭工作简报: **70** 份，位于 `WORKING/WORKPAPER/closed/`
- LTM: **162** 条（审计日志 + ChromaDB）
- 指南: **12** 份，位于 `WORKING/GUIDELINES/`
- 工作简报生命周期: active → observe → closed
- 健康评分: **10/10**
- 清单原则 (D9): AAMS 描述，不规定行为。

---

## AAMS 在真实世界中

已在使用的 AAMS 的项目 → [**SHOWCASE.md**](SHOWCASE.md)

想添加你的项目？提交一个 PR — 我们很乐意看看你在构建什么。

---

## 👋 感兴趣？

想在自己的项目中使用 AAMS、有问题或有想法？欢迎联系：[**GitHub @ogerly**](https://github.com/ogerly) 或 [**打开一个 Issue**](https://github.com/ogerly/AAMS/issues)。*（也将在 HuggingFace 上 — 即将推出。）*

---

## 合约参考

- [`reference/CONTRACT.md`](./reference/CONTRACT.md) — 技术参考（Autonomous Agent Manifest Specification）
- [`reference/AGENT.json`](./reference/AGENT.json) — 完整注释清单
- [`reference/AGENT_SCHEMA.json`](./reference/AGENT_SCHEMA.json) — 用于验证的 JSON Schema

---

## 许可证

MIT — 参见 [LICENSE](LICENSE)

---

<p align="center"><strong>你项目的隐形秩序。</strong></p>
<p align="center">每个代理。一个文件。 — AAMS/2.6.0 · Autonomous Agent Manifest Specification</p>
