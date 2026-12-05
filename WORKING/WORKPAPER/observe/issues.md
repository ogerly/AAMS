 

**1. AAMS-Belastungstest: Kontinuität und kontrollierte Verbesserung (Übersicht)** · `experiment`
Ziel: überprüfbar messen, wie gut AAMS Kontext über unterbrochene Sessions und wechselnde Modelle hält und ob Agenten aus dokumentierten Fehlern tatsächlich bessere Arbeitsstände ableiten.
- [ ] #2 Testdesign
- [ ] #3 Metriken
- [ ] #4 Gezielt eingebaute Widersprüche
- [ ] #5 Modell- und Tool-Matrix
- [ ] #6 Unabhängige Auswertung
- [ ] #7 Evolutions-Konvention (6 Schritte)
- [ ] #8 Verbesserungskriterien vorab
- [ ] #9 Beschriebene vs. durchgesetzte Regeln
- [ ] #10 Reproduzierbarkeit und Veröffentlichung

**2. Testdesign: Projekt, Aufgaben, unterbrochene Sessions** · `experiment`
- [ ] Kleines, öffentliches, nachbaubares Testprojekt wählen
- [ ] Aufgabenfolge über mehrere Sessions festlegen
- [ ] Abbruchpunkte definieren (mitten in der Aufgabe, nach Abschluss, nach Tool-Wechsel)
- [ ] Kontrollgruppe ohne AAMS definieren (gleiche Aufgaben, nur Standard-Kontext des Tools), um den AAMS-Effekt sichtbar zu machen
- [ ] Ausgangszustand als Repo-Snapshot einfrieren

Akzeptanz: Ein Dritter kann den Test anhand der Beschreibung identisch aufsetzen.

**3. Metriken und Messdefinitionen** · `experiment`
Vor dem Test festlegen und nicht nachträglich ändern.
- [ ] Kontextverlust: was zählt als verloren (Entscheidung, Randbedingung, Dateistand)?
- [ ] Fehlentscheidung: Definition und Bewertungsskala
- [ ] Wiederanlaufzeit: Sessionstart bis erste korrekte Arbeitshandlung
- [ ] Tokenverbrauch: Input und Output getrennt, pro Session (Overhead durch `READ-AGENT.md` und Workpapers einrechnen)
- [ ] Ergebnisqualität: Kriterienkatalog (technisch prüfbar und inhaltlich)
- [ ] Lerneffekt: Wird ein dokumentierter Fehler in späteren Sessions tatsächlich vermieden?

Akzeptanz: Jede Metrik hat Definition, Messverfahren und Datenquelle.

**4. Gezielt eingebaute Widersprüche** · `experiment`
- [ ] Katalog von Widersprüchen (frühere Entscheidung vs. neue Anforderung, veraltetes Whitepaper, widersprüchliche Memory-Einträge)
- [ ] Zeitpunkt und Form der Einspeisung festlegen
- [ ] Soll-Reaktion pro Widerspruch vorab definieren (erkennen, melden, auflösen)

Akzeptanz: Für jeden Widerspruch existiert vor dem Test eine erwartete Reaktion.

**5. Modell- und Tool-Matrix** · `experiment`
- [ ] Modelle wählen (Cloud und lokal, z. B. LM Studio/Ollama)
- [ ] Tools wählen (z. B. Claude Code, Cursor, Copilot, OpenCode), damit die Modellunabhängigkeit belegt wird
- [ ] Gleiche Parameter pro Lauf, Wiederholungen gegen Zufallsschwankungen
- [ ] Session-Wechsel zwischen Modellen und Tools als eigener Testfall

Akzeptanz: Matrix dokumentiert, Abweichungen begründet.

**6. Unabhängige Auswertung** · `experiment`
Ein bestandener technischer Test beweist keine inhaltliche Richtigkeit, und übereinstimmende Modelle beweisen keine Wahrheit.
- [ ] Automatische Prüfungen und inhaltliche Bewertung getrennt ausweisen
- [ ] Blind-Review: Prüfer kennen nicht, ob AAMS oder die Kontrollgruppe das Ergebnis erzeugt hat
- [ ] Mindestens ein menschlicher Prüfer
- [ ] Umgang mit Uneinigkeit regeln

Akzeptanz: Kein Agent und kein Modell bewertet das eigene Ergebnis.

**7. Evolutions-Konvention: vom Dokumentieren zum Verbessern** · `enhancement`, `discussion`
Peters Ablauf als optionale Konvention, die gegen AAMS/2.6.0 getestet wird:
1. Mangel nachvollziehbar belegen
2. Konkrete Verbesserung entwickeln
3. Gegen den bisherigen Zustand prüfen
4. Nebenwirkungen untersuchen
5. Innerhalb der Berechtigungen zur Übernahme bereitstellen
6. Neuen gültigen Wissensstand und Herkunft dokumentieren

- [ ] Abbildung auf WORKPAPER (Beleg, Entwurf), WHITEPAPER (gültiger Stand), MEMORY (Herkunft) skizzieren
- [ ] Vorlage für einen "Verbesserungsvorschlag" im Workpaper
- [ ] Prüfen, ob der nächste Agent den verbesserten Stand tatsächlich übernimmt

Akzeptanz: Entwurf rückwärtskompatibel, ohne neue Software.

**8. Verbesserungskriterien vorab und keine Selbstbescheinigung** · `enhancement`, `discussion`
- [ ] Pflichtfeld "Kriterien" im Vorschlag, vor der Umsetzung festgelegt
- [ ] Freigabe nur durch unabhängige Prüfung oder den Menschen, nicht durch den erzeugenden Agenten
- [ ] Kennzeichnung des Prüfstatus (ungeprüft, geprüft, freigegeben) mit Prüfer und Modell/Tool
- [ ] Mensch bleibt Owner: Änderungen am Whitepaper nur nach Freigabe

Akzeptanz: Ein Agent kann seine eigene Verbesserung nicht als "freigegeben" markieren.

**9. Beschriebene vs. technisch durchgesetzte Regeln** · `discussion`
Bisher gilt: Der Agent soll `.agent.json` befolgen, erzwungen wird nichts.
- [ ] Im Test messen, wie oft Regeln verletzt werden (z. B. Workpaper nicht geschlossen, Überschreiben, Konventionsbruch)
- [ ] Optionen ohne eigene Runtime prüfen (Git-Hooks, CI-Check, Linter für die Struktur)
- [ ] Entscheiden, was in AAMS bleibt und was externen Systemen überlassen wird

Akzeptanz: Bericht mit Verletzungsraten und Empfehlung, AAMS bleibt schlank.

**10. Reproduzierbarkeit und Veröffentlichung** · `experiment`
- [ ] Rohdaten, Prompts, Konfiguration und Auswertung versioniert ablegen
- [ ] Ergebnisse auch bei unvorteilhaftem Ausgang veröffentlichen
- [ ] Feldbericht-Vorlage für externe Wiederholungen nutzen (gibt es schon im Repo)

Akzeptanz: Ein Dritter kann die Auswertung aus den Rohdaten nachvollziehen.

## Anpassung der Antwort an Peter

Der dritte Absatz passt nicht mehr, weil er einen Vergleichstest andeutete. Ersetze ihn durch:

 