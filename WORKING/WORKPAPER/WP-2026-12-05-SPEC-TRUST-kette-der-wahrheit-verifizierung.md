# WP-023 — Kette der Wahrheit (Chain of Trust): Zustand, Lücken, Vorschlag

> **BY:** — / opencode / LM Studio: Qwen 3.8 27B (lokal) / local
> **Status:** offen · **TOPIC:** SPEC · **SUBTOPIC:** TRUST · **Datum:** 2026-12-05
> **Verwandt:** WH-009 (Guard), WH-012 (Authorship), WP-022 (M13: „Kette der Wahrheit" in social.md), `social.md`, **GitHub [Issue #57](https://github.com/ogerly/AAMS/issues/57)** (Labels: spec, architecture)
> **Anlass:** User-Frage: „Wie gehen wir mit der Chain of Trust / Kette der Wahrheit um? Gibt es einen Check des Systems durch AAMS? Gibt es irgendetwas, was die Wahrheit prüft? TRUST.md oder READ-AGENT.md?"

---

## 1. Frage des Users

1. Wie behandeln wir die **Kette der Wahrheit**, die in den Whitepapers stehen soll?
2. Gibt es einen **vorgeschlagenen Check des Systems durch AAMS**?
3. Gibt es irgendetwas, **was die Wahrheit auch prüft**?
4. Umsetzungsoption: **TRUST.md** anlegen oder in **READ-AGENT.md**?

## 2. RFL — 3-Stufen-Konsistenzcheck

- **Stage 1** (closed/ `*-SPEC-*`): `2026-04-09-SPEC-VER-version-centralization`, `2026-04-10-AAMS-STRAT-reorientation-spec-vs-contract`, `WP-2026-09-16-SPEC-QUEST-hermes-sidecar` → keine Konflikte. STRAT 2026-04-10 („AAMS = Spezifikation, kein Regelwerk", N1/D9) **stützt** den unten vorgeschlagenen Ansatz (Beschreibung, keine Zwangsstruktur).
- **Stage 2/3:** — (Stage 1 ausreichend).
- **Ergebnis:** Kein Konflikt-Flag.

## 3. Check der aktuellen Lage (sehr genau, mit Live-Ausführung am 2026-12-05)

### 3.1 Inventar: Was existiert bereits an Vertrauens-Mechanismen?

| # | Mechanismus | Ort | Prüft | Live-Status 2026-12-05 |
|---|---|---|---|---|
| 1 | **wiki_lint.py** (L1–L7 + L4b) | `WORKING/TOOLS/wiki_lint.py` | Whitepaper-Index vs. Dateien, Staleness, Naming, **Decision-Promotion**, Orphan-Decisions, Cross-Refs, **LTM-Nummerierung**, Pending-Marker | ✅ läuft: **0 ERROR, 51 WARN, 1 INFO** |
| 2 | **validate_tools.py** („AAMS Doctor", D1–D4) | `WORKING/TOOLS/validate_tools.py` | Tool-Lokation, fragile Offset-Pfade, WORKING-Struktur vs. `.agent.json`, Root-Hygiene | ✅ läuft: **0 Findings** |
| 3 | **_selfcheck.py** | `WORKING/TOOLS/_selfcheck.py` | `.agent.json` vs. Schema, Referenz-Dateien existieren, Capabilities-Registry | ❌ **CRASH**: `FileNotFoundError: AGENT_SCHEMA.json` (Pfad veraltet — liegt jetzt unter `reference/`; `registry/` heißt jetzt `reference/registry/`) |
| 4 | **Guard-Pattern** (WH-009) | `.agent.json` §`guard`, `WORKING/TOOLS/aams-guard-opencode.ts` (Referenz-Impl.) | pro-Operation-Gates: `manifest_read → workpaper_open → authorship_present → tools_gated` | ✅ definiert + Referenz-Impl. (OpenCode) |
| 5 | **BY-Zeile** (WH-012) | Workpaper-Header, `.agent.json` §`team` | Provenienz: wer + welches Tool + welches Modell (passiv, optionaler Gate) | ✅ definiert |
| 6 | **Git als letzter Anker** | Repo | Kompletter Audit-Trail; closed Workpapers werden nie gelöscht; `check_git_history`-Regel | ✅ |
| 7 | **RFL 3-Stufen-Check** | `READ-AGENT.md` §on_session_start | Decision-Konsistenz über Sessions (Konflikte → Flag) | ✅ definiert |
| 8 | **Decision-Promotion-Protokoll** | `READ-AGENT.md` §on_session_end | „Knowledge chain: `WP → Whitepaper → LTM` — never skip or reorder" | ✅ definiert; **Aber:** wiki_lint L4b findet **35+ Orphan-Decisions** (u. a. `INDEX.md` D-1…D-11 nie gepromoted) |
| 9 | **trust_score: 0.97** | `.agent.json` §`behavioral_signals` | „Behavioral indicators of agent trustworthiness" | ⚠️ **beschreibend** — keine Berechnungsformel, keine Verifikation hinter dem Wert |
| 10 | **wiki_lint „optional"** | `READ-AGENT.md` §on_session_end Schritt 7 | — | ⚠️ Check ist im Protokoll *optional*, kein Pflichtschritt |

**Kurzantwort auf Q2:** Ja — AAMS hat bereits einen System-Check: **3 Scripts** (wiki_lint, validate_tools, _selfcheck) + **Guard-Pattern** (WH-009). Aber: verstreut, 1 Script kaputt (#3), 1 Guideline-Text passt nicht zum Tool (s. F3), und im Session-Protokoll nur optional.

**Kurzantwort auf Q3:** **Teilweise.** Was geprüft *wird*: strukturelle Wahrheit (Indizes konsistent, Nummerierung lückenlos, Decisions gepromoted, Provenienz BY-Zeile, Git-Trail). Was **nicht** geprüft werden kann: **semantische Wahrheit** (ob der Inhalt stimmt) — das ist prinzipiell menschliches Urteil (RFL-Flags, Review). Diese Trennung ist aber **nirgends explizit definiert** — das ist genau die Lücke hinter der User-Frage.

### 3.2 Befunde (Lücken)

| # | Befund | Evidenz |
|---|---|---|
| **F1** | **Kein Whitepaper** definiert die Kette der Wahrheit als Modell (Konzept existiert nur in `social.md` + einer Zeile in `READ-AGENT.md`: „Knowledge chain: WP → Whitepaper → LTM") | WH-INDEX: WH-001…WH-012 — keines behandelt Trust/Verifizierung; Grep „chain of trust/kette der wahrheit" → nur social.md + aktuelle WORKING-Dokus |
| **F2** | **_selfcheck.py kaputt** (veraltete Pfade `AGENT_SCHEMA.json`, `registry/` → jetzt `reference/…`) → der beworbene Schema-Check crash-t | Live-Run: `FileNotFoundError` |
| **F3** | **Doku/Tool-Divergenz:** Guideline `aams-doctor.md` beschreibt D1–D4 als „Schema / Whitepaper-Index / File-Protocol / LTM-Ingest", das **aktuelle** validate_tools.py implementiert D1–D4 als „Tool-Lokation / Offset-Pfade / Struktur-vs-`.agent.json` / Root-Ordner" → die Doku verspricht Checks, die das Tool so nicht liefert | `WORKING/GUIDELINES/aams-doctor.md` vs. `WORKING/TOOLS/validate_tools.py` (Header + Checks) |
| **F4** | **Orphan-Decision-Backlog:** wiki_lint L4b → **35+ Decisions nie gepromoted** (u. a. `WORKING/WORKPAPER/INDEX.md` D-1…D-11), plus 9× L3-Naming (alte Dateien ohne TOPIC-Tag) | wiki_lint `--json`, 2026-12-05 |
| **F5** | **Trust-Check nicht im Protokoll verankert:** wiki_lint ist „optional" (Schritt 7, in Klammern) — kein definierter Check-Zyklus (wann, wer, Ergebnis wo dokumentiert) | `READ-AGENT.md` §on_session_end |
| **F6** | **Keine Verifizierungs-Ebenen:** nicht definiert, was mechanisch prüfbar ist (Indizes, Pfade, Nummerierung, Provenienz) vs. was nur menschlich (Inhalt, Absichten) → jede Diskussion über „Wahrheit" läuft ins Leere | Grep: kein Dokument definiert T-Ebenen/Verifikationsstufen |
| **F7** | **trust_score deko:** `0.97` ohne Berechnungsformel, ohne Quelle, ohne Verifikation — im Manifest einer Spezifikation, die „beschreibt statt vorgibt", ist das entweder Beispiel oder Lüge | `.agent.json` §`behavioral_signals` |

## 4. Antwort auf Q4 — TRUST.md oder READ-AGENT.md?

**Empfehlung: Weder als alleinige Lösung — beides zusammen mit einem Whitepaper.** Begründung:

| Option | Pro | Contra | Urteil |
|---|---|---|---|
| **TRUST.md** (neues Struktur-Element neben TEAM.md) | sichtbar, schreibbar zur Laufzeit, „Zustand der Kette" auf einen Blick | (1) 8. Struktur-Element = **Spec-Änderung** (müsste in `.agent.json` `workspace.structure` + Whitepaper), (2) Overlap mit Whitepaper + Guideline + TOOLS, (3) bei Downstream-Usern = Pflicht-/Fragezeichen-Datei, (4) N1/D9: AAMS soll klein bleiben | ❌ **ablehnen** als Dauer-Element — es ist ein *Statusdokument*, und Statusdokumente gehören in **LOGS** (Audit-Trail), nicht in die Struktur |
| **Nur READ-AGENT.md** | kein neues File | definiert nur *Prozess*, nicht das *Modell*; die stabile Wahrheit fehlt weiterhin (F1) | ⚠️ zu wenig |
| **Whitepaper + Protokoll + Logs** (meine Empfehlung) | stabile Wahrheit (WH-013) + Prozess (READ-AGENT) + Nachweis (LOGS/Trust-Report) + bestehende Tools bleiben die Prüfer | 3 kleine Änderungen statt 1 Datei | ✅ |

### Empfohlene Umsetzung (Konkret)

1. **WH-013 „Kette der Wahrheit (Chain of Trust)"** — das fehlende Whitepaper:
   - Die Kette: **Workpaper** (Sitzungs-Wahrheit) → **Diary** (chronologischer Index) → **LTM** (langfristiges Gedächtnis) → **Whitepaper** (stabile Wahrheit) → **Git** (letzter Anker).
   - **Verifikations-Ebenen (F6):**
     - **T1 strukturell** (maschinell prüfbar): Indizes, Nummerierung, Naming, File-Protocol, Promotion, Cross-Refs → `wiki_lint.py`
     - **T2 Integrität** (maschinell): Schema, Tools, Struktur, Pfade → `validate_tools.py` + `_selfcheck.py`
     - **T3 semantisch** (menschlich): Inhalt, Absichten, Konflikte → RFL-Flags + Review — **explizit nicht maschinell prüfbar** (das ist Feature, nicht Bug: AAMS kann Herkunft beweisen, nicht Richtigkeit).
   - **Trust-Check-Protokoll:** `wiki_lint + validate_tools + _selfcheck` laufen; **0 ERROR = Vertrauen**, WARN → im Workpaper-File-Protocol vermerken; Ergebnis als Report `WORKING/LOGS/trust-check-{DATUM}.md`.
   - **trust_score (F7):** entweder Formel definieren (z. B. `1 − (ERROR + WARN×0,1)/Gewicht` über T1+T2 der letzten Checks, historisiert in LOGS) **oder** als `example`-Feld klar kennzeichnen.
2. **Tools reparieren (F2, F3):** `_selfcheck.py`-Pfade auf `reference/` anpassen; `aams-doctor.md`-Guideline mit dem tatsächlichen D1–D4 ausgleichen.
3. **READ-AGENT.md (F5):** Session-End-Schritt 7 von „optional" → definierter **Trust-Check** (3 Scripts, Ergebnis in WP + LOGS).
4. **Backlog abarbeiten (F4):** L4b-Orphans (INDEX.md D-1…D-11): je promote → Whitepaper oder explizit verwerfen (Decision-Promotion-Regel).

## 5. Decisions

> **Alle D-Vorschläge — User-Freigabe ausstehend** (User hat Optionen abgefragt, Entscheidung liegt bei ihm).

- **D1** — **WH-013 „Kette der Wahrheit"** anlegen (Modell + T1/T2/T3-Ebenen + Trust-Check-Protokoll + trust_score-Definition). → **User-Entscheidung.**
- **D2** — **_selfcheck.py reparieren** (Pfade → `reference/…`) + **aams-doctor.md mit validate_tools.py ausgleichen** (Doku = Tool). → **User-Entscheidung** (technisch unaufgeboten, aber F2/F3 sind echte Brüche in der Kette).
- **D3** — **READ-AGENT.md:** Trust-Check als definierter Schritt (nicht „optional") in `on_session_end`, Report nach `WORKING/LOGS/`. → **User-Entscheidung.**
- **D4** — **TRUST.md abgelehnt** (Begründung §4): Statusdokumente → LOGS, keine neue Struktur-Datei (N1/D9-Konsistenz, Downstream-Leichtigkeit). → **User-Entscheidung (Veto möglich: dann wird TRUST.md zusätzlich in `.agent.json` structure definiert).**
- **D5** — **Max-5-Freigabe:** `WP-020` (HuggingFace-Deploy) → `observe/` — die HF-Delivery ist in WP-022 M9/M10 vollständig geliefert + live verifiziert (Space + Repo, 3×200); WP-020 trägt keine offenen eigenen Aufgaben mehr. Freigibt Platz für WP-023. → **User-Veto möglich.**
- **D6** — **Orphan-Decision-Backlog (F4)** in Folgesession abarbeiten (INDEX.md D-1…D-11: promote oder verwerfen) — gehört zur Kette, wird aber nicht in dieser Analyse-Session erledigt. → **User-Entscheidung (Zeitpunkt).**

## 6. File-Protocol

| Aktion | Datei | Status |
|---|---|---|
| CREATE | `WORKING/WORKPAPER/WP-2026-12-05-SPEC-TRUST-kette-der-wahrheit-verifizierung.md` (dieses WP) | ✅ |
| CREATE (extern) | **GitHub [Issue #57](https://github.com/ogerly/AAMS/issues/57)** — „Chain of Trust (Kette der Wahrheit): Verifikations-Modell (WH-013), Trust-Check-Protokoll, Tools-Fixes (F1–F7)", Labels `spec` + `architecture`, Body = §3–§5 dieses WPs (Zustand, F1–F7, Kernthese, Umsetzung, D-Tabelle, Referenzen) | ✅ |
| MOVE (D5, Freigabe) | `WP-2026-10-17-MKT-PUB-huggingface-deploy.md` → `WORKING/WORKPAPER/observe/` | ✅ |
| UPDATE | `WORKING/WORKPAPER/INDEX.md` (WP-020 → observe, WP-023 → offen, Fußnote) | ✅ |
| UPDATE | `WORKING/MEMORY/ltm-index.md` (#171) | ✅ |
| UPDATE | `WORKING/DIARY/2026-12.md` ((11)) | ✅ |
| (keine Code-/Spez-Änderungen in dieser Session — alle D-Punkte ausstehend) | — | ✅ |

## 7. Nächste Schritte

1. **User:** D1–D6 freigeben (v. a. D1 WH-013 + D4 TRUST.md-Veto/Anahme + D5 Freigabe) — **als Kommentar in [Issue #57](https://github.com/ogerly/AAMS/issues/57)** oder direkt hier.
2. Nach Freigabe: **WH-013** schreiben (Entwurf in WP-024/WH-Session), `aams-doctor.md` + `_selfcheck.py` ausgleichen, READ-AGENT-Schritt 7 definieren.
3. **F4-Backlog:** INDEX.md D-1…D-11 + 9× L3-Naming triagieren (promote/verwerfen/Tag) → wiki_lint auf 0 WARN-Ziel (oder explizit tolerierte Liste in WH-013).
4. **Optional:** Trust-Check als `aams-trust`-Alias/Wrapper (ein Befehl, 3 Scripts, ein Report in LOGS) — würde D3 vereinfachen.
5. **social.md / Außendarstellung:** Nach WH-013 kann „Kette der Wahrheit" in Website/README als verifiziertes Feature genannt werden (T1/T2 maschinell geprüft) — heute ist die Phrase in social.md noch rein konzeptionell.

---

> **Letztes Update:** 2026-12-05 — Erzeugung (Analyse-Session, alle D-Vorschläge ausstehend).
