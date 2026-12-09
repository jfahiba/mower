// Captures de contrôle : node snap.js v01 out.png t1 t2 ...  (planche horizontale)
const { chromium } = require('playwright'); const path = require('path');
const [, , v, out, ...ts] = process.argv;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('pageerror', e => console.error('ERR', e.message)); p.on('console', m => m.type()==='error' && console.error(m.text()));
  await p.goto('file://' + path.join(__dirname, v, 'index.html') + '?render'); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
  const tl = await p.evaluate(() => window.__timeline()); console.log(JSON.stringify(tl));
  const shots = [];
  for (const t of ts) { await p.evaluate(t => window.__render(t), +t); shots.push((await p.screenshot({ type: 'jpeg', quality: 70 })).toString('base64')); }
  const q = await b.newPage({ viewport: { width: 270 * shots.length, height: 480 } });
  await q.setContent(`<body style="margin:0;display:flex">${shots.map(s => `<img src="data:image/jpeg;base64,${s}" style="width:270px;height:480px">`).join('')}</body>`);
  await q.screenshot({ path: out }); await b.close();
})();
