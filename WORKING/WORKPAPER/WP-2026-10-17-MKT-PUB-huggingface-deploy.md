# WP-2026-10-17-MKT-PUB-huggingface-deploy

**Status:** offen (2026-10-17 — v1: Analyse + Optionen A/B/C; Umsetzung nach User-Freigabe)
**Datum:** 2026-10-17
**TOPIC/SUBTOPIC:** MKT/PUB
**BY:** — / opencode / qwen/qwen3.8-27b / local
**Session-Ziel:** AAMS-Präsenz auf **HuggingFace** anlegen — **Englische Version als Hervorhebung** (internationales AI-Publikum), die AAMS-Webseite als **reine Informationsquelle** (wie GitHub Pages) dort abbilden.
**Bezug:**
- WP-019 (PHI/PUB, offen) — Philosophie-Kern P1–P7 (EN-Text = 1:1 aus DE, D5)
- WP-017 (closed 2026-09-24) — Public-Page-Regel „nur was bei GitHub liegt"; D5 (DE = Quelle)
- `README.en.md` (AAMS/2.6.0) — inhaltliche Basis für die HF-Seite
- `docs/en/index.html` — Website-Basis für die Space-Option (B)
- User-Auftrag (2026-10-17): „ein workpaper was den deploy zu huggingface macht. und da die englische sprachversion hervorhebt. cool wäre es da auch die webseite wie bei github laufen zu haben. als reine infoquelle und vorstellen von AAMS."

---

## 1. RFL Consistency Check (3-stufig)

- **Stage 1** (`*-MKT-*` in `closed/`): WP-011 (MKT-DOC, closed 2026-09-16) — README/Website-Relaunch; WP-017 (MKT-PUB, closed 2026-09-24) — Public-Page-Wahrheitscheck. → Beide definieren die DE/EN/ZH-Oberfläche **auf GitHub**; HuggingFace ist eine **neue Fläche** — keine Konflikte, nur Erweiterung.
- **Stage 2** (LTM): #154–156 (WP-017) — Wahrheit-Regel gilt für die GitHub-Oberfläche; HF-Präsenz = dieselbe Wahrheit, **EN-first**. Konsistent.
- **Stage 3** (WH-006 README-Consistency): gilt für README×3 — analog auf die HF-README anwendbar (gleiche Zahlen, gleiche Fakten). → **Ergebnis: kein ⚠ RFL Consistency Flag.**

---

## 2. Zielbild

- **Präsenz:** `huggingface.co/{user}/AAMS` — internationale Entdeckung: HuggingFace ist das zentrale Portal für AI/ML-Assets; AAMS passt dorthin als „workspace standard für KI-Agenten im Projekt".
- **Sprache:** **EN zuerst** (internationales Publikum); DE/ZH als Secondary-Links (1:1 aus DE, D5).
- **Charakter:** **Reine Informationsquelle** — AAMS vorstellen (Was/Warum/Wie), keine Interaktion, kein Login, keine Datenverarbeitung. Wie GitHub Pages.

---

## 3. Optionen (Analyse)

| Option | Was | Pro | Contra | Aufwand |
|---|---|---|---|---|
| **A: HF-Repo mit EN-README** | Repo `AAMS` anlegen; `README.md` = EN-Vorstellung (1:1 aus DE-README, adaptiert); Dateien: `.agent.json`, `AGENTS.md`, `READ-AGENT.md`, `reference/`, `LICENSE` | Nativer HF-Stil (Repo-READMEs werden gerendert, wie Model Cards); einfach zu pflegen; direkter „Download"-Effekt (User klont das Manifest) | Kein eigenes Website-Design | niedrig |
| **B: HF-Space (statisch)** | Space `aams` = statische Site aus `docs/en/index.html` + Assets (EN-first, Sprachumschalter DE/ZH) | **„Webseite wie bei GitHub" ✅** (expliziter User-Wunsch); eigenes Design; saubere URL `huggingface.co/{user}/aams` | Space-Setup etwas mehr; Updates = Space-Repush | mittel |
| **C: A + B** | Repo **und** Space, verlinkt | Repo = kanonische Quelle + Download; Space = Präsentation/Info-Quelle; beide von derselben DE/EN-Quelle gespeist | Beides pflegen (1:1-Regel hält es zusammen) | mittel |

**Empfehlung: C** (Repo als kanonische Quelle + Space als Info-Seite) — deckt beide User-Wünsche ab. **Minimum: A.**

---

