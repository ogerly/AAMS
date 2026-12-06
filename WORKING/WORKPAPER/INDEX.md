# Workpaper Index

> Dieser Index listet alle Workpapers dieses Projekts.
> Workpapers sind temporäre Arbeitsdokumente — sie werden nach Session-Ende nach `closed/` verschoben.
> Bei der Arbeit mit RAG/LTM sollte dieser Index geprüft werden, um den Kontext zu verstehen.

**Zustände:** `offen` (aktiv) · `observe` (wartet auf externes Input) · `closed` (abgeschlossen)

---

## Offene Workpapers

| # | Datei | Datum | TOPIC | Thema | Status | Nächstes |
|---|---|---|---|---|---|---|
| WP-015 | [WP-2026-09-22-GOV-GRP-aams-arbeitsgrundstruktur-gruppenprozesse.md](./WP-2026-09-22-GOV-GRP-aams-arbeitsgrundstruktur-gruppenprozesse.md) | 2026-09-22 | GOV | AAMS als Arbeitsgrundstruktur für autonome Gruppenprozesse (Souveränität, keine verlorenen Decisions) | offen | Artefakt-Inhalt einpflegen → §4 befüllen → D1 bestätigen |
| WP-021 | [WP-2026-10-17-MKT-PUB-naming-positionierung-audit.md](./WP-2026-10-17-MKT-PUB-naming-positionierung-audit.md) | 2026-10-17 | MKT | **Naming- & Positionierungs-Audit (bindend N1–N4):** AAMS = „Autonomous Agent Manifest Specification", immer Spezifikation (nie Framework/Regelwerk), Devmatrose = veraltet; 22 Stellen + 2 funktionale Bugs (bootstrap-Keys) fixiert, 11 D-Items offen | offen | D1–D11 (User) → D-Items umsetzen → D10: Version + WH-001-Promotion → Push + Issue-Closes |
| WP-022 | [WP-2026-12-05-MKT-VIS-aussendarstellung-visual-praesenz.md](./WP-2026-12-05-MKT-VIS-aussendarstellung-visual-praesenz.md) | 2026-12-05 | MKT | **Außendarstellung / Visual Presence:** AAMS trocken → schön + besser erklärt; **tree.js (D3) Visualisierung** der WORKING/-Struktur + Wissensfluss als Hero (Website×3, README×3 via GIF, HuggingFace); konsolidierender Schirm über WP-019/020 | offen (M1–M13 ✅, funktional abgeschlossen — User-Posting Social + #56-Entscheidung ausstehend) | M1–M13: Website×3 (D3-Baum+Chain, Layout-1:1, 0 Bilder, 1 Quick-Start-Block) → README×3 (Logo+GIF, aktuell) → HF (Repo+Space, live) → Push+8 Issue-Closes → Layout-Unifikation (DE-Design) → Bilder raus + Quick-Start-Text (User-Feedback) → social.md (Forum-Post, „Kette der Wahrheit") |
| WP-023 | [WP-2026-12-05-SPEC-TRUST-kette-der-wahrheit-verifizierung.md](./WP-2026-12-05-SPEC-TRUST-kette-der-wahrheit-verifizierung.md) | 2026-12-05 | SPEC | **Kette der Wahrheit (Chain of Trust):** Zustand + Lücken (F1–F7: kein WH, _selfcheck kaputt, Doku/Tool-Divergenz, 35+ Orphan-Decisions, Check nur optional, keine T-Ebenen, trust_score deko) + Vorschlag (WH-013 + T1/T2/T3 + Trust-Check-Protokoll + TRUST.md-Abwägung) | offen (Analyse ✅, D1–D6 User-Freigabe ausstehend) | D1 (WH-013) + D2 (Tools-Fix) + D3 (READ-AGENT-Schritt) + D4 (TRUST.md Veto/Anahme) + D6 (Orphan-Backlog) |
 **Anzahl offen: 4 (WP-025 → observe/ als Schließung 2026-12-06; WP-024 → observe/ als Schließung 2026-12-06; davor WP-019 → observe/ als Max-5-Freigabe für WP-024, 2026-12-05.)**

---

## Observe (warten auf externes Input)

| # | Datei | Datum | TOPIC | Thema | Wartet auf |
|---|---|---|---|---|---|
| — | [observe/2026-04-02-wording-faktencheck.md](./observe/2026-04-02-wording-faktencheck.md) | 2026-04-02 | — | Wording-Faktencheck | externes Input |
| — | [observe/2026-04-15-mempalace-analyse.md](./observe/2026-04-15-mempalace-analyse.md) | 2026-04-15 | RES | MemPalace-Analyse | externes Input |
| — | [observe/2026-04-15-social-outreach.md](./observe/2026-04-15-social-outreach.md) | 2026-04-15 | MKT | Social-Outreach | externes Input |
| WP-004 | [observe/WP-2026-04-29-projekt-analyse.md](./observe/WP-2026-04-29-projekt-analyse.md) | 2026-04-29 | ISS | Absolute Projekt-Analyse — Health-Check | Max-5-Freigabe 2026-09-22 (WP-015) | Issue-Triage |
| WP-008 | [observe/WP-2026-07-08-session-start-issue-check.md](./observe/WP-2026-07-08-session-start-issue-check.md) | 2026-07-08 | ISS | Session-Start & Issue-Check nach v2.3.0 | Max-5-Freigabe 2026-09-22 (WP-016) | Issue-Triage |
| WP-014 | [observe/WP-2026-09-22-GOV-SYNC-dump-auflösung-status-sync.md](./observe/WP-2026-09-22-GOV-SYNC-dump-auflösung-status-sync.md) | 2026-09-22 | GOV | Total-AAMS-Check + Chat-Dumps → saubere WPs + Status-Sync (Zweck erfüllt) | Max-5-Freigabe 2026-10-17 (WP-021) | Review → Close |
| WP-013 | [observe/WP-2026-09-22-RES-JEV-open-jev-decision-layer.md](./observe/WP-2026-09-22-RES-JEV-open-jev-decision-layer.md) | 2026-09-22 (v3) | RES | Jev Decision Layer: Rollenmodell, 8 Use-Cases, Confidence-Model, **Kernfrage: Sinn in AAMS-Spec?** (Spec-First, D4) | Spec-Decision (Kernfrage §6.1) + Repo-Verifizierung |
| WP-012 | [observe/WP-2026-09-22-SPEC-NOTE-hermes-namensabgrenzung-nous-vs-local.md](./observe/WP-2026-09-22-SPEC-NOTE-hermes-namensabgrenzung-nous-vs-local.md) | 2026-09-22 | SPEC | Hermes-Namensabgrenzung: Hermes-Local (Session-Guard) ≠ Hermes-Nous (Runtime) | Review → D1/D3 nach WH-002 promote → Close (via Max-5-Freigabe 2026-12-05 für WP-022) |
| WP-020 | [observe/WP-2026-10-17-MKT-PUB-huggingface-deploy.md](./observe/WP-2026-10-17-MKT-PUB-huggingface-deploy.md) | 2026-10-17 | MKT | HuggingFace-Deploy (Option C: Repo + Space) — **vollständig geliefert + live verifiziert in WP-022 M9/M10** (ogerl/AAMS + Space, 3×200) | Zweck erfüllt (via Max-5-Freigabe 2026-12-05 für WP-023) |
| WP-019 | [observe/WP-2026-10-17-PHI-PUB-philosophie-aussendarstellung.md](./observe/WP-2026-10-17-PHI-PUB-philosophie-aussendarstellung.md) | 2026-10-17 | PHI | AAMS-Philosophie P1–P7 + Außendarstellung B1–B5 — **Scope in WP-022 M1–M13 vollständig geliefert** (Website×3, README×3, HF, Social) | Zweck erfüllt (via Max-5-Freigabe 2026-12-05 für WP-024) |
| WP-024 | [observe/WP-2026-12-05-FLD-ADOPT-daniel-adoption-feedback-8-punkte.md](./observe/WP-2026-12-05-FLD-ADOPT-daniel-adoption-feedback-8-punkte.md) | 2026-12-05 | FLD | Adoption-Feedback Daniel (labs.ooo): 8 Punkte — **D1–D14 ✅ (AAMS-Härtung), Issue #68 8/8 ✅**, Whitepaper-Promotion ✅ (WH-014 neu, WH-011/WH-001/WH-008) | Zweck erfüllt (2026-12-06) · verbleibend optional: §7 1a/1b (Korrekturtexte Daniel), §7 1c (WARN-Cleanup) |
| WP-025 | [observe/WP-2026-12-06-GOV-REL-release-2-7-0.md](./observe/WP-2026-12-06-GOV-REL-release-2-7-0.md) | 2026-12-06 | GOV | **Release 2.7.0** — AAMS-Härtung: Version-Bump (~18 Dateien), CHANGELOG (sauber erklärt), **Tag v2.7.0 + GitHub-Release ✅**, Issue #56 → 2.8 | Zweck erfüllt (2026-12-06) | Review → Close |

---

## Geschlossene Workpapers (neueste zuerst)

| # | Datei | Datum | TOPIC | Thema | Geschlossen |
|---|---|---|---|---|---|
| WP-018 | [closed/WP-2026-09-24-SPEC-TEAM-d10-adoption-team-md-wh011.md](./closed/WP-2026-09-24-SPEC-TEAM-d10-adoption-team-md-wh011.md) | 2026-09-24 | SPEC | **D10-Adoption (WP-016):** AAMS-Repo selbst via Upgrade-Pfad → `WORKING/TEAM.md` angelegt (v2.6.0-Bootstrap) + WH-011-Test (Selbst-Adoption = erster Consumer) | 2026-09-24 (D10 ✅, Roster ✅, WH-011-Status ✅) |
| WP-017 | [closed/WP-2026-09-24-MKT-PUB-public-pages-wahrheitscheck-analyse.md](./closed/WP-2026-09-24-MKT-PUB-public-pages-wahrheitscheck-analyse.md) | 2026-09-24 (v3) | MKT | Public-Page-Wahrheitscheck nach v2.6.0: 15 Befunde (F1–F15) + Umsetzung M1–M13 + Q1–Q6 + **F14-Cleanup (v3)** (opencode.json untrack, Logos committen, README.old.md entfernt) | 2026-09-24 (v3: Commit-Präparation + Session-Close) |
| WP-016 | [closed/WP-2026-09-22-SPEC-TEAM-agent-json-team-fähigkeit-analyse.md](./closed/WP-2026-09-22-SPEC-TEAM-agent-json-team-fähigkeit-analyse.md) | 2026-09-22 (v5) | SPEC | AAMS-Spec team-fähig: `team`-Sektion (dynamisches Roster TEAM.md, **Detection-Authorship** BY: tool/model/capability, Handover `continued_from`, Guard `authorship_present`), Whitepaper author-frei, **Struktur-Invarianz** | 2026-09-24 (Release ✅ v2.4.0/v2.5.0/v2.6.0 = Latest; **WH-012 promoted** — D2/D3/D7/D8/D9-WP/D10) |
| WP-007 | [closed/WP-2026-07-08-index-dateien.md](./closed/WP-2026-07-08-index-dateien.md) | 2026-07-08 | SPEC | INDEX-Dateien für Whitepaper/Workpaper (Basis für v2.5.0) | 2026-09-24 (via WP-017 D2 — alle 8 Schritte ✅) |
| WP-011 | [closed/WP-2026-09-16-MKT-DOC-readme-website-analyse.md](./closed/WP-2026-09-16-MKT-DOC-readme-website-analyse.md) | 2026-09-16 | MKT | README + Webseite: Ist→Soll-Analyse + Umsetzung (M1–M3, Archiv, Relaunch) | 2026-09-16 |
| WP-010 | [closed/WP-2026-09-16-SPEC-QUEST-hermes-sidecar-stellungnahme.md](./closed/WP-2026-09-16-SPEC-QUEST-hermes-sidecar-stellungnahme.md) | 2026-09-16 | SPEC | Hermes-Sidecar-Stellungnahme (Q1–Q5 + Pattern-Entwurf), Issue #53 | 2026-09-16 |
| WP-006 | [closed/WP-2026-07-07-skills-guard-agent-erkennung.md](./closed/WP-2026-07-07-skills-guard-agent-erkennung.md) | 2026-07-07 | ARCH | Skills, Guard & Agent-Erkennung | 2026-07-08 |
| WP-005 | [closed/WP-2026-07-06-guard-pattern.md](./closed/WP-2026-07-06-guard-pattern.md) | 2026-07-06 | ARCH | Guard-Pattern Implementierung | 2026-07-08 |
| WP-003 | [closed/WP-2026-04-17-RES-WIKI-karpathy-llm-wiki-vergleich.md](./closed/WP-2026-04-17-RES-WIKI-karpathy-llm-wiki-vergleich.md) | 2026-04-17 | RES | Karpathy LLM-Wiki vs. AAMS Vergleich | 2026-07-08 |
| WP-002 | [closed/2026-07-06-session-start-analyse.md](./closed/2026-07-06-session-start-analyse.md) | 2026-07-06 | ISS | Post-Migration Status-Check | 2026-07-08 |
| WP-001 | [closed/2026-04-29-skill-konzept.md](./closed/2026-04-29-skill-konzept.md) | 2026-04-29 | ARCH | Skill-Konzept — Issue #51 | 2026-07-08 |

> **Hinweis:** Vollständige Liste (70 Dateien inkl. 4 archivierter Roh-Dumps/Backups) in `WORKING/WORKPAPER/closed/`.

---

## Nicht-Workpapers in WORKPAPER/ (ausstehend, Zielort offen)

| Datei | Art | Vorschlag |
|---|---|---|
| `aams_landing_page.html` | Landing-Page-Draft | `docs/` oder Repo-Root |
| `neue_README.md` | README-Draft | Repo-Root (Vergleich mit `README.md`) |
| `neue_WEBSEITE.md` | Webseite-Plan | `docs/` |

> Entscheidung dokumentiert in [WP-014 §D4](./WP-2026-09-22-GOV-SYNC-dump-auflösung-status-sync.md).

---

## Regeln

- **Max 5 offene Workpapers** — bei Ueberschreitung: neuer Workpaper wird blockiert oder gewarnt
- **Observer-Pattern** — Workpapers in `observe/` werden kontinuierlich beobachtet
- **INDEX.md-Pflege** — bei jedem neuen Workpaper/Whitepaper muss INDEX.md aktualisiert werden
- **on_update** — bei AAMS-Upgrade wird INDEX.md automatisch erstellt und bestehende Papers indexiert
- **Reklassifizierung 2026-09-22:** `skill-opencode-agent.md` (ehem. WP-009) war eine **Skill-Datei**, kein Workpaper → jetzt in `WORKING/TOOLS/skills/opencode/opencode-agent.md`

---

> Letztes Update: 2026-12-06 (WP-025 Schließung) — **WP-025 (GOV/REL) → observe/** (Release 2.7.0 LIVE: Commit `9976063`, Tag `v2.7.0`, GitHub-Release; Issue #56 → „Vorschlag AAMS 2.8“); 4 offen, 12 observe, 70 closed. Vorher (2026-12-06): **WP-025 (GOV/REL) → offen** (Release 2.7.0: Version-Bump, CHANGELOG, Tag, GitHub-Release; Issue #56 → 2.8); 5 offen, 11 observe, 70 closed. Vorher (2026-12-06): **WP-024 (FLD/ADOPT) → observe/** (D1–D14 ✅, Issue #68 8/8 ✅, Whitepaper-Promotion ✅ → WH-014 neu, WH-011/WH-001/WH-008, WHITEPAPER-INDEX 13 WP); 4 offen, 11 observe, 70 closed. Vorher (2026-12-05): **WP-023 (SPEC/TRUST) → offen** (Kette der Wahrheit); **WP-020 → observe/**; 5 offen, 9 observe, 70 closed.
