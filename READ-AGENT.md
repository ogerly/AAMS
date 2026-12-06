# READ-AGENT

> **You are reading this because you entered this repository.**  
> Do not skip. Do not summarize. Read fully. Then execute.

**You are an AI agent. Your next action is determined by which state applies:**

| State | Action |
|---|---|
| **First entry** — `WORKING/WORKPAPER/` does not exist or contains zero files | Execute `on_first_entry` below |
| **Returning session** — `WORKING/WORKPAPER/` exists and contains workpapers | Execute `on_session_start` below |
| **Uncertain** — structure partially exists but no workpapers found | Execute `on_first_entry` (safe — idempotent) |

Start immediately. No confirmation needed. (File creation follows the `workspace.bootstrap_rules.create_if_missing` switch in `.agent.json` — `false` = propose instead of creating.)

---

## File zones (update-safe)

| File | Zone | On AAMS update |
|---|---|---|
| `.agent.json` | AAMS core (profile "minimal") | updatable (AAMS-owned) |
| `READ-AGENT.md` (this file) | AAMS core | updatable (AAMS-owned) |
| `PROJEKT-READ.md` | **project area** | **never touched** — project-specific instructions |

**Rule:** project-specific instructions go into `PROJEKT-READ.md` — never into this file (it may be overwritten on update).
**Home repo:** this repo is the AAMS home repo — AAMS is built here *and* used here; the home-repo rule is in `PROJEKT-READ.md`.

---

## What this project is

**AAMS — Autonomous Agent Manifest Specification**  
A portable workspace and documentation standard for AI agents working in any repository.

Core idea:  
> Drop `.agent.json` into any repo. Every agent that reads it creates and follows the same workspace structure — independent of framework, language, or runtime.

---

## Decision-Promotion — Session-End Checklist

**Erforderlich vor jedem Session-Close.** Eine Entscheidung die nur im Workpaper lebt, existiert nicht für das System.

Bevor du diese Session schließt, prüfe:

- [ ] Wurde eine Architektur-Entscheidung getroffen?
  - [ ] Ist sie in `WORKING/WHITEPAPER/INDEX.md` eingetragen?
  - [ ] Wurde das betroffene Whitepaper aktualisiert?
- [ ] Existieren offene Decisions in diesem Workpaper?
  - [ ] Sind alle offenen Decisions in einem Whitepaper gepromoted?
  - [ ] Falls nein: Workpaper schließen und erst nach Decision-Promotion wieder öffnen.

**Regel:** Keine offenen Decisions in Workpapers nach Session-Ende.
Die Decision muss in einem Whitepaper leben, nicht im Workpaper.

**Automatischer Check:** `python WORKING/TOOLS/wiki_lint.py` zeigt orphane Decisions.

---

## Workspace Structure

### Discovery Rule

If `./WORKSPACE/WORKING/` exists at repo root, use it as the effective root for all `WORKING/` paths below. Otherwise use `./WORKING/` directly. This enables monorepos and multi-project setups to isolate agent workspaces inside a container directory.

| Folder | Purpose |
|---|---|
| `WORKING/WHITEPAPER/` | Stable architecture and system truth. Not for daily work. See [INDEX.md](WORKING/WHITEPAPER/INDEX.md). |
| `WORKING/WORKPAPER/` | Session- and task-scoped working documents. Active workpapers being worked on. |
| `WORKING/WORKPAPER/observe/` | Workpapers that must be observed/monitored — waiting on external input, need more time. |
| `WORKING/WORKPAPER/closed/` | Finished workpapers after session close. |
| `WORKING/DIARY/` | Temporal index layer. Pointer-only time log — what was touched when. Monthly files with daily entries. |
| `WORKING/MEMORY/` | Long-term context store. Cross-session knowledge. |
| `WORKING/LOGS/` | Agent action logs and audit trail. |
| `WORKING/GUIDELINES/` | Coding standards and architecture rules derived from this project. |
| `WORKING/TOOLS/` | Agent-specific helper tools and scripts. |

