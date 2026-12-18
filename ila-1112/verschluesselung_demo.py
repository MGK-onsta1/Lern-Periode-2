"""Nachbau der Verschlüsselung aus ChatNode.cs (gleiche Schritte, nur in Python).

1. Schlüssel aus dem Passwort: PBKDF2-SHA256, Salz "MorseCode/v1", 100'000 Runden, 32 Bytes
2. Nachricht verschlüsseln: AES-GCM mit zufälliger Nonce (12 Bytes) und Prüfsumme/Tag (16 Bytes)
3. Paket = Base64( Nonce + Tag + verschlüsselter Text )
"""
import base64, hashlib, json, os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag

def schluessel(passwort):
    return hashlib.pbkdf2_hmac("sha256", passwort.encode(), b"MorseCode/v1", 100_000, 32)

def verschluesseln(passwort, paket):
    nonce = os.urandom(12)
    ct = AESGCM(schluessel(passwort)).encrypt(nonce, json.dumps(paket).encode(), None)
    cipher, tag = ct[:-16], ct[-16:]
    return base64.b64encode(nonce + tag + cipher).decode()

def entschluesseln(passwort, zeile):
    d = base64.b64decode(zeile)
    try:
        return json.loads(AESGCM(schluessel(passwort)).decrypt(d[:12], d[28:] + d[12:28], None))
    except InvalidTag:
        return None  # wie in ChatNode.cs: falscher Schlüssel -> null

paket = {"T": "msg", "N": "Anna", "M": "Hallo"}
print("Schlüssel aus 'geheim':", schluessel("geheim").hex()[:32], "...")
print("Schlüssel aus 'Geheim':", schluessel("Geheim").hex()[:32], "...  (ein Buchstabe anders -> ganz anderer Schlüssel)")
z1, z2 = verschluesseln("geheim", paket), verschluesseln("geheim", paket)
print("Gleiche Nachricht 2x verschlüsselt:")
print("  ", z1)
print("  ", z2, " (anders, wegen zufälliger Nonce)")
print("Richtiges Passwort 'geheim' ->", entschluesseln("geheim", z1))
print("Falsches Passwort  'Geheim' ->", entschluesseln("Geheim", z1), " -> Programm zeigt die 🔒-Meldung")
manipuliert = base64.b64decode(z1); manipuliert = manipuliert[:-1] + bytes([manipuliert[-1] ^ 1])
print("Ein Bit verändert (Angriff) ->", entschluesseln("geheim", base64.b64encode(manipuliert).decode()), " -> Prüfsumme (Tag) merkt es")
