# Spickzettel: So wird eine Nachricht verschlüsselt (AP3)

Damit kann ich einem Freund in 2 Minuten erklären, wie mein Chat Nachrichten schützt.
Der Code steht in `ChatNode.cs` (Zeilen 131–155).

## 1. Schlüssel – aus dem Passwort wird ein Schlüssel
- Alle im Chat geben **dasselbe Passwort** ein.
- Das Programm macht aus dem Passwort einen **Schlüssel** (32 Bytes).
  Dafür rechnet es **100'000-mal** (PBKDF2 mit SHA-256). Das ist absichtlich langsam,
  damit ein Angreifer nicht schnell Millionen Passwörter ausprobieren kann.
- Ein Buchstabe anders („geheim“ / „Geheim“) → ein **ganz anderer** Schlüssel.

## 2. AES – die Nachricht wird verschlüsselt
- Mit dem Schlüssel wird die Nachricht mit **AES** verschlüsselt (wie ein Tresor).
- Jede Nachricht bekommt eine **Zufallszahl (Nonce)**. Darum sieht dieselbe Nachricht
  „Hallo“ jedes Mal anders aus. Ein Mitleser erkennt also nicht einmal Wiederholungen.

## 3. Prüfsumme – merkt, wenn etwas nicht stimmt
- Zu jeder Nachricht gibt es eine **Prüfsumme (Tag, 16 Bytes)**, wie ein Siegel.
- Hat jemand ein **falsches Passwort** oder hat jemand die Nachricht **verändert**,
  passt das Siegel nicht → die Nachricht wird weggeworfen.
- Mein Programm zeigt dann die **🔒-Meldung**: „Jemand wollte mitchatten, hat aber ein anderes Passwort.“

## Was wird verschickt?
`Base64( Nonce + Prüfsumme + verschlüsselter Text )` – für einen Mitleser nur Buchstabensalat, z. B.
`IXrOGNfM1ZpXJni2E17CghGZN/OBxwZjLWFYHztckZUlTBth3G...`

## Beweis
`python3 verschluesselung_demo.py` baut die gleichen Schritte nach. Ergebnis in `demo-ausgabe.txt`:
richtiges Passwort → Nachricht lesbar, falsches Passwort → nichts, 1 Bit verändert → nichts.

## 3 Kontrollfragen an meinen Freund
1. Warum sieht „Hallo“ zweimal verschlüsselt verschieden aus? (Nonce)
2. Was passiert bei einem falschen Passwort? (Prüfsumme passt nicht → 🔒-Meldung)
3. Warum rechnet das Programm 100'000-mal? (Passwort-Raten wird langsam)
