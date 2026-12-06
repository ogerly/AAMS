# WP-025 — Release 2.7.0: AAMS-Härtung — Version-Bump, CHANGELOG, Tag, Release

> **BY:** — / opencode / LM Studio: Qwen 3.8 27B (lokal) / local
> **Status:** offen · **TOPIC:** GOV · **SUBTOPIC:** REL · **Datum:** 2026-12-06
> **Quelle:** User: „ich würde noch einen release draus machen … und die AAMS version hoch setzen!?" → Klarstellung: **„ich meine natürlich ein release. kein branch. … ja version 2.7.0 und sauber erklären was wir gemacht haben"** (2026-12-06)
> **Kontext:** AAMS-Härtung vollständig (WP-024: D1–D14 ✅, Issue #68 8/8 ✅, Whitepaper-Promotion ✅). Repo-Stand = Release-Stand.

---

## 1. RFL — 3-Stufen-Konsistenzcheck

- **Stage 1 (closed):** kein Konflikt — Release-Prozess etabliert (Tags v1.0.0 … v2.6.0 existieren; WH-008 dokumentiert das Tag-Muster).
- **Stage 2:** LTM #180 (WP-024 Schließung), WH-011/WH-014/WH-001 (Promotion ✅), WHITEPAPER-INDEX (Pending-Zeile „Tags ❌" = **stale** — Tags existieren).
- **Ergebnis:** Kein Konflikt. **Einzige Kollision:** Issue #56 trägt „Vorschlag AAMS **2.7**" (team.runtime) → wird auf **2.8** umnummeriert (Vorschlag bleibt unverändert).

## 2. Entscheidungen

- **D1** ✅ — **Version 2.7.0** (Minor: neue optionale Fähigkeiten + geklärte Semantik; **nichts breaking** — das neue Schema ist *permissiver*, alte Manifests validieren weiter). Kein 2.6.1 (Härtung > Patch).
- **D2** ✅ — **Release auf main + Git-Tag v2.7.0** (User: „ein release. kein branch.") + GitHub-Release via API. Tag-Muster = v1.0.0 … v2.6.0.
- **D3** ✅ — **CHANGELOG 2.7.0 erklärt sauber, was wir gemacht haben** (Härtung als Produkt-Änderungen in Added/Changed/Fixed, Referenz Issue #68 8/8) — **ohne die D14-Wording-Korrektur zu erwähnen** (User-Klausel: keine externe Ankündigung des Wording-Wechsels).
- **D4** ✅ — **Issue #56:** Titel „Vorschlag AAMS 2.7" → **„Vorschlag AAMS 2.8"** (2.7.0 ist vergeben; Body unverändert).
- **D5** ✅ — **Versions-Fläche (~17 Dateien):** `.agent.json` + `reference/AGENT.json` (`_contract` + `_version_date`) · `AGENT_SCHEMA.json` ($id/version/Description) · `AGENTS.md`-Footer · `README×3` (Status- + Footer-Zeilen; historische „Seit AAMS/2.6.0"-Sätze **bleiben**) · `SPEC.md` + `SPEC-DE.md` (Header — SPEC-DE war „Version 1.0" = Drift seit v2.0) · `CONTRACT.md` · `READ-AGENT.md` · Site×3 + Tree-Prototype + 2 Outreach-Dokus · `.aams-version` · `MIGRATION.md` · `UPGRADE.md`.
- **D6** ✅ — **WHITEPAPER-INDEX Pending-Zeile** „Versioning / CHANGELOG … Tags ❌" → ✅ (v2.7.0, 2026-12-06). WH-008 bleibt als Zeitpunkt-Snapshot (2026-04-30) ungeschrieben.

## 3. File-Protokoll

| Aktion | Datei | Status |
|---|---|---|
| CREATE | dieses Workpaper | ✅ |
| UPDATE | `CHANGELOG.md` (Sektion 2.7.0) | ⏳ |
| UPDATE | ~17 Dateien (Versions-Bump) | ⏳ |
| UPDATE | `WORKING/WHITEPAPER/INDEX.md` (Pending-Zeile Tags ✅) | ⏳ |
| UPDATE (extern) | Issue #56 Titel → 2.8 | ⏳ |
| TAG | `v2.7.0` + Push + GitHub-Release | ⏳ |
| UPDATE | `WORKING/MEMORY/ltm-index.md` (#181), `WORKING/DIARY/2026-12.md` ((22)) | ⏳ |
| UPDATE | `WORKING/WORKPAPER/INDEX.md` (WP-025 offen → Schließung) | ⏳ |

## 4. Nächste Schritte

1. Ausführen (diese Session) — Proof: Validatoren + `2.6.0`-Rest-Scan (nur historische Zeilen).
2. Release-Tag + GitHub-Release.
3. WP-025 → `observe/` (Zweck erfüllt) — 5 offen → 4.
