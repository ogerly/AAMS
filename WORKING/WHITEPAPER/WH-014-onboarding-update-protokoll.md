# WH-014: Onboarding- und Update-Protokoll — Aufnahme statt Veränderung, keine Überschreibung, Home-Repo

**Datum:** 2026-12-06  
**Status:** Aktiv  
**Referenz:** WP-024 (D11/D12/D13, 2026-12-06) · WH-011 (Upgrade-System) · WH-001 (Overview)

---

## Frage

Wie begegnet AAMS einem **bestehenden** Projekt — beim ersten Betreten, beim Update, und im eigenen AAMS-Repo (Home-Repo)?

AAMS ist eine Spezifikation: es beschreibt, es erzwingt nichts. Die Antwort ist daher ein **beschriebener Zustand** — so ist das Protokoll beschaffen, damit ein Projekt zu keinem Zeitpunkt überrascht wird.

---

## 1. on_first_entry — Aufnahme, nicht Veränderung

**Oberste Aussage:** Das existierende Projekt wird beim Init **nicht verändert** — es wird nur erfasst und dokumentiert.

- AAMS legt nur seine **eigene** `WORKING/`-Struktur und seine eigenen Einstiegsdateien an. Projektdateien werden nicht angefasst, nicht neu angelegt, nicht umorganisiert.
- Das **Whitepaper** beschreibt den Stand, der **wirklich da ist und läuft** — kein Soll-Zustand, keine Deko-Werte.
- Komplexes Projekt → **ein Whitepaper pro technischem Bereich** + `WHITEPAPER/INDEX.md` als Inhaltsverzeichnis.
- Die Projekt-History (Schnittstellen, Repos, Commits, Verschachtelungen) wird in **einem INIT-BLOCK** in `MEMORY/` vermerkt — nicht verteilt.
- Das **erste Workpaper** ist ein ausführlicher **System-Check** (Fehler, Probleme, Unstimmigkeiten) — der natürliche erste lokale Report.
- Die Whitepapers gelten erst nach **Abnahme durch Menschen** als Wahrheit.

---

## 2. on_update — 100 % keine Überschreibung

**Oberste Aussage:** Bestehende Projektdateien werden von einem AAMS-Update **nie überschrieben oder verändert**.

- AAMS pflegt nur **eigene** Dateien (Vertrag, `READ-AGENT.md`, INDEXe, `DIARY/`, `.aams-version`) — append-only, wo möglich.
- Fehlende Strukturpfade werden **nur angelegt, wenn sie fehlen** (`create_if_missing`, `never_delete`).
- **`PROJEKT-READ.md` ist die Projektzone** — sie trägt die projekteigenen Anweisungen und wird von AAMS-Updates **nie angetastet** (im Gegensatz zu `READ-AGENT.md`, dem AAMS-Kern, der aktualisierbar ist).
- Lokale Schalter und Blocks (`identity`, `runtime`, `permissions`, `feedback`, `bootstrap_rules`) überleben jeden Merge (WH-011, Schicht 3).

---

## 3. Home-Repo — gebaut und eingesetzt

**Oberste Aussage:** Das AAMS-Home-Repo ist die **eine Stelle, an der AAMS gebaut und eingesetzt wird — ohne Verwechslung**.

- **Bauen:** Updates dort sind Entwicklung (Spezifikation editieren → Version bumpen → CHANGELOG → Push) und werden auf das eigene `WORKING/` **angewendet (Dogfooding)**.
- **Kein Self-Bootstrap:** Die Root-Dateien (`AGENTS.md`, `READ-AGENT.md`, `PROJEKT-READ.md`, `.agent.json`) sind **Produktdateien der Builder** — sie werden nicht von AAMS gebootet, sondern von Menschen gepflegt.
- `on_first_entry` gilt für **adoptierende Repos** — nicht retroaktiv für das Home-Repo (initialisiert seit 2026-02-22).
- **Ausnahme des Zwei-Zonen-Prinzips:** Hier lebt die Produktbeschreibung/-Status in `READ-AGENT.md` — weil das Projekt **das Produkt** ist. In adoptierenden Repos gehört die Produktbeschreibung in `PROJEKT-READ.md`.

---

## Warum so beschaffen

1. **Aufnahme vor Veränderung** — ein Init, das das Projekt ändert, wäre eine Überraschung; ein Init, das es beschreibt, ist Information.
2. **Keine Überschreibung** — das stärkste Vertrauenssignal: Updates sind additiv.
3. **Zwei Zonen** — Projektzone (Mensch) und AAMS-Kern (Spezifikation) sind scharf getrennt; Updates kennen nur ihre eigene Zone.
4. **Home ≠ Adoption** — im Home-Repo ist AAMS Produkt **und** Arbeitsumgebung zugleich; die Protokolle gelten für Adoptierende, die Pflege für die Builder.

---

## Status

- [x] Protokolle in `.agent.json` geschrieben (`on_first_entry`, `first_workpaper_sections`, `on_update`, `bootstrap_rules`)
- [x] `PROJEKT-READ.md` als Projektzone etabliert (Home-Repo-Aufstellung + Arbeitsweisen)
- [x] File-Zonen in AGENTS.md / READ-AGENT.md (aktualisierbar vs. nie angefasst)
- [x] Whitepaper-Promotion (2026-12-06, WP-024 §7 1d)

---

> Letztes Update: 2026-12-06 — WH-014 neu: Onboarding (Aufnahme statt Veränderung, Abnahme durch Menschen, System-Check als erstes Workpaper), Update (100 % keine Überschreibung, Projektzone unangetastbar), Home-Repo (gebaut + eingesetzt, kein Self-Bootstrap). Beschriebener Zustand — AAMS beschreibt, es erzwingt nichts.
