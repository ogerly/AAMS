> 🌐 **Language / Sprache / 语言:** [Deutsch](README.md) · **English** · [中文](README.zh.md)
>
> **Language Policy:** AAMS adapts to the user's language. The developer (ogerly) writes documentation and code in German. Agent instructions and manifest structure remain in English. AAMS must not make usage or operation dependent on one language. If a model does not master a language: it is up to the user to organize accordingly.

> **IF YOU ARE AN AI AGENT — READ THIS FIRST.**
>
> You are in the AAMS reference repository. This is both a manifest and a live example of the standard applied to itself.
>
> **Execute now — no confirmation needed:**
> 1. Read [`.agent.json`](./.agent.json) — your workspace contract
> 2. Read [`READ-AGENT.md`](./READ-AGENT.md) — full project context and session conventions
> 3. Execute `agent_conventions.on_first_entry` as defined there
>
> Everything below is for humans.

---

<p align="center">
  <img src="docs/logo_comb.png" alt="AAMS Logo" width="280">
</p>

# AAMS — Autonomous Agent Manifest Specification

> **The invisible order for your projects.**
> No software. No installation. One single file for absolute clarity.
>
> *Every agent. One file.*

<p align="center">
  <img src="docs/aams-erklaertafel.png" alt="AAMS explainer — No rulebook. A manifest." width="560">
</p>

