// Moteur commun des reels viraux.
// Chaque page : <div id="stage"> avec des <section class="scene" data-vo="..."> (hook, valeur…, CTA en dernier)
// et window.TIMING = {durs:[durée de la voix de chaque scène]} (écrit par build.py dans timing.js).
// Un élément hors scène portant data-s="k" (ou dans un tel parent) est animé depuis le début de la scène k et reste visible ensuite.
// Toutes les animations CSS sont figées puis positionnées à (t − début de leur scène) : rendu image par image exact.
(function () {
  const LEAD = 0.25;
  const scenes = [...document.querySelectorAll('.scene')];
  const D = (window.TIMING && TIMING.durs) || scenes.map(() => 4);
  let t0 = 0;
  scenes.forEach((el, i) => {
    const d = D[i] || 4, last = i === scenes.length - 1;
    el._vo = d;
    el._dur = i === 0 ? Math.max(d + LEAD + 0.8, 3.6) : last ? d + LEAD + 1.8 : d + LEAD + 0.8;
    el._start = t0; t0 += el._dur;
    el.style.setProperty('--sd', el._dur + 's');
  });
  const TOTAL = t0;
  const stage = document.getElementById('stage');
  const cap = document.createElement('div'); cap.id = 'cap'; stage.appendChild(cap);
  if (window.SIG !== false) { const s = document.createElement('div'); s.id = 'sig'; s.innerHTML = window.SIG || 'Me Carenne Ahiba · Lexia Notaires'; stage.appendChild(s); }

  // Sous-titres : mots répartis sur la durée réelle de la voix (poids = longueur + pauses de ponctuation), par groupes de 3.
  scenes.forEach(el => {
    const words = (el.dataset.vo || '').split(/\s+/).filter(Boolean);
    const g = []; words.forEach(w => { if (/^[:;?!»]/.test(w) && g.length) g[g.length - 1] += ' ' + w; else g.push(w); });
    const wt = g.map(w => w.length + 3 + (/[.?!]$/.test(w) ? 6 : /[,:;]$/.test(w) ? 3 : 0));
    const sum = wt.reduce((a, b) => a + b, 0) || 1;
    let acc = 0; el._words = g.map((w, k) => { const s = acc / sum * el._vo; acc += wt[k]; return { w, s: s + LEAD }; });
    const chunks = []; let cur = [];
    el._words.forEach((o, k) => { cur.push(k); if (cur.length === 3 || /[.?!,:]$/.test(o.w)) { chunks.push(cur); cur = []; } });
    if (cur.length) chunks.push(cur);
    el._chunks = chunks;
  });
  let lastKey = '';
  function caption(el, local) {
    if (el.dataset.nocap !== undefined) { if (lastKey) { cap.innerHTML = ''; lastKey = ''; } return; }
    const W = el._words; let ci = -1;
    el._chunks.forEach((c, k) => { if (local >= W[c[0]].s - 0.05) ci = k; });
    if (ci < 0 || local > el._vo + LEAD + 0.6) { cap.innerHTML = ''; lastKey = ''; return; }
    const c = el._chunks[ci], key = el.id + ci;
    if (key !== lastKey) { cap.innerHTML = c.map(k => `<span class="w">${W[k].w}</span>`).join(' '); lastKey = key; cap.classList.remove('pop'); void cap.offsetWidth; }
    cap.querySelectorAll('.w').forEach((s, j) => s.classList.toggle('on', local >= W[c[j]].s - 0.03));
    cap.style.transform = `scale(${1 + 0.08 * Math.max(0, 1 - (local - W[c[0]].s) / 0.12)})`;
  }

  let curI = -1;
  window.__render = function (t) {
    let i = scenes.findIndex(s => t < s._start + s._dur); if (i < 0) i = scenes.length - 1;
    if (i !== curI) { scenes.forEach((s, k) => s.classList.toggle('on', k === i)); stage.dataset.scene = i; curI = i; }
    const el = scenes[i], local = t - el._start;
    document.getAnimations().forEach(a => {
      const tg = a.effect && a.effect.target; const ds = tg && tg.closest ? tg.closest('[data-s]') : null;
      const sc = ds ? scenes[+ds.dataset.s] : (tg && tg.closest ? tg.closest('.scene') : null);
      a.pause(); a.currentTime = Math.max(-1e6, (t - (sc ? sc._start : 0)) * 1000);
    });
    caption(el, local);
    if (window.onFrame) window.onFrame(t, i, local, el);
  };
  window.__timeline = () => ({ total: TOTAL, lead: LEAD,
    scenes: scenes.map(s => ({ start: s._start, dur: s._dur, impact: s.dataset.impact ? s._start + parseFloat(s.dataset.impact) : null })) });

  // Aperçu dans un navigateur (sans ?render) : lecture en boucle
  if (!/render/.test(location.search)) {
    const st = Number(new URLSearchParams(location.search).get('t'));
    if (!isNaN(st) && location.search.includes('t=')) { window.__render(st); return; }
    let p0 = null; const loop = now => { if (p0 == null) p0 = now; window.__render(((now - p0) / 1000) % TOTAL); requestAnimationFrame(loop); };
    requestAnimationFrame(loop);
  }
})();
