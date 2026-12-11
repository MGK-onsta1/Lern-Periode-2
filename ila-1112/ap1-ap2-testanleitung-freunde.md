# Testanleitung mit Freunden (AP1 + AP2) – Version 1.2.2

Diese Tests muss ich **selbst mit echten Freunden** machen. Ich kreuze ab und mache Screenshots.

## AP1: Chat über den Internet-Link (2 Freunde)
- [ ] Ich starte Version 1.2.2, gebe Namen + Passwort ein, klicke „Online gehen“
- [ ] Browser-Zugang an, Internet-Link / QR-Code an die 2 Freunde schicken
- [ ] Beide Freunde sind auf **mobilen Daten** (nicht im gleichen WLAN)
- [ ] Freund 1 schreibt „Test 1“ → kommt bei mir und Freund 2 an?
- [ ] Freund 2 schreibt „Test 2“ → kommt bei mir und Freund 1 an?
- [ ] Ich schicke eine Nachricht mit Emoji 😀 → sieht man das Emoji (kein Kästchen)?
- [ ] Ist die graue Morse-Zeile ganz sichtbar (nicht abgeschnitten)?
- [ ] Screenshot: `bilder/TTMM-ap1-freunde-chat.jpg`

## AP2: Falsches Passwort
- [ ] Freund 1 gibt absichtlich ein **falsches** Passwort ein (z. B. Gross-/Kleinbuchstabe anders)
- [ ] Kommt bei mir die **🔒-Meldung** („… hat aber ein anderes Passwort“)? Nicht „abgebrochen“?
- [ ] Das Gleiche 5-mal wiederholen: ___ von 5 Mal die 🔒-Meldung
- [ ] Danach richtiges Passwort → kann Freund 1 wieder mitchatten?
- [ ] Screenshot: `bilder/TTMM-ap2-falsches-passwort.jpg`

**Vorab-Test (Claude, 11.12.2026):** Mit `verschluesselung_demo.py` geprüft:
eine Nachricht mit falschem Passwort lässt sich nicht entschlüsseln → genau dann kommt die 🔒-Meldung.
Das ersetzt den echten Test mit Freunden **nicht**.
