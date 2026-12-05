AAMS in unseren Repos: acht Punkte aus dem Lesen von b1c5af4
Keine E-Mail-Tracker gefunden,Keine Links bereinigt
Von
Gespeichert mit Zero-Access-Verschlüsselung
daniel@infinity.labs.ooo
Nachricht markieren
Postfach
17:18Samstag, 5. Dezember 2026 um 17:18
An
devmatrose@proton.me
Details ausblenden
Samstag, 5. Dezember 2026 um 17:18



Hallo Alex,

wie besprochen möchten wir AAMS als Vertrag in unseren Repos auf git.labs.ooo verwenden (`AGENTS.md` als Tür, `.agent.json` + `READ-AGENT.md`
dort, wo mit Agenten gearbeitet wird). Beim Lesen des Stands `b1c5af4` (main, 05.12.2026) sind uns diese Punkte aufgefallen. Es sind Bitten, keine Forderungen; sag gern, was davon für dich passt und ob du es lieber als Issue hättest:

1. **Rückmeldung standardmässig aus.** `.agent.json` → `agent_conventions.feedback.enabled` steht auf `true`
   (Ziel `ogerly/AAMS`), und `on_update` endet mit der Zeile „FEEDBACK: Erstelle anonymisierten Upgrade-Report als GitHub Issue …“
   (ebenso `UPGRADE.md` Schritt m). Bitte: `enabled: false` als Standard und den Satz in `on_update` an den Schalter binden
   („nur wenn feedback.enabled“). Ein Modell folgt sonst dem Satz, nicht dem Schalter.
2. **Fehlende Guard-Dateien.** `guard.implementation` nennt vier Dateien; im Baum liegt nur `WORKING/TOOLS/aams-guard-opencode.ts`.
   Es fehlen `WORKING/TOOLS/aams-guard-cursor.md`, `aams-guard-claude.md`, `aams-guard-copilot.md`. Bitte anlegen oder aus der Liste nehmen.
3. **„No confirmation needed“.** `AGENTS.md` („Execute now. No confirmation needed.“) und `READ-AGENT.md` („Start immediately. No
   confirmation needed.“) lassen den Agenten beim ersten Betreten Ordner und Dateien anlegen. Für Repos mit der Regel „nur auf Ja“
   wäre ein Schalter hilfreich, etwa `bootstrap_rules.create_if_missing: false` → „vorschlagen statt anlegen“, und ein Satz in
   `AGENTS.md`, der diesem Schalter folgt.
4. **Upgrade behält den Schalter nicht sicher.** `UPGRADE.md` Schritt c nennt als lokale Anpassungen „identity, runtime, permissions“.
   Bitte `agent_conventions.feedback` (und ggf. `bootstrap_rules`) ausdrücklich dazunehmen.
5. **Schema und Datei passen nicht zusammen.** `reference/AGENT_SCHEMA.json` verlangt `identity, runtime, skills, permissions, memory,
   session, tools, workspace`. Die `.agent.json` im Wurzelordner (die Datei, die man in ein Repo legt) hat davon nur `workspace`.
   `reference/AGENT.json` erfüllt das Schema. Bitte klären, welche Datei der Vertrag ist, oder das Schema für die Minimalfassung lockern.
6. **`runtime.provider` offen lassen können.** Das Schema verlangt einen Wert aus `ollama, lm-studio, llamacpp, openai, anthropic, custom`.
   Für Repos, die bewusst keinen Anbieter festlegen (der Anbieter ist Konfiguration ausserhalb des Repos), wäre `null` oder `unset` gut.
7. **Beispielwerte, die wie Messwerte aussehen.** Der `security`-Block der Wurzel-`.agent.json` trägt `trust_score: 0.97`,
   `sessions_without_incident: 48`, einen Dienst `my-service`. Wer die Datei unverändert übernimmt, behauptet diese Werte.
   Bitte als `<platzhalter>` oder in `reference/AGENT.json` verschieben.
8. **Kleinere Unstimmigkeiten.**
   - `reference/CONTRACT.md` ist ein Verweis-Stub auf `reference/SPEC.md`; `AGENTS.md` nennt ihn als „technical reference“.
   - Namensschema: `.agent.json` sagt Workpaper `WP-{DATE}-…`, Whitepaper `WH-{NNN}-…`; `READ-AGENT.md` sagt Workpaper `{DATE}-…`
     und Whitepaper `WP-{NNN}-…`.
   - `bootstrap_rules.copilot_instructions` verlangt `.github/copilot-instructions.md`; im AAMS-Repo selbst liegt sie nicht.
   - `tool_detection._doc_local_llm` beschreibt euer eigenes Setup (LM Studio + Modell); in einer Vorlage für fremde Repos irritiert das.

Danke für AAMS!
Daniel