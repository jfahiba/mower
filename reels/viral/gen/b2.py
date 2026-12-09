from common import *
INFO='Me Carenne Ahiba · Lexia Notaires<br>📞 514-303-3272<br>info@lexianotaires.ca'
# ---------- v16 carte à gratter
page(16,"Carte à gratter — dettes de succession","billet à gratter — vert émeraude, or, cases argentées qui se grattent, Bebas Neue + Inter","""
#stage{background:radial-gradient(900px 900px at 50% 35%,#0f7a4f,#06331f 75%);font-family:Inter,sans-serif;color:#fff}
.tk{position:absolute;top:220px;left:70px;right:70px;height:960px;background:linear-gradient(160deg,#ffd75e,#f2a900);border-radius:40px;box-shadow:0 40px 80px rgba(0,0,0,.5);padding:40px;color:#3b2500}
.tk h1{font:400 120px/1 'Bebas Neue';text-align:center;letter-spacing:.04em;color:#7a1010}
.tk h1 small{display:block;font:800 34px Inter;letter-spacing:.3em;color:#3b2500}
.cells{display:grid;grid-template-columns:1fr 1fr;gap:26px;margin-top:40px}
.cell{position:relative;height:340px;border-radius:28px;background:#fffaf0;display:flex;flex-direction:column;align-items:center;justify-content:center;font:400 64px/1 'Bebas Neue';text-align:center;overflow:hidden}
.cell span{font-size:130px;margin-bottom:10px}
.foil{position:absolute;inset:0;background:repeating-linear-gradient(135deg,#c9ccd1 0 18px,#e7e9ec 18px 36px);animation:scr .5s steps(6) both}
.foil::after{content:"GRATTE";position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:400 70px 'Bebas Neue';color:#8a8f97;letter-spacing:.1em}
@keyframes scr{from{clip-path:circle(150% at 50% 50%)}to{clip-path:circle(0% at 100% 100%)}}
.coin{position:absolute;font-size:150px;animation:coin .5s ease-in-out both}
@keyframes coin{0%{transform:translate(0,0) rotate(0)}25%{transform:translate(120px,40px) rotate(20deg)}50%{transform:translate(0,90px) rotate(-10deg)}75%{transform:translate(140px,140px) rotate(25deg)}100%{transform:translate(60px,200px);opacity:0}}
.q{position:absolute;top:1360px;left:60px;right:60px;text-align:center;font:400 96px/1 'Bebas Neue';display:none}
.big{position:absolute;top:240px;left:60px;right:60px;text-align:center;font:400 150px/.95 'Bebas Neue';color:#ffd75e;animation:up .4s both}
.big small{display:block;font:800 52px/1.3 Inter;color:#fff;margin-top:30px}
@keyframes up{from{opacity:0;transform:translateY(60px)}to{opacity:1;transform:none}}
.shield{position:absolute;top:820px;left:0;right:0;text-align:center;font-size:300px;animation:up .4s both}
.warn{position:absolute;top:900px;left:70px;right:70px;background:#fff;color:#06331f;border-radius:36px;padding:40px;text-align:center;font:800 56px/1.2 Inter;animation:up .4s both}
#sig{bottom:60px;left:0;right:0;text-align:center;font:700 30px Inter;color:#bfe9d3}
#cap{top:1440px}
#cap .w{font:400 100px/1 'Bebas Neue';color:#fff;letter-spacing:.02em;text-shadow:0 6px 0 #032014}
#cap .w.on{color:#ffd75e}
.info{position:absolute;top:900px;left:70px;right:70px;background:#fffaf0;color:#3b2500;border-radius:36px;padding:44px;text-align:center;font:700 50px/1.55 Inter;animation:up .4s both 1.2s}
.legal{color:#fff;bottom:120px}
""",[
('data-impact="0.2"','''<div class="tk"><h1>GRATTE &amp; HÉRITE<small>SUCCESSION DE TES PARENTS</small></h1><div class="cells">
<div class="cell"><span>🏠</span>LA MAISON<div class="foil" style="animation-delay:.15s"></div></div>
<div class="cell"><span>🚗</span>L'AUTO<div class="foil" style="animation-delay:.6s"></div></div>
<div class="cell" style="background:#ffe1e1;color:#a10f0f"><span>💳</span>LES DETTES ?<div class="foil" style="animation-delay:1.3s"></div></div>
<div class="cell" style="background:#ffe1e1;color:#a10f0f"><span>🧾</span>LES IMPÔTS ?<div class="foil" style="animation-delay:1.8s"></div></div>
</div></div><div class="coin" style="top:420px;left:180px;animation-delay:.1s">🪙</div><div class="coin" style="top:760px;left:180px;animation-delay:1.25s">🪙</div>'''),
('','''<div class="big" style="animation-delay:.2s">En général,<br>tu ne paies pas plus<small>que ce que tu reçois de la succession.</small></div><div class="shield" style="animation-delay:2s">🛡️</div>'''),
('','''<div class="big" style="animation-delay:.1s;font-size:130px">À condition<br>de suivre les règles</div><div class="warn" style="animation-delay:1.3s">⚠️ Demande avant d'accepter</div>'''),
('','<div class="big">Écris<br>« PROTÈGE »<br><small>en commentaire</small></div><div class="info">'+INFO+'</div>'+LEGAL),
])
# ---------- v17 coffre-fort
page(17,"Coffre-fort — homologation du mandat","coffre-fort — acier brossé, cadran qui tourne, voyants, porte qui s'ouvre, JetBrains Mono + Inter","""
#stage{background:linear-gradient(#1c1f24,#0b0c0e);font-family:Inter,sans-serif;color:#e8ecf1}
.door{position:absolute;top:300px;left:90px;width:900px;height:900px;border-radius:60px;background:repeating-linear-gradient(90deg,#9aa3ad 0 3px,#b8c0c8 3px 7px);box-shadow:inset 0 0 0 24px #6c757f,inset 0 0 0 30px #2b3036,0 40px 80px #000}
.dial{position:absolute;top:200px;left:200px;width:500px;height:500px;border-radius:50%;background:radial-gradient(circle,#3b4148 0 30%,#d5dbe1 31% 33%,#5d656e 34% 100%);box-shadow:0 10px 30px #000a;animation:spin 1.6s cubic-bezier(.4,0,.2,1) both}
.dial::before{content:"";position:absolute;top:20px;left:246px;width:8px;height:60px;background:#ff3b30}
.dial i{position:absolute;inset:0;background:repeating-conic-gradient(#e8ecf1 0 1deg,transparent 1deg 10deg);border-radius:50%;-webkit-mask:radial-gradient(circle,transparent 62%,#000 63% 70%,transparent 71%)}
@keyframes spin{0%{transform:rotate(0)}40%{transform:rotate(-260deg)}70%{transform:rotate(-120deg)}100%{transform:rotate(-300deg)}}
.lamp{position:absolute;top:150px;right:100px;display:flex;gap:20px;align-items:center;font:700 40px 'JetBrains Mono'}
.lamp b{width:44px;height:44px;border-radius:50%;background:#ff3b30;box-shadow:0 0 30px #ff3b30;animation:bk .6s steps(2) infinite}
@keyframes bk{50%{opacity:.25}}
.label{position:absolute;top:1230px;left:60px;right:60px;text-align:center;font:700 66px/1.15 'JetBrains Mono';animation:up .4s both}
.label em{font-style:normal;color:#ff3b30}.label .g{color:#30d158}
@keyframes up{from{opacity:0;transform:translateY(50px)}to{opacity:1;transform:none}}
.lock{position:absolute;top:500px;left:0;right:0;text-align:center;font-size:330px;animation:up .4s both}
.chip{position:absolute;top:220px;left:60px;right:60px;background:#2b3036;border:4px solid #ff3b30;border-radius:30px;padding:36px;text-align:center;font:700 60px/1.2 'JetBrains Mono';animation:up .4s both}
.open{transform-origin:left;animation:dopen .9s cubic-bezier(.6,0,.3,1) both}
@keyframes dopen{to{transform:perspective(2200px) rotateY(-75deg)}}
.glow{position:absolute;top:300px;left:90px;width:900px;height:900px;border-radius:60px;background:radial-gradient(circle,#fff7d6,#e8c26b 50%,#6b4e16);display:flex;align-items:center;justify-content:center;font:800 70px/1.15 Inter;color:#3a2a08;text-align:center;padding:80px 60px 80px 360px}
#sig{bottom:60px;left:0;right:0;text-align:center;font:700 28px 'JetBrains Mono';color:#9aa3ad}
#cap{top:1440px}
#cap .w{font:800 76px/1.12 Inter;color:#fff;text-shadow:0 6px 18px #000}
#cap .w.on{color:#30d158}
.cta{position:absolute;top:220px;left:60px;right:60px;text-align:center;font:800 116px/1 Inter;animation:up .4s both .1s}
.cta em{font-style:normal;color:#e8c26b}
.info{position:absolute;top:900px;left:60px;right:60px;border:4px solid #e8c26b;border-radius:30px;padding:44px;text-align:center;font:700 50px/1.55 'JetBrains Mono';animation:up .4s both 1.2s}
.legal{color:#e8ecf1;bottom:120px}
""",[
('data-impact="0.1"','''<div class="lamp"><b></b>VERROUILLÉ</div><div class="door"><div class="dial"><i></i></div></div>
<div class="label" style="animation-delay:1s">MANDAT DE PROTECTION<br><span class="g">SIGNÉ ✓</span> · ACTIF ? <em>✕</em></div>'''),
('','''<div class="chip" style="animation-delay:.1s">PAS ENCORE ACTIF</div><div class="lock" style="animation-delay:.6s">🔒</div>
<div class="label" style="top:1000px;animation-delay:1.6s">Il doit être<br><em>homologué</em><br>quand tu deviens inapte.</div>'''),
('','''<div class="glow">Le notaire peut s'en occuper pour ta famille ✓</div><div class="door open" style="animation-delay:.2s"><div class="dial" style="animation:none"><i></i></div></div>'''),
('','<div class="cta">Écris<br><em>« PROTÈGE »</em><br>en commentaire</div><div class="info">'+INFO+'</div>'+LEGAL),
])
# ---------- v18 magazine
page(18,"Magazine — patrimoine familial","couverture de magazine — papier glacé, titre géant à empattements, rouge et noir, flash photo, Fraunces + Inter","""
#stage{background:#f5efe6;font-family:Inter,sans-serif;color:#141414}
.flash{position:absolute;inset:0;background:#fff;z-index:30;animation:fl .35s ease-out both}
@keyframes fl{from{opacity:1}to{opacity:0}}
.mast{position:absolute;top:120px;left:20px;right:20px;font:900 168px/.85 Fraunces;color:#d0021b;letter-spacing:-.04em;text-align:center;animation:sl .4s cubic-bezier(.2,1.4,.4,1) both}
@keyframes sl{from{transform:scale(1.5);opacity:0}to{transform:none;opacity:1}}
.iss{position:absolute;top:310px;left:40px;right:40px;display:flex;justify-content:space-between;font:700 28px Inter;letter-spacing:.2em;border-top:4px solid #141414;padding-top:10px}
.hero{position:absolute;top:400px;left:0;right:0;height:820px;background:radial-gradient(circle at 50% 40%,#ffd9a8,#e8a35e 60%,#a85d22);display:flex;align-items:center;justify-content:flex-end;padding-right:70px;font-size:330px}
.cl{position:absolute;left:50px;max-width:520px;font:900 64px/1 Fraunces;animation:up .35s both}
.cl small{display:block;font:700 30px Inter;letter-spacing:.15em;color:#d0021b;margin-bottom:8px}
@keyframes up{from{opacity:0;transform:translateX(-60px)}to{opacity:1;transform:none}}
.big5{position:absolute;top:1000px;right:40px;font:900 180px/1 Fraunces;color:#fff;-webkit-text-stroke:6px #141414;transform:rotate(-6deg);animation:pop .4s cubic-bezier(.2,1.8,.4,1) both}
@keyframes pop{from{transform:scale(.2) rotate(-20deg);opacity:0}to{transform:rotate(-6deg);opacity:1}}
.list{position:absolute;top:400px;left:50px;right:50px}
.it{display:flex;align-items:center;gap:30px;font:900 70px/1 Fraunces;padding:30px 0;border-bottom:4px solid #141414;animation:up .35s both}
.it span{font-size:100px}
.half{position:absolute;top:420px;left:0;right:0;text-align:center;font:900 330px/.9 Fraunces;color:#d0021b;animation:pop .4s both}
.half small{display:block;font:900 90px Fraunces;color:#141414}
.bc{position:absolute;bottom:250px;right:50px;width:220px;height:120px;background:#fff;padding:12px}
.bc i{display:block;height:100%;background:repeating-linear-gradient(90deg,#141414 0 4px,transparent 4px 7px,#141414 7px 9px,transparent 9px 14px)}
#sig{bottom:60px;left:0;right:0;text-align:center;font:700 28px Inter;letter-spacing:.2em;color:#555;text-transform:uppercase}
#cap{top:1440px}
#cap .w{font:900 84px/1.05 Fraunces;color:#141414}
#cap .w.on{color:#d0021b;font-style:italic}
.info{position:absolute;top:900px;left:50px;right:50px;border-top:8px solid #d0021b;padding:40px 0;font:700 50px/1.55 Inter;animation:up .4s both 1.2s}
.legal{color:#141414;bottom:120px}
""",[
('data-impact="0.05"','''<div class="flash"></div><div class="mast">PATRIMOINE</div><div class="iss"><span>ÉDITION FAMILLE</span><span>QUÉBEC</span></div>
<div class="hero">💍</div>
<div class="cl" style="top:440px;animation-delay:.9s"><small>EXCLUSIF</small>Mariés : ce qui est à ton nom n'est pas tout à toi</div>
<div class="big5" style="animation-delay:2.4s">50/50</div><div class="bc"><i></i></div>'''),
('','''<div class="mast" style="font-size:150px;animation:none">LE DOSSIER</div><div class="iss"><span>PATRIMOINE FAMILIAL</span><span>P. 1</span></div><div class="list">
<div class="it" style="animation-delay:.2s"><span>🏠</span>Maison familiale</div><div class="it" style="animation-delay:1.2s"><span>🛋️</span>Meubles</div>
<div class="it" style="animation-delay:1.8s"><span>🚗</span>Autos</div><div class="it" style="animation-delay:2.6s;font-size:58px"><span>📈</span>Épargne-retraite accumulée pendant le mariage</div></div>'''),
('','''<div class="half" style="animation-delay:.3s">50/50<small>moitié-moitié</small></div>'''),
('','<div class="mast" style="font-size:150px">PROTÈGE</div><div class="iss"><span>ÉCRIS « PROTÈGE » EN COMMENTAIRE</span><span></span></div><div class="hero" style="height:420px;font-size:220px">🛡️</div><div class="info">'+INFO+'</div>'+LEGAL),
])
# ---------- v19 tableau noir
page(19,"Tableau noir — testament olographe","salle de classe — tableau noir vert, craie blanche et jaune, éponge, Caveat + Inter","""
#stage{background:#5b3a1e;font-family:Caveat,cursive;color:#f4f4ef}
.board{position:absolute;top:110px;left:40px;right:40px;bottom:330px;background:radial-gradient(1000px 800px at 40% 30%,#2f5e45,#1d3d2c);border:30px solid #7a4e28;border-radius:16px;box-shadow:inset 0 0 120px rgba(0,0,0,.5),0 20px 40px #000}
.board::before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(20deg,rgba(255,255,255,.025) 0 3px,transparent 3px 9px)}
.ch{position:absolute;left:70px;right:70px;font:700 92px/1.08 Caveat;text-shadow:0 0 2px rgba(255,255,255,.6);animation:wr .7s steps(14) both}
.ch.y{color:#ffe36e}
@keyframes wr{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 0 0 0)}}
.box{position:absolute;font:700 120px Caveat;animation:wr .4s steps(6) both}
.ul{position:absolute;height:8px;background:#ffe36e;border-radius:4px;transform-origin:left;animation:ln .4s ease-out both}
@keyframes ln{from{transform:scaleX(0)}to{transform:none}}
.chalk{position:absolute;width:150px;height:34px;background:#f4f4ef;border-radius:8px;transform:rotate(-30deg);animation:mv 1.2s ease-in-out both;box-shadow:0 4px 8px #0006}
@keyframes mv{0%{transform:translate(0,0) rotate(-30deg)}50%{transform:translate(500px,30px) rotate(-26deg)}100%{transform:translate(780px,10px) rotate(-30deg);opacity:0}}
.fire{position:absolute;top:900px;left:0;right:0;text-align:center;font-size:200px;animation:wr .3s both}
#sig{bottom:60px;left:0;right:0;text-align:center;font:700 44px Caveat;color:#f4e2c6}
#cap{top:1610px}
#cap .w{font:700 84px/1 Caveat;color:#fff}
#cap .w.on{color:#ffe36e}
.legal{color:#f4e2c6;bottom:120px}
""",[
('data-impact="0.2"','''<div class="board"></div><div class="ch" style="top:230px;animation-delay:.05s">Testament écrit</div><div class="ch" style="top:330px;animation-delay:.7s">à la main…</div>
<div class="ch y" style="top:470px;font-size:150px;animation-delay:1.4s">valide ?</div><div class="chalk" style="top:300px;left:90px;animation-delay:.05s"></div>
<div class="box" style="top:760px;left:190px;animation-delay:2.2s">☐ oui</div><div class="box" style="top:760px;left:620px;animation-delay:2.5s">☐ non</div>'''),
('','''<div class="board"></div><div class="ch y" style="top:220px;font-size:130px;animation-delay:.05s">OUI ✓</div>
<div class="ch" style="top:400px;animation-delay:.7s">• entièrement écrit</div><div class="ch" style="top:510px;animation-delay:1.4s">&nbsp;&nbsp;et signé par toi</div><div class="ul" style="top:620px;left:110px;width:700px;animation-delay:2s"></div>
<div class="ch" style="top:700px;animation-delay:3.1s">• vérifié après</div><div class="ch" style="top:810px;animation-delay:3.7s">&nbsp;&nbsp;ton décès ⚠</div>'''),
('','''<div class="board"></div><div class="ch" style="top:240px;animation-delay:.05s">Il peut se perdre…</div><div class="fire" style="top:420px;animation-delay:.6s">🗑️🔥</div>
<div class="ch y" style="top:780px;font-size:110px;animation-delay:1.7s">Le notarié : non.</div>'''),
('','''<div class="board"></div><div class="ch" style="top:200px;animation-delay:.05s">Devoir du jour :</div><div class="ch y" style="top:320px;font-size:120px;animation-delay:.6s">écris « PROTÈGE »</div><div class="ch" style="top:460px;animation-delay:1.1s">en commentaire</div>
<div class="ch" style="top:680px;font-size:70px;animation-delay:1.8s">Me Carenne Ahiba · Lexia Notaires</div><div class="ch" style="top:780px;font-size:70px;animation-delay:2.3s">514-303-3272 · info@lexianotaires.ca</div>'''+LEGAL),
])
# ---------- v20 GPS
page(20,"GPS — mariage et testament","navigation GPS mode nuit — carte sombre, route bleue lumineuse, flèche de virage, Space Grotesk","""
#stage{background:#11161c;font-family:'Space Grotesk',sans-serif;color:#fff}
.map{position:absolute;inset:0;background:linear-gradient(90deg,#1b232c 0 2px,transparent 2px) 0 0/160px 160px,linear-gradient(#1b232c 0 2px,transparent 2px) 0 0/160px 160px,#11161c}
.map::after{content:"";position:absolute;inset:0;background:linear-gradient(28deg,transparent 46%,#232d38 46% 50%,transparent 50%),linear-gradient(-60deg,transparent 60%,#232d38 60% 63%,transparent 63%)}
.route{position:absolute;inset:0}
.route path{fill:none;stroke:#3d8bff;stroke-width:34;stroke-linecap:round;filter:drop-shadow(0 0 20px #3d8bff);stroke-dasharray:2400;animation:rt 1.2s ease-out both}
@keyframes rt{from{stroke-dashoffset:2400}to{stroke-dashoffset:0}}
.car{position:absolute;left:470px;top:1180px;width:140px;height:140px;border-radius:50%;background:#fff;box-shadow:0 0 0 18px rgba(61,139,255,.35);display:flex;align-items:center;justify-content:center;font-size:80px}
.turn{position:absolute;top:120px;left:40px;right:40px;background:#1f7a3a;border-radius:40px;padding:36px 40px;display:flex;gap:34px;align-items:center;box-shadow:0 20px 40px #0008;animation:dn .4s cubic-bezier(.2,1.4,.4,1) both}
.turn .ar{font:700 160px/1 'Space Grotesk'}
.turn b{display:block;font:700 70px/1.05 'Space Grotesk'}.turn span{font:500 44px 'Space Grotesk';opacity:.9}
@keyframes dn{from{transform:translateY(-500px)}to{transform:none}}
.ring{position:absolute;top:640px;left:620px;font-size:150px;animation:pp .4s cubic-bezier(.2,1.8,.4,1) both}
@keyframes pp{from{transform:scale(0)}to{transform:none}}
.red{background:#c62828}
.card{position:absolute;top:560px;left:60px;right:60px;background:rgba(17,22,28,.92);border:4px solid #3d8bff;border-radius:36px;padding:44px;font:700 64px/1.2 'Space Grotesk';animation:pp .4s both}
.card em{font-style:normal;color:#ff5a5a}
.spin{position:absolute;top:620px;left:50%;margin-left:-150px;width:300px;height:300px;border-radius:50%;border:24px solid #2a3440;border-top-color:#3d8bff;animation:sp .8s linear infinite}
@keyframes sp{to{transform:rotate(360deg)}}
#sig{bottom:60px;left:0;right:0;text-align:center;font:600 28px 'Space Grotesk';color:#8aa0b8}
#cap{top:1440px}
#cap .w{font:700 82px/1.1 'Space Grotesk';color:#fff;text-shadow:0 6px 18px #000}
#cap .w.on{color:#3d8bff}
.info{position:absolute;top:900px;left:60px;right:60px;background:#1b232c;border-radius:36px;padding:44px;text-align:center;font:700 50px/1.55 'Space Grotesk';animation:pp .4s both 1.2s}
.legal{color:#cfe0ff;bottom:120px}
""",[
('data-impact="0.15"','''<svg class="route" viewBox="0 0 1080 1920"><path d="M540 1250 L540 900 Q540 800 640 760 L1000 620"/></svg><div class="ring" style="animation-delay:.9s">💍</div><div class="car">▲</div>
<div class="turn"><div class="ar">↱</div><div><b>Tu t'es marié ?</b><span>Ton testament ne change pas tout seul</span></div></div>'''),
('','''<svg class="route" viewBox="0 0 1080 1920"><path d="M540 1250 L540 900 Q540 800 640 760 L1000 620"/></svg><div class="car">▲</div>
<div class="turn red"><div class="ar">⚠</div><div><b>Au Québec</b><span>Info importante</span></div></div>
<div class="card" style="animation-delay:.6s">Le mariage <em>n'annule pas</em> ton ancien testament.</div>'''),
('','''<div class="turn" style="background:#3d8bff"><div class="ar">↻</div><div><b>Recalcul de l'itinéraire…</b><span>Mets ton testament à jour</span></div></div><div class="spin"></div><div class="car">▲</div>'''),
('','''<div class="turn"><div class="ar">⚑</div><div><b>Destination</b><span>Écris « PROTÈGE » en commentaire</span></div></div><div class="info">'''+INFO+'</div>'+LEGAL),
])
