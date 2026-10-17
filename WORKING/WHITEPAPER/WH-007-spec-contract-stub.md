# WH-007: SPEC.md / CONTRACT.md — Referenzstruktur und Circular-Stub-Problem

**Datum:** 2026-04-30 (wiederhergestellt 2026-09-24)
**Status:** Aktiv
**Referenz:** WP-007 (closed), LTM #131, AAMS/2.0-Reorientation (2026-04-29)

---

## Hintergrund

Bei der AAMS/2.0-Reorientation (Spec→Contract, 2026-04-29) wurde `SPEC.md` zu `CONTRACT.md` umbenannt. Der vollständige Spezifikationsinhalt blieb erhalten; die Selbstbeschreibung wechselte von „Specification" zu „Agent Manifest" (Manifest-Prinzip D9: AAMS beschreibt, es schreibt kein Verhalten vor).

## Ist-Zustand (verifiziert 2026-09-24)

| Datei | Rolle | Inhalt |
|---|---|---|
| `reference/SPEC.md` | **Vollständige Spezifikation (kanonisch)** | 900+ Zeilen: Philosophy, Sections (`identity`, `runtime`, `permissions`, `memory`, `session`, `tools`, `workspace`), Compliance, Integration Patterns, LTM-Regeln. Trägt oben ein Legacy-Rename-Banner. |
| `reference/CONTRACT.md` | **Redirect-Stub (Eintrittspunkt)** | 21 Zeilen: Umbenennungs-Banner + Verweis auf `reference/SPEC.md` + AAMS-Footer. |
| `README.md` / `AGENTS.md` | Referenz | Verweisen auf `reference/CONTRACT.md` (neuer Name). |

## Bekannte Problematik: Circular-Stub-Problem (WP-007)

- `CONTRACT.md` verweist auf `SPEC.md` („Die vollständige AAMS-Spezifikation finden Sie unter `reference/SPEC.md`").
- `SPEC.md` trägt ein Banner „umbenannt von `SPEC.md` → `CONTRACT.md`" und verweist auf `CONTRACT.md`.
- Beide Banner zeigen aufeinander — für einen Leser entsteht der Eindruck, beide Dateien seien leere Stubs.

**Fakt:** `SPEC.md` enthält den vollen Inhalt. `CONTRACT.md` ist der bewusst leere Umbenennungs-Stub. Die Banner sind ein kosmetisches Relikt der 2.0-Reorientation, kein Funktionsproblem.

## Decisions

- **SPEC.md = kanonische Voll-Spezifikation** — der Inhalt lebt dort.
- **CONTRACT.md = Redirect-Stub** — Einstiegspunkt für das neue Naming („Agent Manifest"), verweist auf `SPEC.md`.
- **README/AGENTS verweisen auf CONTRACT.md** (neuer Name).
- **Banner bleiben** als Historie der Umbenennung (bekanntes kosmetisches Problem, dokumentiert in WP-007).

## Pending (offen)

- Vollständige Konsolidierung (einheitlicher Dateiname + ein Banner) — künftiges Release.
- `reference/SPEC.md` Philosophy-Block enthält noch `AGENT.json` / `_spec`-Terminologie aus der 1.x-Ära (Doku-Drift, nicht blocking).

## Cross-Referenzen

- WH-001: AAMS-Overview (Manifest-Prinzip D9)
- WH-012: Team-Authorship (verwendet `team`-Sektion in `.agent.json`)
- WP-007 (closed): Originale Dokumentation des Circular-Stub-Problems

---

> Letztes Update: 2026-09-24 — WH-007 wiederhergestellt (Datei fehlte, war in INDEX gelistet — F10/Q3 aus WP-017). Ist-Zustand + Decisions fixiert.
