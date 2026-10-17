# WP-2026-09-24-MKT-PUB-public-pages-wahrheitscheck-analyse

**Status:** closed (2026-09-24, v3 — Analyse + Umsetzung + Commit-Präparation)
**Datum:** 2026-09-24
**TOPIC/SUBTOPIC:** MKT/PUB
**BY:** — / opencode / qwen/qwen3.8-27b / local
**Session-Ziel:** User-Auftrag (2026-09-24, wörtlich): „Wir hatten gestern zwei Releases hochgeschoben und haben nun Team-Fähigkeit. Wir sollten prüfen, wie die Öffentlichkeits-Seiten daraufhin angepasst werden müssen — dass sie aktuell sind und die Wahrheit abbilden. In den READMEs soll der Wahrheitsstand und die technische Umsetzung sauber dargestellt werden. UPGRADE.md, SHOWCASE.md, MIGRATION.md, CHANGELOG.md: erklären, was sie machen und für was sie da sind. Auf der Webseite kann es mit Worten präsentiert werden, die auch nicht-technische Menschen verstehen. Bitte ein Analyse-Workpaper zu dem Thema."
**Bindende Regel (User-Hinweis):** *Wir erklären nur, was auch bei GitHub liegt.* — Jede Behauptung in einer öffentlichen Datei muss in Repo/GitHub verifizierbar sein.

**Bezug:**
- WP-011 (closed, 2026-09-16) — README/Webseite-Relaunch; Follow-ups M7 (EN/ZH-Rewrite) + LICENSE sind hier relevant.
- WP-016 (offen, SPEC/TEAM) — Team-Authorship v2.6.0; Release ausgeführt (v2.4.0 → v2.5.0 → v2.6.0, 2026-09-23).
- WH-006 (README-Konsistenz) + Guideline `readme-consistency.md` — DE/EN/ZH müssen synchron sein.
- GitHub-Verifikation: Releases-API + Repo-API (2026-09-24, anonym).

---

## 1. RFL Consistency Check (3-stufig)

