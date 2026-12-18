"""Test-Server: Nachbau von WebBridge.cs (HTTP + WebSocket + gleiche Verschlüsselung).
Ersetzt das Windows-Programm, damit die echte Webseite (web/index.html) getestet werden kann."""
import asyncio, base64, hashlib, hmac, json, os, re, struct, sys
REPO, PW, PORT = sys.argv[1], sys.argv[2], int(sys.argv[3])
key = hashlib.pbkdf2_hmac("sha256", PW.encode(), b"MorseCode/web1", 20000, 64)
ENC, MAC = key[:32], key[32:]
table = open(f"{REPO}/MorseTable.cs", encoding="utf-8").read().split("Umgekehrte")[0]
codes = {m[0] if m[0] != "\\'" else "'": m[1] for m in re.findall(r"\['(\\'|.)'\] = \"([.-]+)\"", table)}
page = open(f"{REPO}/web/index.html", encoding="utf-8").read().replace("__MORSE_CODES__", json.dumps(codes, ensure_ascii=False))
page = page.replace("__THEME__", json.dumps({"name": "Blau", "accent": "#3b82f6", "dark": True})).encode()
font = open(f"{REPO}/fonts/PressStart2P-Regular.ttf", "rb").read()
def xor(nonce, data):
    out = bytearray()
    for c in range(0, len(data), 32):
        ks = hmac.digest(ENC, nonce + struct.pack(">i", c // 32), "sha256")
        out += bytes(a ^ b for a, b in zip(data[c:c+32], ks))
    return bytes(out)
def enc(p):
    n = os.urandom(16); c = xor(n, json.dumps(p).encode())
    return base64.b64encode(n + c + hmac.digest(MAC, n + c, "sha256")).decode()
def dec(t):
    try:
        d = base64.b64decode(t)
        if len(d) < 48 or not hmac.compare_digest(d[-32:], hmac.digest(MAC, d[:-32], "sha256")): return None
        return json.loads(xor(d[:16], d[16:-32]))
    except Exception: return None
clients = {}  # writer -> name
async def send(w, text):
    b = text.encode(); h = bytes([0x81]) + (bytes([len(b)]) if len(b) < 126 else bytes([126]) + struct.pack(">H", len(b)))
    w.write(h + b); await w.drain()
async def recv(r):
    h = await r.readexactly(2); op, ln = h[0] & 15, h[1] & 127
    if ln == 126: ln = struct.unpack(">H", await r.readexactly(2))[0]
    elif ln == 127: ln = struct.unpack(">Q", await r.readexactly(8))[0]
    m = await r.readexactly(4); p = bytes(b ^ m[i % 4] for i, b in enumerate(await r.readexactly(ln)))
    return None if op == 8 else p.decode()
async def handle(r, w):
    req = (await r.readuntil(b"\r\n\r\n")).decode()
    path = req.split(" ")[1].split("?")[0]
    hk = re.search(r"(?i)sec-websocket-key: *(\S+)", req)
    if path == "/ws" and hk:
        acc = base64.b64encode(hashlib.sha1((hk[1] + "258EAFA5-E914-47DA-95CA-C5AB0DC85B11").encode()).digest()).decode()
        w.write(f"HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Accept: {acc}\r\n\r\n".encode())
        try:
            while (t := await recv(r)) is not None:
                p = dec(t)
                if p is None:
                    if w not in clients:
                        await send(w, "!Falsches Passwort – frag deinen Freund nach dem richtigen.")
                        print("abgelehnt: falsches Passwort", flush=True); break
                    continue
                if p["T"] == "hello" and w not in clients:
                    others = ", ".join(["Laptop (Programm)"] + list(clients.values()))
                    clients[w] = p["N"].strip()[:30] or "Gast"; print("hallo von", clients[w], flush=True)
                    await send(w, enc({"T": "welcome", "N": "", "M": others}))
                elif p["T"] == "msg" and w in clients:
                    print(clients[w], "schreibt", p["M"], flush=True)
                    for o in list(clients):
                        if o is not w: await send(o, enc({"T": "msg", "N": clients[w], "M": p["M"]}))
        except Exception: pass
        clients.pop(w, None); w.close(); return
    body, ct = (page, "text/html; charset=utf-8") if path in ("/", "/index.html") else (font, "font/ttf") if path == "/pixel.ttf" else (b"", "")
    w.write(f"HTTP/1.1 {'200 OK' if ct else '404 Not Found'}\r\nContent-Type: {ct}\r\nContent-Length: {len(body)}\r\nConnection: close\r\n\r\n".encode() + body)
    await w.drain(); w.close()
async def main():
    async with await asyncio.start_server(handle, "127.0.0.1", PORT): await asyncio.Future()
asyncio.run(main())