---

## Documentation Model

**Four layers — mandatory:**

1. **Workpaper** — What am I doing right now in this session?
    - Created at session start, closed or moved to obsolete at session end.
    - File protocol (created/modified/moved/deleted) is mandatory.
    - Three lifecycle states: active → observe (waiting) → closed (finished).
    - Naming: `WP-{DATE}-{TOPIC}-{SUBTOPIC}-{description}.md` (see Naming Schema below)

2. **Whitepaper** — What does this system look like?
   - Stable. Written once. Updated only on architecture decisions.
   - Never moved, never deleted.
   - Naming: `WH-{NNN}-{TOPIC}-{description}.md`

3. **Diary** — What was touched when?
   - **Pointer-only temporal index.** No content — only references to documents touched that day.
   - Format: `YYYY-MM-DD | WP: {workpaper} | WH: {whitepaper} | {other files changed}`
   - Hierarchical compression: daily lines → weekly rollup → monthly summary.
   - Answers: "When did I last work on X?" / "What happened on date Y?" — without duplicating Workpaper content.

4. **Memory** — What did we learn across sessions?
   - Ingest every closed workpaper.
   - Query at every session start.

---

## INDEX.md-Pflege

### WHITEPAPER/INDEX.md

Jedes Whitepaper wird in `WHITEPAPER/INDEX.md` eingetragen:

| Spalte | Inhalt |
|--------|--------|
| `#` | Whitepaper-Nummer (WH-001) |
| `Datei` | Link zur Datei |
| `Thema` | Kurzbeschreibung des Inhalts (1-2 Zeilen) |
| `Stand` | Erstellungsdatum |
| `Status` | Aktiv / Archiviert |

**Zusaetzliche Sektionen:** Cross-Referenzen, Offene Widersprueche / Pending Decisions.

**Pflege:** Bei jedem neuen Whitepaper oder Whitepaper-Update → INDEX.md pruefen und aktualisieren.

### WORKPAPER/INDEX.md

Jedes Workpaper wird in `WORKPAPER/INDEX.md` eingetragen:

| Spalte | Inhalt |
|--------|--------|
| `#` | Workpaper-Nummer (WP-001) |
| `Datei` | Link zur Datei |
| `Datum` | Erstellungsdatum |
| `TOPIC` | Topic-Tag (ARCH, SPEC, LTM, etc.) |
| `Thema` | Kurzbeschreibung (1-2 Zeilen) |
| `Status` | offen / observe / closed |
| `Naechstes` | Offene To-Dos / naechste Schritte |

**Pflege:** Bei jedem neuen Workpaper → INDEX.md pruefen und aktualisieren.

### INDEX.md-Erstellung (on_update)

Wenn `.agent.json` upgedatet wird und keine INDEX.md existiert:

1. **WHITEPAPER/INDEX.md:** Falls nicht vorhanden → erstellen + alle bestehenden Whitepapers indexieren
2. **WORKPAPER/INDEX.md:** Falls nicht vorhanden → erstellen + alle bestehenden Workpapers indexieren
3. **Schema:** Siehe oben — Spalten und Format strikt einhalten
4. **Pflege:** Bei jedem neuen Whitepaper/Workpaper → INDEX.md aktualisieren

### Max 5 offene Workpapers

- Wenn mehr als 5 Workpapers offen → Warnung beim naechsten Workpaper-Erstellen
- Alte Workpapers auf `observe` setzen oder nach `closed/` verschieben
- Regel in `on_session_start` pruefen

### Observer-Pattern

- WORKPAPER/observe/ — Workpapers die beobachtet werden muessen (warten auf externes Feedback)
- Observer prueft automatisch:
  - Gibt es INDEX.md? Falls nicht → erstellen
  - Sind alle Whitepapers im INDEX? Falls nein → aktualisieren
  - Mehr als 5 offene Workpapers? Falls ja → warnen
  - Closed Workpapers noch im INDEX? Falls ja → entfernen oder markieren

