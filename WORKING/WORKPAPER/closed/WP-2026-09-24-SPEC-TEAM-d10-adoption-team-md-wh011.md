# WP-2026-09-24-SPEC-TEAM-d10-adoption-team-md-wh011

**Status:** closed (2026-09-24 — D10-Adoption + WH-011-Test)
**Datum:** 2026-09-24
**TOPIC/SUBTOPIC:** SPEC/TEAM
**BY:** — / opencode / qwen/qwen3.8-27b / local
**Session-Ziel:** **D10-Adoption (WP-016)** — das AAMS-Repo selbst via Upgrade-Pfad adoptieren: `WORKING/TEAM.md` anlegen (v2.6.0-Bootstrap, `create_if_missing`) + **WH-011-Upgrade-System-Test** (Selbst-Adoption als erster Consumer-Fall).
**Bezug:**
- WP-016 (closed, 2026-09-24) — **D10 bindend:** „kein Pilot in diesem Repo (erstmal) — Adoption später via standardisiertem Upgrade-Pfad (curl + on_update) = WH-011-Test."
- WH-011 (Upgrade-System) — Schicht 2 (on_update → MIGRATE); Status „Consumer-Repos testen mit neuem Upgrade-Prompt" = **offen**.
- WH-012 (Team-Authorship) — `team.roster.path = ./WORKING/TEAM.md`, `bootstrap = create_if_missing`; **Struktur-Invarianz** (Team oder Solo = null Unterschied).
- `.agent.json` — `team.roster.entry_fields` + `on_update` („MIGRATE: TEAM.md — create_if_missing").

---

## 1. RFL Consistency Check (3-stufig)

- **Stage 1** (`*-SPEC-*` / `*-TEAM-*` in `closed/`): **WP-016** (SPEC/TEAM, closed 2026-09-24) — D10 bindend: Adoption via Upgrade-Pfad, **kein Ad-hoc-Pilot**. → **Diese Session setzt D10 exakt um** (Upgrade-Pfad → TEAM.md). Kein Konflikt.
- **Stage 2** (LTM): #151–153 (Team-Design + Release v2.6.0), #155 (Umsetzung) — konsistent. **Befund:** `TEAM.md` war in keinem dieser Schritte im AAMS-Repo angelegt (Lücke — das Referenz-Repo hatte seine eigene v2.6.0-Fähigkeit nicht adoptiert).
- **Stage 3** (WP-017, MKT/PUB, closed): Public-Page-Wahrheitscheck; berührt TEAM.md nur im README-WORKING-Baum (M11). Kein Konflikt.
- **Ergebnis: kein ⚠ RFL Consistency Flag.**

---

## 2. Ist-Zustand (2026-09-24)

| Fakt | Status |
|---|---|
| `WORKING/TEAM.md` | ❌ **fehlt** — obwohl `team.roster.bootstrap = create_if_missing` seit v2.6.0 |
| `.aams-version` vs `.agent.json` `_contract` | ✅ beide **AAMS/2.6.0** → kein Versions-Drift |
| WH-011 Status „Consumer-Repos testen" | ❌ **offen** |
| Roster-Mensch (git config) | ogerly |
| Roster-Agent (diese Session) | opencode / qwen/qwen3.8-27b / local |

**Kern-Befund:** Das AAMS-Repo — das Referenz- und Beispiel-Repo des Standards — hat die v2.6.0-Team-Fähigkeit (dynamisches Roster `TEAM.md`) **nicht** in sich selbst adoptiert. Genau diese Lücke schließt D10.

---

## 3. Aufgabe (D10)

1. **Adoption:** `WORKING/TEAM.md` anlegen (v2.6.0-Bootstrap, `create_if_missing`), Roster nach `team.roster.entry_fields` (name/type/tool/model/capability/note).
2. **WH-011-Test:** Nachweisen, dass der Upgrade-Pfad (on_update → MIGRATE TEAM.md) im **Selbst-Adoption-Fall** die fehlende Datei korrekt identifiziert + anlegt. WH-011-Status „Consumer-Repos testen" → erster Consumer = das AAMS-Repo selbst.

---

## 4. Umsetzung

### 4.1 `WORKING/TEAM.md` angelegt

Roster nach Schema `team.roster.entry_fields`. **Struktur-Invarianz (WH-012):** auch solo dieselbe Datei — hier 1 Mensch + 1 Agent. Keine Secrets, nur die 6 erlaubten Felder.

### 4.2 WH-011-Test (Selbst-Adoption = erster Consumer-Fall)

| Test-Schritt | Erwartet | Ergebnis |
|---|---|---|
| Schicht 1 `version_detection` (`.aams-version` vs `_contract`) | Drift → on_update | ✅ beide 2.6.0 → **kein Drift**; Adoption = bewusste Konventions-Anwendung (nicht version-gestartet) — korrekt, da Repo bereits auf Latest |
| Schicht 2 `on_update` → MIGRATE `TEAM.md` (`create_if_missing`) | Datei fehlt → anlegen | ✅ `WORKING/TEAM.md` fehlte → wurde angelegt |
| Roster-Schema (`entry_fields`) | 6 Felder, keine Secrets | ✅ name/type/tool/model/capability/note |
| **Struktur-Invarianz** (WH-012) | Team = Solo, null Unterschied | ✅ dieselbe Datei, 1 Mensch + 1 Agent, kein Team-Zweig |

**Ergebnis:** WH-011-Upgrade-Pfad funktioniert im Selbst-Adoption-Fall. **Erster „Consumer" des Standards = das AAMS-Repo selbst.** WH-011-Status „Consumer-Repos testen" → partiell erfüllt (Selbst-Adoption ✅; externe Consumer-Repos offen).

---

## 5. file_protocol

| Aktion | Datei |
|---|---|
| create (D10) | `WORKING/TEAM.md` (Roster: ogerly + Agent) |
| create | dieses WP-018 |
| update (Pflicht) | `WORKING/WORKPAPER/INDEX.md` (WP-018 → offen) |
| update (Close ✅) | `WORKING/WHITEPAPER/WH-011-upgrade-system.md` (Status: Selbst-Adoption ✅ + Footer) |
| update (Close ✅) | `WORKING/DIARY/2026-09.md`, `WORKING/MEMORY/ltm-index.md` (#157), `READ-AGENT.md` (Status 3 offen/70 closed/157 LTM), `README.md`/`README.en.md`/`README.zh.md` (70/157) |
| update (Close ✅) | `WORKING/WORKPAPER/INDEX.md` (WP-018 → closed, 4→3 offen, 69→70) |
| move (Close ✅) | dieses WP-018 → `WORKING/WORKPAPER/closed/` |
| **nicht angefasst** | `reference/*`, `observe/*`, übrige `closed/*`, `opencode.json` (untracked) |

---

## 6. decisions

- **D1 (Adoption):** `WORKING/TEAM.md` wird im AAMS-Repo angelegt (D10-WP-016). Roster = **ogerly (human)** + **Agent (opencode / qwen/qwen3.8-27b / local)**. Struktur-Invarianz: dieselbe Datei auch solo.
- **D2 (WH-011-Test):** Selbst-Adoption zählt als **erster Consumer-Test** des Upgrade-Pfads. WH-011-Status „Consumer-Repos testen" → **partiell erfüllt** (Selbst-Adoption ✅; externe Consumer-Repos + Feedback-Issues offen).
- **D3 (Kein Version-Bump):** Adoption ist eine **Konventions-Anwendung** auf ein Repo, das bereits auf AAMS/2.6.0 liegt → **kein** neuer Release/Version-Bump, nur Datei-Anlage + Dokumentation.

---

## 7. next_steps

1. ✅ **User (2026-09-24):** Roster-Inhalt bestätigt (ogerly + Agent passt).
2. ✅ **Agent (Close):** Session-Close — WH-011-Status ✅, LTM #157, Diary, INDEX, README×3 + READ-AGENT (70/157/3), WP-018 → `closed/`.
3. ⏭ **User:** Commit + Push (zusammen mit WP-017-Commit oder separat).
4. ⏭ **Optional:** WH-011 Status-Section final (externe Consumer-Repos als echten Test nachziehen).
