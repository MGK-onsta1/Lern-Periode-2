# Fehler-Liste (AP4) – Handy-Test vom 18.12.2026

Test: echte Webseite `web/index.html` auf einem nachgebauten iPhone 13 und Pixel 7 (Android),
mit einem Test-Server (`test-server.py`), der die gleiche Verschlüsselung wie `WebBridge.cs` benutzt.
Noch **kein** Test mit echten Freunden.

| # | Was ist passiert? | Wie schlimm? | Status |
|---|---|---|---|
| 1 | Emoji 😀 wird im Browser beim Senden einfach weggelassen („Hallo Lea 😀“ kommt als „HALLO LEA“ an). Es gibt keine Warnung. | klein – Morse hat keine Emojis, aber man sollte es dem Benutzer sagen | offen |
| 2 | Auf dem Handy liegt oben rechts auf der Beitreten-Karte das Farb-Kästchen über dem Text „DIT · DAH“. Man sieht nur „D▯“. | klein – nur Aussehen | offen |
| 3 | Text wird immer GROSS angezeigt („HALLO LEA“). | kein Fehler – Morse kennt keine Klein-Buchstaben | – |

Hat geklappt: Beitreten mit dem Handy, Nachrichten hin und zurück, Morse-Zeile nicht abgeschnitten,
Meldung bei falschem Passwort („Falsches Passwort – frag deinen Freund nach dem richtigen.“).

## Für den Test mit Freunden ergänzen
| # | Was ist passiert? | Handy / Laptop? | Wie schlimm? |
|---|---|---|---|
| 4 | | | |
| 5 | | | |