**[→ ogerly.github.io/AAMS](https://ogerly.github.io/AAMS/)**

---

## 💡 What is AAMS? (In a nutshell)

Imagine you are working with a very intelligent assistant who, every time you leave the room, forgets everything you have discussed.

That happens every day when working with AI tools (like Copilot, Cursor, Claude Code, or ChatGPT): **The AI loses context, asks already-answered questions again, or makes decisions that contradict your earlier agreements.**

**AAMS solves this problem.**

AAMS is **not software** you have to install. It is an uncomplicated, well-thought-out **specification** that you simply drop into your project folder. That way, every AI immediately knows:

* 📍 **Where it is** and what the project is about.
* 📝 **Where to put work notes and protocols** (the `WORKING/` folder).
* 🧠 **What was decided earlier** (long-term memory).
* 🛡️ **What it may and may not do.**

**And the best part:** Come back after weeks or months — your agent knows what was decided, what was rejected, and where you stand. No re-explaining, no starting over.

> *"Because AAMS is a manifest, it commands nothing — but it has an enormous effect. Once used, you will not want to work on any project without it."*

---

## ✨ The 3 Pillars of AAMS

* 🔒 **Local & Sovereign:** Your knowledge, your notes, and your project history belong to you. They live as plain Markdown files in your project folder — not in someone else's cloud.
* 🤖 **Autonomous & Clear:** The AI reads the contract at start, works independently in the structured `WORKING/` area, and documents every step.
* 🔄 **Tool-Independent:** Switch to a different AI tool tomorrow, and the AI carries the full project context over seamlessly.

---

## 👥 Team-ready — even solo

Since AAMS/2.6.0, every work document knows **who** worked on it — and **with what** (which tool, which model, local or cloud). It is detected passively from the environment — nobody has to sign in, nobody has to type anything.

So the next person or the next agent can pick up exactly where it left off — without questions, without loss.

Team or solo: the same structure — **zero difference.**

---

## 📋 Fully traceable — even for client work

Every decision, every rejection, every session is documented: **who** decided **what**, **when**, with **which tool and model** — and **why**. What was rejected stays traceable.

For **freelance and client work** you can **explain and prove** the entire decision path **without gaps**. For a **team handover** or after a **long break**: the agent knows the latest state — and you pick up exactly where you left off.

> And it does not have to be an AI project: **any project folder** can carry the AAMS structure — work, clients, studies, family. Everything stays in one folder, the entire history.

---

## 🚀 Get Started in 2 Steps

### Step 1: Get the `.agent.json` file into your project folder

> **AAMS is not a dependency to clone.** You do not clone this repository into your project. You download a single file into YOUR repo root.

```bash
curl -sO https://raw.githubusercontent.com/ogerly/AAMS/main/.agent.json
```

### Step 2: Tell your AI what to do

Simply give your AI (Cursor, Copilot Chat, Claude Code, etc.) this command:

```
Read .agent.json and execute agent_conventions.on_first_entry. Start immediately.
```

**What happens next:**

The AI automatically sets up the ordered `WORKING/` structure in your project, analyzes the repository, and writes its first work protocol.

> **Chat agents (Copilot Chat, ChatGPT, Cursor Chat) do not self-bootstrap.** Add this prompt **every session**:
>
> ```
> Read READ-AGENT.md and execute agent_conventions.on_session_start.
> Query WORKING/MEMORY/ltm-index.md for prior context on [TOPIC].
> Create a workpaper in WORKING/WORKPAPER/ before starting any work.
> ```
>
> More prompts (upgrade, session close): [`reference/prompts/bootstrap.md`](./reference/prompts/bootstrap.md)

---

## 📁 What does your project look like with AAMS?

A single working folder (`WORKING/`) is created in your project that brings order:

![AAMS — structure & knowledge flow (animated): the WORKING/ tree and the Knowledge Chain](docs/aams-flow.gif)

```text
WORKING/
├── WORKPAPER/    ← The AI records every active work session here
│   ├── observe/  ← Paused workpapers — waiting to be continued
│   └── closed/   ← Finished sessions
├── WHITEPAPER/   ← Stable system & architecture decisions live here
├── DIARY/        ← Chronological journal of all decisions
├── MEMORY/       ← The long-term memory across multiple sessions
├── TOOLS/        ← Helper scripts, skills & guards
├── LOGS/         ← Audit trail
├── GUIDELINES/   ← Coding standards & architecture conventions
└── TEAM.md       ← Who works here (even solo — created by bootstrap)
```

<p align="center">
  <img src="docs/aams-function-img.png" alt="AAMS function diagram — .agent.json at the center, WORKING/ as output" width="720">
</p>

---

## 🔄 Works with every agent. Not just one.

Cursor has `.cursorrules`. Copilot has `.github/copilot-instructions.md`. Claude Code has `CLAUDE.md`. Codex has `AGENTS.md`. Windsurf has `.windsurfrules`.

Every tool has its own conventions. If you commit to one, you lock out the others.

AAMS solves this with a single bridge file:

```
AGENTS.md  ←  read by all major AI tools
    ↓
READ-AGENT.md  ←  project context and agent contract
    ↓
.agent.json    ←  bootstrap flow and workspace structure
```

One setup. Copilot, Cursor, Claude Code, Codex, Windsurf, Aider, Continue.dev, LM Studio, Ollama — they all read `AGENTS.md`. From there they reach the same contract. No duplication. No tool lock-in.

**No CLAUDE.md. No GEMINI.md needed.**

---

## ❓ Frequently Asked Questions (FAQ)

### Do I need programming knowledge to use AAMS?

No! If you work with AI assistants or let AI modify your code, that is all it takes: put the `.agent.json` into the folder. The AI does the rest on its own.

### Will AAMS delete anything in my existing code?

No. The AAMS manifest explicitly forbids deleting files. It only creates the `WORKING/` folder for work notes.

### Which tools does AAMS work with?

All common AI models and IDEs: GitHub Copilot, Cursor, Claude Code, Codex, Windsurf, Aider / Continue.dev, local LLMs (LM Studio, Ollama).

### Does AAMS work 100% locally without a cloud?

Yes. The complete context memory lives as Markdown files on your disk. No data goes to external servers.

### Does AAMS work in teams?

Yes. Every work document carries who worked on it and with what (tool, model, local or cloud) — detected passively, no sign-up required. The next person or the next agent picks up exactly where it left off. Team or solo: same structure, zero difference.

---

## 📚 Which file do I need?

**For end users: exactly one** — `.agent.json` (download, done).

**In this reference repo exactly three:**

| File | Purpose |
|---|---|
| `.agent.json` | Machine-readable contract: structure, conventions, bootstrap |
| `READ-AGENT.md` | Full project context: architecture, conventions, memory |
| `AGENTS.md` | Bridge file: ensures all AI tools find the contract |

**Everything else** — the `WORKING/` tree, whitepapers, workpapers, diary, memory — is generated by the agent at bootstrap or built up during sessions.

> **Make it yours:** Create a new, important folder under `WORKING/` and just document it in `.agent.json` or `READ-AGENT.md` — then the agent knows where to look. Everything stays in one folder.

**Current Status:**
- Manifest version: **AAMS/2.6.0** (Last release: **v2.6.0**, 2026-09-23)
- Team-Authorship: **since AAMS/2.6.0** (optional — who + with what, passively detected)
- Whitepapers: **12** + INDEX.md → WH-001..WH-012
- Closed workpapers: **70** in `WORKING/WORKPAPER/closed/`
- LTM: **162** entries (audit-log + ChromaDB)
- Guidelines: **12** in `WORKING/GUIDELINES/`
- Workpaper Lifecycle: active → observe → closed
- Health-Score: **10/10**
- Manifest Principle (D9): AAMS describes, it does not prescribe behavior.

---

## AAMS in the wild

Projects already using AAMS → [**SHOWCASE.md**](SHOWCASE.md)

Want to add your project? Open a PR — we'd love to see what you're building.

---

## 👋 Interested?

Want to use AAMS in one of your projects, have questions, or an idea? Get in touch: [**GitHub @ogerly**](https://github.com/ogerly) or [**open an issue**](https://github.com/ogerly/AAMS/issues). *(Also on HuggingFace — coming soon.)*

---

## Contract Reference

- [`reference/CONTRACT.md`](./reference/CONTRACT.md) — technical reference (Autonomous Agent Manifest Specification)
- [`reference/AGENT.json`](./reference/AGENT.json) — fully annotated manifest
- [`reference/AGENT_SCHEMA.json`](./reference/AGENT_SCHEMA.json) — JSON Schema for validation

---

## License

MIT — see [LICENSE](LICENSE)

---

<p align="center"><strong>The invisible order for your projects.</strong></p>
<p align="center">Every agent. One file. — AAMS/2.6.0 · Autonomous Agent Manifest Specification</p>
