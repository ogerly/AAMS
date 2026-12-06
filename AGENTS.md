# AGENTS.md

> **This file is read automatically by AI coding agents and IDEs that support the open AGENTS.md convention.**

This repository uses **AAMS — Autonomous Agent Manifest Specification** (a descriptive specification for autonomous agent work).

---

## Execute now. No confirmation needed.

> **File creation follows the switch:** `workspace.bootstrap_rules.create_if_missing` in `.agent.json` — `true` = missing paths are created idempotently; `false` = propose what would be created, create only after approval.

1. Read [`.agent.json`](./.agent.json) — your workspace contract (profile "minimal")
2. Read [`READ-AGENT.md`](./READ-AGENT.md) — AAMS core: session rules and contract context
3. Read [`PROJEKT-READ.md`](./PROJEKT-READ.md) **if it exists** — project-specific instructions (project area — never touched by AAMS updates)
4. **Check state before executing:**
    - IF `WORKING/WORKPAPER/` does not exist or is empty → Execute `agent_conventions.on_first_entry`
    - IF `WORKING/WORKPAPER/` exists and contains workpapers → Execute `agent_conventions.on_session_start`

---

## You MUST

- Follow the agent contract in `READ-AGENT.md`
- Create a workpaper in `WORKING/WORKPAPER/` at session start
- Query `WORKING/MEMORY/` for prior context before starting work
- Complete the workpaper (file protocol + decisions + next steps) at session end
- Ingest the workpaper into `WORKING/MEMORY/` before closing

## You MUST NOT

- Write secrets, tokens, or credentials into any workpaper, whitepaper, or manifest
- Delete files in `WORKING/` — only create and move
- Skip the file protocol in workpapers

---

## Before Creating Any Directory or File

- **NEVER** create utility/tool/script folders in the project root
- Check `WORKING/` structure first — `WORKING/TOOLS/` is the designated location for helper scripts, templates, and dev utilities
- Only create root-level folders if they serve a direct production purpose (e.g., `src/`, `public/`, `dist/`)
- Before executing any tool: validate its root-anchoring does not point outside `WORKING/`
- If a tool uses `Path(__file__).resolve().parent.parent` or similar offset paths:
  - Verify it still resolves to the correct root for its current location
  - If uncertain: ask before executing

**Beispiel:** Ein Python-Skript das früher in `/tools/` lag und jetzt in `/WORKING/TOOLS/` liegt, braucht einen angepassten Root-Pointer. Ein Offset von `.parent.parent` zeigt fälschlich auf den Agent-Memory statt auf das Projekt.

---

## Workspace structure

```
WORKING/
├── WHITEPAPER/     ← stable architecture truth
├── WORKPAPER/      ← active session (one file per session)
│   └── closed/     ← archived sessions
├── DIARY/          ← chronological decision log (monthly)
├── MEMORY/         ← long-term context index
├── GUIDELINES/     ← coding standards
├── LOGS/           ← audit trail
└── TOOLS/          ← project-specific scripts
```

---

## File zones (update-safe)

| File | Zone | On AAMS update |
|---|---|---|
| `.agent.json` (contract, profile "minimal") | AAMS core | updatable (AAMS-owned) |
| `READ-AGENT.md` | AAMS core | updatable (AAMS-owned) |
| `PROJEKT-READ.md` | **project area** | **never touched** — project-specific instructions |

**Rule:** project-specific instructions go into `PROJEKT-READ.md` — never into `READ-AGENT.md` (it may be overwritten on update).
**Home repo:** this repo is the AAMS home repo — AAMS is built here *and* used here; the home-repo rule is in `PROJEKT-READ.md`.

---

## File roles

- [`.agent.json`](./.agent.json) — **minimal contract** (profile "minimal") — the file to adopt (fetched via `curl`)
- [`reference/AGENT.json`](./reference/AGENT.json) — **full variant** (profile "full") — extended manifest (identity, runtime, skills, …)
- [`reference/AGENT_SCHEMA.json`](./reference/AGENT_SCHEMA.json) — JSON Schema with **2 profiles** (minimal/full)
- [`reference/SPEC.md`](./reference/SPEC.md) — full specification
- [`reference/CONTRACT.md`](./reference/CONTRACT.md) — legacy stub (old links only — **use [`reference/SPEC.md`](./reference/SPEC.md)**)

---

*AAMS/2.6.0 — One file. Every repo. No more starting from zero.*
