# WH-012: Team-Authorship — wer + womit, Handover und Struktur-Invarianz

**Datum:** 2026-09-24
**Status:** Aktiv
**Referenz:** WP-016 (closed), AAMS/2.6.0 (released 2026-09-23), `team`-Sektion in `.agent.json`

---

## Problem

AAMS-Workspaces werden von mehreren Menschen und Agenten weiterbearbeitet — aber kein Artefakt trug, **wer** mit **welchem Tool/Modell** gearbeitet hat. Konsequenzen:

1. **Review-Tiefe blind** — Frontier-Modell vs. lokales Modell (z. B. `qwen/qwen3.8-27b`) war in keinem Artefakt sichtbar.
2. **Delegation ohne Datenbasis** — „Wer kann was mit welcher Leistungsklasse?" war nicht abfragbar.
3. **Handover ohne Provenienz** — Weiterarbeit begann, ohne zu wissen, wer vorher daran gearbeitet hat.
4. **Trust-Signale unverbunden** — `security.behavioral_signals` denkt pro-Agent, aber Artefakte waren worker-neutral.

## Lösung: optionale `team`-Sektion (AAMS/2.6.0)

Sämtliche Felder `descriptive_only` (D9) — nichts required, bestehende Repos 1:1 gültig.

### 1. Roster (dynamisch)

- `WORKING/TEAM.md` — dynamisches Roster im Workspace, **nicht** statisch in der Spec-Datei.
- Bootstrap erstellt es idempotent (`create_if_missing`) — **ab Tag 1, auch für Solo**.
- Eintragsfelder: name (optional, sonst `—`), type (`human`|`agent`), tool, model (volle Modell-ID), capability (`local`|`frontier`, optional), note.

### 2. Authorship

- Workpaper-Header: `BY: {name|—} / {tool} / {model} / {capability}`
- Beispiel: `BY: — / opencode / qwen/qwen3.8-27b / local`
- Diary-Format und LTM-Spalte `BY` — Pointer/Provenienz, kein Content-Duplikat.
- **Whitepaper bleiben author-frei** (Wahrheit-in-Zeit) — keine „wer/womit"-Infos.

### 3. Detection statt Frage

- Tool/Modell/capability werden **passiv aus dem Tech-Stack erkannt**: tool_detection + Runtime-Konfiguration + Endpoint/Provider (localhost/LAN → `local`, Cloud → `frontier`).
- Name nur wenn bekannt, sonst `—` — **niemals an den Menschen gefragt**.
- Der Check liefert immer dasselbe Schema — ohne sich auf eine richtige menschliche Antwort zu verlassen.

### 4. Handover

- `continued_from` — ID des Vorgänger-Workpapers (Weiterarbeit an fremdem Workpaper).
- `observe/`-Status — wartet auf Weiterarbeit (menschlich oder agentisch).
- **Single-Writer** pro Workpaper — Übergabe = Statuswechsel, nie paralleles Schreiben.

### 5. Guard-Check (optional)

- `authorship_present` — aktives Workpaper trägt einen `BY:`-Header.
- Reihenfolge: `manifest_read → workpaper_open → authorship_present → tools_gated`.
- Status: `descriptive_only` + optionale Tool-Enforcement (analog WH-009).

## Kern-Prinzipien (Decisions aus WP-016)

1. **Struktur-Invarianz** — Team oder Solo = gleiche Struktur, null Unterschied. Kein Team-Zweig im Schema, keine Bedingung „wenn Team", keine manuelle Frage.
2. **Detection statt Frage** — AAMS bleibt Spezifikation: erkennbare Fakten (Tool, Modell, local/frontier) aus dem Tech-Stack statt menschlicher Eingabe.
3. **Whitepaper author-frei** — Wahrheit-in-Zeit trägt keine Worker-Infos.
4. **Alles optional** — `descriptive_only` (D9), keine Enforcement, kein Required-Feld.
5. **Kein Pilot im AAMS-Repo (erstmal)** — Adoption über den standardisierten Upgrade-Pfad (`curl .agent.json` → `on_update`), testet zugleich das eigene Upgrade-System (WH-011).

## Release

- **AAMS/2.6.0** (2026-09-23) — minor, additive, backward-kompatibel. Breaking changes: keine.
- `team`-Sektion in `.agent.json`, `reference/AGENT.json`, `AGENT_SCHEMA.json` (validiert: `AGENT.json` erfüllt Schema 2.6.0).
- `bootstrap_rules.team_file` + `on_update`-MIGRATE-Schritt (`TEAM.md`, `create_if_missing`, nie überschrieben).

## Cross-Referenzen

- WH-005: Workpaper-Lifecycle (`observe/` = Handover-Wartezustand)
- WH-009: Guard-Pattern (Zwei-Ebenen-Modell — `authorship_present` analog)
- WH-011: Upgrade-System (Adoption-Pfad für Consumer-Repos)
- WP-015: Kreis-Modell (Roster = Datenbasis des Focalizer)

---

> Letztes Update: 2026-09-24 — WH-012 aus WP-016 (D2/D3/D7/D8 + Invarianz-Prinzip + Detection-Modell) promoted. Stabile Wahrheit für Team-Authorship in AAMS/2.6.0.
