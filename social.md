# AAMS — warum meine KI-Agenten einen Arbeitsplatz bekamen (und nicht noch eine Prompt-Datei)

> **Zweck:** Kleiner Forum-Beitrag (Hacker News, Reddit, Dev-Communitys) — AAMS aus Entwickler-Sicht erklären + die Frage in den Raum stellen, wie andere es machen.
> **Autor:** ogerly (Entwickler von AAMS) · **Sprache:** Deutsch · **Länge:** ~400 Wörter · **Post-fertig**

---

## Titel-Varianten

- *Meine KI-Agenten vergessen alles — also habe ich ihnen einen Arbeitsplatz gegeben. Wie macht ihr das?*
- *Eine Datei statt Dutzend Prompt-Dateien: So behält mein Agent den Kopf frei. Und wie ihr?*

## Der Post

Hallo zusammen,

ich bin ogerly und arbeite täglich mit KI-Agenten — Copilot, Cursor, Claude Code, lokal laufende Modelle. Und ich bin immer wieder an derselben Wand gelandet:

- **Session 47 ist weg.** Tool gewechselt — weg. Entscheidung, die ich vor drei Wochen getroffen habe — weg.
- Der Agent **erfindet Entscheidungen neu**, die längst geklärt waren. Oder widerspricht still den Absprachen aus dem letzten Chat.
- Die Chat-Protokolle? Eingesperrt in der Cloud des jeweiligen Tools. Nehme ich nichts mit.

Also habe ich aufgehört, noch eine weitere Prompt-Datei zu schreiben. Stattdessen habe ich mir eine andere Frage gestellt:

> **Wem gehört eigentlich die Arbeit des Agenten?**

Meine Antwort: **Dem Projekt selbst.** So ist AAMS (Autonomous Agent Manifest Specification) entstanden:

1. **Eine Datei** — `.agent.json` — definiert den Arbeitsbereich, die Konventionen und das Bootstrap.
2. **Eine Brückendatei** — `AGENTS.md` — die wird von allen großen Tools gelesen (Copilot, Cursor, Claude, Codex, Windsurf …). Dort finden sie denselben Vertrag. Kein Tool-Lock-in.
3. **Ein Arbeitsbereich** — `WORKING/` — in dem der Agent seine Workpapers, sein Diary, sein Langzeitgedächtnis und seine Whitepapers ablegt.

Keine Software. Keine Installation. Keine Cloud. Nur Markdown und JSON in euren Repo.

Und das, was mich am meisten freut, ist die **Kette der Wahrheit**: Jede Session hinterlässt einen belegbaren Abdruck — Workpaper → Diary → Memory → Whitepaper. Wer hat was entschieden, wann, mit welchem Tool, mit welchem Modell. Einen Monat später übernimmt der nächste Agent (oder die nächste Person) genau dort, wo es steht. Kein Re-Erklären. Kein „Waren wir uns da nicht einig?"

Was AAMS **nicht** ist: kein Regelwerk, kein Framework, kein Lock-in. Ein Manifest — es beschreibt, es befiehlt nichts.

**Und jetzt die Frage an euch:**

- Haltet ihr eure `CLAUDE.md` / `AGENTS.md` / `.cursorrules` — und wie aktuell sind die noch, wenn das Projekt wächst?
- Wie haltet **Entscheidungen über Sessions und Tools hinweg** wach?
- Dokumentiert ihr die Agenten-Arbeit überhaupt — und wo landet sie?

Ich bin sehr gespannt auf euer Setup — besonders, wenn ihr es anders (oder besser) macht als ich. Teilt eure Ansätze, ich lese alles.

👉 [github.com/ogerly/AAMS](https://github.com/ogerly/AAMS) · [ogerly.github.io/AAMS](https://ogerly.github.io/AAMS/)

— ogerly

---

## Hinweise (intern, nicht mitposten)

- **Ton:** persönlich, Entwickler-zu-Entwickler, keine Marketing-Sprache.
- **AAMS = Spezifikation/Manifest — NIEMALS „Regelwerk/rules" als AAMS-Bezeichnung** (Manifest beschreibt, es befiehlt nichts — dieser Satz ist bewusst drin).
- **CTA:** GitHub @ogerly + Repo/Website. HF-Präsenz (`ogerl`) optional, falls das Forum HF kennt.
- **Kommentar-Pflege:** Auf Antworten mit „wie macht ihr das?" konkret eingehen; gute Setups ggf. mit Permission in `SHOWCASE.md` aufnehmen.
- **EN-Version:** bei Bedarf auf HN/Reddit-EN — Struktur 1:1, Übersetzung nach EN-Website-Phrasings.
