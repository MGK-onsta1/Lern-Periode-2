---
name: ila
description: ILA-Sitzung (Lernperiode 2, Morse-Projekt). Nutzen, wenn der User "/ila" schreibt, gefolgt von Arbeitspaketen. Löst alle Arbeitspakete, schreibt danach das Lernjournal (Zusammenfassung + Planung nächste Sitzung mit 4 Arbeitspaketen) und lädt alles mit den Artefakten auf GitHub hoch.
---

# /ila – Arbeitspakete lösen und Lernjournal hochladen

Der User schreibt `/ila` und danach eine Liste von Arbeitspaketen (AP1, AP2, ...).
Antworte immer auf **Deutsch**, in einfacher Sprache (Schüler-Niveau).

## 1. Arbeitspakete lösen
- Löse **alle** genannten Arbeitspakete, eines nach dem anderen.
- Nutze **bevorzugt Computer-Use** (Skill `anthropic-skills:computer-use` bzw. `/use-computer`),
  z. B. um das Programm zu starten, im Browser/Handy-Ansicht zu testen und Screenshots zu machen.
  Wenn das nicht geht, mit den normalen Werkzeugen (Code ändern, bauen, testen) arbeiten.
- Für jedes Arbeitspaket mindestens ein **Artefakt** erstellen (Screenshot, Code-Änderung, Erklärung).
  Screenshots in `bilder/` speichern, Namensschema: `TTMM-apN-kurzbeschreibung.jpg`
  (z. B. `0412-ap1-passwort-meldung.jpg`).
- Wenn ein Arbeitspaket nicht lösbar ist: ehrlich aufschreiben, warum.

## 2. Lernjournal in README.md ergänzen
Am Ende von `README.md` einen neuen Eintrag im gleichen Stil wie die bisherigen anhängen:

```
# TT.MM.JJJJ | Projekt: Morse-Übersetzer

## Heute
- [x] **AP1 ...:** was gemacht wurde (+ Bild: ![](bilder/...))
- [x] **AP2 ...:** ...
**Status:** fertig / nicht fertig

## Zusammenfassung
Kurze Zusammenfassung der heutigen Sitzung (3–5 Sätze, einfach).

## Ausblick
Ein Satz, was als Nächstes kommt.

## Nächstes Mal (4 Arbeitspakete)
- [ ] **...:** ...
- [ ] **...:** ...
- [ ] **...:** ...
- [ ] **...:** ...
```
- Immer **genau 4** Arbeitspakete für die nächste Sitzung planen (konkret, überprüfbar).
- Datum = heutiges Datum.

## 3. Auf GitHub hochladen
- Alle Änderungen (Code, `README.md`, Bilder/Artefakte) committen.
  Commit-Message z. B.: `Lernjournal TT.MM.JJJJ: <kurz was gemacht wurde> (mit Hilfe von Claude)`
- Auf den aktuellen Arbeits-Branch pushen (`git push -u origin <branch>`).
- Zum Schluss dem User kurz melden: welche APs gelöst wurden, die 4 neuen APs und was hochgeladen wurde.
