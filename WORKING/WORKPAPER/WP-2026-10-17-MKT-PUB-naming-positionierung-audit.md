# WP-2026-10-17-MKT-PUB-naming-positionierung-audit

**Status:** offen (2026-10-17 — v1: Audit + Fixes umgesztzt; D-Items 1–11 auf User-Bestätigung)
**Datum:** 2026-10-17
**TOPIC/SUBTOPIC:** MKT/PUB
**BY:** — / opencode / qwen/qwen3.8-27b / local
**Session-Ziel:** AAMS-Naming und Positionierung systematisch prüfen und bereinigen (alle öffentlichen Oberflächen + Live-Dateien): offizielle Bezeichnung, Spezifikations-Kontext, kein Devmatrose-Rest.
**Bezug:**
- WP-019 (PHI/PUB, offen) — Philosophie-Kern P1–P7 (N3 = öffentliche Form von P2)
- WH-007 (Spec/Contract-Stub) — Circular-Banner gelöst (2026-10-17, N-M)
- WP-017 (closed) — M6: `agent_contract`→`agent_conventions` (7 Dateien; **bootstrap-Dateien wurden übersehen → F1/F2**)
- User-Richtlinien 2026-10-17 (bindend): N1–N4 (§1)

---

## 1. Bindende Regeln (User, 2026-10-17)

- **N1 (Devmatrose):** Devmatrose existiert nicht mehr (Firma aufgelöst). Alles ist bei GitHub **@ogerly** (privater Alexander Friedland, in den Entwicklerkreisen). **Jeder Bezug zu devmatrose ist veraltet** → entfernen bzw. aktualisieren.
- **N2 (Offizielle Bezeichnung):** AAMS wird immer gleich ausgeschrieben: **„Autonomous Agent Manifest Specification"** — und nichts anders.
- **N3 (Kontext):** AAMS wird **immer und nur als Spezifikation** positioniert (zwischen Mensch und Maschine). **Was nie irgendwo stehen darf:** AAMS als „Framework", „Regelwerk" oder ähnliches. AAMS ist und bleibt immer eine **SPEZIFIKATION**.
- **N4 (Wahrheit):** Das Quell-der-Wahrheit-Prinzip gilt **nicht nur für Whitepapers, sondern auch für den öffentlichen Auftritt von AAMS** (README×3, Website×3, reference/, Outreach, Assets, HuggingFace).

> **Kontext:** In AAMS/2.0 (2026-04) wurde AAMS von „Specification" auf „Agent Manifest/Contract" reorientiert (SPEC.md→CONTRACT.md, MIGRATION.md, WH-001). Der User hat die Positionierung am 2026-10-17 **neu festgelegt**: AAMS = **Autonomous Agent Manifest Specification** — der Spezifikations-Kontext ist wieder bindend (und bleibt es).

---

## 2. Audit-Methodik

- **Scope:** alle Live-Dateien (README×3, AGENTS.md, READ-AGENT.md, `.agent.json`, `reference/*`, MIGRATION/UPGRADE/CHANGELOG, SHOWCASE, LICENSE, `docs/*.html`×3, `docs/outreach/*`, `WORKING/WHITEPAPER/*`, `WORKING/TOOLS/skills/*`)
- **Historie aus der Korrektur herausgenommen** (closed/observe-WPs, LTM, Diary, CHANGELOG-Historieinträge, WH-003/WH-004-Kontextzeilen) — diese dokumentieren, was *damals* stimmte
- **Patterns:** devmatrose · Mesh · Framework · Regelwerk · agent-contract/agent_contract · „Agent Manifest" · „Autonomous Agent" · `<title>`/hero/footer · Manifest-Keys

---

## 3. Befunde + Fixes (2026-10-17)

### 3.1 Funktionale Bugs (FIXED)

