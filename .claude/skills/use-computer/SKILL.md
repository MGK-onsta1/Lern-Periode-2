---
name: use-computer
description: Den Computer des Users steuern. Nutzen, wenn der User "/use-computer" schreibt oder in /ila Arbeitspakete am echten Computer getestet werden sollen.
---

# /use-computer – meinen Computer steuern

Antworte auf **Deutsch**, einfach erklärt.

1. **Computer verbinden**
   - `list_computer_folders` aufrufen.
   - Ist ein Ordner online (am besten der Ordner mit dem Morse-Projekt): sofort
     `request_computer_folder` mit genau diesen Werten aufrufen (nicht vorher im Chat fragen,
     der User bestätigt in der App).
   - Ist die Liste leer oder der Computer offline: dem User sagen, er soll auf seinem Computer
     die **Claude-Desktop-App** öffnen und unter *Einstellungen → Claude Code → Remote Control*
     den Projektordner freigeben. Danach nochmal versuchen, wenn er Bescheid gibt.

2. **Computer steuern**
   - Wenn verbunden: Befehle und Dateien mit `_host` = Name des Computers ausführen
     (z. B. Programm bauen/starten mit `dotnet run`).
   - Für Bildschirm, Maus und Tastatur den Skill `anthropic-skills:computer-use` laden und benutzen
     (Programm öffnen, klicken, tippen, Screenshots machen).
   - Screenshots als Artefakte im Projekt unter `bilder/` speichern.

3. **Am Ende** kurz melden, was auf dem Computer gemacht wurde.
