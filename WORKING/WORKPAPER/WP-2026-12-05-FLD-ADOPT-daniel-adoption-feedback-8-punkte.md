# WP-024 — Adoption-Feedback Daniel (labs.ooo): 8 Punkte, Check + Antwort + Dringlichkeitsliste

> **BY:** — / opencode / LM Studio: Qwen 3.8 27B (lokal) / local
> **Status:** offen · **TOPIC:** FLD · **SUBTOPIC:** ADOPT · **Datum:** 2026-12-05
> **Quelle:** `WORKING/WORKPAPER/observe/question.md` (E-Mail Daniel, daniel@infinity.labs.ooo, 2026-12-05 17:18, Stand `b1c5af4`)
> **Kontext:** AAMS als Vertrag in fremden Repos (`git.labs.ooo`), `AGENTS.md` als Tür + `.agent.json` + `READ-AGENT.md`. „Es sind Bitten, keine Forderungen."
> **Rahmen (User):** **AAMS bleibt Spezifikation** (N1/D9) — alle Fixes im Geist: Schalter, die das adoptierende Repo setzen kann; Text, der den Schaltern folgt; Beispiele als Beispiele markiert.

---

## 1. RFL — 3-Stufen-Konsistenzcheck

- **Stage 1** (closed/ `*-FLD-*`): `2026-03-31-field-report-analyse.md` (Feldbericht-Prozess existiert) → kein Konflikt.
- **Stage 2:** LTM #171 (WP-023): F7 „trust_score deko" — **wird durch Daniels Punkt 7 bestätigt** (externer Beleg!). WH-007 (SPEC/CONTRACT-Stub) — wird durch Punkt 8.1 bestätigt.
- **Ergebnis:** Kein Konflikt; zwei unserer internen Befunde erhalten externe Bestätigung.

## 2. Check der 8 Punkte (alle gegen `b1c5af4`/main verifiziert, 2026-12-05)

