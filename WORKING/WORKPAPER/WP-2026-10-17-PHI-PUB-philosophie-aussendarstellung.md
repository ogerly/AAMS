# WP-2026-10-17-PHI-PUB-philosophie-aussendarstellung

**Status:** offen (2026-10-17 — v1: Philosophie-Kern + Befunde Außendarstellung; B1 ✅ fixiert)
**Datum:** 2026-10-17
**TOPIC/SUBTOPIC:** PHI/PUB
**BY:** — / opencode / qwen/qwen3.8-27b / local
**Session-Ziel:** AAMS-Philosophie als stabilen Kern kristallisieren (Quelle: `gedanken-zu-AAMS.md`) + Außendarstellung (README×3, Website×3, Assets) darauf ausrichten — **DE zuerst, EN/ZH = 1:1-Übersetzung** (D5-WP-017).
**Bezug:**
- `WORKING/WORKPAPER/gedanken-zu-AAMS.md` (Rohquelle: User-LLM-Diskurs — Manifest vs. Manifestieren, Projekt-Anker, Disziplin, Human-in-the-Loop, CLI/"gar nicht")
- WP-017 (closed 2026-09-24) — **D5 bindend:** DE = Quelle, EN/ZH = vollständige Übersetzung; Public-Page-Regel „nur was bei GitHub liegt"
- WH-012 (Team-Authorship) — Struktur-Invarianz (P7)
- WH-006 (README-Consistency) — Regelwerk für die Außendarstellung
- `.agent.json` — D9-Prinzip: „AAMS describes, es schreibt kein Verhalten vor"
- Oberfläche: `README.md`/`README.en.md`/`README.zh.md` (Z.123 = Struktur-Bild), `docs/index.html` (Z.415), `docs/en/index.html`, `docs/zh/index.html`

---

## 1. RFL Consistency Check (3-stufig)

- **Stage 1** (`*-PHI-*` in `closed/`): keine Treffer (neues TOPIC). Nächste Kandidaten: WP-011 (MKT-DOC, closed 2026-09-16) + WP-017 (MKT-PUB, closed 2026-09-24) — README/Website-Regelwerk. → Keine Konflikte; D5 wird hier fortgeführt.
- **Stage 2** (LTM): #155–157 (WP-017/-018) konsistent. #146/#147 (Spec-First-Prinzip, User bindend): „AAMS bleibt Spezifikation" → konsistent mit P2 (beschreibend, nicht normierend).
- **Stage 3** (WH-012 + WH-006): WH-012 berührt Philosophie nur über Struktur-Invarianz (wird hier P7); WH-006 = Konsistenz-Regeln für README×3 — wird hier um die Philosophie-Ebene ergänzt. → **Ergebnis: kein ⚠ RFL Consistency Flag.**

---

## 2. Philosophie-Kern (Kristallisierung aus `gedanken-zu-AAMS.md`)

> Rohquelle: User-LLM-Diskurs (2026-10, `gedanken-zu-AAMS.md`, 320 Zeilen, unformatierter Chat-Dump).
> Hier: **7 stabile Prinzipien (P1–P7)** — die Antwort auf „Warum AAMS?" — als Grundlage für README/Website/HF-Texte.

