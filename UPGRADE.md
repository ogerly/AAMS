# AAMS Upgrade-Anleitung

## Für Consumer-Repos — AAMS upgraden

### Automatischer Upgrade-Befehl (empfohlen)

Gib diesen Prompt an deinen KI-Agenten:

```
Upgrade AAMS in diesem Repo. Führe folgende Schritte aus:

1. VERSION-CHECK: Lies `.aams-version` und vergleiche `installed_version` mit Remote `https://raw.githubusercontent.com/ogerly/AAMS/main/.agent.json` → `_contract`
2. WENN Version unterschiedlich:
   a. **Backup:** Kopiere `.agent.json` nach `.agent.json.bak`
   b. **Lade Remote:** `curl -sO https://raw.githubusercontent.com/ogerly/AAMS/main/.agent.json`
   c. **Merge:** Vergleiche `.agent.json.bak` mit neuer `.agent.json` — behalte lokale Anpassungen (z.B. identity, runtime, permissions, feedback, bootstrap_rules)
    d. Lies CHANGELOG.md von AAMS (Remote: `https://raw.githubusercontent.com/ogerly/AAMS/main/CHANGELOG.md`)
    e. Finde den Abschnitt für die neue Version
    f. Parse "Added" und "Changed" Sektionen für neue workspace.structure-Pfade
    g. MIGRATE: Erstelle alle neuen Pfade in WORKING/ z.B. `WORKING/TOOLS/skills/`, `WORKING/WORKPAPER/observe/`, `WORKING/WHITEPAPER/INDEX.md`, `WORKING/WORKPAPER/INDEX.md`, `WORKING/TEAM.md`
    h. MIGRATE: Wende neue Konventionen an (Skills-Struktur, tool_detection, INDEX-Pflege, Max-5, Team-Authorship, etc.)
    i. MIGRATE: Prüfe ob "Removed" Dateien im lokalen Repo existieren — flagge zur Review (kein Auto-Delete)
    j. Aktualisiere `.aams-version`:
       - `installed_version` = neue `_contract` aus `.agent.json`
       - `installed_date` = heute (YYYY-MM-DD)
       - `last_update` = heute
    k. Aktualisiere `_version_date` in `.agent.json` = heute (YYYY-MM-DD)
    l. Schreibe Migration-Log in `DIARY/{YYYY-MM-DD}.md`
    m. **FEEDBACK:** Kein automatisches Versenden — ein kurzer Report ist willkommen, nie erforderlich (siehe `agent_conventions.feedback`: Kanal + was ein nützlicher Report enthält). Niemals Secrets oder Projektnamen. Der natürliche erste Report: das erste Workpaper (System-Check) — lokal im Repo; der Versand ist eine menschliche Entscheidung.
    n. Lösche `.agent.json.bak` nach erfolgreichem Merge
3. WENN keine neue Version: nichts tun

Berichte was passiert ist.
```

### Manuelles Upgrade (wenn Agent nicht migrieren kann)

```bash
# 1. Remote Version prüfen
curl -s https://raw.githubusercontent.com/ogerly/AAMS/main/.agent.json | grep '"_contract"'

# 2. Lokale Version prüfen
cat .aams-version | grep 'installed_version'

# 3. Wenn unterschiedlich — Upgrade:
# Backup vor Überschreiben!
cp .agent.json .agent.json.bak
curl -sO https://raw.githubusercontent.com/ogerly/AAMS/main/.agent.json
# Diff vergleichen: diff .agent.json.bak .agent.json
# Lokale Anpassungen aus .agent.json.bak übernehmen

# 4. CHANGELOG prüfen für neue Konventionen
curl -s https://raw.githubusercontent.com/ogerly/AAMS/main/CHANGELOG.md | head -100

# 5. Neue Pfade manuell erstellen falls nötig
#    (Pfade je nach Version — Details im CHANGELOG "Added"/"Changed")
#    v2.3.0:  WORKING/TOOLS/skills/
#    v2.1.0:  WORKING/WORKPAPER/observe/
#    v2.5.0:  WORKING/WHITEPAPER/INDEX.md, WORKING/WORKPAPER/INDEX.md
#    v2.6.0:  WORKING/TEAM.md
#    v2.7.0:  — (keine neuen Strukturpfade; Semantik-Klärungen, s. CHANGELOG)
mkdir -p WORKING/TOOLS/skills
mkdir -p WORKING/WORKPAPER/observe
[ -f WORKING/TEAM.md ] || echo "# Team-Roster — Wer arbeitet hier? (Team oder Solo: gleiche Struktur, null Unterschied)" > WORKING/TEAM.md

# 6. .aams-version aktualisieren
# installed_version → neue Version aus .agent.json
# installed_date → heute
# last_update → heute
```

### Wichtige Hinweise

- **Kein `git pull`** — AAMS wird per `curl` bezogen, nicht geklont
- **Kein Auto-Delete** — "Removed" Dateien werden nur flaggt, nicht gelöscht
- **Migration wird geloggt** — Alle Änderungen in `DIARY/{YYYY-MM-DD}.md`
- **`.env` nicht überschreiben** — `.agent.json` enthält keine Secrets
- **`.agent.json.bak` nach Merge löschen** — nur so lange zum Vergleichen nötig
- **FEEDBACK: kein Auto-Versand** — der Report ist willkommen, nie erforderlich; kein Schalter, kein Imperativ (siehe `agent_conventions.feedback`)
- **`WORKING/` nicht löschen** — nur neue Pfade erstellen
- **Keine Secrets in Reports** — gilt für jeden Bericht, den ein Mensch optional versendet
- **Keine Überschreibung** — ein Update legt nur fehlende Pfade an; Projektdateien bleiben unberührt. `READ-AGENT.md` (AAMS-Kern) darf aktualisiert werden; `PROJEKT-READ.md` (Projektbereich) nie

### Troubleshooting

**Agent hat nur `.agent.json` aktualisiert, aber keine Migration durchgeführt:**
- Der alte `on_update`-Contract (vor 2.3.1) migrierte nur Versionsnummern
- Manuell nachholen: Neue Pfade aus CHANGELOG erstellen
- Siehe `CHANGELOG.md` → Abschnitt "MIGRATE"

**Versions-Detection funktioniert nicht:**
- Prüfe: `cat .aams-version` vs `grep _contract .agent.json`
- `version_detection` vergleicht `_contract` UND `_version_date`
- Bei Diskrepanz → `on_update` muss ausgeführt werden