| # | Punkt Daniel | Evidenz im Repo | Urteil | Fix (Vorschlag) |
|---|---|---|---|---|
| **1** | Feedback standardmäßig an | `.agent.json` → `agent_conventions.feedback.enabled: true` + `target_repo: ogerly/AAMS`; `on_update` Schritt 19: „FEEDBACK: Erstelle anonymisierten Upgrade-Report als GitHub Issue …" (nur an `GITHUB_TOKEN`-Anwesenheit gebunden, **nicht** an den Schalter); `UPGRADE.md` Schritt m ebenso | ✅ **Recht** — Schalter existiert, Text folgt ihm nicht („Modell folgt dem Satz, nicht dem Schalter") | `enabled: false` als Default; Schritt 19 + UPGRADE-m an den Schalter binden („nur wenn `feedback.enabled: true` **und** GITHUB_TOKEN vorhanden") |
| **2** | Fehlende Guard-Dateien | `.agent.json` → `workspace.guard.implementation` nennt 4 Dateien (`opencode`, `cursor`, `claude`, `copilot`); in `WORKING/TOOLS/` existiert **nur** `aams-guard-opencode.ts` | ✅ **Recht** | **D2 ✅ (User-Entscheidung 2026-12-06):** Vendor-Keys aus Vertrag + Vollvariante + **Schema** entfernt (dort waren `opencode/cursor/claude/copilot` mit `additionalProperties: false` hartkodiert) → `implementation` ist jetzt eine offene Tool-Map (beliebige Tool-Namen), `_doc` toolneutral. Begründung: N1 (toolneutral, keine Vendor-Abhängigkeit; es gibt >3 Tools) — Daniels eigene Option „aus der Liste nehmen". 3 Dateien: **nicht** angelegt (User-Veto) |
| **3** | „No confirmation needed" | `AGENTS.md:9` „Execute now. No confirmation needed."; `READ-AGENT.md:14` + `:211` „Start immediately. No confirmation needed." | ✅ **Recht** — und: **der Schalter existiert schon!** `.agent.json` → `workspace.bootstrap_rules.create_if_missing: true` (`idempotent`, `never_delete`) | Text an den Schalter binden: bei `create_if_missing: false` → „vorschlagen statt anlegen". Kein neuer Key nötig (Spec bleibt schlank) |
| **4** | Upgrade behält Schalter nicht sicher | `UPGRADE.md` Schritt c: „behalte lokale Anpassungen (z.B. identity, runtime, permissions)" — `feedback` + `bootstrap_rules` fehlen | ✅ **Recht** (Liste nicht abschließend) | `agent_conventions.feedback` + `workspace.bootstrap_rules` ausdrücklich in die Liste aufnehmen (1 Zeile) |
| **5** | **Schema und Datei passen nicht zusammen** | Schema `reference/AGENT_SCHEMA.json` `required: [_contract, identity, runtime, skills, permissions, memory, session, tools, workspace]`; **Wurzel-`.agent.json`** hat davon nur `workspace` (+`agent_conventions`, `team`, `_`-Felder); `reference/AGENT.json` erfüllt das Schema (alle Keys + `governance`, `file_safety`, `tool_detection`, `security`, `guard`, …). Beide tragen `_contract: AAMS/2.6.0` | ✅ **Recht — Kernbefund:** Zwei Manifest-Varianten derselben Version koexistieren; das Schema validiert nur die **Vollvariante** → die adoptierte Minimal-Datei ist nach unserem eigenen Schema „ungültig". `_selfcheck.py` validiert genau dieses Paar (und ist zudem kaputt, s. WP-023 F2) | **Spec-Integritäts-Fix #1:** Rollen klären (Wurzel = Minimal-Vertrag; reference = Vollvariante/Erweiterungs-Beispiel) + **Schema in zwei Profile** (minimal: `required: [_contract, workspace, agent_conventions]`, Erweiterungs-Keys optional) + README-Satz „welche Datei ist der Vertrag" + `_selfcheck.py` entsprechend |
| **6** | `runtime.provider` offen lassen | Schema: `provider.enum: [ollama, lm-studio, llamacpp, openai, anthropic, custom]` — kein `null`/`unset` | ✅ **Recht** (betrifft die Vollvariante) | `null`/`"unset"` in das Schema aufnehmen (Anbieter = Konfiguration außerhalb des Repos) |
| **7** | **Beispielwerte wie Messwerte** | Wurzel-`.agent.json` → `workspace.security.behavioral_signals`: `trust_score: 0.97`, `sessions_without_incident: 48`, `deployed_services: [my-service]` | ✅ **Recht — und peinlich:** Wer die Datei unverändert übernimmt, „behauptet" diese Werte. **Externe Bestätigung unseres WP-023 F7** (trust_score = Deko) | Block als Beispiel kennzeichnen (`_example: true` + Platzhalter `<...>`) oder komplett in `reference/AGENT.json` auslagern; in WP-023/WH-013 als T3-Beispiel verweisen |
| **8a** | CONTRACT.md = Stub, AGENTS.md nennt ihn „technical reference" | `reference/CONTRACT.md`: selbst deklariert als „Kompatibilitäts-Stub" → `reference/SPEC.md`; `AGENTS.md`: „technical reference (redirect from SPEC.md)" | ⚠️ **Teilweise** (Redirect ist deklariert, aber der Verweis ist trotzdem irreführend) | `AGENTS.md` direkt auf `reference/SPEC.md` zeigen |
| **8b** | Namensschema widersprüchlich | `.agent.json`: `WP-{DATE}-…` + `WH-{NNN}-…` (konsistent); **`READ-AGENT.md` ist intern inkonsistent:** Zeile 76 `{DATE}-{TOPIC}-…` (ohne `WP-`), **Zeile 81 `WP-{NNN}-…` für Whitepapers (falsch — muss `WH-{NNN}`)**, Zeile 235 `{DATE}-…` „recommended", Zeile 373 `{DATE}-…` „recommended, not enforced" — korrekt sind Zeilen 161/172 (`WP-{DATE}-…` / `WH-{NNN}-…`); tatsächliche Dateien: `WP-2026-…` + `WH-001-…` | ✅ **Recht** — 4 veraltete Zeilen in READ-AGENT.md | Alle 4 auf das Kanon-Schema aus `WP-024`/Naming-Schema-Sektion vereinheitlichen (Fix-Liste P4, s. §3) |
| **8c** | `copilot-instructions.md` fehlt im AAMS-Repo | `.agent.json` → `workspace.bootstrap_rules.copilot_instructions`: „create .github/copilot-instructions.md pointing to AGENTS.md"; `ls .github/` → **nicht vorhanden** | ✅ **Recht** (Dogfooding-Lücke) | **D8-Entscheidung:** Datei im AAMS-Repo anlegen (Empfehlung) oder Regel-Text auf „empfohlen" absenken |
| **8d** | `_doc_local_llm` beschreibt unser Setup | `tool_detection._doc_local_llm`: „AAMS voll unterstützt lokale LLMs. **Unser Setup: LM Studio + qwen/qwen3.6-35b-a3b.** Manchmal Ollama …" | ✅ **Recht** — Repo-spezifischer Kontext in einer Vorlage für fremde Repos | Generalisieren („Beispiel: LM Studio + lokales Modell; AAMS ist neutral") oder in `WORKING/`-Doku auslagern |

