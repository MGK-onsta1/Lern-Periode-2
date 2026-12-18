const { chromium, devices } = require('playwright');
const B = require('path').join(__dirname, '../bilder/'), U = 'http://127.0.0.1:8099/';
(async () => {
  const browser = await chromium.launch();
  const phone = d => browser.newContext({ ...devices[d] });
  const join = async (p, name, pw) => { await p.goto(U); await p.fill('#name', name); await p.fill('#pw', pw); await p.click('#joinBtn'); };
  const results = [];
  // Handy 1 (iPhone) und Handy 2 (Android) mit richtigem Passwort
  const a = await (await phone('iPhone 13')).newPage(); await join(a, 'Ben', 'geheim');
  await a.waitForSelector('#app:not(.hidden)', { timeout: 15000 });
  const b = await (await phone('Pixel 7')).newPage(); await join(b, 'Lea', 'geheim');
  await b.waitForSelector('#app:not(.hidden)', { timeout: 15000 });
  results.push('Beitreten iPhone + Android: OK');
  // Text-Nachricht von Ben (Text wird zu Morse übersetzt)
  await a.fill('#input', 'Hallo Lea 😀'); await a.click('#send');
  await b.waitForSelector('#log .msg:not(.mine)', { timeout: 5000 });
  const got = await b.textContent('#log .msg:not(.mine) .txt'), code = await b.textContent('#log .msg:not(.mine) .code');
  results.push(`Lea empfängt: "${got}"  Morse: ${code}`);
  await b.fill('#input', '.... .- .-.. .-.. ---'); await b.click('#send');
  await a.waitForSelector('#log .msg:not(.mine)', { timeout: 5000 });
  results.push(`Ben empfängt: "${await a.textContent('#log .msg:not(.mine) .txt')}"`);
  // Morse-Zeile abgeschnitten? Höhe vom Inhalt vs. sichtbare Höhe
  const clip = await a.$$eval('.code', els => els.map(e => e.scrollHeight - e.clientHeight));
  results.push('Morse-Zeile abgeschnitten (px zu viel): ' + JSON.stringify(clip));
  await a.screenshot({ path: B + '1812-ap3-handy-chat-iphone.png' });
  await b.screenshot({ path: B + '1812-ap3-handy-chat-android.png' });
  // Falsches Passwort
  const c = await (await phone('iPhone 13')).newPage(); await join(c, 'Max', 'Geheim');
  await c.waitForFunction(() => /Passwort/.test(document.querySelector('#joinStatus').textContent), null, { timeout: 15000 });
  results.push('Falsches Passwort, Max sieht: "' + await c.textContent('#joinStatus') + '"');
  await c.screenshot({ path: B + '1812-ap2-falsches-passwort-handy.png' });
  console.log(results.join('\n')); await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