- **Stage 1** (`*-MKT-*` in `closed/`): **WP-011** (2026-09-16) — Decisions F-A (Slogan beides), F-B (Landing migrieren), F-C (README neu), F-D (EN/ZH: Fixes mitziehen, inhaltlicher Rewrite = Follow-up M7), D-Audit-Ausnahme (closed/ LTM/WHITEPAPER unangetastet). → **Kein Konflikt.** Diese Session setzt exakt WP-011s Mission nach dem v2.6.0-Release fort; F4/F13 hier unten sind die noch offenen M7-Follow-ups.
- **observe/**: `2026-04-02-wording-faktencheck` + `2026-04-15-social-outreach` — gleiche Richtung (Wording-Prüfung), keine Gegen-Decision.
- **Stage 2** (LTM): #141 (Relaunch), #151–153 (Team-Design + Release) — konsistent.
- **Stage 3** (letztes WP): WP-016 — Release ausgeführt; Öffentlichkeits-Sync ist die natürliche Fortsetzung. Kein Konflikt.
- **Ergebnis: kein ⚠ RFL Consistency Flag.**

---

## 2. Wahrheitsbasis (verifiziert 2026-09-24)

| Fakt | Status | Quelle |
|---|---|---|
| GitHub-Releases: **v2.4.0, v2.5.0, v2.6.0** — alle publiziert 2026-09-23 20:53 UTC | ✅ | GitHub-API `releases` |
| **v2.6.0 = Latest** („Team-Authorship (optional)") | ✅ | GitHub-API |
| Davor: v2.3.2 (2026-07-08) = bisher Latest | ✅ | GitHub-API |
| Manifest `AAMS/2.6.0` + `_version_date 2026-09-23` in `.agent.json`, `reference/AGENT.json`, `AGENT_SCHEMA.json` | ✅ | Datei-Grep |
| `team`-Sektion in allen 3 Spec-Dateien; Schema validiert (WP-016 v4) | ✅ | WP-016 §11.3 |
| Whitepapers: **10 Dateien** (WH-001..006, 008..011) + INDEX.md; **WH-007 in INDEX gelistet, Datei fehlt** | ✅ | `ls WHITEPAPER/` + READ-AGENT |
| Workpapers: 5 offen (vor dieser Session) + 6 observe + 64 closed | ✅ | WORKPAPER/INDEX.md |
| LTM: **153** Einträge (letzter #153) | ✅ | ltm-index.md |
| **LICENSE-Datei: fehlt** im Repo | ✅ | `ls LICENSE*` → rc=2 |
| Website DE (`docs/index.html`): v2.6.0, ogerly-URLs | ✅ | Grep |
| Website EN/ZH (`docs/en`, `docs/zh`): „Specification / **1.0**" | ❌ | Grep (s. F13) |
| README DE: v2.6.0 aktuell | ✅ | Datei |
| README EN/ZH: **AAMS/2.0**, Last release **v2.2.0**, `devmatrose.github.io` | ❌ | Datei (s. F4) |
| SHOWCASE-Links: druid ✅, Ocelot-Social-aams ✅, alexander-friedland ✅, MantisClaw → `ogerly/MantisClaw` (Redirect) ✅; **MantisNostr ❌, Mantis-OS ❌, pax ❌** (nicht öffentlich — gelöscht oder privat?) | ⚠ | GitHub-API `repos/...` |
| `.aams-version`: **2.4.0** (2026-07-08) vs. Manifest 2.6.0 | ❌ Drift | Datei |
| Git: `main` gepusht, letzter Commit `f8764f1`; Worktree: `D README.old.md`, `M opencode.json`, 5 ungetrackte `docs/logo*` | ⚠ | `git status` |
| `CHANGELOG.md` `[Unreleased]`: leer (in Ordnung) | ✅ | Datei |

---

## 3. Rollen der öffentlichen Dateien (was sie machen, wofür sie da sind)

> User-Frage: „UPGRADE.md, SHOWCASE.md, MIGRATION.md, CHANGELOG.md — erklären, was sie machen und für was sie da sind." Vollständige Tabelle:

| Datei | Rolle | Wofür sie da ist | Seit |
|---|---|---|---|
| **README.md** | Einstieg für Menschen (DE) + Agent-Block für KI-Tools | Gesicht des Repos auf GitHub: Was ist AAMS, 2-Schritte-Start, FAQ, Status | Relaunch 2026-09-16 |
| **README.en.md / README.zh.md** | Sprach-Spiegel (EN/ZH) | Sprachpolitik: AAMS passt sich an die Sprache des Nutzers an; alle 3 müssen synchron sein (WH-006) | alt — **nicht** im Relaunch mitgezogen |
| **UPGRADE.md** | **Upgrade-Pfad für Consumer-Repos** | Wie ein Repo, das AAMS per `curl` nutzt, auf eine neue Version kommt: automatischer Prompt (Backup + Merge + CHANGELOG-Parsing + Migration) + manuelle Fallback-Schritte + Troubleshooting. **Nicht für dieses Repo** — für alle, die `.agent.json` herunterladen. | v2.4.0 (2026-07-08) |
| **SHOWCASE.md** | **Öffentlicher Beleg für Adoption** | Social Proof + Community: welche Projekte AAMS wirklich einsetzen; PR-Prozess zum Hinzufügen (1 Zeile pro Projekt). | vorhanden + Hermes-Eintrag 2026-09-23 |
| **MIGRATION.md** | **Migrations-Guide für Breaking Changes** | Backward-Compatibility-Aussage bei Versions-Sprüngen. Aktuell: 1.x → 2.0 (Spec → Manifest). Da v2.0 ist jede Version additive → Inhalt ist historisch, aber der Footer sagt noch „AAMS/2.0". | v2.0.0 (2026-04-29) |
| **CHANGELOG.md** | **Kanonische Versions-Historie** | Single Source of Truth für „was hat sich wann geändert" (Keep-a-Changelog). **Gleichzeitig maschinenlesbare Quelle** für `on_update` (parsed Added/Changed → neue Pfade). | v1.0.0 (2026-02-18) |
| **docs/index.html (+en/+zh)** | **Webseite (GitHub Pages)** | Öffentliche, nicht-technische Präsentation: Hero, Warum, Struktur, Knowledge-Chain, FAQ — für Menschen ohne Code-Hintergrund | DE: Relaunch 2026-09-16 + 2.6.0-Sync; EN/ZH: alt |
| **AGENTS.md** | **Bridge für alle KI-Tools** | Copilot/Cursor/Claude/Codex/Windsurf/Aider lesen diese Datei → verweisen auf READ-AGENT.md → `.agent.json`. | seit 2.0.0-Ära |
| **.aams-version** | **State-File für Version-Detection** | Consumer-Repos vergleichen `installed_version` mit Remote `_contract` → Upgrade-Auslösung. In diesem Repo: eigener Stand. | v2.3.2 |
| **reference/** (CONTRACT.md, AGENT.json, AGENT_SCHEMA.json) | **Technische Referenz** | Vollständige Spezifikation + validierbares Schema. CONTRACT.md = Redirect auf SPEC.md bzw. umgekehrt (Stub-Kreuzverweis, bekannt). | laufend |

**System der 4 Kern-Dateien (User-Liste):**
`CHANGELOG.md` = **Was** sich geändert hat (Fakt) · `UPGRADE.md` = **Wie** man es bekommt (Aktion) · `MIGRATION.md` = **Ob** etwas bricht (Aussage) · `SHOWCASE.md` = **Wer** es nutzt (Beweis).

---

## 4. Befunde (F1–F15)

Schweregrade: 🔴 = falsche/tote Wahrheit auf GitHub (öffentlich sichtbar) · 🟡 = veraltet/unvollständig · 🟢 = Hygiene/Verbesserung

### 🔴 F1 — CHANGELOG.md: doppelte [2.3.0]-Sektion
- Zeilen **101–126** und **128–153** sind zu 100 % identisch (Added/Changed/Removed/Security, gleicher Inhalt).
- Öffentliche Doppelung im Changelog — wirkt wie ein Kopierfehler.
- **Fix:** Eine der beiden Sektionen löschen.

### 🔴 F2 — CHANGELOG.md [2.5.0]: widersprüchliche Versions-Zeile
- Zeile **56**: `**_contract** — AAMS/2.3.1 → AAMS/2.4.0` und Zeile **57**: `**_contract** — ... → AAMS/2.4.0` (`.aams-version` → 2.4.0) in einer Sektion, die **2.5.0** heißt.
- Ursache (WP-016 G8): Tag `v2.5.0` zeigt auf Commit `6ed5003` (2026-07-08), wo das Manifest 2.4.0 war. Die Sektion beschreibt ehrlich den Code am Tag — liest sich aber öffentlich wie ein Versionsfehler. Datum „2026-07-08" vs. Release-Publikation 2026-09-23 verstärkt die Verwirrung.
- **Fix-Optionen (Q4):** (a) Sektion umformulieren: „Retroaktiv released 2026-09-23; Tag = Stand 2026-07-08 (Code-Zeitpunkt)" + die `_contract`-Zeile als historischen Kontext kennzeichnen. (b) 2.5.0-Inhalt in die 2.6.0-Erzählung („seit v2.3.2") einbetten, Sektion straff halten.

### 🔴 F3 — LICENSE fehlt, aber wird in allen 3 READMEs behauptet
- `README.md:201`: „MIT — eine `LICENSE`-Datei im Repo-Root ist als Follow-up zu ergänzen (bislang fehlte sie…)".
- `README.en.md:237` + `README.zh.md:229`: „MIT — see [LICENSE](LICENSE)" → **toter Link auf GitHub** (Datei existiert nicht, verifiziert).
- Regel „nur was bei GitHub liegt": Lizenz-Anspruch ohne Lizenz-Datei = unbelegte Wahrheit.
- **Fix (Q1):** LICENSE-Datei (MIT) anlegen **oder** Anspruch entfernen/abschwächen. User-Entscheidung.

### 🔴 F4 — README.en.md + README.zh.md: veralteter Status + alte Site-URL
- Zeile **25** (beide): `[→ devmatrose.github.io/AAMS](https://devmatrose.github.io/AAMS/)` — alter Account (DE: `ogerly.github.io/AAMS`, `README.md:29`).
- **Status-Block** EN Zeilen **185–198** / ZH Zeilen **177–190**:
  | Behauptung | Wahrheit (2026-09-24) |
  |---|---|
  | Manifest version: **AAMS/2.0** | AAMS/**2.6.0** |
  | Whitepapers: **8** (WH-001..WH-008) | 10 Dateien (WH-007 fehlt) + INDEX |
  | Closed workpapers: **52** | 64 |
  | LTM: **136** entries | 153 |
  | Last release: **v2.2.0** (2026-04-30) | **v2.6.0** (2026-09-23) |
- EN Zeile **5** „This is both a **specification** and a live example" — altes Naming (Manifest-Prinzip D9: describes, does not prescribe).
- EN Zeile **242** / ZH Zeile **234** Footer: „**AAMS/2.0** — Agent Manifest".
- Struktur = Pre-Relaunch (Cookbook, „AAMS Is Not a Framework"), **kein FAQ, keine Sprachpolitik, keine 3 Säulen** → WP-011 Follow-up **M7 (EN/ZH-Rewrite) ist offengestanden**.

### 🔴 F13 — Website EN/ZH: „Specification / 1.0"
- `docs/en/index.html:352` (Hero-Label) + **697** (Footer): „Autonomous Agent Manifest **Specification**" / „…Specification / **1.0**".
- `docs/zh/index.html:268` + **613**: identisch.
- Während `docs/index.html` (DE) korrekt v2.6.0 zeigt. → Name **und** Version (seit 1.0!) falsch auf den Live-EN/ZH-Seiten.
- Zusätzlich: `docs/en/index.html:569` + `docs/zh/index.html:485` — Showcase-Link `github.com/DEVmatrose/MantisClaw` (Redirect funktioniert, aber veraltet → `ogerly/MantisClaw`).

### 🟡 F5 — Alter Manifest-Key `agent_contract` in allen Agent-Prompts
Das Manifest kennt seit v2.0.0 nur `agent_conventions` (`.agent.json:237`). Die öffentlichen Copy-Prompts nennen aber `agent_contract` — ein Feld, das nicht existiert:
| Datei | Stellen |
|---|---|
| `README.md` | Zeile 12, 75, 85 |
| `README.en.md` | Zeile 10, 42, 86 |
| `README.zh.md` | Zeile 10, 42, 78 |
| `AGENTS.md` | Zeile 14, 15 |
| `docs/index.html` | Zeile 10 (Meta-Tag), 192, 193 (Copy-Button) |
| `docs/en/index.html` | Zeile 664 |
| `docs/zh/index.html` | Zeile 580 |
- **Fix:** überall → `agent_conventions.on_first_entry` / `agent_conventions.on_session_start`. (Agenten interpretieren meist den Intent — aber streng ist es ein Fehlwies.)

### 🟡 F6 — Team-Fähigkeit (v2.6.0) in KEINER öffentlichen Darstellung
- HEADLINE-Feature des aktuellen Latest-Release fehlt in: README (alle 3 Sprachen), Website (alle 3 Seiten), UPGRADE.md, SHOWCASE.md.
- Nur CHANGELOG.md + Spec-Dateien kennen es. User: „In den READMEs soll der Wahrheitsstand und die technische Umsetzung sauber dargestellt werden. Auf der Webseite kann es mit Worten präsentiert werden, die auch nicht-technische Menschen verstehen."
- **Fix:** §5-Wording in README (3×) + Website-Sektion + FAQ-Eintrag; UPGRADE.md manuelle Sektion um `TEAM.md` (→ F8).

### 🟡 F7 — MIGRATION.md: eingefroren auf 1.x → v2.0
- Zeile **1**: „AAMS Migration Guide — v1.x → v2.0"; Zeile **51** Footer: „**AAMS/2.0** — Agent Manifest".
- Wahrheit: v2.1–v2.6 sind **alle additive, keine Breaking Changes** (CHANGELOG: „Keine" jeweils) — das steht aber nirgends in MIGRATION.md. Ein Leser denkt, die Migrations-Geschichte ende bei 2.0.
- **Fix:** kurze Sektion „v2.1 → v2.6: keine Migration nötig (additive; Upgrade-Pfad → UPGRADE.md)" + Footer auf 2.6.0 + Cross-Link UPGRADE.md.

### 🟡 F8 — UPGRADE.md: manueller Pfad unvollständig + Buchstabier-Bug
- Zeilen **59–61** (manuelle Schritte): nur `WORKING/TOOLS/skills` + `WORKING/WORKPAPER/observe` — **fehlend:** v2.5.0 → `WORKING/WHITEPAPER/INDEX.md` + `WORKING/WORKPAPER/INDEX.md`; v2.6.0 → `WORKING/TEAM.md`.
- Zeilen **13–34** (Auto-Prompt): nach „2d. Lies CHANGELOG" folgt Zeile 18 „**c.** Finde den Abschnitt" → doppeltes „c", danach d–l (Buchstabenfolge kaputt).
- Der Auto-Prompt ist generisch (parsed CHANGELOG) → prinzipiell OK; die konkreten Beispiel-Pfade sind aber 2.4.0-Alt.
- **Fix:** Beispiel-Pfade um INDEX/TEAM.md erweitern; Buchstaben 2a–2l korrigieren.

### 🟡 F9 — SHOWCASE.md: 3 von 8 Einträgen nicht öffentlich verifizierbar
| Eintrag (Zeile) | GitHub-Check 2026-09-24 |
|---|---|
| AAMS (11) | ✅ `ogerly/AAMS` |
| MantisClaw (12) | ⚠ `DEVmatrose/MantisClaw` → Redirect → `ogerly/MantisClaw` ✅ (Link alt, funktioniert) |
| **MantisNostr (13)** | ❌ `DEVmatrose/MantisNostr` = Not Found (gelöscht oder privat?) |
| **Mantis-OS (14)** | ❌ `DEVmatrose/Mantis-OS` = Not Found (gelöscht oder privat?) |
| **pax (15)** | ❌ `ogerly/pax` = Not Found (gelöscht oder privat?) |
| Ocelot-Social-aams (16) | ✅ |
| druid (17) | ✅ |
| alexander-friedland Blog (18) | ✅ `ogerly/alexander-friedland` |
- Zeile **11**: „Die **Spezifikation** selbst" — altes Naming (→ „Das Manifest" / „Der Standard").
- Regel „nur was bei GitHub liegt": Einträge, die nicht öffentlich sichtbar sind, halten dem nicht stand.
- **Fix (Q2):** MantisClaw-Link → `ogerly/MantisClaw`; Naming „Manifest"; MantisNostr/Mantis-OS/pax: privat → Link entfernen oder kennzeichnen; gelöscht → Eintrag entfernen. User-Entscheidung.

### 🟢 F10 — README.md (DE): Status-Block leicht verdriftet
- Zeile **173**: „Whitepapers: **11** + INDEX.md → WH-001..WH-011" — auf Disk: **10 Dateien** (WH-007 fehlt, in INDEX gelistet). „11" ist nicht disk-wahr.
- Zeile **175**: „LTM: **140** entries" — aktuell **153**.
- Zeile **174**: „Closed workpapers: **50+**" — aktuell **64** („50+" bleibt wahr, aber alt).
- Zeile **172**: v2.6.0 / 2026-09-23 ✅.
- **Fix:** Zahlen disk-wahr machen (oder mit Quellen-Hinweis „Stand 2026-09-24" versehen); WH-007-Frage → Q3.

### 🟢 F11 — `.aams-version`: Drift 2.4.0 vs. Manifest 2.6.0
- `installed_version: AAMS/2.4.0` (2026-07-08) neben `.agent.json` mit `AAMS/2.6.0` — im **eigenen** Repo, auf GitHub sichtbar.
- WP-016 v4-Protokoll hat die Datei nicht mitgenommen (2.5.0-Sektion hatte sie auf 2.4.0 gesetzt).
- **Fix:** `installed_version` → `AAMS/2.6.0`, `installed_date`/`last_update` → 2026-09-23 (oder nächstes Datum bei Umsetzung).

### 🟢 F12 — README.md: WORKING-Baum unvollständig
- Zeilen **98–107**: kein `observe/` (seit v2.1.0) und kein `TEAM.md` (neue Bootstrap-Datei in v2.6.0).
- **Fix:** Baum ergänzen (+ kurze TEAM.md-Zeile: „Wer arbeitet hier — auch solo").

### 🟢 F14 — Git-Worktree: uncommittete lokale Zustände
- ` D README.old.md` (gelöscht auf Disk, noch im Index), ` M opencode.json`, 5 ungetrackte `docs/logo*.{png,jpg}`.
- Nicht öffentlichkeits-relevant, aber „Wahrheit auf Disk ≠ Wahrheit in Git". Bei nächstem Commit entscheiden (README.old.md: bewusst entfernt → aus Index nehmen; Logos: tracken oder löschen).

### 🟢 F15 — README.en/zh: PAT-Workaround in öffentlicher Doku
- EN Zeile **47** / ZH Zeile **47**: empfiehlt `git push https://Ogerly:<PAT>@github.com/...` als Public-Doku.
- Placeholder, kein Live-Secret — aber das Muster ermutigt zu Secrets in der Shell-History. Repo-eigenes Security-Thema (Issue #26).
- **Fix (optional):** Empfehlung auf `gh auth login` / Credential-Helper umstellen.

---

## 5. Team-Fähigkeit: Wording für die nicht-technische Öffentlichkeit (Entwürfe)

> Basis: CHANGELOG 2.6.0 + WP-016 §4.1. Nur Fakten, die bei GitHub liegen (Spec + TEAM.md-Bootstrap).

**README (DE, z. B. unter „3 Säulen" oder als 4. Säule / eigener Abschnitt):**

> **👥 Team-fähig — auch ohne Team.**
> Seit AAMS/2.6.0 weiß jedes Arbeitsdokument, **wer** daran gearbeitet hat — und **womit** (welches Tool, welches Modell, lokal oder Cloud). Wird die Arbeit passiv aus der Umgebung erkannt — niemand muss sich anmelden, niemand muss etwas eingeben.
> So kann die nächste Person oder der nächste Agent dort anknüpfen, wo es steht — ohne Fragen, ohne Verluste.
> Team und Einzelkämpfer nutzen dieselbe Struktur: **null Unterschied.**

**Technischer Zeile (README „Contract Reference" oder Status-Block):**
> `BY: — / opencode / qwen/qwen3.8-27b / local` — Workpaper-Header · `WORKING/TEAM.md` — Roster (Bootstrap, `create_if_missing`) · `continued_from` + `observe/` — Handover · Guard-Check `authorship_present` (optional) · Details: CHANGELOG [2.6.0]

**Website (DE, neue Sektion „Warum AAMS" oder FAQ-Eintrag):**

> **Arbeitet ihr im Team?** AAMS merkt sich, wer was mit welchem Werkzeug getan hat — automatisch, ohne Anmeldung. Wer später übernimmt (Mensch oder KI), sieht sofort, wer vorher dran war und mit welcher Leistungsklasse. Und wenn ihr ganz allein arbeitet? Genauso — eine Struktur, null Unterschied.

**EN (README.en + docs/en):**
> **Team-ready — even solo.** Since v2.6.0, every workpaper carries *who* worked on it — and *with what* (tool, model, local or cloud). Detected passively from the environment: no sign-up, no input required. The next person or agent picks up exactly where it left off. Team or solo: one structure, zero difference.

**ZH (README.zh + docs/zh):**
> **团队就绪 — 即使是单人。** 自 v2.6.0 起，每份工作简报都记录谁处理过它 — 以及用什么（工具、模型、本地或云端）。通过环境被动识别：无需注册，无需输入。下一位接手者（人或 AI）从上次停下的地方继续。团队或单人：一套结构，零差异。

**FAQ-Eintrag (alle 3 READMEs + Website-FAQ):**
- DE: „Funktioniert AAMS im Team? — Ja. Jedes Arbeitsdokument trägt, wer damit gearbeitet hat und womit (passiv erkannt, keine Anmeldung). Die nächste Person oder der nächste Agent knüpft genau dort an. Team und Solo: gleiche Struktur, null Unterschied."
- EN: „Does AAMS work in teams? — Yes. Every document records who worked on it and with what (passively detected, no sign-up). The next person or agent picks up right where it left off. Team or solo: same structure, zero difference."
- ZH: „AAMS 适用于团队吗？— 适用。每份文档都记录了谁处理过它以及用什么（被动识别，无需注册）。下一位接手者从上次停下的地方继续。团队或单人：相同结构，零差异。"

---

## 6. Maßnahmen (M1–M12)

| # | Maßnahme | Schließt | Prio | Aufwand |
|---|---|---|---|---|
| M1 | CHANGELOG: doppelte [2.3.0]-Sektion löschen (eine behalten) | F1 | 🔴 | klein |
| M2 | CHANGELOG [2.5.0]: `_contract`-Zeile als historischen Kontext kennzeichnen + „retroaktiv released 2026-09-23" ergänzen (Variante nach Q4) | F2 | 🔴 | klein |
| M3 | **LICENSE-Entscheidung (Q1):** MIT-Datei anlegen **oder** Anspruch in 3 READMEs entfernen; EN/ZH-Totlink beheben | F3 | 🔴 | klein |
| M4 | README.en/zh: Status-Block auf Wahrheit (2.6.0/10 WH/64 closed/153 LTM/v2.6.0) + `devmatrose.github.io` → `ogerly.github.io` + Footer-Version + „specification" → Manifest-Wording | F4 | 🔴 | mittel |
| M5 | docs/en + docs/zh: Hero-Label + Footer → „AAMS Agent Manifest / v2.6.0" + MantisClaw-Link → `ogerly` | F13 | 🔴 | klein |
| M6 | `agent_contract` → `agent_conventions` in 7 Dateien (README×3, AGENTS.md, docs×3) | F5 | 🟡 | klein |
| M7 | Team-Fähigkeit: §5-Wording in README (DE/EN/ZH) + Website-DE-Sektion + FAQ-Einträge (alle 3 READMEs + 3 Websites) | F6 | 🟡 | mittel |
| M8 | MIGRATION.md: Sektion „v2.1 → v2.6: keine Migration nötig (additive)" + Cross-Link UPGRADE.md + Footer 2.6.0 | F7 | 🟡 | klein |
| M9 | UPGRADE.md: manuelle Schritte um INDEX.md (2.5.0) + TEAM.md (2.6.0); Auto-Prompt-Buchstaben 2a–2l; Beispiel-Pfade aktuell halten | F8 | 🟡 | klein |
| M10 | SHOWCASE.md: MantisClaw → `ogerly/MantisClaw`; „Spezifikation" → „Manifest"; MantisNostr/Mantis-OS/pax nach Q2 auflösen | F9 | 🟡 | klein |
| M11 | README.md DE: Status-Zahlen disk-wahr (WH: 10 + WH-007-Frage Q3; LTM 153; closed 64) + WORKING-Baum um observe/ + TEAM.md | F10, F12 | 🟢 | klein |
| M12 | Hygiene: `.aams-version` → 2.6.0 + Datum; Git-Worktree (F14) bei nächstem Commit auflösen; PAT-Hinweis (F15) optional | F11, F14, F15 | 🟢 | klein |
| M13 | (Größer, eigene Session) EN/ZH-README-Struktur-Rewrite im Relaunch-Kontext = WP-011 Follow-up M7: FAQ + 3 Säulen + Sprachpolitik + Team-FAQ | F4 (Struktur) | 🟢 | groß |

**Empfohlene Reihenfolge:** M1+M2+M5 (tote/widrige Wahrheit, klein) → M3 (nach Q1) → M4+M6 (Konsistenz) → M7+M8+M9+M10+M11 (Inhalt aktuell) → M12 (Hygiene) → M13 (eigene Session).

---

## 7. Offene Fragen (User-Entscheidungen) — ✅ ALLE BEANTWORTET (2026-09-24, Session v2)

| # | Frage | **User-Entscheidung** |
|---|---|---|
| **Q1** (F3) | LICENSE: anlegen oder Anspruch entfernen? | ✅ **MIT-Datei anlegen** → `LICENSE` erstellt, README×3 + Website-Footer + Outreach-Dokumente (CC0→MIT) |
| **Q2** (F9) | MantisNostr/Mantis-OS/pax: privat oder gelöscht? | ✅ **Alle 3 entfernen** → SHOWCASE.md + docs/en + docs/zh bereinigt; MantisClaw → `ogerly/MantisClaw` |
| **Q3** (F10) | WH-007: wiederherstellen oder INDEX korrigieren? | ✅ **WH-007 wiederherstellen** → `WH-007-spec-contract-stub.md` neu (Ist-Zustand + Decisions + Pending) |
| **Q4** (F2) | CHANGELOG [2.5.0]: Variante (a) oder (b)? | ✅ **Historisch kennzeichnen** → Hinweis-Block „retroaktiv released 2026-09-23" + `*(historischer Kontext)*`-Markierung |
| **Q5** (Scope) | M1–M12 jetzt oder eigene Session? | ✅ **Diese Session** — M1–M12 umgesetzt (+ M13-README als Übersetzung, User-Klarstellung) |
| **Q6** (WP-016) | WP-016 jetzt schließen? | ✅ **Jetzt** → WH-012 Team-Authorship erstellt + INDEX + WP-016 → closed/ |

**Zusätzliche User-Klarstellung (2026-09-24):** „Die englische und chinesische README ist eine Übersetzung der sauberen und korrekten deutschen README." → EN/ZH-README wurden als **vollständige Übersetzungen** der finalen DE-README neu geschrieben (M4 + M13-README in einem Zug).

---

## 8. file_protocol

| Aktion | Datei |
|---|---|
| read (Analyse) | `.agent.json`, `READ-AGENT.md`, `AGENTS.md`, `UPGRADE.md`, `SHOWCASE.md`, `MIGRATION.md`, `CHANGELOG.md`, `README.md`, `README.en.md`, `README.zh.md`, `docs/index.html` (Grep), `docs/en/index.html` (Grep), `docs/zh/index.html` (Grep), `reference/AGENT.json` + `reference/AGENT_SCHEMA.json` (Versions-Grep), `WORKING/WHITEPAPER/` (ls), `WORKING/WORKPAPER/INDEX.md`, `WORKING/MEMORY/ltm-index.md` (Grep), `WORKING/DIARY/2026-09.md` (tail), `.aams-version` |
| read (Kontext) | `WORKING/WORKPAPER/WP-2026-09-22-SPEC-TEAM-agent-json-team-fähigkeit-analyse.md` (WP-016), `WORKING/WORKPAPER/closed/WP-2026-09-16-MKT-DOC-readme-website-analyse.md` (WP-011), `WORKING/WORKPAPER/WP-2026-07-08-index-dateien.md` (WP-007) |
| verify (extern) | GitHub-API: `releases?per_page=8` (v2.4.0/v2.5.0/v2.6.0 publiziert, v2.6.0 Latest), Repo-Checks: `ogerly/MantisClaw` (Redirect ✅), `DEVmatrose/MantisNostr` ❌, `DEVmatrose/Mantis-OS` ❌, `ogerly/pax` ❌, `ogerly/druid` ✅, `ogerly/Ocelot-Social-aams` ✅, `ogerly/alexander-friedland` ✅ |
| create (open) | `WORKING/WORKPAPER/WP-2026-09-24-MKT-PUB-public-pages-wahrheitscheck-analyse.md` (dieses WP-017) |
| move (Max-5, D2) | `WORKING/WORKPAPER/WP-2026-07-08-index-dateien.md` (WP-007) → `WORKING/WORKPAPER/closed/` |
| update (Pflicht) | `WORKING/WORKPAPER/INDEX.md` (WP-007 → closed, WP-017 offen, WP-016-Zeile: Release ✅), `WORKING/DIARY/2026-09.md` (Eintrag), `WORKING/MEMORY/ltm-index.md` (#154) |
| **nicht angefasst** | alle öffentlichen Dateien (README×3, UPGRADE/SHOWCASE/MIGRATION/CHANGELOG, docs/*) — **Analyse-Session, Umsetzung nach Q1–Q6** |

### v2-Protokoll (Umsetzung, 2026-09-24, nach Q1–Q6 ✅)

| Aktion | Datei |
|---|---|
| edit (M1) | `CHANGELOG.md` — doppelte [2.3.0]-Sektion entfernt (eine behalten) |
| edit (M2) | `CHANGELOG.md` — [2.5.0]: Hinweis-Block „retroaktiv released 2026-09-23" + `*(historischer Kontext)*`-Markierung an `_contract`/`.aams-version`-Zeilen |
| create (M3, Q1) | `LICENSE` (MIT) |
| edit (M3) | `README.md`, `README.en.md`, `README.zh.md` (Lizenz-Abschnitt), `docs/en/index.html` + `docs/zh/index.html` (Footer CC0→MIT), `docs/outreach/aams-onepager-akademisch.md` + `docs/outreach/email-vorlage-hochschule.md` (CC0→MIT, AAMS/1.0→2.6.0, devmatrose→ogerly) |
| rewrite (M4+M13, D5) | `README.en.md` + `README.zh.md` — vollständige Übersetzung der finalen DE-README (Status 2.6.0/12 WH/68 closed/155 LTM, Team-Sektion, FAQ-Team, ogerly-URL, agent_conventions, LICENSE-Link) |
| edit (M5) | `docs/en/index.html` + `docs/zh/index.html` — nav/hero/file-badge → AAMS 2.6.0, hero-label „Autonomous Agent Manifest", MantisClaw → `ogerly/MantisClaw`, MantisNostr/Mantis-OS/pax-Cards entfernt, footer-ver → „AAMS Agent Manifest / v2.6.0" |
| edit (M6) | `README.md`, `README.en.md`, `README.zh.md`, `AGENTS.md` (+Footer AAMS/1.0→2.6.0), `docs/index.html`, `docs/en/index.html`, `docs/zh/index.html` — `agent_contract` → `agent_conventions` (historische Erwähnungen in CHANGELOG/MIGRATION korrekt belassen) |
| edit (M7) | `README.md` (Team-Sektion + FAQ + Status-Zeile), `README.en.md`/`README.zh.md` (per D5-Übersetzung), `docs/index.html` (Team-Section `#team` + FAQ-Eintrag), `docs/en/index.html` + `docs/zh/index.html` (Team-Section `#team`) |
| edit (M8) | `MIGRATION.md` — Sektion „v2.1 → v2.6: keine Migration nötig (additive)" + Cross-Link UPGRADE.md + Footer 2.6.0 |
| edit (M9) | `UPGRADE.md` — Auto-Prompt-Buchstaben 2a–2n korrigiert, Beispiel-Pfade + INDEX/TEAM.md, manuelle Schritte um INDEX/TEAM.md |
| edit (M10, Q2) | `SHOWCASE.md` — MantisNostr/Mantis-OS/pax entfernt, MantisClaw → `ogerly/MantisClaw`, „Spezifikation" → „Manifest" |
| edit (M11) | `README.md` — Status-Block (12 WH/68 closed/155 LTM/Team-Authorship) + WORKING-Baum (observe/, closed/, TEAM.md) |
| create (Q3) | `WORKING/WHITEPAPER/WH-007-spec-contract-stub.md` — wiederhergestellt (Ist-Zustand, Decisions, Pending) |
| create (Q6) | `WORKING/WHITEPAPER/WH-012-team-authorship.md` — aus WP-016 (D2/D3/D7/D8/D9-WP/D10 + Invarianz + Detection) |
| edit (Q3/Q6) | `WORKING/WHITEPAPER/INDEX.md` — WH-012-Zeile + Cross-Refs + Footer (12 Whitepapers) |
| edit (Q6) | `WORKING/WORKPAPER/WP-2026-09-22-SPEC-TEAM-...md` (WP-016) — Status closed, §11.7 ✅, §12 Session-Close + Promotion-Tabelle |
| move (Q6) | WP-016 → `WORKING/WORKPAPER/closed/` |
| edit (M12) | `.aams-version` — installed_version 2.6.0, installed_date 2026-09-23, last_update 2026-09-24 |
| edit (Pflicht) | `WORKING/WORKPAPER/INDEX.md` (WP-016 → closed, WP-017 v2, 4 offen, 68 closed), `WORKING/WORKPAPER/...` dieses WP (v2: §7/§9/§10 + Protokoll), `WORKING/DIARY/2026-09.md`, `WORKING/MEMORY/ltm-index.md` (#155), `READ-AGENT.md` (Current-Status-Zahlen) |
| **nicht angefasst** | `reference/*` (Spec-Dateien — v2.6.0-Release-Content bleibt), `docs/_archive/*` (Bewusst Historie), `WORKING/WORKPAPER/observe/*`, `WORKING/WORKPAPER/closed/*` (außer WP-016-Zielort) |

---

## 9. decisions

- **D1 (Scope, v1 → v2):** v1 = Analyse-only. v2 (nach Q1–Q6 ✅) = **Umsetzung M1–M12 + M13-README + Q6 in dieser Session** (User-Q5).
- **D2 (Max-5-Freigabe):** **WP-007** (2026-07-08, SPEC/INDEX) → `closed/`. Begründung: alle 8 `next_steps` ✅, Session-Ende-Sektion geschrieben, Decisions bereits in lebenden Dokumenten. ✅ ausgeführt.
- **D3 (Regel für alle Fixes):** „Nur was bei GitHub liegt" — jede öffentliche Behauptung muss Datei/Repo/Release-basiert verifizierbar sein; keine behaupteten Features, keine toten Links, keine Lizenzen ohne Lizenz-Datei. **Konsequenz v2:** auch CC0-Footer (EN/ZH-Website) + Outreach-CC0-Ansprüche bereinigt → MIT; 3 unverifizierbare Showcase-Repos entfernt.
- **D4 (Q1–Q6, User 2026-09-24):** Q1 = MIT anlegen · Q2 = alle 3 entfernen · Q3 = WH-007 wiederherstellen · Q4 = historisch kennzeichnen · Q5 = diese Session · Q6 = WP-016 jetzt schließen (WH-012). Alle ✅ umgesetzt (v2-Protokoll §8).
- **D5 (User-Klarstellung, bindend):** **DE-README ist die Quelle; EN/ZH-READMEs sind Übersetzungen** davon. Konsequenz: EN/ZH wurden als vollständige Übersetzung der finalen DE-README neu geschrieben (statt Punktfixes). Diese Regel gilt für alle künftigen README-Änderungen.
- **D6 (Zahlen-Basis, disk-wahr):** Whitepapers = **12** (WH-001..WH-012, WH-007 wiederhergestellt + WH-012 neu) · Closed = **68** (inkl. WP-016) · LTM = **155** (nach #155) · Offene WPs = **4** (nach WP-016-Close). Diese Zahlen tragen README×3 + INDEX×2 + READ-AGENT.md.

---

## 10. next_steps

1. ✅ **User:** Q1–Q6 beantwortet (§7 v2) + D5-Klarstellung (DE = Quelle, EN/ZH = Übersetzung).
2. ✅ **Agent:** M1–M12 umgesetzt (v2-Protokoll §8).
3. ✅ **Agent:** M13-README (EN/ZH-Struktur-Rewrite) als Übersetzung der DE-README in dieser Session umgesetzt (D5).
4. ✅ **Agent (Q6):** WP-016 close — WH-012 erstellt, INDEX aktualisiert, WP-016 → closed/ (§12 im WP-016).
5. ✅ **Agent (v3):** F14-Entscheidungen geklärt (§11): `opencode.json` → untrack (in `.gitignore`), `docs/logo1–4` + `logo_variants.jpg` → committen (Design-Assets), `README.old.md` → Löschung gestaged. Commit-Vorschlag unten, WP-017 → `closed/`.
   **⏭ User:** Commit + Push ausführen (Befehle unten).
6. ⏭ **Agent (eigene Session, D10):** Adoption im AAMS-Repo via Upgrade-Pfad (`on_update` → legt `WORKING/TEAM.md` an) + WH-011-Test.
7. ⏭ **Optional:** `docs/aams-arbeitsgrundstruktur-argumente.md` um „Team-Authorship" ergänzen (WP-016 §11.7-Rest).
8. ⏭ **Optional:** `wiki_lint.py` L8 „Team-Authorship" (BY-/Header-Konsistenz).

### Commit-Vorschlag (kein Auto-Commit — User-Entscheidung)

```
docs: Public-Page-Wahrheitscheck umsetzen (WP-017, v2–v3)

- M1/M2: CHANGELOG doppelte [2.3.0] entfernt, [2.5.0] historisch gekennzeichnet
- M3: LICENSE (MIT) + Lizenz-Verweise README×3/Website/Outreach (CC0→MIT)
- M4/M13: README.en/zh als vollständige Übersetzung der finalen DE-README (D5)
- M5: docs/en+zh → AAMS Agent Manifest v2.6.0, MantisClaw → ogerly, 3 unverifizierte Showcase-Repos entfernt
- M6: agent_contract → agent_conventions (7 Dateien)
- M7: Team-Authorship-Sektion + FAQ in README×3 + Website×3
- M8: MIGRATION.md v2.1→v2.6 additive + Footer 2.6.0
- M9: UPGRADE.md INDEX/TEAM.md-Pfade + Buchstaben-Fix 2a–2n
- M10: SHOWCASE.md bereinigt (Q2)
- M11: README DE Status-Zahlen + WORKING-Baum (observe/, closed/, TEAM.md)
- Q3: WH-007 wiederhergestellt
- Q6: WP-016 closed (WH-012 Team-Authorship erstellt + INDEX)
- M12: .aams-version → 2.6.0
- F14 (v3): opencode.json untracked (→ .gitignore, LAN-IP), docs/logo1–4 + logo_variants.jpg committet (Design-Assets), README.old.md entfernt (in Git-History)
- WP-017 finalisiert (v3) + closed/, INDEX×2 + READ-AGENT.md + DIARY + LTM #156
```

---

## 11. v3 — Commit-Präparation + Session-Close (2026-09-24)

> **Kontext:** Neue Kontext-Fenster-Session. User: „lass uns an dem workpaper weitermachen" → Choice: **Commit + Push vorbereiten** (next_steps #5).

### F14-Entscheidungen (User, 2026-09-24)

| Datei | Entscheidung | Begründung | Git-Aktion |
|---|---|---|---|
| **`opencode.json`** | **Untrack** | In `.gitignore` (User-Intent), enthält LAN-IP `172.19.224.1` + persönliche Modell-Config → gehört nicht ins öffentliche Repo. | `git rm --cached opencode.json` (Datei bleibt lokal) |
| **`README.old.md`** | **Löschen** | Pre-Relaunch-Backup (WP-011), Inhalt in Git-History (Commit `73103b5`), §10 empfahl „aus Index nehmen". | `git add README.old.md` (Löschung gestaged) |
| **`docs/logo1–4.png` + `logo_variants.jpg`** | **Committen** | 5 Logo-Drafts (400KB–1.4MB) als Design-Assets behalten. `logo_comb.png` = verwendeter Logo (bleibt). | `git add docs/logo*.png docs/logo_variants.jpg` |

### v3 file_protocol

| Aktion | Datei |
|---|---|
| untrack (F14) | `opencode.json` → `git rm --cached` (in `.gitignore`, LAN-IP) |
| stage (F14) | `README.old.md` → Löschung gestaged |
| add (F14) | `docs/logo1.png` `logo2.png` `logo3.png` `logo4.png` `logo_variants.jpg` → tracked (Design-Assets) |
| update (v3) | dieses WP-017 (Header v3, §10 #5 ✅, Commit-Vorschlag v2–v3, §11) |
| move (Close) | dieses WP-017 → `WORKING/WORKPAPER/closed/` |
| update (Pflicht) | `WORKING/WORKPAPER/INDEX.md` (WP-017 → closed, 4→3 offen, 68→69 closed), `WORKING/MEMORY/ltm-index.md` (#156), `WORKING/DIARY/2026-09.md`, `READ-AGENT.md` (Status-Zahlen), `README.md`/`README.en.md`/`README.zh.md` (Status-Zahlen 69/156/3) |
| **nicht angefasst** | `reference/*` (v2.6.0-Release-Content), `docs/_archive/*`, `observe/*`, übrige `closed/*` |

### Session-Close-Check (Decision-Promotion)

- [x] Keine **neuen** Architektur-Decisions in v3 (F14 = Hygiene/Cleanup, kein Architektur-Wechsel).
- [x] D1–D6 (v2) bereits in WH-012 / README×3 / Spec-Dateien promoted — kein offener `[PROMOTE→]`-Tag.
- [x] Keine toten `[PROMOTE→WP-xxx]`-Tags → Close erlaubt.
- [x] LTM #156 ingested (v3), INDEX×2 + READ-AGENT + DIARY + README×3 sync.
- [x] WP-017 → `closed/` (Single-Writer, kein paralleles Schreiben).

### Offene Rest-Schritte (nächste Sessions)

- ⏭ **User:** Commit + Push (Befehle unten).
- ⏭ **Agent (D10):** Adoption im AAMS-Repo via Upgrade-Pfad (`on_update` → `WORKING/TEAM.md`) + WH-011-Test.
- ⏭ **Optional:** `docs/aams-arbeitsgrundstruktur-argumente.md` um „Team-Authorship" ergänzen.
- ⏭ **Optional:** `wiki_lint.py` L8 „Team-Authorship" (BY-/Header-Konsistenz).

### Commit-Befehle (User ausführt — kein Auto-Commit)

```bash
# Alles Staging finalisieren (öffentliche Dateien + WORKING/ + neue Dateien)
git add -A

# Review vor Commit
git status
git diff --cached --stat

# Commit (Botschaft aus §10)
git commit -F <(cat <<'EOF'
docs: Public-Page-Wahrheitscheck umsetzen (WP-017, v2–v3)
...
EOF
)

# Push
git push origin main
```

> **Hinweis:** `opencode.json` ist jetzt untracked + in `.gitignore` → bleibt lokal, kommt NICHT in den Commit. `docs/logo*` + `LICENSE` + `WH-007` + `WH-012` + WP-017 (in `closed/`) werden committet.