**Fazit-Check:** **8/8 Punkte: Daniel ist recht oder trifft eine echte Mehrdeutigkeit.** Kein Punkt beruht auf veralteten Dateien — aber Punkt 5 zeigt, dass im Repo **zwei Manifest-Varianten** (Minimal + Voll) derselben Version liegen, was Adoption **und** Validierung verwirrt. Genau das ist die „viel schief hängt"-Frage: **ja — die Top-3 sind P5 (Schema/Vertrag), P7 (Beispielwerte), P1 (Feedback-Default).**

## 3. Dringlichkeitsliste (was wir dringend überarbeiten müssen)

| Priorität | ID | Fix | Aufwand | Blockiert |
|---|---|---|---|---|
| ✅ 1 | **P5** | **Schema → 2 Profile (minimal/full) + Rollen (README/AGENTS/SPEC/HEADERS) + `_selfcheck.py` repariert (D5 ✅, 2026-12-06)** | erledigt | **Adoption + Validierung** |
| 🔴 2 | **P7** | `security`-Block in Wurzel-`.agent.json` als Beispiel markieren (`_example` + Platzhalter) oder auslagern | klein | **Vertrauen** (Bestätigung WP-023 F7) |
| ✅ 3 | **P1** | ~~feedback.enabled: false~~ → **kein Auto-Versand, kein Schalter, deskriptive Einladung + Report = System-Check-WP (D1 ✅, 2026-12-06)** | erledigt | **Verhalten/Erwartung** fremder Repos |
| 🟠 4 | **P8b** | 4 veraltete Namens-Zeilen in READ-AGENT.md (76, 81, 235, 373) | winzig | Konsistenz |
| ✅ 5 | **P2** | ~~3 Guard-Referenzdateien anlegen~~ → **Vendor-Keys entfernt, Schema → offene Tool-Map (D2 ✅, 2026-12-06)** | erledigt | Vollständigkeit `guard.implementation` |
| 🟡 6 | **P3** | AGENTS.md/READ-AGENT-Text an `bootstrap_rules.create_if_missing` binden | winzig | Erwartungs-Kontrolle |
| 🟠 7 | **P4** | UPGRADE Schritt c: `feedback` + `bootstrap_rules` in „lokale Anpassungen" | winzig | Upgrade-Korrektheit |
| 🟡 8 | **P6** | Schema: `runtime.provider` + `null`/`"unset"` | winzig | Adoption (Vollvariante) |
| 🟡 9 | **P8a/c/d** | AGENTS.md → SPEC.md; copilot-instructions anlegen (D8); local_llm-Text generalisieren | winzig | Klarheit/Dogfooding |
| 🟡 10 | **Legacy-Klarheit** | `reference/AGENT.json` + `reference/AGENT_SCHEMA.json` als „Vollvariante/Erweiterungs-Beispiel" kennzeichnen (Header-Satz), damit kein Zweitschulden-Verständnis entsteht | winzig | Verständnis |

**Gesamtaufwand: 1 Session** (P5 + P7 + P1 = Kern; Rest ist Text-Work).

## 4. Antwort an Daniel (Entwurf, copy-paste-fertig)