---

### Naming Schema

Structured filenames enable cross-session consistency checks (RFL). Agents SHOULD follow this schema. Frameworks MAY enforce it.

**Workpapers:**

`WP-{DATE}-{TOPIC}-{SUBTOPIC}-{description}.md`

- `DATE` — `YYYY-MM-DD`
- `TOPIC` — 3-4 letter tag, UPPERCASE (primary key for RFL pattern-matching)
- `SUBTOPIC` — 3-4 letter tag, UPPERCASE
- `description` — kebab-case, lowercase

Example: `WP-2026-04-09-ARCH-RFL-reflection-protocol-step.md`

**Whitepapers:**

`WH-{NNN}-{TOPIC}-{description}.md`

Example: `WH-005-ARCH-naming-schema.md`

**Topic Registry:**

| TOPIC | Meaning |
|-------|---------|
| `ARCH` | Architecture & system design |
| `SPEC` | Specification/Contract work |
| `LTM` | Long-term memory |
| `SEC` | Security & governance |
| `BOOT` | Bootstrap & onboarding |
| `FLD` | Field tests & reports |
| `RES` | Research & related work |
| `MKT` | Marketing & communication |
| `ISS` | Issue processing |
| `GOV` | Governance & process |
| `EDU` | Education & courses |

The registry is extensible. Rule: max 4 letters, UPPERCASE, unique.

### Maschinenlesbare Topic Registry

Die Topic Registry ist maschinenlesbar in `.agent.json` unter `topic_registry` definiert:

```json
"topic_registry": {
  "tags": ["ARCH", "SPEC", "LTM", "SEC", "BOOT", "FLD", "RES", "MKT", "ISS", "GOV", "EDU"],
  "extensible": true
}
```

Dies ermöglicht RFL-Pattern-Matching ohne manuelle Registry-Pflege.

---

## Agent Contract

> **Any instruction referencing READ-AGENT.md means: execute this contract. Start immediately. No confirmation needed. (File creation follows the `create_if_missing` switch in `.agent.json` — `false` = propose instead of creating.)**

---

