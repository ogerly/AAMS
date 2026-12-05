---
BY: — / opencode / qwen/qwen3.8-27b / local
Datum: 2026-12-05
TOPIC: MKT
SUBTOPIC: VIS
Status: offen
Kurz: AAMS-Außendarstellung (GitHub + HuggingFace + Website) visuell & erklärend aufwerten — tree.js-Visualisierung als Herzstück.
---

# WP-022 — Außendarstellung: Visual Presence (tree.js)

> **Ziel in einem Satz:** AAMS ist ein trockenes, abstraktes Thema — die öffentliche Präsenz (README×3, Website×3, HuggingFace) soll es **schön, einprägsam und besser verständlich** machen, mit einer interaktiven **tree.js-Visualisierung der AAMS-Struktur** als visuellem Herzstück.
>
> Dieses Workpaper ist der **konsolidierende Schirm** über die Außendarstellung. Es baut auf [WP-019](./WP-2026-10-17-PHI-PUB-philosophie-aussendarstellung.md) (Philosophie/Inhalt) und [WP-020](./WP-2026-10-17-MKT-PUB-huggingface-deploy.md) (HuggingFace-Mechanik) auf und nimmt die **optische/erklärende Ebene** als eigenständiges Thema.

---

## 0. RFL — Reflection (Konsistenz-Check)

- **TOPIC `MKT`:** Vorherige MKT-Workpapers = WP-017 (Public-Page-Wahrheitscheck), WP-019 (Philosophie), WP-020 (HF-Deploy), WP-021 (Naming-Audit).
- **Bindende Vor-Entscheidungen (übernommen, nicht verhandelt):**
  - **N1–N4 (WP-021, bindend):** AAMS = *„Autonomous Agent Manifest Specification"* (immer) · immer **Spezifikation** (nie Framework/Regelwerk) · Devmatrose = veraltet (→ @ogerly) · Wahrheit gilt auch für öffentlichen Auftritt.
  - **D5 (WP-017, bindend):** **DE-README = Quelle**, EN/ZH = vollständige Übersetzungen.
  - **P1–P7 (WP-019):** Philosophie-Kern — insbesondere **P3 Projekt als Anker** und **P7 Struktur-Invarianz** prägen die Visualisierung.
  - **Wahrheit-Prinzip:** Die Visualisierung muss **exakt die echte `WORKING/`-Struktur** zeigen (keine Erfindung), inkl. `observe/`, `closed/`, `TEAM.md`.
- **Keine Konflikte** gefunden mit dem Ziel dieses WPs. ⚠ Kein Consistency-Flag nötig.

---

## 1. Ist-Zustand (Check 2026-12-05)

### 1.1 Fakten-Konsistenz (README×3 + Website×3) — **✅ sauber**

| Prüfung | Ergebnis |
|---|---|
| Versions-Drift (2.0–2.5) | **0** Stale-Referenzen, alles **2.6.0** ✅ |
| `devmatrose` / `DEVmatrose` | **0** ✅ |
| `agent_contract` (alter Key) | **0** ✅ |
| `Mesh` (B1-Bug) | **0** ✅ |
| `Regelwerk` / `Framework` | nur **Verneinung** ("Kein Regelwerk", "No framework") + Showcase-Beschreibungen anderer Projekte ✅ |
| Zahlen (12 WH / 70 closed / 162 LTM / 12 Guidelines) | **README×3 konsistent** ✅ |
| "9 whitepapers" (Website-EN/ZH) | = **Showcase-Eintrag** (Projekt *Ocelot-Social-aams*), **nicht** AAMS-eigene Zahl ✅ |

**Fazit:** Inhaltlich/wahrheitstechnisch steht die Außendarstellung gut. **Kein Fakten-Fix nötig.**

### 1.2 Visuelle/erklärende Schwächen (das eigentliche Thema)

1. **Website (docs/index.html, EN, ZH):** Hat eine Sektion *"Interaktive AAMS Ordnerstruktur"* — aber ein **flacher HTML/CSS-Ordnerbaum** (Liste + `onclick`-Karte). Funktional, aber **nicht schön, nicht animiert, kein echtes "wow"**.
2. **README×3:** rein textbasiert + 3 **statische** PNGs (`logo_comb`, `aams-erklaertafel`, `aams-function-img`). Die Struktur wird nur als `text`-Codeblock (ASCII-Tree) gezeigt — **trocken**.
3. **HuggingFace:** **existiert noch nicht** (WP-020 offen).
4. **Trockenheits-Problem:** AAMS ist abstrakt (Dateien, Ordner, Konventionen). Ein Mensch muss lesen, um zu verstehen. **Fehlt ein visuelles "Aha".**

---

## 2. Kernidee — Die AAMS-Struktur wird zum Bild

> **These: Die `WORKING/`-Struktur + der Wissensfluss sind DAS Herzstück von AAMS — sie soll man *sehen*, nicht nur lesen.**

Zwei sich ergänzende Visualisierungen:

