# AAMS Migration Guide

## v2.1 → v2.6: keine Migration nötig

**Keine Breaking Changes.** Alle Versionen von v2.1.0 bis v2.7.0 sind **additive** (CHANGELOG: „Breaking changes: Keine" in jeder Sektion):

- v2.1.0 — `observe/`-Zustand, `topic_registry`, 12 Guidelines
- v2.2.0 — Naming Schema (WH-*/WP-*), Health-Score
- v2.3.x — Skill-Baukasten, Passive Tool Detection, Update-Detection-Fixes
- v2.4.0 — Upgrade-Sicherheit (Backup + Merge), anonymisierter Upgrade-Report, UPGRADE.md
- v2.5.0 — INDEX.md-Pflege, Max-5-Regel
- v2.6.0 — Team-Authorship (optional): Roster, BY-Header, passive Detection, Handover
- v2.7.0 — AAMS-Härtung: feedback deskriptiv (Einladung, kein Versand), toolneutrale Guards, 2 Schema-Profile (minimal/full), Provider = freier String, Onboarding-/Update-Protokoll, Home-Repo-Prinzip

Alles optional bzw. beschreibend — bestehende Repos bleiben 1:1 gültig. Für den Upgrade-Pfad (wie man eine neue Version bekommt): **[UPGRADE.md](UPGRADE.md)**.

## v1.x → v2.0

## Ist das ein Breaking Change?

**Nein** — AAMS/2.0 ist backward-kompatibel.

Bestehende `./WORKING/`-Repos funktionieren weiterhin. Der curl-Befehl bleibt identisch.

## Was ändert sich automatisch?

- Neue Ordner in `workspace.structure` werden angelegt (idempotent)
- `topic_registry` in `.agent.json` — maschinenlesbare Topic-Liste für RFL-Pattern-Matching
- `agent_conventions` replaces `agent_contract` — beschreibend statt preskriptiv

## Was muss der User manuell tun?

- **Nichts.** AAMS/2.0 ist additive — kein manueller Schritt nötig.
- Optional: `.aams-version` Datei im Zielrepo anlegen für Upgrade-Transparenz.

## Was ändert sich NICHT?

- Bestehende Workpapers bleiben unberührt
- Bestehende WORKING/MEMORY/ bleibt unberührt
- curl-Befehl bleibt identisch
- Ordnerstruktur bleibt identisch
- `.agent.json` bleibt der einzige Bootstrap-Einstieg

## Backward Compatibility

- Repos mit `./WORKING/` (legacy) funktionieren weiterhin
- `_spec: AAMS-MINI/1.0` wird noch erkannt (deprecated, aber funktional)
- Alte Agenten die `_contract` nicht kennen: ignorieren das Feld (patternProperties `^_` erlaubt)
- JSON Schema: `_contract` required, `_spec` deprecated — alte Deployments mit nur `_spec` brechen nicht (patternProperties `^_` erlaubt)

## Was sich konzeptionell ändert

AAMS ist eine **Spezifikation** (Autonomous Agent Manifest Specification) — keine Software, kein Framework, kein Regelwerk.

- Beschreibt Workspace- und Dokumentationskonventionen
- Schreibt Agenten kein Verhalten vor
- Keine "MUST"-Sprache — beschreibend, nicht preskriptiv

Der curl-Befehl bleibt identisch:

```bash
curl -sO https://raw.githubusercontent.com/ogerly/AAMS/main/.agent.json
```

---

> **AAMS/2.7.0 — Autonomous Agent Manifest Specification**
> AAMS describes. It does not prescribe.
> [Learn more](https://github.com/ogerly/AAMS)