## 4. Content-Plan (EN-first)

1. **HF-README (EN):**
   - Titel + Tagline: „Every agent. One file." + AAMS/2.6.0
   - **What is AAMS** — Philosophie P1–P7 in Kurzform (aus WP-019 M2, 1:1 aus DE)
   - **Quickstart** — die 3-Command-Installation (curl) + `on_first_entry`
   - **WORKING-Struktur** — Baum + eine Zeile pro Ordner
   - **Works with every agent** — Tool-Liste (keine falschen Claims, WP-017-Regel)
   - **Team-Authorship (v2.6.0)** — wer + womit, passiv erkannt, Struktur-Invarianz
   - **Showcase** — nur verifizierte Links (WP-017-Regel: ogerly/MantisClaw + Alexander-Friedland-Blog)
   - **License:** MIT + **Source:** github.com/ogerly/AAMS (Wahrheits-Quelle)
2. **Space (falls B/C):** `docs/en/index.html` als Startseite (EN-first), DE/ZH als Sprachumschalter; Footer: „Source: github.com/ogerly/AAMS".
3. **Repo-Dateien (Option A/C):** `.agent.json`, `AGENTS.md`, `READ-AGENT.md`, `reference/` (SPEC.md + SPEC-DE.md + AGENT.json + Schema), `LICENSE`, `CHANGELOG.md`, optional `UPGRADE.md`/`MIGRATION.md` — alles, was ein Consumer-Repo braucht.

---

## 5. Voraussetzungen & Risiken

| Punkt | Status |
|---|---|
| HF-Konto (ogerly) | ❓ offen — User bestätigt (falls nicht vorhanden: Anlage) |
| HF-Token | nur in `.env` (User-Regel bindend, analog GitHub-PAT) — **kein Token in Workpapers/Repo** |
| Push-Timing | erst in der **Push-Session** (User-Regel 2026-10-17: „Push erst wieder bei einer wirklichen Änderung") |
| Wahrheit | nur Inhalte, die in v2.6.0/GitHub existieren (WP-017-Regel analog); Zahlen aktuell halten |
| Enthalten | keine Secrets, keine LAN-IPs, keine persönliche Config (F14-WP-017 analog) |

---

## 6. file_protocol

| Aktion | Datei |
|---|---|
| create | dieses WP-020 |
| update (Pflicht) | `WORKING/WORKPAPER/INDEX.md` (WP-020 → offen, 3→5 = **Max-5 erreicht**) |
| update (Pflicht) | `WORKING/MEMORY/ltm-index.md` (#160), `WORKING/DIARY/2026-10.md` (neu), `READ-AGENT.md` (Current Status), `README.md`/`README.en.md`/`README.zh.md` (LTM-Zahlen) |
| **nicht angefasst** | `reference/*`, `docs/*` (Content-Basis bleibt unangetastet), `observe/*`, übrige `closed/*` |

---

## 7. decisions

- **D1 (offen, User-Entscheidung):** Option A (nur Repo) vs. B (nur Space) vs. **C (beide — empfohlen)**.
- **D2 (offen, User-Entscheidung):** HF-User/Org-Name (ogerly vs. eigene Org/Gruppen-Präsenz).
- **D3 (offen, User-Entscheidung):** Repo-Inhalt: nur Manifest-Dateien (`.agent.json`, `AGENTS.md`, `READ-AGENT.md`, `reference/`, `LICENSE`, `CHANGELOG`) vs. vollständiger Repo-Spiegel.
- **D4 (fixiert):** **EN-first**; DE/ZH als 1:1-Übersetzung (D5-WP-017); reine Info-Quelle (kein Login/Interaktion); Wahrheit = GitHub-Quelle.

---

## 8. next_steps

1. ⏭ **User:** D1–D3 entscheiden + HF-Konto sicherstellen (Token später via `.env`).
2. ⏭ **Agent (nächste Session):** EN-README für HF aus `README.en.md` + WP-019-Philosophie (M2) ableiten — als Datei im Repo (z. B. `WORKING/TOOLS/hf/` oder `docs/hf/`).
3. ⏭ **Agent (Push-Session):** HF-Repo anlegen + pushen (User/Token via `.env`).
4. ⏭ **Agent (falls C):** Space mit `docs/en/index.html` aufsetzen + verlinken.
5. ⏭ **Agent:** Cross-Links „Auch verfügbar auf HuggingFace" in README×3 + Website×3 (nach erfolgreicher Publikation, nur dann — WP-017-Regel).