- **(A) Struktur-Baum (tree)** — `WORKING/` als lebhafter, farbcodierter, **interaktiver Baum**:
  - `.agent.json` (Wurzel/Anker)
  - `WORKPAPER/` (amber) → `observe/` + `closed/`
  - `WHITEPAPER/` (blau)
  - `DIARY/` (lila)
  - `MEMORY/` (emerald)
  - `TOOLS/` (teal) · `LOGS/` + `GUIDELINES/` (grau)
  - `TEAM.md` (Akzent)
  - Hover/Klick → kurze Erklärung pro Knoten (wie die heutige Detail-Karte, aber eingebettet in den Baum).

- **(B) Wissensfluss (flow/graph)** — die **Knowledge Chain** als animierter Fluss:
  - `Session-Start → Workpaper → (Decision) → Whitepaper → Diary → Memory → nächste Session`
  - Plus **Lifecycle**: `offen → observe → closed` als Zustandsschleife.

**Zielbild:** Ein einziger, schöner, animierter Hero — Baum + Fluss kombiniert — der in **3 Sekunden** erklärt, was AAMS ist.

---

## 3. Umsetzungsorte (Scope)

| Ort | Was | Priorität |
|---|---|---|
| **Website DE/EN/ZH** | tree.js-Visualisierung als **Hero/Section** ersetzt/aufwertet den flachen Baum | **P0** |
| **README×3** | **animierte GIF/Loop** (oder SVG) des Baums + Flusses statt reiner ASCII-Tree | **P1** |
| **HuggingFace** | EN-README + (optional) Space mit **gleicher Visualisierung** | **P1** (nach WP-020 D1–D3) |
| **docs/assets** | `aams-tree.svg` / `aams-tree.gif` als statische Fallbacks | **P1** |

> **Prinzip:** Die **gleiche** Visualisierung in DE/EN/ZH (nur Sprache der Labels wechselt) — Struktur-Invarianz (P7) gilt auch für die Optik.

---

## 4. Offene Decisions (D-Items) — **User-Entscheidung nötig**

| # | Decision | Optionen | Empfehlung |
|---|---|---|---|
| **D1** ✅ | **Visualisierungs-Bibliothek** ("tree.js") | **A: D3.js** (CDN) · B: Apache ECharts · C: Custom SVG/CSS (0-Dep) | **A — D3.js**: schönste Kontrolle, animierbar, "wow"-Faktor; ECharts = weniger Code + Zoom/Tooltip; Custom SVG = 0-Dep am AAMS-"One-File"-Ethos. **→ BESTÄTIGT (User 2026-12-05): D3.js** |
| **D2** ✅ | **Was ist der Hero?** | A: Nur Struktur-Baum · B: Nur Wissensfluss · C: **Beide kombiniert** (Baum + animierter Fluss) | **C** — ergibt das stärkste "Aha". **→ BESTÄTIGT (User 2026-12-05): Baum + Fluss kombiniert** |
| **D3** | **README-Medium** | A: **GIF-Loop** (GitHub renderbar) · B: SVG (scharf, statisch) · C: MP4 | **A — GIF** (GitHub zeigt es nativ, leicht, animiert) + **B-SVG als Fallback** |
| **D4** | **Beziehung zu WP-019/WP-020** | A: WP-022 = **Schirm/Eltern**, WP-019/020 bleiben offen als Sub-Arbeitspakete · B: WP-022 **subsumiert** beide (die beiden → observe) | **A** (sicher, nicht destruktiv) — WP-019 (Inhalt) + WP-020 (HF-Mechanik) behalten ihren eigenen D-Item-Status |
| **D5** | **Sprache der Labels** in der Visualisierung | DE/EN/ZH pro Seite (1:1) vs. EN-Labels überall + DE/ZH-Beschreibung | **1:1 pro Seite** (DE = Quelle, D5-WP-017) |
| **D6** ✅ | **Scope dieser Session** | A: Nur Plan + Prototyp (dieses WP) · B: **Plan + fertige Visualisierung** (D3-Prototyp in `docs/`) | **B** (User will "besser als jetzt" — direkt liefern). **→ BESTÄTIGT (User 2026-12-05): Plan + fertiger Prototyp** |

> **Max-5 (2026-12-05):** Dieses WP öffnet als **6.** → **WP-012 (Hermes, ältestes, user-blocked, off-topic) → `observe/`** verschoben (sicher/reversibel). Siehe File-Protocol.

---

## 5. Maßnahmenplan (M-Items)