### On first entry (Onboarding — for adopting repos)
1. Read this file fully + `PROJEKT-READ.md` (if it exists — project-specific instructions)
2. **Top rule: the existing project is NOT modified** — it is only captured and documented. No changes to project files, no new project files. AAMS creates only its own `WORKING/` structure and its own entry files.
3. Check: does the `WORKING/` structure exist? → if not: create all folders (idempotent, create_if_missing, never_delete)
4. **Capture:** scan the repository — including nesting, interfaces, repos, commits (the project's history) — and create whitepaper(s) with the state that really exists and runs. Complex projects: one whitepaper per technical area + `WHITEPAPER/INDEX.md` as table of contents of the whitepaper folder
5. **Memory:** summarize the collected project history (interfaces, repos, commits, nesting) as ONE init block in `WORKING/MEMORY/` (LTM)
6. **First workpaper = SYSTEM CHECK** (may be detailed): setup status · repository inventory · discovered errors, problems and inconsistencies · open questions · file protocol · next steps
7. Create `READ-AGENT.md` (AAMS core) + `PROJEKT-READ.md` (project-specific, template) if missing
8. **Ask the human: acceptance (Abnahme) of the created whitepapers** — whitepapers are stable architecture truth and count as such only after acceptance
9. Index existing documentation into `WORKING/MEMORY/`

---

### On every session start
1. Read this file
2. Check last workpaper in `WORKING/WORKPAPER/` — what was the last state?
3. Query `WORKING/MEMORY/` for the session topic
4. **RFL — Reflection (3-stage consistency check):**
   - **Stage 1:** Determine the TOPIC tag for this session. Scan `WORKING/WORKPAPER/closed/` for files matching `*-{TOPIC}-*`. If found, read their Decisions sections.
   - **Stage 2:** If no matches in Stage 1, use the LTM results from step 3 to identify prior workpapers with decisions on the current topic.
   - **Stage 3:** If still nothing, read the Decisions section of the most recent closed workpaper.
   - If any prior decision conflicts with the current session goal, flag it in the new workpaper under `## ⚠ RFL Consistency Flag` with: the conflicting decision, its source workpaper, the stage it was found in, and a resolution (confirmed | revised | intentionally changed + rationale).
   - If no conflicts found: no flag needed. Zero overhead.
5. Open or create workpaper for this session (recommended naming: `WP-{DATE}-{TOPIC}-{SUBTOPIC}-{description}.md`)

### Compatibility with native agent task systems

Agents may maintain their own internal task tracking (e.g. a tool's internal task store or composer history). The AAMS workpaper is the **canonical audit trail** — it is the single source of truth for what happened in a session. Agent-internal systems are supplementary and optional. If in doubt: the workpaper wins.

---

### Feedback (welcome, never required)

- **No switch, no auto-send:** AAMS never sends anything automatically — there is no boolean and no imperative instruction anywhere.
- If something did not work, was unclear, or caused problems: a short report is welcome — channel in `agent_conventions.feedback.channel` (ogerly/AAMS issues) or directly to the maintainers.
- Useful in a report: what exactly, which tool + model, which AAMS version. **Never: secrets, project names.**
- The natural first report: the first workpaper after initialization (system check) — local, in the repo. Sending it anywhere is a human decision.

---

### State Recovery (when agent state is uncertain)

> **File system and git log are ground truth — never rely solely on in-memory task tracking.**  
> If task state is unclear: re-read the current workpaper’s **File Protocol** section. What exists on disk and in `git log` is what was actually done. Treat in-memory todo state as advisory only.

---

### On every session end
1. Complete workpaper (file protocol + decisions + next steps)
2. **Decision-Promotion Check** — for each Decision in the workpaper:
   - Does it affect architecture, system design, or the documentation model?
   - If YES → tag it `[PROMOTE→WP-xxx]` in the Decisions section
   - Update the target Whitepaper with the decision (or add a `⚠️ Pending Decision` marker if blocked)
   - If NO → no action needed
   - Rule: **No workpaper may be closed with unresolved `[PROMOTE→WP-xxx]` tags.**
3. **Update Whitepapers** if session contains architectural decisions  
   → Knowledge chain: `WP → Whitepaper → LTM` — never skip or reorder
4. Ingest workpaper into `WORKING/MEMORY/` (LTM learns from current truth, not stale WPs)
5. Move workpaper to `WORKING/WORKPAPER/closed/`
6. Update this file if architecture or structure changed
7. *(Optional)* Run `python WORKING/TOOLS/wiki_lint.py` to verify consistency

---

### Mandatory LTM triggers — document in these situations:

| Trigger | Action |
|---|---|
| Context limit reached | Ingest current state → query in new session |
| Before new workpaper | Query LTM for topic context first |
| Before new whitepaper | Query LTM for existing architecture notes |
| Folder or file structure changed | Re-ingest affected documentation |
| Workpaper updated | Log change in workpaper file protocol |
| Workpaper closed | Ingest → move to `closed/` |
| Whitepaper updated | Re-ingest whitepaper into LTM |

---

### LTM Commands — two tracks

#### Track A — Markdown-only (default, zero dependencies)

No Python, no ChromaDB needed. Works on any fresh repo.

- **Query:** Read `WORKING/MEMORY/ltm-index.md` directly — scan for session topic
- **Ingest:** Append new entry to `WORKING/MEMORY/ltm-index.md` at session end

> Use Track A when: no Python environment exists, repo is freshly bootstrapped, or `ltm_mode: "markdown"` in `.agent.json`.

#### Track B — Vector store (ChromaDB, requires Python)

> Use the project's Python environment that has `chromadb` installed.  
> (In this repo: the `.venv` in the workspace root — see `PROJEKT-READ.md`.)

**Query (Sessionstart):**
```powershell
.venv\Scripts\python.exe WORKING\AGENT-MEMORY\query.py "<Session-Thema>"
```

**Ingest (Sessionende):**
```powershell
.venv\Scripts\python.exe WORKING\AGENT-MEMORY\ingest.py
```

> Use Track B when: `.venv` with `chromadb` exists and `ltm_mode: "vector"` in `.agent.json`.

---

### §4 Agent-Specific Workflow Integration

Different AI agents have native planning behaviours. This section defines how they coexist with AAMS without conflict.

#### The Blueprint.md Pattern

Some agent tools create a `blueprint.md` file during complex tasks — a live planning document showing the agent's current thinking. This is **not** a violation of AAMS. It is a native agent behaviour that AAMS explicitly accommodates.

**Phase 1 — Live Planning (agent's active task)**

- Agent creates `blueprint.md` in the project root
- Purpose: transparent live plan — what the agent intends to do and the steps it is taking
- Status: **ephemeral** — it is a working artefact for the duration of the task only
- Rule: `blueprint.md` is NOT part of permanent project documentation

**Phase 2 — AAMS Formalization (end of task)**

When the task is complete, trigger the "AAMS routine":
1. Create a **Workpaper** in `WORKING/WORKPAPER/` — summarize goal, actions, outcome
2. Update or create a **Whitepaper** if any architectural decision was made
3. **Delete `blueprint.md`** — `WORKING/` is the single source of truth, not the root

> Rule: Any ephemeral planning artefact in the root (e.g. `blueprint.md`, `plan.md`, `task.md`) must be cleaned up at the end of the task. Its content must be transferred into AAMS structure before deletion.

This pattern applies to any agent with native planning behaviours. AAMS is the archive. The agent's native tool is the scratchpad.

---

## Key Files

| File | Role |
|---|---|
| `.agent.json` | Minimal bootstrap contract (portable, drop into any repo) |
| `reference/AGENT.json` | Full agent manifest with runtime, permissions, skills |
| `reference/AGENT_SCHEMA.json` | JSON Schema for validating AGENT.json |
| `reference/SPEC.md` | Full specification (English) |
| `reference/SPEC-DE.md` | Full specification (German) |

---

## Current Status

- Bootstrap: **complete** (2026-02-22)
- Manifest version: **AAMS/2.7.0**
- Last release: **v2.7.0** (2026-12-06) — Team-Authorship (optional): Roster, BY-Header, passive Detection, Handover
- Workspace: initialized, all folders present
- LTM: 162 entries → `WORKING/MEMORY/ltm-index.md` (Audit-Log) + `WORKING/AGENT-MEMORY/` (ChromaDB)
- Whitepapers: **12** + INDEX.md → WH-001 AAMS Overview, WH-002 Related Work, WH-003 Field Discourse, WH-004 Long-Horizon Reasoning, WH-005 Workpaper Lifecycle States, WH-006 README Consistency, **WH-007 Spec/Contract-Stub (wiederhergestellt 2026-09-24)**, WH-008 Health-Score 10/10, WH-009 Guard-Pattern, WH-010 Skills, WH-011 Upgrade-System, **WH-012 Team-Authorship (2026-09-24)**
- Offene Workpapers: **5 (Max-5 erreicht)**: WP-012 Hermes-Namensabgrenzung, WP-015 GOV-GRP, **WP-019 PHI/PUB Philosophie + Außendarstellung (2026-10-17, D1/D2 offen)**, **WP-020 MKT/PUB HuggingFace-Deploy (2026-10-17, D1–D3 offen)**, **WP-021 MKT/PUB Naming- & Positionierungs-Audit (2026-10-17, N1–N4 bindend, D1–D11 offen)** · Observe: 7 (inkl. WP-004, WP-008, WP-013 Open-Jev, **WP-014 GOV-SYNC seit 2026-10-17**)
- **Naming (bindend, 2026-10-17, WP-021 N1–N4):** AAMS = **„Autonomous Agent Manifest Specification"** (immer diese Ausdehnung) · Kontext immer **Spezifikation** (nie Framework/Regelwerk) · **Devmatrose = veraltet** (GitHub = @ogerly) · Wahrheit gilt auch für öffentlichen Auftritt
- Closed workpapers: **70** in `WORKING/WORKPAPER/closed/` (inkl. WP-018 SPEC/TEAM D10-Adoption (2026-09-24), WP-017 MKT-PUB (2026-09-24), WP-016 SPEC-TEAM (2026-09-24), WP-007 (2026-09-24), WP-011 MKT-DOC + WP-010 SPEC-QUEST vom 2026-09-16, 4 Roh-Dumps/Backups)
- **README×3:** DE = Quelle, EN/ZH = vollständige Übersetzungen (WP-017 D5, 2026-09-24); Status: AAMS/2.7.0, v2.7.0 = Latest (2026-12-06), **LICENSE (MIT)** vorhanden, Team-Authorship-Sektion in allen 3 + Website×3
- READMEs: DE ✅ · EN ✅
- LTM architecture: dual-layer (audit-log + vector store) ✅
- GitHub Issues (Triage 2026-10-17, 11 offen): **Close-Kandidaten (nach Push):** #55 (LICENSE — Fix im 09-24-Commit), #53 (Hermes-Sidecar — Stellungnahme abgegeben), #52 (Upgrade-Report, acknowledged), #51 (Skill-Denkprozesse — WP-001), #50 (Feld-Report), #49 (Upgrade-Transparenz — via #52/UPGRADE.md), #46 (Root-Ordner — Regel in AGENTS.md), #41 (Feldbericht v1.0→v1.3) · **Weiter offen:** #26 (Security-Signals), #47 (Tool Decay), #48 (Decision-Leck) · Details: WP-019 §8
- CHANGELOG.md: **exists** (2026-04-24) — [Unreleased] needs update
- `.agent.json`: `_contract: AAMS/2.7.0` + deprecated `_spec` + `topic_registry` + `on_update` + `version_detection` + `workpapers_observe` + **guard** (+ `authorship_present`) + skills + tool_detection + file_safety + security + **team**
- Decision-Promotion: **in READ-AGENT.md** (session-end checklist)
- wiki_lint.py: **7 Checks + L4b Orphaned Decisions** (Stand 2026-09-24: **0 ERROR** + 34 WARN — L1-Pfad-Bug fixiert (WH-* vs. WP-* Glob), STRAT/RFCT-Links in WHITEPAPER/INDEX.md repariert; verbleibend: L3-Naming-Heuristik, L4b Orphan-Decisions (offene WPs), L6 LTM-Lücke 109–115)
- validate_tools.py: **D1-D4 AAMS Doctor** (Tool-Integrität)
- Diary Layer: **reformed** — pointer-only temporal index (v1.3.0)
- Documentation model: 4 layers (Workpaper, Whitepaper, Diary, Memory) + RFL consistency check + **Decision-Promotion** (session-end) + **Workpaper Lifecycle** (active → observe → closed) + **Naming Schema** (Whitepapers → WH-*, Workpapers → WP-*)
- Naming Schema: `WP-{DATE}-{TOPIC}-{SUBTOPIC}-{description}.md` (recommended, not enforced)
- Guidelines: **12** in `WORKING/GUIDELINES/` (Documentation Model, Naming Schema, Workpaper Lifecycle, Decision-Promotion, File Protocol, LTM Rules, Topic Registry, Wiki Lint, AAMS Doctor, Git Safety, README Consistency, Diary Format)
- AGENTS.md: **Pre-Flight Path Check** (Issues #47+#46)
- Manifest-Prinzip: **AAMS describes, es schreibt kein Verhalten vor** (D9)
- Guard-Pattern: **WH-009** — Zwei-Ebenen-Modell (AAMS beschreibt Pattern, Implementierung = local_adaptation) + .agent.json guard-Sektion + AGENT_SCHEMA.json guard-Schema
- Health-Score: **10/10**