### P1 — Manifest (Objekt) vs. Manifestieren (Prozess)
- Ein **Manifest** ist ein festes Dokument: Ziele, Ordnung, Vertrag (wie das „Kommunistische Manifest").
- **Manifestieren** ist der Prozess, innere Zustände/Intentionen in äußere, beobachtbare Realität zu überführen.
- **AAMS ist das Manifest** — der stabile Boden: eine Datei + Disziplin + Struktur. Der Agent *manifestiert* darauf: Gedanke → Artefakt, über Sessions hinweg, persistent.
- AAMS gibt dem Agenten einen „Körper" (Ordner, Memory, Regeln), damit Manifestation **akkumuliert** statt im Nichts verpufft.

### P2 — Beschreibend, nicht normierend (D9)
- AAMS **beschreibt** die Ordnung — es erzwingt nichts. Kein `aams init`, kein `aams enforce`, keine Regel-Engine, kein Framework mit Lifecycle/Abhängigkeiten.
- **Erzwingung wäre ein Bruch des Manifests:** aus einem Vertrag, den Mensch und Maschine gemeinsam lesen, würde ein Kontrollsystem.
- Erlaubt: **optionale Helfer/Consumer** (Dienste, Tools), die AAMS als Gedächtnis-Standard *nutzen* — aber der Kunde bleibt aktiv (User, bindend: „ein automatisches vollziehen würde ich aber ehe nicht empfehlen").

### P3 — Projekt als Anker (radikal projektbezogen)
- Das Manifest liegt im **Root des Projekts**; das gesamte Gedächtnis (WORKING/) lebt **im Projekt** — nicht am Agenten (OpenClaw/Hermes: agent-zentriert), nicht am User (`~/.claude`: user-zentriert), nicht an der Session (tool-zentriert).
- Konsequenzen: **Souveränität + Portabilität** (Ordner kopieren = Kontext mitnehmen) · **natürliche Grenze** (kein globaler Lebenslauf, weniger Drift) · **gemeinsame Wahrheit für Teams** (Menschen + Agenten teilen dasselbe strukturierte Gedächtnis) · **klarer Lebenszyklus** (Projekt endet → Gedächtnis altert mit).
- **Strategischer Unterschied:** Die meisten Frameworks stellen den **Agenten** in den Mittelpunkt; AAMS stellt das **Projekt** in den Mittelpunkt.

### P4 — Disziplin ist menschlich, KI macht sie skalierbar
- Workpaper-/Whitepaper-Disziplin kommt aus **20+ Jahren Entwickler-Workflow** — nicht aus Agenten-Wissen. Ein Agent „weiß" nicht von sich aus, *warum* man Session-Protokolle führt oder Architekturentscheidungen versteinert.
- Die KI macht das Führen der Dokumente zum Kinderspiel — **aber nur, weil die Disziplin vorher da war**.
- Maschine-optimiert wäre es kompakter (weniger Prosa, mehr strukturierte Daten) — **genau dann bricht die Brücke** zum Menschen.

### P5 — Human-in-the-Loop ist nicht optional — er ist der Zweck
- AAMS ist die Schnittstelle, an der Mensch und Maschine **dieselbe Wahrheit** teilen.
- Der Mensch entscheidet (Workpaper eröffnen, Whitepaper anfangen, Commit, Push). Der Agent kann lesen, vorschlagen, pflegen — aber die Disziplin nicht als harte Constraint behandeln.
- Automatisches Vollziehen (Blackbox) untergräbt die Brücke → **Proaktivität ist ein selbstgebauter Layer außerhalb des Manifests** (in der Verantwortung des Betreibers).

### P6 — Tools nutzen AAMS, AAMS ist kein Tool
- AAMS = **unsichtbare Ordnung**. Ein Dienst/Tool darf AAMS als projektbezogenes Gedächtnis-System anbieten („lückenloser Einstieg" für Kunden) — aber es startet nichts von allein.
- **Kein Tool-Lock-in:** die AGENTS.md-Brücke → Copilot, Cursor, Claude Code, Codex, Windsurf, Aider, Continue.dev, lokale LLMs (LM Studio, Ollama) lesen denselben Vertrag. Kein CLAUDE.md, kein GEMINI.md nötig.

### P7 — Struktur-Invarianz (seit v2.6.0, WH-012)
- **Team oder Solo = null Unterschied.** Ein Mensch + N Agenten arbeiten in derselben Struktur (Roster `TEAM.md`, BY-Authorship: wer + womit + capability).
- Das Manifest ist der Samen; die fortlaufende, dokumentierte Aktivität ist die Pflanze.

---

## 3. Außendarstellung — Ist-Zustand & Befunde (2026-10-17)

> Regel (WP-017): „nur was bei GitHub liegt". Oberfläche: README×3 (DE/EN/ZH) + Website×3 (docs/) + Assets (docs/*).

| # | Schwere | Befund | Status |
|---|---|---|---|
| **B1** | 🔴 | **`docs/aams-structur.jpg` war falsch** (in README×3 + docs/index.html eingebunden): Titel „Autonomous Agent **Mesh** System" (offiziell: „Autonomous Agent **Manifest** Specification" — `reference/SPEC-DE.md` Z.1); Tool-Logos vertauscht (Aider-Logo als „Claude Code" beschriftet, Windsurf doppelt); WORKPAPER-Baum ohne `observe/` + `TEAM.md` | ✅ **FIXED (diese Session):** alle 4 Referenzen (README.md/.en/.zh Z.123, docs/index.html Z.415) → `docs/aams-function-img.png` (korrekte Ausdeutung; EN/ZH-Website nutzten sie bereits) + **neues Flagship-Bild** `docs/aams-erklaertafel.{png,svg}` (User, 2026-10-17) als Hero in README×3 (D5) |
| **B2** | 🟡 | `docs/aams-function-img.png`: „DIARY" doppelt im WORKING-Stack (WORKPAPERS/DIARY/DIARY/MEMORY) | bekannt, kosmetisch akzeptiert — Neurender optional (M5) |
| **B3** | 🟡 | Philosophie-Kern (P1–P7) ist **nirgends** in der öffentlichen Darstellung systematisch ausgedrückt — README×3 + Website×3 sind feature-/how-to-orientiert; „Warum AAMS?" fehlt als eigene Sektion | offen → M2/M4 |
| **B4** | 🟢 | Neue öffentliche Fläche: **HuggingFace** (internationales AI-Publikum, EN-first) | offen → **WP-020** |
| **B5** | 🔴 | `docs/aams-structur.jpg` + `aams-structur_mobil.jpg` trugen beide die **falsche AAMS-Bezeichnung** („Autonomous Agent **Mesh** System", mobile Version bestätigt 2026-10-17) | ✅ **ENTFERNT (diese Session, User-Instruction „die müssen raus"):** `git rm` beider Dateien — keine Live-Referenzen mehr; Inhalt bleibt in Git-History. **+ `docs/aams-das-kochbuch-fuer-dein-repro.jpg` ENTFERNT** (falsches Handle `github.com/DEVmatrose/AAMS`, unreferenziert — User: JA, 2026-10-17). **Befund (offen):** `reference/README-DE.md` = DEVmatrose-Era-Rest (alte URL, gebrochener Bild-Pfad, altes Naming „AGENT.json") — unreferenziert, Löschung empfohlen |

---

## 4. Maßnahmen (Plan — Umsetzung nach User-Freigabe)

| # | Maßnahme | Scope | Status |
|---|---|---|---|
| M1 | Philosophie-Kern P1–P7 in stabiles Dokument gießen — **Anker offen:** (a) Whitepaper WH-013 „AAMS-Philosophy" (author-frei, D2-WP-016) vs. (b) Root-Datei `PHILOSOPHY.md` (öffentlich, Git-versioniert) vs. (c) nur README-/Website-Sektion | Decision | offen (D1) |
| M2 | **README.md (DE):** Sektion „Warum AAMS? — Philosophie" (P1–P7, prägnant, nicht-technisch) | DE | offen (nach D1/D2) |
| M3 | **README.en.md + README.zh.md:** 1:1-Übersetzung der M2-Sektion (D5 bindend) | EN/ZH | offen (nach M2) |
| M4 | Website×3 (docs/): gleiche Sektion — DE zuerst, dann EN/ZH 1:1 | DE→EN/ZH | offen (nach M2) |
| M5 | Asset-Policy: nur korrekte Bilder in README×3 + Website×3; optional Neurender B1/B2 (AI-Render mit korrekten Texten + vollständigem Baum) | Assets | offen (optional) |
| M6 | HuggingFace-Präsenz (EN-first) | → WP-020 | offen |

**Arbeitsreihenfolge (User 2026-10-17: „erstmal die Papers, dann tiefer gehen"):** D1/D2 klären → M2 (DE) → M3/M4 (1:1) → M5/M6 optional.

---

## 5. file_protocol

| Aktion | Datei |
|---|---|
| fix (B1) | `README.md`, `README.en.md`, `README.zh.md` (Z.123: `aams-structur.jpg` → `aams-function-img.png` + alt-Text), `docs/index.html` (Z.415: dito) |
| hero (B1/D5) | `README.md`, `README.en.md`, `README.zh.md` (Hero nach Tagline: `docs/aams-erklaertafel.png`, User-Asset 2026-10-17) |
| **delete (B5)** | `docs/aams-structur.jpg` + `docs/aams-structur_mobil.jpg` (falsche Bezeichnung „Mesh System" — User-Instruction „die müssen raus"; keine Live-Referenzen; Git-History bleibt) + `docs/aams-das-kochbuch-fuer-dein-repro.jpg` (falsches DEVmatrose-Handle — User: JA) |
| commit (09-24-Backlog) | 09-24-Session nachgezogen: LICENSE, TEAM.md, WH-007, WH-012, README×3, CHANGELOG, MIGRATION, UPGRADE, SHOWCASE, docs×3, .aams-version, INDEX×2, LTM, DIARY, closed-WPs×5, Logos, README.old.md (deleted), opencode.json (untracked) |
| create | dieses WP-019 |
| create | `WORKING/WORKPAPER/WP-2026-10-17-MKT-PUB-huggingface-deploy.md` (WP-020) |
| commit | `gedanken-zu-AAMS.md` (Rohquelle, wird von WP-019 zitiert → ins Repo) |
| update (Pflicht) | `WORKING/WORKPAPER/INDEX.md` (WP-019 + WP-020 → offen, 3→5 = **Max-5 erreicht**) |
| update (Pflicht) | `WORKING/MEMORY/ltm-index.md` (#158–#161), `WORKING/DIARY/2026-10.md` (neu), `READ-AGENT.md` (Current Status: LTM 161, offen 5, Issues-Triage), `README.md`/`README.en.md`/`README.zh.md` (LTM 157→161) |
| **nicht angefasst** | `reference/*` (Befund: `reference/README-DE.md` = DEVmatrose-Era-Rest, User-Entscheidung), `WORKING/TEAM.md`, `observe/*`, übrige `closed/*`, `aams_landing_page.html`/`neue_README.md`/`neue_WEBSEITE.md` (tracked, verbleiben) |

---

## 6. decisions

- **D1 (offen, User-Entscheidung):** Anker der Philosophie — (a) Whitepaper WH-013, (b) Root `PHILOSOPHY.md`, (c) nur README-/Website-Sektion. **Empfehlung: (b)** — Philosophie ist Public-Positionierung (wie AGENTS.md im Root), Whitepapers bleiben für Architektur-Entscheidungen (D2-WP-016).
- **D2 (offen, User-Entscheidung):** Scope der öffentlichen Philosophie-Sektion — Kurzform (2–4 Sätze pro Prinzip) vs. Langform (je 1 Absatz + Beispiel). **Empfehlung: Kurzform** in README/Website; Langform optional im M1-Dokument.
- **D3 (diese Session, fixiert):** B1-Asset-Fix — `aams-structur.jpg` (falsche Ausdeutung „Mesh System", vertauschte Tool-Logos, unvollständiger Baum) wird **nicht mehr** in README×3/Website referenziert → `aams-function-img.png`.
- **D4 (diese Session, fixiert):** EN/ZH-Arbeit folgt **1:1 aus DE** (D5-WP-017, bestätigt durch User 2026-10-17).
- **D5 (diese Session, fixiert):** **`docs/aams-erklaertafel.{png,svg}`** (User, 2026-10-17 — „Kein Regelwerk. Ein Manifest.") = **Flagship-Bild**: Hero in README×3 (alle 3 Sprachen, 1:1). Struktur-Sektion behält `aams-function-img.png`. Asset-Policy für Website×3 + HF = offen (M5).

---

## 7. next_steps

1. ⏭ **User:** D1 + D2 entscheiden (Anker + Scope der Philosophie).
2. ⏭ **Agent (nächste Session):** M2 — Philosophie-Sektion in `README.md` (DE) nach P1–P7.
3. ⏭ **Agent:** M3/M4 — 1:1-Übersetzung EN/ZH + Website×3 (DE zuerst).
4. ⏭ **Agent (WP-020):** HuggingFace-Deploy vorbereiten (EN-first).
5. ⏭ **User (Push-Session):** Push → danach GitHub-Issues abschließen (§8).

---

## 8. GitHub-Issue-Triage (2026-10-17, 11 offen)

| Issue | Titel (Kurz) | Empfehlung |
|---|---|---|
| **#55** | LICENSE fehlt (README sagt MIT, GitHub sagt „kein Eintrag") | **Close nach Push** — Fix liegt im 09-24-Commit (LICENSE MIT + Verweise), wartet nur auf Push |
| **#53** | Hermes Sidecar Stufe 2 — Stellungnahme | **Close-Kandidat** — Stellungnahme abgegeben (Comment 5692798068, WP-010 closed) |
| **#52** | Upgrade-Report AAMS/2.0→2.4.0 | **Close-Kandidat** — informativer Feld-Report, acknowledged (ist selbst die Antwort auf #49) |
| **#51** | Kann ein Skill Denkprozesse auslassen? | **Close-Kandidat** — beantwortet in WP-001 (Skill-Konzept, closed) |
| **#50** | Feld-Report | **Close-Kandidat** — Feldbericht acknowledged |
| **#49** | Upgrade-Transparenz fehlt | **Close-Kandidat** — beantwortet seit v2.3.2 (Upgrade-Report #52, UPGRADE.md) — mit Verweis schließen |
| **#48** | Decision-Kompoundierungs-Leck | offen — Teilweise adressiert (Decision-Promotion-Check in READ-AGENT.md); Rest prüfen |
| **#47** | Tool Decay & Relative Path Execution | offen — prüfen (wiki_lint L1-Pfad-Bug war ein Teilaspekt, fixiert 09-24) |
| **#46** | Ordner im Root statt WORKING/TOOLS/ | offen — Regel steht in AGENTS.md („NEVER create utility folders in root"); Close-Kandidat mit Verweis |
| **#41** | Feldbericht v1.0→v1.3 (MantisClaw) | **Close-Kandidat** — Feldbericht acknowledged (1 Comment) |
| **#26** | Security Signals in AGENT.json | offen — Enhancement, weiter offen |

**Aktion:** Closes in der Push-Session (User-Regel 2026-10-17: Push nur bei „wirklicher Änderung"; Token via `.env`).