| # | Datei | Befund | Fix |
|---|---|---|---|
| **F1** | `reference/prompts/bootstrap.md` | **10× `agent_contract.on_first_entry`** — der Manifest-Key ist `agent_conventions` (09-24-Rename M6; bootstrap übersehen) → die distribuierte Bootstrap-Prompt verweist auf eine **nicht existierende Key** | ✅ `agent_contract` → `agent_conventions` (10×) |
| **F2** | `WORKING/TOOLS/skills/opencode/bootstrap.md` | gleicher Bug in der opencode-Skill | ✅ (3×) |

### 3.2 Devmatrose (N1) — FIXED

| # | Datei | Befund | Fix |
|---|---|---|---|
| **D-1** | `reference/AGENT.json:44` | `_capability_registry` → `github.com/DEVmatrose/AAMS/...` (**öffentliche Distributionsdatei!**) | ✅ → `github.com/ogerly/AAMS/...` |
| **D-2** | `reference/README-DE.md` | Devmatrose-Era-Datei (alte URL, gebrochener Bild-Pfad, altes Naming), unreferenziert, nicht im Bundle | ✅ **gelöscht** |
| **D-3** | `WH-001:197,222,259` | Issue-Links #48/#49 → DEVmatrose; „GitHub Pages — devmatrose.github.io" | ✅ → ogerly (Issues + `ogerly.github.io/AAMS`) |
| **D-4** | `WH-003:25`, `WH-004:8,265` | **historischer Kontext** (Feldtest, v2.0-Quelle) — damals war devmatrose korrekt | ⏸ **behalten** (Historie, zeitlich korrekt) — D6 |

### 3.3 Naming + Positionierung (N2/N3) — FIXED (22 Stellen)

| # | Datei | Vorher | Nachher |
|---|---|---|---|
| N-A | README×3:22 | `# AAMS — Agent Manifest` | `# AAMS — Autonomous Agent Manifest Specification` |
| N-B | README.md:45 | „ein … **Standard** (ein **Regelwerk**)" | „eine … **Spezifikation** (Autonomous Agent Manifest Specification)" |
| N-C | README×3:215 | „(Agent Manifest)" | „(Autonomous Agent Manifest Specification)" |
| N-D | README×3:228 | „AAMS/2.6.0 Agent Manifest" | „AAMS/2.6.0 · Autonomous Agent Manifest Specification" |
| N-E | AGENTS.md:5 | „an agent-contract standard for autonomous work" | „AAMS — Autonomous Agent Manifest Specification (a descriptive specification for autonomous agent work)" |
| N-F | READ-AGENT.md:20 | „AAMS — Agent Manifest" | Vollbezeichnung |
| N-G | `.agent.json:4` | „Minimal Agent Manifest …" | „Minimal Autonomous Agent Manifest Specification …" |
| N-H | reference/AGENT.json:6 | „Autonomous Agent Manifest —" | „Autonomous Agent Manifest Specification —" |
| N-I | reference/AGENT_SCHEMA.json:4 | title „AAMS — Agent Manifest" | Vollbezeichnung |
| N-J | MIGRATION.md:52 | „AAMS ist jetzt ein Agent Manifest, keine Specification" | „AAMS ist eine **Spezifikation** (Autonomous Agent Manifest Specification) — keine Software, kein Framework, kein Regelwerk" |
| N-K | MIGRATION.md:66 | „AAMS/2.6.0 — Agent Manifest (not Specification)" | „AAMS/2.6.0 — Autonomous Agent Manifest Specification" |
| N-L | reference/CONTRACT.md:1,5,15 | „Agent Manifest", „(nicht Specification)", AAMS/2.0 | Vollbezeichnung + Naming-Hinweis (2026-10-17 bindend) + AAMS/2.6.0 |
| N-M | reference/SPEC.md:1,3–16 | „Agent Manifest (legacy name: Specification)" + **circular Redirect-Banner** (SPEC↔CONTRACT) | Vollbezeichnung + Canonical-Hinweis + Naming-Hinweis + AAMS/2.6.0 → **WH-007-Circular-Banner gelöst** |
| N-N | docs/index.html:6,147,618 | title/badge/footer „AAMS — Agent Manifest" | Vollbezeichnung |
| N-O | docs/en:352,710 + docs/zh:268,626 | hero-label „Autonomous Agent Manifest", footer | Vollbezeichnung |
| N-P | docs/outreach/onepager-akademisch:1 | `# AAMS — Agent Manifest` | Vollbezeichnung |
| N-Q | docs/outreach/email-hochschule:17,32,56 | „ein Agent Manifest … Standard" | „die Autonomous Agent Manifest Specification … Spezifikation" |
| N-R | WH-001:14 | „AAMS ist ein Agent Manifest — …" | „AAMS ist eine **Spezifikation** (Autonomous Agent Manifest Specification) — keine Software, keine Runtime, kein Framework, kein Regelwerk" |
| N-S | WH-002/003/004:3, WH-005/006/008:3, WHITEPAPER/INDEX:2 | „AAMS / Agent Manifest" bzw. „AAMS — Agent Manifest" (7 Header) | Vollbezeichnung |

