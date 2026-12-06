# WH-007: SPEC.md / CONTRACT.md — Referenzstruktur (Circular-Banner gelöst 2026-10-17)

**Datum:** 2026-04-30 (wiederhergestellt 2026-09-24, Circular-Banner gelöst 2026-10-17)
**Status:** Aktiv
**Referenz:** WP-007 (closed), LTM #131, AAMS/2.0-Reorientation (2026-04-29), **WP-021 (Naming-Audit 2026-10-17, N-M)**

---

## Hintergrund

Bei der AAMS/2.0-Reorientation (Spec→Contract, 2026-04-29) wurde `SPEC.md` zu `CONTRACT.md` umbenannt. Der vollständige Spezifikationsinhalt blieb erhalten; die Selbstbeschreibung wechselte von „Specification" zu „Agent Manifest" (Manifest-Prinzip D9: AAMS beschreibt, es schreibt kein Verhalten vor).

## Ist-Zustand (verifiziert 2026-09-24)

| Datei | Rolle | Inhalt |
|---|---|---|
| `reference/SPEC.md` | **Vollständige Spezifikation (kanonisch)** | 900+ Zeilen: Philosophy, Sections (`identity`, `runtime`, `permissions`, `memory`, `session`, `tools`, `workspace`), Compliance, Integration Patterns, LTM-Konventionen. Trägt oben Canonical- + Naming-Banner (2026-10-17). |
| `reference/CONTRACT.md` | **Redirect-Stub (Eintrittspunkt)** | 21 Zeilen: Umbenennungs-Banner + Verweis auf `reference/SPEC.md` + AAMS-Footer. |
| `README.md` / `AGENTS.md` | Referenz | Verweisen auf `reference/CONTRACT.md` (neuer Name). |

## Bekannte Problematik: Circular-Stub-Problem (WP-007) — **GELÖST (2026-10-17, WP-021 N-M)**

- `CONTRACT.md` verweist auf `SPEC.md` („Die vollständige AAMS-Spezifikation finden Sie unter `reference/SPEC.md`").
- `SPEC.md` trug ein Banner „umbenannt von `SPEC.md` → `CONTRACT.md`" und verwies auf `CONTRACT.md`.
- Beide Banner zeigten aufeinander — für einen Leser entstand der Eindruck, beide Dateien seien leere Stubs.
- **Auflösung 2026-10-17:** Zirkuläres Banner entfernt. `SPEC.md` = kanonisch (Canonical- + Naming-Banner), `CONTRACT.md` = sauberer Kompatibilitäts-Stub mit eindeutigem Verweis auf `SPEC.md`.

**Fakt:** `SPEC.md` enthält den vollen Inhalt. `CONTRACT.md` ist der bewusst leere Umbenennungs-Stub. Die Banner sind ein kosmetisches Relikt der 2.0-Reorientation, kein Funktionsproblem.

## Decisions

- **SPEC.md = kanonische Voll-Spezifikation** — der Inhalt lebt dort.
- **CONTRACT.md = Redirect-Stub** — Kompatibilitäts-Einstiegspunkt, verweist eindeutig auf `SPEC.md`.
- **README/AGENTS verweisen auf CONTRACT.md** (Kompatibilitäts-Pfad; kanonisch ist SPEC.md).
- **Banner gelöst (2026-10-17, WP-021)** — zirkuläres Stub-Problem behoben (siehe „Bekannte Problematik"); Naming seit 2026-10-17 bindend: „Autonomous Agent Manifest Specification".

## Pending (offen)

- Vollständige Konsolidierung (einheitlicher Dateiname) — Banner-Frage gelöst 2026-10-17; Dateinamen-Konsolidierung künftiges Release.
- `reference/SPEC.md` Philosophy-Block enthält noch `AGENT.json` / `_spec`-Terminologie aus der 1.x-Ära (Doku-Drift, nicht blocking).

## Cross-Referenzen

- WH-001: AAMS-Overview (Manifest-Prinzip D9)
- WH-012: Team-Authorship (verwendet `team`-Sektion in `.agent.json`)
- WP-007 (closed): Originale Dokumentation des Circular-Stub-Problems

---

> Letztes Update: 2026-09-24 — WH-007 wiederhergestellt (Datei fehlte, war in INDEX gelistet — F10/Q3 aus WP-017). Ist-Zustand + Decisions fixiert.
