// Rend un épisode image par image en MP4 muet.  node render.js <ep> <out.mp4> <timeline.json> [fps]
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');
const [, , ep, out, tlOut, fpsArg] = process.argv;
const fps = +fpsArg || 30;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  p.on('pageerror', e => console.error('ERR', e.message));
  await p.goto('file://' + path.join(__dirname, 'engine.html') + `?ep=${ep}&t=0`);
  await p.waitForTimeout(1200);
  await p.evaluate(() => document.fonts.ready);
  const tl = await p.evaluate(() => window.__timeline());
  fs.writeFileSync(tlOut, JSON.stringify(tl));
  const N = Math.round(tl.total * fps);
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let f = 0; f < N; f++) {
    await p.evaluate(t => window.__render(t), f / fps);
    const buf = await p.screenshot({ type: 'jpeg', quality: 90 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
  }
  ff.stdin.end();
  await new Promise(r => ff.on('close', r));
  await b.close();
})();