**Verifikation nach Fixes:** „Agent Manifest" als Bezeichnung in Live-Dateien = **0** (nur Historieinträge) · devmatrose in Live-Dateien = **0** (nur WH-003/004-Historie) · `agent_contract` in Live-Dateien = **0** (nur CHANGELOG/MIGRATION-Historie).

### 3.4 Akzeptiert (bewusst nicht geändert)

| Stelle | Begründung |
|---|---|
| „Das AAMS-Manifest" / „Projekt-Manifest" / „Haupt-Manifest" (docs/index.html, README-FAQ) | Bezug auf die **Datei** `.agent.json` — nicht AAMS-Positionierung |
| „Manifest-Prinzip" (D9), `manifest_read`-Guard (`.agent.json`) | internes Prinzip / funktionale Key — korrekt so |
| `docs/en:599` „agent-loop framework" | beschreibt **MantisClaw** (anderes Projekt) — korrekt |
| „kein Framework / not a framework / No framework" | **Negation** — erlaubt, sogar gefordert (N3) |
| `reference/SPEC-DE.md:1` | bereits korrekt („Autonomous Agent Manifest Specification") |
| `mesh-v1` (SPEC.md/SPEC-DE.md) | Name eines **geplanten Profils** innerhalb der Spezifikation — keine AAMS-Bezeichnung |

---

## 4. D-Items (offen — User-Bestätigung)

| # | Item | Vorschlag (Agent) |
|---|---|---|
| **D1** | Erklärtafel: „KEIN REGELWERK. **EIN MANIFEST.**" → nach N3: „KEIN REGELWERK. **EINE SPEZIFIKATION.**". SVG ist editierbar (Text); PNG (in README×3 genutzt) = Raster → Re-Render nötig (oder User rendert selbst). Alt-Texte README×3 folgen der Entscheidung | **ändern** (N3 bindend) — User bestätigt + PNG-Re-Render klären |
| **D2** | `READ-AGENT.md:209` Heading „## Agent Contract" | → „## AAMS-Spezifikation (Workspace-Vertrag)" |
| **D3** | `AGENTS.md:21` „Follow the agent contract in READ-AGENT.md" | → „Follow the AAMS specification in READ-AGENT.md" |
| **D4** | `README.en.md:143` + `docs/en/index.html:556` „project context and agent contract" (READ-AGENT-Beschreibung) | → „project context and specification" |
| **D5** | `docs/*/index.html:8` meta name „aams-agent-contract" (maschinenlesbar) | → „aams-specification" |
| **D6** | `WH-003:25` + `WH-004:8,265` devmatrose in **historischem Kontext** | **behalten** (Historie zeitlich korrekt) |
| **D7** | `WH-001:180` „de-facto Standard" + `WH-002:171` „coordination contract" (Positionierung als Standard/Contract) | **behalten** (kein Framework/Regelwerk; „Standard" ≈ Spezifikation) |
| **D8** | `CHANGELOG.md:184` „AAMS redefined as Agent Manifest (not Specification)" (v2.0-Historie) | **behalten** (Changelog = Historie) |
| **D9** | `SPEC.md:1173` + `SPEC-DE.md:822` Footer „released under **CC0**" vs. Repo-**MIT** (09-24) | → auf **MIT** angleichen (N4) |
| **D10** | **Version/Release:** Naming-Redefinition = inhaltliche Änderung → neues Release (2.6.1? 2.7.0?) + CHANGELOG-Eintrag + WH-001-Update (Naming-Regel als stabile Wahrheit, Decision-Promotion N1–N4)? | **ja** — Version-Nummer User-Entscheidung |
| **D11** | `docs/index.html:593` „The standard applied to itself" (AAMS-Showcase-Eintrag, EN-Site) | **behalten** (de-facto-Standard-Sinn, kein Verstoß) oder → „specification" |

---

## 5. file_protocol

| Aktion | Datei |
|---|---|
| create | dieses WP-021 |
| fix (F1/F2) | `reference/prompts/bootstrap.md` (10×), `WORKING/TOOLS/skills/opencode/bootstrap.md` (3×) |
| delete (D-2) | `reference/README-DE.md` |
| fix (D-1/D-3) | `reference/AGENT.json` (URL), `WORKING/WHITEPAPER/WH-001-aams-overview.md` (Issue-Links + Pages-URL) |
| fix (N2/N3) | `README.md`/`README.en.md`/`README.zh.md` (Titel, Definition, Footer, Referenz), `AGENTS.md`, `READ-AGENT.md`, `.agent.json`, `reference/AGENT.json`, `reference/AGENT_SCHEMA.json`, `MIGRATION.md`, `reference/CONTRACT.md`, `reference/SPEC.md`, `docs/index.html`, `docs/en/index.html`, `docs/zh/index.html`, `docs/outreach/aams-onepager-akademisch.md`, `docs/outreach/email-vorlage-hochschule.md`, `WH-001/002/003/004/005/006/008`, `WH-007` (Circular-Banner „gelöst" + Status), `WORKING/WHITEPAPER/INDEX.md` |
| move (Max-5) | `WORKING/WORKPAPER/WP-2026-09-22-GOV-SYNC-dump-auflösung-status-sync.md` (WP-014) → `observe/` (3 Wochen alt, Zweck erfüllt, „Session-Ende → closed/" nie abgearbeitet → beobachtet) |
| update (Pflicht) | `WORKING/WORKPAPER/INDEX.md` (WP-021 offen, WP-014 → observe), `WORKING/MEMORY/ltm-index.md` (#162), `WORKING/DIARY/2026-10.md`, `READ-AGENT.md` (LTM 162, Status-Zeilen), `README×3` (LTM 162) |
| **nicht angefasst** | Historie (closed/observe-WPs, LTM, Diary, CHANGELOG-Historie), `docs/_archive/*`, `.venv/*`, `docs/aams-erklaertafel.*` (D1 offen) |

---

## 6. decisions

- **N1–N4 (User, 2026-10-17, bindend):** §1 — Devmatrose veraltet / Vollbezeichnung „Autonomous Agent Manifest Specification" / immer Spezifikation-Kontext, nie Framework-Regelwerk / Wahrheit gilt auch für öffentlichen Auftritt.
- **D1–D11:** offen, User-Bestätigung (§4). Vorschläge dokumentiert.

---

## 7. next_steps

1. ⏭ **User:** D1–D11 bestätigen (insb. **D1** Erklärtafel-Slogan + PNG-Re-Render, **D10** Version/Release).
2. ⏭ **Agent (nächste Session):** D-Items umsetzen (Erklärtafel-SVG-Text + Alt-Texte, Heading/Meta-Namings, CC0→MIT-Footer).
3. ⏭ **Agent (nach D10):** Version-Bump + CHANGELOG-Eintrag + **WH-001-Update** (Naming-Regel N1–N4 als stabile Wahrheit = Decision-Promotion) → danach **Push** + Issue-Closes (WP-019 §8: #55/#53/#52/#51/#50/#49/#46/#41).
4. ⏭ **Agent:** N3 in WP-019 M1 verankern (Philosophie-Anker: N3 = öffentliche Form von P2 „beschreibend, nicht normierend").
