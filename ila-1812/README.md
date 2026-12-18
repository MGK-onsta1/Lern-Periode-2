# Handy-Test ohne Freunde (18.12.2026)

- `test-server.py` – Nachbau von `WebBridge.cs` in Python (HTTP, WebSocket, gleiche Verschlüsselung).
  Start: `python3 test-server.py <Projektordner> <Passwort> 8099`
- `handy-test.js` – Playwright-Test: iPhone + Android treten bei, schicken Nachrichten, Freund mit falschem Passwort.
  Start: `node handy-test.js` (Server muss mit Passwort `geheim` laufen). Screenshots landen in `bilder/`.
- `fehler-notiert.md` – gefundene Fehler.

Wichtig: Das ersetzt nicht den echten Test mit Freunden über den Internet-Link und das echte Windows-Programm.