| # | Maßnahme | Status | Abhängig |
|---|---|---|---|
| **M1** | D1–D6 vom User finalisieren (D1/D2/D6 ✅, D3/D4/D5 empfohlen + offen) | ✅ (D1/D2/D6) | — |
| **M2** | Daten-Modell der Struktur definieren — exakt wie `WORKING/` ist (Wahrheit) | ✅ (inline im Prototyp; optional `aams-tree-data.json` auslagern) | M1 |
| **M3** | D3.js-Prototyp: Struktur-Baum (farbcodiert, Hover/Klick → Erklärung) in `docs/` | ✅ (`docs/aams-tree-prototype.html`) | M2, D1 |
| **M4** | Wissensfluss-Animation (Knowledge Chain + Loop) in den Prototyp integrieren | ✅ (im Prototyp) | M3, D2 |
| **M5** | Website DE: Visualisierung als Hero/Section einbetten (ersetzt flachen Baum) | ✅ (D3-interaktiver Baum + Knowledge-Flow, `selectFolder`-Detailkarte bleibt, jsdom-verifiziert 0 Fehler) | M4 |
| **M6** | Website EN + ZH: gleiche Visualisierung, Labels 1:1 (D5) | ✅ (animierte Knowledge Chain + **voller interaktiver Struktur-Explorer** — User-Entscheidung 2026-12-05: „ja überall mit vollem Baum"; je 12 Knoten, Klick→Detailkarte, EN/ZH-Design; statischer „Core Loop" durch Knowledge Chain ersetzt) | M5 |
| **M7** | **GIF-Loop** rendern → `docs/aams-flow.gif` (Name geändert: Inhalt = Struktur-Baum + Knowledge Chain, nicht nur Baum) | ✅ (32 Frames @1280×800/2x via Playwright + deterministischer `?t=`-Phase, ffmpeg-Palette → **960×600, 16,7fps, 2s-Loop, 132 KB** « 2-MB-Target) | M4 |
| **M8** | README×3: **GIF** in Struktur-Sektion (vor ASCII-Tree = Text-Fallback; statisches Funktionsbild bleibt) | ✅ (DE/EN/ZH 1:1, Alt-Text je Sprache) | M7 |
| **M9** | HuggingFace (Option C, User @**ogerl**): Model-Repo + Space | ✅ (2026-12-05) | M6 + WP-020 (D1–D3) |
| **M10** | Push-Session: Commits + **Issue-Closes** (#55, #53, #52, #51, #50, #49, #46, #41) + HF-Deploy | ✅ (2026-12-05) | M5–M9 |
| **M11** | **Layout-Unifikation Website×3:** User-Entscheidung „DE-Design auf EN/ZH übertragen" → identisches Layout + identische Sektionen in DE/EN/ZH (nur Text wechselt) + DE-Flow-Display-Bugfix | ✅ (2026-12-05) | User-Feedback (Layout) |
| **M12** | **Aufräum-Session (User-Feedback):** statische Bilder raus (Logo + animierte Knowledge Chain bleiben), Hero = **ein** Quick-Start-Block (curl + Prompt, User-Text), README×3 aktuell (LTM/Guidelines/HF-live-Links) + Space/Repo deploy | ✅ (2026-12-05) | User-Feedback (Bilder, Copy-Block, README-Check) |
| **M13** | **Social/Forum:** `social.md` — Forum-Beitrag (AAMS aus Entwickler-Sicht + „Kette der Wahrheit" + Community-Frage „Wie macht ihr das?") + finale Doku-Session (User: „damit haben wir es sauber") | ✅ (2026-12-05) | User-Request (Social + Doku) |

---

## 6. File-Protocol

| Aktion | Datei | Status |
|---|---|---|
| CREATE | `WORKING/WORKPAPER/WP-2026-12-05-MKT-VIS-aussendarstellung-visual-praesenz.md` (dieses WP) | ✅ |
| MOVE (Max-5) | `WORKING/WORKPAPER/WP-2026-09-22-SPEC-NOTE-hermes-namensabgrenzung-nous-vs-local.md` → `observe/` | ✅ |
| UPDATE | `WORKING/WORKPAPER/INDEX.md` (WP-022 offen, WP-012 → observe) | ✅ |
| UPDATE | `WORKING/MEMORY/ltm-index.md` (Eintrag #163) | ✅ |
| CREATE | `WORKING/DIARY/2026-12.md` (Session 2026-12-05) | ✅ |
| CREATE | `docs/aams-tree-prototype.html` — **D3.js-Prototyp** (Baum + Wissensfluss, AAMS-Look) | ✅ |
| UPDATE (B1–B7) | `README.md` + `README.en.md` + `README.zh.md` — Tagline „deine Projekte", Regel→Konvention/Vertrag, Sektion „Lückenlos nachvollziehbar", „👋 Interesse?"-CTA, „lange Pause"- + Erweiterbarkeits-Satz | ✅ |
| UPDATE (B1–B7) | `docs/index.html` + `docs/en/index.html` + `docs/zh/index.html` — Tagline (DE), Regel→Konvention, Sektion „Traceability/可追溯", Kontakt-CTA (GitHub+Issues) | ✅ |
| UPDATE (M5) | `docs/index.html` — **D3-Integration:** flacher Baum → interaktiver D3-Baum (12 Knoten, Klick → Detail-Karte via `selectFolder`), neue Knowledge-Chain-Section (animierte Partikel + Rückkehr-Bogen), `folderData` +3 Einträge (observe/closed/team), D3-CDN + CSS | ✅ |
| UPDATE (M6) | `docs/en/index.html` + `docs/zh/index.html` — statischer „Core Loop"-Block → **animierte D3 Knowledge Chain** (Labels 1:1 DE-Framing: Session→Diary→Memory→Whitepaper→Return / 会话→日记→记忆→白皮书→返回), D3-CDN + CSS | ✅ |
| UPDATE (M6+, User „ja überall") | `docs/en/index.html` + `docs/zh/index.html` — **voller Struktur-Explorer:** neue Section `#structure` (Baum-SVG + Detailkarte), `folderData` 12 Einträge (EN/ZH), `selectFolder` + Badge-Farben, D3-Baum (12 Knoten) | ✅ |
| FIX (M5–M6) | `docs/index.html` + `docs/en/index.html` + `docs/zh/index.html` — **d3.tree-Achsen-Tausch:** `px = xPad + d.y; py = yPad + d.x` (d3: x=Breite→vertikal, y=Tiefe→horizontal); zuvor vertikal kollidiert | ✅ |
| CREATE (M7) | `docs/aams-flow.gif` — animiertes AAMS-Visual (Baum + Knowledge Chain, Partikel, Return-Loop), 960×600, 16,7fps, 2s, **132 KB** | ✅ |
| UPDATE (M8) | `README.md` + `README.en.md` + `README.zh.md` — GIF in Struktur-Sektion (vor ASCII-Tree) | ✅ |
| UPDATE (M9-Vorbereitung) | `docs/index.html` — Sprachumschalter EN/中 im Nav (1:1 zu EN/ZH) | ✅ |
| CREATE (M9, extern) | HF **`ogerl/AAMS`** (Model-Repo): EN-Model-Card-README (GIF via GitHub-Raw-Link — **HF verweigert Binary-Push ohne Xet**), public | ✅ |
| CREATE (M9, extern) | HF **`spaces/ogerl/AAMS`** (Static Space): DE/EN/ZH-Sites (Bilder via GitHub-Raw-Link), Space-Card-Metadaten, live: `ogerl-aams.static.hf.space` + `huggingface.co/spaces/ogerl/AAMS` | ✅ |
| PUSH (M10) | GitHub `ogerly/AAMS`: Merge `c35dfce` (LICENSE User-UI, Konflikt→User-Version `Alexander Friedland`) + WP-022-Commits → **`49671f7`, `69875f4`**; **8 Issues geschlossen** (#55, #53, #52, #51, #50, #49, #46, #41) via API + Closing-Comments | ✅ |
| FIX (M11) | `docs/index.html` — **DE-Flow-Display-Bug:** Knowledge-Chain + Funktionsbild waren Kinder des 12er-Grids ohne `col-span` → auf Desktop 1/12 breit (SVG 39×9px, nur mobil ok); `lg:col-span-12` + fehlendes `</div>` ergänzt; dazu Flow-Sektion neu geordnet (struktur → flow → features) + Erklärtafel + 4-Karten-Schritte zusammengeführt | ✅ |
| REWRITE (M11) | `docs/index.html` (DE v2, kanonisch): +Problem-Sektion, +Stats-Bar, +Showcase (4 Projekte), +One-File (File-Card, Bridge, Tool-Chips), +Erklärtafel-Bild, +Feldbericht-CTA, +HF-Link (live), Nav 1:1 | ✅ |
| REWRITE (M11) | `docs/en/index.html` (EN v2): **gleiche Struktur + DE-Design**, 173/173 Text-Paare DE→EN (Übersetzungs-Skript `/tmp/opencode/make-en.js` mit strikter Validierung); 🐛 `doesn't` in JS-Single-Quotes = Syntax-Error gefangen | ✅ |
| REWRITE (M11) | `docs/zh/index.html` (ZH v2): **gleiche Struktur + DE-Design**, 191/191 Text-Paare DE→ZH (Skript `make-zh.js`), bewährte ZH-Formulierungen aus der alten ZH-Site wiederverwendet; Bild-Pfade `../` korrigiert, Sprachumschalter-Links korrigiert | ✅ |
| UPDATE (M11, extern) | HF **`spaces/ogerl/AAMS`**: neue Sites×3 deployed, Bilder via GitHub-Raw (200 verifiziert), live auf `ogerl-aams.static.hf.space` (DE/EN/ZH je 200 + neuer Content) | ✅ |
| FIX (M11, extern) | **🐛 HF-Static-Host:** keine Directory-Index-Auflösung — `/en/`,`/zh/` → 404 → Fallback-Redirect auf `huggingface.co/en`/`/zh` (HF-Profilseiten! = User-Bug „EN/ZH nicht sauber auf HF"). GitHub Pages (`ogerly.github.io/AAMS/`) macht's automatisch → dort ok. Fix (nur Space-Kopien): 6 Sprach-Links explizit `.../index.html`; Browser-Klick-Loop DE→EN→ZH→DE verifiziert (alle 200, 0 Profil-Hits, 0 JS-Fehler). **Regel: HF-Spaces = explizite index.html-Links.** | ✅ |
| PUSH (M11) | GitHub: Commit `861eea8` (Website×3 Unifikation) → `main`; Space-Push ok | ✅ |
| EDIT (M12) | `docs/index.html` + `docs/en/index.html` + `docs/zh/index.html` — **Hero: 2 Blocks → 1 Quick-Start-Block** („ein Block, beides"): Zeile 1 `Bitte hole folgende Datei: curl -sO .../.agent.json, dann` + Zeile 2 `Lies .agent.json und führe agent_conventions.on_first_entry aus. Starte sofort. Lege eine saubere AAMS Struktur an. Prüfe genau das Projekt und lege eine saubere AAMS Struktur an.` (User-Text, EN/ZH übersetzt) — 1 Copy-Button kopiert beides (Toast „Kopiert!/Copied!/已复制" verifiziert) | ✅ |
| DELETE (M12) | `docs/index.html` + EN + ZH — **statische Bilder raus:** `aams-function-img.png` (Struktur-Sektion) + `aams-erklaertafel.png` (Flow-Sektion) entfernt (User: „keine Bilder mehr, nicht aktuell"; D3-Baum + animierte Knowledge Chain bleiben = „cool"); div-Balance 133/133 in allen 3 ✅ | ✅ |
| DELETE (M12) | `docs/aams-erklaertafel.png` + `docs/aams-function-img.png` aus dem Repo (git rm — keine aktiven Referenzen mehr; nur `docs/_archive/` verweist noch, historisch ok) | ✅ |
| EDIT (M12) | `README.md` + `README.en.md` + `README.zh.md` — 2 statische `<img>`-Blöcke entfernt (Logo + `aams-flow.gif` bleiben); **aktualisiert:** LTM 162→**169**, Guidelines 12→**13**, HF-Zeile „folgt/coming soon" → **live-Links** `ogerl/AAMS` + Space | ✅ |
| UPDATE (M12, extern) | HF **`spaces/ogerl/AAMS`**: neue Sites×3 deployed (0 Bilder, 1 Quick-Start-Block, Sprach-Links explizit `index.html`), verifiziert: 3×200 + QuickStart-Content + 0 img-Tags + 0 Raw-Links | ✅ |
| PUSH (M12) | GitHub: Commit `24ea910` → `main` (Sites + READMEs + Bild-Deletes); Space-Push ok | ✅ |
| EDIT (M12b) | **Quick-Start-Text gestrafft (User-Feedback):** redundanter Satz „Lege eine saubere AAMS Struktur an." (1.×) raus → final: `… Starte sofort. Prüfe genau das Projekt und lege eine saubere AAMS Struktur an.` (EN/ZH analog); 2× pro Datei (Anzeige + Copy-String), Browser-verifiziert | ✅ |
| PUSH (M12b) | Space ZUERST (alte Kopie mit altem Text) → dann GitHub `10cda4e` → `main`; Space live verifiziert (korrekter Text ×2/Seite) | ✅ |
| CREATE (M13) | `social.md` (Repo-Root, wie SHOWCASE.md) — **Forum-Beitrag** (Post-fertig, DE, ~400 Wörter): AAMS aus Entwickler-Sicht (3 Punkte: `.agent.json` → `AGENTS.md`-Brücke → `WORKING/`), Kern-Konzept **„Kette der Wahrheit"** (Workpaper → Diary → Memory → Whitepaper, wer/was/wann/welches Tool+Modell), „kein Regelwerk/Framework/Lock-in — ein Manifest", **Community-Frage** (CLAUDE.md/AGENTS.md pflegen? Entscheidungen über Sessions/Tools wach halten? Agenten-Arbeit dokumentiert?), CTA GitHub+Website, Titel-Varianten + interne Hinweise (N1: keine „Regel"-Bezeichnung, Kommentar-Pflege, EN-Version bei Bedarf) | ✅ |
| TEST | `/tmp/opencode/test-aams-de.js` + `test-flow-en-zh.js` + `test-tree-en-zh.js` (jsdom + lokales d3) + **Playwright-Screenshots** (DE-Struktur-Sektion + GIF-Frames) — DE: 12 Knoten/11 Links/Klick-Flow ok; EN+ZH: 12 Knoten + Karte + Flow ok; **0 JS-Fehler**; **Achtung: jsdom prüft nur Struktur — visuelle Verifikation braucht Screenshots** (dort wäre der Achsen-Bug durchgerutscht) | ✅ |

> Offen (M7/M8): `docs/aams-tree.gif` (GIF-Loop aus dem Prototyp, D3) + ggf. `docs/aams-tree.svg` (Fallback) + `docs/aams-tree-data.json` (optional, Daten auslagern) → dann README×3.

---

## 7. Offene Fragen / Risiken

- **Q1:** D3.js via CDN — passt das zum AAMS-"Zero-Dependency"-Ethos? (Website nutzt bereits Tailwind + Font-Awesome CDN → konsistent. **Empfehlung: ja, CDN ok**.)
- **Q2:** GIF-Größe im Repo (GitHub-Push) — Target **< 1–2 MB**, sonst SVG/MP4.
- **Q3:** ✅ Gelöst (2026-12-05): Option C umgesetzt (Model-Repo + Space), User = **`ogerl`** (HF-Handle, ≠ GitHub `ogerly`), EN-Card + trilingualer Space. **Achtung HF-Policy: Binary-Push via git wird ohne Xet abgelehnt** → Bilder/GIFs in HF-Repos per GitHub-Raw-Link referenzieren.
- **Risiko:** "Besser" ist subjektiv → **D1–D6 zuerst finalisieren**, dann bauen (keine Spekulation).

---

## 8. Nächste Schritte

1. ✅ **D1/D2/D6 bestätigt** (D3.js · Baum+Fluss · Plan+Prototyp). **D3/D4/D5** (Medium, WP-Beziehung, Labels) = empfohlen, noch offen.
2. ✅ **Prototyp geliefert:** `docs/aams-tree-prototype.html` (D3.js, Baum + Wissensfluss, AAMS-Look).
3. ✅ **M5+M6 (2026-12-05):** Alle 3 Websites = **voller interaktiver D3-Baum** (12 Knoten, Klick→Karte) + **animierte Knowledge Chain** (Labels 1:1). Verifiziert: jsdom (Struktur/Klick) + Playwright-Screenshots (Visueller).
4. ✅ **M7+M8 (2026-12-05):** `docs/aams-flow.gif` (960×600, 2s-Loop, 132 KB) in README×3 (vor ASCII-Tree).
5. ✅ **M10 (2026-12-05):** Push (`49671f7` + `69875f4`, inkl. Merge der User-LICENSE) + 8 Issues geschlossen (#55, #53, #52, #51, #50, #49, #46, #41).
6. ✅ **M9 (2026-12-05):** HuggingFace `ogerl/AAMS` (Model-Repo, EN-Card) + `spaces/ogerl/AAMS` (DE/EN/ZH-Sites live: `ogerl-aams.static.hf.space`).
7. **User:** Websites (GitHub + HF) + GIF im Browser prüfen → Feedback (Optik/Inhalt). Danach optional: Feinschliff, ggf. Release-Notes für die Außendarstellungs-Änderung.
8. **Offen im Repo:** Issues #26, #47, #48 (weiter offen, siehe LTM #161) + #56 (Vorschlag AAMS 2.7 team.runtime — neu, nicht in Close-Liste).
9. ✅ **M11 (2026-12-05, User-Feedback):** User meldete (a) DE-Knowledge-Chain „wird nicht richtig angezeigt" + (b) „DE hat anderes Layout als EN/ZH" → (a) Grid-Bug gefixt, (b) **Layout-Unifikation nach User-Entscheidung „DE-Design auf EN/ZH übertragen"**: alle 3 Sites jetzt 1:1 identisch (11 Sektionen, DE-Design, nur Text je Sprache) — Commit `861eea8`, Space neu deployed. **Verifikation:** alle 3 Sites: 0 JS-Fehler, 12 Tree-Knoten, Flow 846px, Bilder laden, DE-Reste in EN/ZH entfernt (Übersetzungs-Skripte mit strikter Pair-Validierung). **Nächste:** User prüft die 3 uniformen Sites + Space → Feedback.
10. ✅ **M12 (2026-12-05, User-Feedback „HF ok jetzt; alles sauber speichern"):** (a) **Bilder raus** (außer AAMS-Logo + animierte Knowledge Chain/GIF, die der User explizit „super" findet): `aams-erklaertafel.png` + `aams-function-img.png` aus Sites×3 + README×3 + Repo entfernt. (b) **Hero = 1 Copy-Block** mit User-Text (curl + „Lies .agent.json … Lege eine saubere AAMS Struktur an. Prüfe genau das Projekt und lege eine saubere AAMS Struktur an."), EN/ZH übersetzt, 1 Button kopiert beides. (c) **README×3 gecheckt:** LTM 169, Guidelines 13, HF-Links live. **Verifikation:** 3 Sites (0 JS-Fehler, 12 Knoten, 846px, 0 Bilder, 1 Copy-Block, Toast-Test ok) + Space 3×200 mit neuem Content. **Status: M1–M12 alle ✅ — WP-022 funktional komplett; User-Finalcheck ausstehend.**
11. ✅ **M12b (2026-12-05, User-Text-Feedback):** Quick-Start-Block-Text: redundanter 1. Satz „Lege eine saubere AAMS Struktur an." entfernt (doppelte Aussage) → final `… Starte sofort. Prüfe genau das Projekt und lege eine saubere AAMS Struktur an.` (EN: `… Start immediately. Inspect the project carefully and set up a clean AAMS structure.` / ZH: `… 立即开始。仔细检查项目，并建立一套干净的 AAMS 结构。`); Space-Zuerst-Regel angewandt, Push `10cda4e`, Space live verifiziert (2×/Seite: Anzeige + Copy-String).
12. ✅ **M13 (2026-12-05, User: „damit haben wir es sauber — alles sauber dokumentieren + social.md"):** (a) `social.md` angelegt (Forum-Post, DE, Post-fertig): AAMS aus Entwickler-Sicht + **Kette der Wahrheit** + Frage an die Community (wie macht ihr das: CLAUDE.md/AGENTS.md, Kontext über Sessions/Tools, Agenten-Arbeit-Doku). (b) **WP-022 damit funktional abgeschlossen (M1–M13 ✅)** — Außendarstellung komplett: Website×3 (1:1, 0 Bilder, 1 Quick-Start-Block), README×3 (aktuell), HF-Präsenz (Repo+Space, live), 8 Issues geschlossen, Social-Draft. **Offen nur:** User-Posting des Social-Posts + Kommentare + ggf. EN-Version + Issue #56-Entscheidung (AAMS 2.7 team.runtime).

---

## 9. Positionierungs-Abgleich (User-Erklärung 2026-12-05)

> **User (2026-12-05, bindende Einordnung):** AAMS ist ein Herzensprojekt, das **vor den Agenten** entstand. Es ist **für JEDES Projekt** — muss **kein KI-Projekt** sein (Arbeit, Kunde, Familie, „für alles, in jedem Ordner"). Kern: Daten so strukturiert erfassen (Historie, Speicher), dass man **zu jeder Zeit, auch nach langer Pause**, zum Projekt zurückkehren, **den letzten Stand abfragen** und **dort weiterarbeiten** kann — **ohne Cloud**, nur Ordner + MD-Dateien. **Wichtigste Dateien: `.agent.json` + `AGENTS.md`/`READ-AGENT.md`** (dort dem Agenten strukturiert erklären, wie man arbeitet; neue wichtige Ordner dort dokumentieren). **Kunden-Arbeit:** lückenlos erklären + beweisen, welche **Entscheidungswege** gefällig wurden, was **verworfen** wurde. **Kontakt:** Wer Interesse hat, meldet sich. **UND — ganz wichtig: AAMS macht KEINE REGELN — es ist eine SPEZIFIKATION.** Das muss im gesamten Projekt klar sein, nirgends darf „Regel/Regelwerk" stehen.

### 9.1 ✅ Passt schon (keine Änderung nötig)

| User-Punkt | Wo |
|---|---|
| Keine Cloud, nur Ordner + MD-Dateien, lokal | README×3 („Lokal & Souverän", FAQ „100 % lokal") + Website (\"Zero Setup · 100% Local\") |
| `.agent.json` + `AGENTS.md` + `READ-AGENT.md` = die wichtigsten Dateien | README×3 „Welche Datei brauche ich?" (Endanwender: genau eine) |
| Funktioniert mit JEDEM Agent/Tool (Claude, Gemini, wo auch immer) | README×3 „Funktioniert mit jedem Agent" + Website-Bridge-Sektion |
| Team-fähig, Handover, weiterarbeiten | README×3 „Team-fähig" + Website „Team Authorship" |
| „Kein Regelwerk. Ein Manifest." (Verneinung) | Erklärtafel-Hero + MIGRATION.md („AAMS ist eine Spezifikation … kein Regelwerk") ✅ |
| Lückenloses Gedächtnis (allgemein) | Website „Warum AAMS" (Lückenloses Gedächtnis) |

### 9.2 ❌ Befunde — widersprechen der Positionierung

| # | Schw. | Befund | Wo | Vorschlag |
|---|---|---|---|---|
| **B1** | 🔴 | **„(a set of rules)" / „（规则体系）"** — AAMS wird explizit als *Regel-Sammlung* beschrieben — **direkt gegen N3 + User-2026-12-05** | `README.en.md:45` · `README.zh.md:45` | Satz: „It is an uncomplicated, well-thought-out **specification** …" (Klammer „(a set of rules)"/„（规则体系）" **entfernen**) |
| **B2** | 🔴 | Systematisches „Regeln/rules/规则"-Wording in README×3 (6 Stellen je Sprache): „liest die **Regeln**", „Bootstrap-**Regeln**", „Struktur, **Regeln**, Bootstrap", „Architekturregeln", „Session-**Regeln**" + Website DE (`.agent.json` definiert „**Sicherheitsregeln**") | `README.md:11,59,117,145,186` · `README.en.md:11,59,117,145,186` · `README.zh.md:11,59,117,145,186` · `docs/index.html:638,702` | **Regel → Konvention** (passt zu D9: AAMS *beschreibt*, schreibt nichts vor): „liest den **Vertrag**", „Bootstrap-**Abläufe**", „Struktur, **Konventionen**, Bootstrap", „Architektur-**entscheidungen**", „Session-**Konventionen**" |
| **B3** | 🔴 | **Tagline = „für deine KI-Projekte"** — aber AAMS ist für **JEDES** Projekt (User: „muss kein KI-Projekt sein … für meine Kinder, für alles") | `README.md:24,227` · `README.en.md:24,227` · `README.zh.md:24,227` · `docs/index.html:7,154` | Option A: „Die unsichtbare Ordnung für **deine Projekte**." · Option B: „… für deine Projekte — **egal ob mit KI oder ohne**." (+ ein Satz: „Muss kein KI-Projekt sein: Jeder Ordner kann die AAMS-Struktur tragen — Arbeit, Kunde, Familie.") |
| **B4** | 🟡 | **Kunden-Arbeit-Winkel fehlt komplett**: „lückenlos erklären + beweisen, Entscheidungswege, was verworfen wurde" | (nirgendwo) | Neue Sektion README×3 + Website: **„Lückenlos nachvollziehbar"** — jede Entscheidung/Verwerfung/Session dokumentiert (wer+womit), bei Auftragsarbeit den kompletten Entscheidungsweg belegen, beim Handover/nach Pausen den letzten Stand abfragen |
| **B5** | 🟡 | **Kontakt-CTA fehlt** („wer Interesse hat, meldet sich") | (nirgendwo) | Neue Sektion: „**👋 Interesse?** Melde dich über [GitHub @ogerly](https://github.com/ogerly) / [Issue öffnen](https://github.com/ogerly/AAMS/issues)" → **D10: Kontakt-Kanal** (GitHub? E-Mail?) |
| **B6** | 🟢 | „Nach langer Pause zurückkehren" nur implizit (KI-vergisst-Problem), nicht als eigenes Versprechen | README×3 „Was ist AAMS?" | 1 Satz: „Komme nach Wochen oder Monaten zurück — dein Agent weiß, was entschieden, was verworfen wurde und wo du stehst. Kein Re-Klären, kein Neu-Starten." |
| **B7** | 🟢 | Erweiterbarkeit („neuen wichtigen Ordner → in `.agent.json`/`READ-AGENT.md` dokumentieren") nur in SPEC, nicht in README | SPEC (workspace.structure) | Optionaler Satz in „Welche Datei brauche ich?" |

> **Kontext-Trennung (keine Befunde):** „Max-5-Regel", „Session-Regeln" in `READ-AGENT.md`, „Auflösungsregel" in SPEC-DE, „Architektur-Regeln" (GUIDELINES-Inhalt) = **projektinterne** Regeln/Konzepte, die AAMS *beschreibt* — das ist ok und kein Widerspruch (AAMS selbst bleibt Spezifikation).

### 9.3 Decisions D7–D11 — **ALLE UMGESETZT (2026-12-05)** ✅

| # | Decision | Status | Ergebnis |
|---|---|---|---|
| **D7** | B1+B2: „(a set of rules)"/„（规则体系）" entfernen + „Regel→Konvention/Vertrag/Abläufe/Entscheidungen" | ✅ **UMGESETZT** | README×3 (je 6 Stellen) + Website×3 (DE 5, EN 3, ZH 3) — Rest-Treffer nur Tool-Dateinamen (`.cursorrules` o. ä.) + Verneinungen |
| **D8** | B3: Tagline „KI-Projekte" → „Projekte" | ✅ **UMGESETZT** | User-Choice = **kurz („deine Projekte" / "your projects" / "你项目")** in README×3 (Z.24+227) + Website-DE (hero + meta) |
| **D9** | B4: Neue Sektion „Lückenlos nachvollziehbar" (Kunden-Arbeit) | ✅ **UMGESETZT** | README×3 (neue Sektion) + Website×3 (neue Sektion „Traceability") |
| **D10** | B5: Kontakt-CTA — welcher Kanal? | ✅ **UMGESETZT** | User-Choice = **GitHub @ogerly + Issues** (HF später): README×3 („👋 Interesse?") + Website×3 (CTA-Button + Sektion DE) |
| **D11** | B6+B7: „Lange Pause"-Satz + Erweiterbarkeit-Satz | ✅ **UMGESETZT** | README×3: „Komme nach Wochen/Monaten zurück …" + „Passend machen: neuen Ordner → in `.agent.json`/`READ-AGENT.md`" |

> **Verifikation (2026-12-05):** `grep` über README×3 + Website×3 → **0 problematische „Regel/rules/规则"**-Stellen, **0 „KI-Projekte/AI projects"-Taglines**. Verbleibende Treffer = Tool-Dateinamen + Verneinungen (ok).

---

## 10. Referenzen

- [WP-019](./WP-2026-10-17-PHI-PUB-philosophie-aussendarstellung.md) — Philosophie P1–P7 + Außendarstellung
- [WP-020](./WP-2026-10-17-MKT-PUB-huggingface-deploy.md) — HuggingFace-Deploy (D1–D3 offen)
- [WP-021](./WP-2026-10-17-MKT-PUB-naming-positionierung-audit.md) — Naming N1–N4 (bindend)
- [WP-017](./closed/WP-2026-09-24-MKT-PUB-public-pages-wahrheitscheck-analyse.md) — D5 (DE = Quelle)
- WH-006 README-Konsistenz · WH-005 Workpaper-Lifecycle · WH-012 Team-Authorship
- `docs/index.html` (akt. flacher Baum, Zeile ~290–420) · `README.md` (Struktur-Codeblock Zeile 108–128)