> Hi Daniel,
>
> vielen Dank für den sorgfältigen Read und den fairen Ton — ich habe alle 8 Punkte gegen `b1c5af4` einzeln verifiziert. Kurzfassung: **Du hast in allen Fällen recht oder träfst eine echte Mehrdeutigkeit in unserem Repo.** Das ist genau das, worauf die Spezifikation wartet. Punkt für Punkt:
>
> 1. **Feedback standardmäßig an** — stimmt, und es ist ein Kontrast-Fehler im Vertragstext: der Schalter `feedback.enabled` existiert, aber `on_update`/`UPGRADE.md` folgen dem Satz statt dem Schalter. Fix: `enabled: false` als Standard + Text an den Schalter binden („nur wenn `feedback.enabled: true` **und** Token vorhanden").
> 2. **Fehlende Guard-Dateien** — korrekt, 3 von 4 referenzierten Dateien fehlen. Wir legen die drei als kurze Referenz-Implementierungen an (jeweils ~30 Zeilen, nach dem WH-009-Prinzip: AAMS beschreibt das *Was*, die Datei das *Wie* fürs jeweilige Tool).
> 3. **„No confirmation needed"** — guter Punkt. Der Schalter existiert bereits im Manifest (`workspace.bootstrap_rules.create_if_missing`), nur der Text in `AGENTS.md`/`READ-AGENT.md` folgt ihm nicht. Fix: Text an den Schalter binden — bei `create_if_missing: false` heißt es dann „vorschlagen statt anlegen". Kein neuer Key nötig, die Spezifikation bleibt schlank.
> 4. **Upgrade & Schalter** — stimmt. `agent_conventions.feedback` und `workspace.bootstrap_rules` kommen in die „lokale Anpassungen"-Liste von Schritt c.
> 5. **Schema vs. Datei** — der Kernbefund, und Du hast recht, hier zu zweifeln: Im Repo liegen **zwei** Manifest-Varianten derselben Version — die Wurzel-`.agent.json` ist der **Minimal-Vertrag** für Adoption, `reference/AGENT.json` die **Vollvariante** (identity, runtime, skills, …). Das Schema validiert aktuell nur die Vollvariante. Fix: Schema in zwei Profile (minimal = Pflicht, Erweiterungen = optional), Rollen in README + Dateiköpfen klären, und der Validator entsprechend reparieren.
> 6. **`runtime.provider`** — stimmt, `null`/`"unset"` gehört in das Schema. Der Anbieter ist Konfiguration außerhalb des Repos, kein Vertragswert.
> 7. **Beispielwerte wie Messwerte** — korrekt, und ehrlich gesagt peinlich: `trust_score: 0.97` & Co. sind Beispieldaten, die wie Messwerte wirken. Fix: als `_example` markieren (Platzhalter) oder in die Referenz-Variante auslagern. Das Thema „was ist Beispiel, was ist Wahrheit" arbeiten wir gerade intern auf.
> 8. **Die kleineren Punkte** — alle vier stimmen: CONTRACT.md ist ein deklariertes Kompatibilitäts-Stub (wir zeigen künftig direkt auf SPEC.md); in READ-AGENT.md stehen 4 veraltete Namens-Zeilen (u. a. Whitepaper als `WP-{NNN}` statt `WH-{NNN}`) — werden vereinheitlicht; die `copilot-instructions.md` fehlt bei uns selbst (Dogfooding-Lücke) — wird angelegt; und der Local-LLM-Satz („Unser Setup: …") wird zu einem neutralen Beispiel.
>
> Deine Frage, ob du es als Issue möchtest: **Ja, gerne** — wir bündeln die 8 Punkte in einem Issue mit Status je Punkt (damit ihr sie bei eurer Adoption auf git.labs.ooo tracken könnt). Wenn ihr es selbst öffnen wollt: auch völlig in Ordnung, wir übernehmen die Verlinkung.
>
> Und die ehrliche Antwort auf die dahinterliegende Frage: **AAMS bleibt eine Spezifikation** — es beschreibt, es erzwingt nichts. Alle Fixes oben sind in genau diesem Geist: Schalter, die euer Repo setzen kann, Texte, die den Schaltern folgen, und Beispiele, die als Beispiele gekennzeichnet sind.
>
> Danke — genau so ein Read macht die Spezifikation besser.
>
> — Alex

## 5. Decisions (alle Vorschläge — User-Freigabe ausstehend)

- **D1** ✅ — P1 (User-Entscheidung 2026-12-06, **einen Schritt strenger als Daniels Bitte**): **kein Auto-Versand, kein Boolean** (User: „ein true/false-Schalter spricht gegen unsere Spezifikation"). `feedback`-Block = **rein deskriptiv** (Einladung + `channel` + `useful_report_contains` + `_local_adaptation`); `on_update`-Schritt 19 (Imperativ FEEDBACK) **entfernt**; `UPGRADE.md` Schritt m → „kein Auto-Versand — Report ist willkommen, nie erforderlich"; Guardrails angepasst. **Report als lokales Artefakt = erstes Workpaper (System-Check)** (lokal, im Repo; Versand = menschliche Entscheidung) — User-Originalgedanke N1-konform gemacht. ⚠️ Abweichung zur gesendeten Daniel-Antwort („enabled: false + Schalter-Bindung") → Issue #68 Punkt 1 korrigiert, Korrekturtext §7 (1b).
- **D2** ✅ — P2: **Vendor-Keys „aus der Liste genommen"** (User-Entscheidung 2026-12-06, Veto gegen „anlegen"): `.agent.json` + `reference/AGENT.json`: `guard.implementation` = nur `_doc` (toolneutral, WHAT/HOW-Satz + `WORKING/TOOLS/`-Pointer); `reference/AGENT_SCHEMA.json`: `implementation` von geschlossener 4-Tool-Liste (`additionalProperties: false`) → **offene Tool-Map** (`additionalProperties: {type: string}`). Begründung: N1 toolneutral — keine Abhängigkeit zu Frontier-Tools; >3 Tools existieren; die 3 Pfade zeigten auf **nicht existierende** Dateien und existieren in adoptierenden Repos ohnehin nicht. Verifiziert: beide JSONs parsebar, Vollvariante validiert gegen neues Schema, Probe-Key `gemini-cli` akzeptiert, `validate_tools` 0 ERROR. ⚠️ Abweichung zur bereits gesendeten Daniel-Antwort („legen an") → Issue #68 Punkt 2 korrigiert, Kurz-Korrekturtext für Daniel siehe §7.
- **D3** — P3: AGENTS.md/READ-AGENT.md-Texte an `bootstrap_rules.create_if_missing` binden (Modus „vorschlagen statt anlegen"). → *Vorschlag: ja.*
- **D4** — P4: UPGRADE.md Schritt c: `feedback` + `bootstrap_rules` in „lokale Anpassungen". → *Vorschlag: ja.*
- **D5** ✅ — P5 (2026-12-06): **Schema → 2 Profile** in `reference/AGENT_SCHEMA.json`: `$defs.minimal` (adoptierbarer Vertrag, **permissiv/N1**: required `_contract`+`workspace`+`agent_conventions`, Repo darf deskriptive Sektionen ergänzen) + `$defs.full` (Vollvariante, **strict**) + Top-Level `anyOf`. **Rollen geklärt:** Root-`.agent.json` = minimal (`_profile: "minimal"` + `_doc` + `_home_repo`), `reference/AGENT.json` = full (`_profile: "full"` + `_doc`); **README „Datei-Rollen"**, AGENTS.md „File zones + File roles", SPEC.md/SPEC-DE.md Profil-Notes. **`_selfcheck.py` repariert** (WP-023 F2): Pfade → `reference/`, 2-Profil-Validierung, Versions-Konsistenz (beide Manifeste gleiches `_contract`), Registry → `reference/registry/` — **ALL CHECKS PASSED (5 WARN: `templates/`, `prompts/`, `DATABASE` fehlen = Folge-Kandidaten)**. Proof: root→minimal ✅, reference→full ✅, beide via anyOf ✅.
- **D6** — P6: Schema `runtime.provider`: `null`/`"unset"` zulassen. → *Vorschlag: ja.*
- **D7** — P7: `security`-Block Wurzel-`.agent.json` als `_example` markieren + Platzhalter (oder auslagern). → *Vorschlag: ja — Vertrauens-Fix, bestätigt WP-023 F7.*
- **D8** — P8: 4 Text-Fixes (AGENTS.md→SPEC.md, READ-AGENT-Zeilen 76/81/235/373, local_llm-Text generalisieren) + **copilot-instructions.md im AAMS-Repo anlegen**. → *Vorschlag: ja.*
- **D9** ✅ — **Issue für Daniel angelegt: [#68](https://github.com/ogerly/AAMS/issues/68)** „Adoption-Feedback (labs.ooo): 8 Punkte aus Stand b1c5af4 — Status & Fix-Plan", Labels `spec` + `field-report`, 8 Checkpoints mit Fix-Vorschlägen + Top-3 + Eindeutige Einladung „Ergänzt hier gerne, was fehlt" (User-Anweisung: Daniel darf ergänzen, wenn was fehlt). User: Antwort an Daniel bereits gesendet („1. ist erledigt").
- **D10** — **Max-5-Freigabe:** `WP-019` (Philosophie + Außendarstellung) → `observe/` — ihr Scope (Website×3, README×3, DE-zuerst) wurde in WP-022 M1–M13 vollständig geliefert; WP-019 trägt keine offenen eigenen Aufgaben mehr. Freigibt Platz für WP-024. → *Vorschlag: ja, User-Veto möglich.*
- **D11** ✅ — **`on_first_entry`-Protokoll** (User-Entscheidung 2026-12-06): **Oberste Regel: am existierenden Projekt wird beim Init NICHTS verändert** — nur erfasst und dokumentiert (keine Projekt-Dateien ändern/neu anlegen) · **Whitepaper mit dem Stand, der wirklich da ist und läuft** · komplexes Projekt → **1 Whitepaper pro technischem Bereich + `WHITEPAPER/INDEX.md` = Inhaltsverzeichnis** · Projekt-History (Schnittstellen, Repos, Commits, Verschachtelungen) → **1 INIT-BLOCK in MEMORY** · **erstes Workpaper = ausführlicher System-Check** (Fehler/Probleme/Unstimmigkeiten) · **Menschen um Abnahme der Whitepapers bitten** (gelten erst danach als Wahrheit) · `PROJEKT-READ.md`-Template. Geschrieben in `.agent.json` (on_first_entry + first_workpaper_sections + on_session_start/end + bootstrap_rules) + READ-AGENT.md.
- **D12** ✅ — **`on_update`-Protokoll** (User-Entscheidung 2026-12-06): **Oberste Regel: 100% keine Überschreibung** — existierende Projektdateien bleiben unberührt; nur fehlende Pfade werden angelegt (create_if_missing, never_delete) · AAMS pflegt nur eigene Dateien (Vertrag, READ-AGENT.md, INDEX.md, DIARY/, .aams-version — append-only wo möglich) · **`PROJEKT-READ.md` = Projektbereich, wird von AAMS-Updates NIEMALS angefasst** · `READ-AGENT.md` = AAMS-Kern, aktualisierbar · Konflikte bereinigt: „write READ-CHANGELOG.md" → anlegen/append, „Apply new conventions"/„implement passive detection" → nur WORKING/-bzw. AAMS-eigene Dateien. Geschrieben in `.agent.json` (on_update) + UPGRADE.md („Keine Überschreibung") + AGENTS.md/READ-AGENT.md (File zones).
- **D13** ✅ — **Home-Repo-Regel** (User: „wir bauen AAMS hier und einsetzen … verwechsel das nicht!!", 2026-12-06): dieses Repo = AAMS-Home — **Updates = Entwicklung** (editieren → `_contract` bumpen → CHANGELOG → Push) und **werden auf sich selbst angewendet (Dogfooding)**; **kein Self-Bootstrap** (Root-Dateien = Produkt-Dateien, gepflegt von den Buildern); `on_first_entry` gilt für **Adoptierende Repos**, nicht retroaktiv (dieses Repo initialisiert seit 2026-02-22). **Ausnahme der 2-Zonen-Regel:** Produkt-Beschreibung/-Status bleibt in READ-AGENT.md (hier ist das Projekt = das Produkt). Geschrieben in `.agent.json` (`_home_repo`), **`PROJEKT-READ.md` (neu: Home-Repo-Regel + Arbeitsregeln: HF `ogerl`, Push-Muster, DE-first, Bilder, N1, .venv)**, README (Home-vs-Adopting), AGENTS.md/READ-AGENT.md (File zones).

## 6. File-Protocol

| Aktion | Datei | Status |
|---|---|---|
| READ (Analyse) | `WORKING/WORKPAPER/observe/question.md` (bleibt in observe/, Quelle) | ✅ |
| CHECK (16 Einzelverifikationen) | `.agent.json` (feedback, on_update, guard.implementation, bootstrap_rules, security, local_llm, Naming), `UPGRADE.md` (c, m), `AGENTS.md` (9), `READ-AGENT.md` (14, 21, 76, 81, 161, 172, 235, 373), `reference/AGENT_SCHEMA.json` (required, provider), `reference/AGENT.json` (Top-Level), `reference/CONTRACT.md`, `.github/` | ✅ |
| CREATE | `WORKING/WORKPAPER/WP-2026-12-05-FLD-ADOPT-daniel-adoption-feedback-8-punkte.md` (dieses WP) | ✅ |
| MOVE (D10, Freigabe) | `WP-2026-10-17-PHI-PUB-philosophie-aussendarstellung.md` → `WORKING/WORKPAPER/observe/` | ✅ |
| UPDATE | `WORKING/WORKPAPER/INDEX.md` (WP-019 → observe, WP-024 → offen, Fußzeile) | ✅ |
| UPDATE | `WORKING/MEMORY/ltm-index.md` (#173) + `WORKING/DIARY/2026-12.md` ((13)) | ✅ |
| CREATE (extern, D9 ✅) | **GitHub [Issue #68](https://github.com/ogerly/AAMS/issues/68)** — „Adoption-Feedback (labs.ooo): 8 Punkte aus Stand b1c5af4 — Status & Fix-Plan", Labels `spec` + `field-report`, 8 Checkpoints (je mit Evidenz + Fix) + Top-3 + Daniel-Invite „Ergänzt gerne, was fehlt" | ✅ |
| UPDATE (D2 ✅, 2026-12-06) | `.agent.json` + `reference/AGENT.json` (`guard.implementation` → toolneutral `_doc`, Vendor-Keys raus) · `reference/AGENT_SCHEMA.json` (`implementation` → offene Tool-Map) — Proof: JSON-Parity, `jsonschema` ✅, Probe `gemini-cli` ✅, `validate_tools` 0 ERROR | ✅ |
| UPDATE (extern, D2 ✅) | **GitHub Issue #68** — Punkt 2: Fix „anlegen" → „aus der Liste genommen" (toolneutral), Status ✅ | ✅ |
| UPDATE (D1 ✅) | `.agent.json` (`feedback`-Block → deskriptiv: Einladung + `channel` + `useful_report_contains`; `enabled`/Templates/`anonymization_rules` raus) · `UPGRADE.md` (Schritt m + 3 Guardrail-Zeilen) · `READ-AGENT.md` (Feedback-Sektion) | ✅ |
| UPDATE (D5 ✅) | `reference/AGENT_SCHEMA.json` (2 Profile `$defs.minimal`/`$defs.full` + `anyOf`) · `.agent.json` + `reference/AGENT.json` (Header: `_profile`, `_doc`, `_home_repo`) · `README.md` („Datei-Rollen" + Home-vs-Adopting) · `AGENTS.md` (File zones + File roles) · `reference/SPEC.md` + `reference/SPEC-DE.md` (Profil-Notes) | ✅ |
| REWRITE (D5 ✅) | `WORKING/TOOLS/_selfcheck.py` (Pfade → `reference/`, 2-Profil-Validierung, Versions-Konsistenz, Registry → `reference/registry/`) — **ALL CHECKS PASSED (5 WARN)** | ✅ |
| UPDATE (D11/D12 ✅) | `.agent.json` (on_first_entry, first_workpaper_sections, on_update, on_session_start/end, bootstrap_rules `project_read_file`) · `READ-AGENT.md` (On-first-entry → D11, File zones, Track-B-Note) · `UPGRADE.md` (Keine-Überschreibung) | ✅ |
| CREATE (D12/D13 ✅) | **`PROJEKT-READ.md`** (Home-Repo-Regel + Arbeitsregeln dieses Repos) | ✅ |
| UPDATE (extern, D1/D5 ✅) | **GitHub Issue #68** — Punkt 1 final (kein Schalter, kein Auto-Versand) + Kontext: Folge-Entscheidungen D5/D11/D12/D13 | ✅ |
| (übrige Repo-Fixes aus §3: D3, D4, D6, D7, D8 — User-Freigabe ausstehend) | — | ⏸ |

## 7. Nächste Schritte

1. **User:** D3, D4, D6, D7, D8 + D10 ausstehend (v. a. D7 Beispielwerte `trust_score`) — **D1 ✅ D2 ✅ D5 ✅ D9 ✅ D11 ✅ D12 ✅ D13 ✅ erledigt (2026-12-06)**, Antwort an Daniel vom User gesendet.
1a. **User (optional, höflich):** Kurz-Korrektur zu Punkt 2 an Daniel senden (Antwort wurde vor der D2-Entscheidung gesendet): *„Kurz zu Punkt 2: nach eurem Feedback haben wir die vier Tool-Dateien nicht angelegt, sondern aus der Liste genommen — der Vertrag ist jetzt toolneutral (beliebiges Tool darf seinen eigenen Guard local definieren). Das Schema erlaubt das jetzt ebenfalls. Issue #68 habe ich entsprechend aktualisiert."* (liegt im Rahmen seiner eigenen Option „anlegen **oder** aus der Liste nehmen")
1b. **User (optional):** Kurz-Korrektur zu Punkt 1 an Daniel senden (Antwort hatte „enabled: false + Schalter-Bindung" versprochen, finale Entscheidung ist strenger): *„Kurz zu Punkt 1: wir sind einen Schritt weitergegangen als zunächst kommuniziert — es gibt keinen Schalter und keinen Auto-Versand mehr: der Feedback-Block ist jetzt rein deskriptiv (Einladung + Kanal + was ein guter Report enthält), und das erste Workpaper nach dem Init (System-Check) ist der natürliche lokale Report. Der Versand irgendwohin ist eine menschliche Entscheidung. Issue #68 habe ich entsprechend aktualisiert."*
1c. **Folge-Kandidaten (aus `_selfcheck`-WARNs):** `templates/` (workpaper-Template) + `prompts/system.md` (Vollvariante-Referenzen) + `WORKING/DATABASE/` — anlegen oder Referenzen in `reference/AGENT.json` anpassen (zusammen mit D8-Cleanup).
1d. **Whitepaper-Promotion bei WP-Schließung:** D5/D11/D12/D13 in WH-011 (Upgrade-System) + WH-001 (Overview) bzw. neues Whitepaper für das Init-Protokoll — nach D7/D8.
2. Nach Freigabe (1 Session): §3-Dringlichkeitsliste abarbeiten (🔴1–3 zuerst), `wiki_lint` + `validate_tools` + reparierter `_selfcheck` als Abschluss-Proof (0 ERROR), Antwort an Daniel versenden (Entwurf §4) + Issue-Link.
3. **Verbindung WP-023:** D7 (Beispielwerte) ist Teil von WH-013/„Kette der Wahrheit" (T3-Beispiel) — bei WH-013 als erledigt vermerken; D5 (Schema) liefert die „Verifizierbarkeit" (T1/T2-Basis) für WH-013.
4. **Adoption-Tracking:** labs.ooo als erstes externes Adopter-Repo notieren (SHOWCASE-Kandidat nach deren Go).

---

> **Letztes Update:** 2026-12-06 — **AAMS-Härtung: D1 ✅ D2 ✅ D5 ✅ D11 ✅ D12 ✅ D13 ✅** (Feedback: kein Schalter/kein Auto-Versand/deskriptiv · Guard: toolneutral · Schema: 2 Profile + Rollen + `_selfcheck` repariert · Init/Update-Protokolle: Capture-only, Abnahme, 100% keine Überschreibung, PROJEKT-READ.md = Projektbereich · Home-Repo-Regel). Proof: `_selfcheck` ALL CHECKS PASSED (5 WARN), `validate_tools` 0 ERROR, `wiki_lint` 0 ERROR, JSON 3/3. Offen: D3, D4, D6, D7, D8, D10 + Folge-Kandidaten (§7 1c/1d).
