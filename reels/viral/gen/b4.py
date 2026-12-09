from common import *
INFO='Me Carenne Ahiba · Lexia Notaires<br>📞 514-303-3272<br>info@lexianotaires.ca'
# ---------- v26 sablier
page(26,"Sablier — 6 mois pour décider","sablier géant — sable doré qui coule, fond terre cuite, calendrier qui s'effeuille, Fraunces + Space Grotesk","""
#stage{background:radial-gradient(900px 1100px at 50% 40%,#c8643b,#5a2412 80%);font-family:'Space Grotesk',sans-serif;color:#fff4e3}
.hg{position:absolute;left:50%;top:330px;width:440px;height:760px;margin-left:-220px}
.hg .fr{position:absolute;left:-30px;right:-30px;height:40px;background:#3b1a0c;border-radius:12px;box-shadow:0 8px 0 #2a1208}
.glass{position:absolute;left:0;right:0;top:40px;bottom:40px;background:rgba(255,255,255,.12);clip-path:polygon(0 0,100% 0,100% 8%,56% 48%,56% 52%,100% 92%,100% 100%,0 100%,0 92%,44% 52%,44% 48%,0 8%);border:0}
.top,.bot{position:absolute;left:0;right:0;background:#ffd36b}
.top{top:40px;height:340px;clip-path:polygon(0 0,100% 0,100% 8%,56% 48%,56% 100%,44% 100%,44% 48%,0 8%);transform-origin:bottom;animation:drain 6s linear both}
@keyframes drain{from{clip-path:polygon(0 4%,100% 4%,100% 8%,56% 48%,56% 100%,44% 100%,44% 48%,0 8%)}to{clip-path:polygon(44% 98%,56% 98%,56% 98%,56% 98%,56% 100%,44% 100%,44% 98%,44% 98%)}}
.bot{bottom:40px;height:340px;clip-path:polygon(50% 100%,50% 100%,50% 100%);animation:fillb 6s linear both}
@keyframes fillb{from{clip-path:polygon(40% 100%,60% 100%,50% 99%)}to{clip-path:polygon(0 100%,100% 100%,100% 40%,50% 15%,0 40%)}}
.stream{position:absolute;left:50%;top:380px;width:10px;margin-left:-5px;height:340px;background:repeating-linear-gradient(#ffd36b 0 14px,transparent 14px 22px);animation:st .3s linear infinite}
@keyframes st{to{background-position:0 22px}}
.ttl{position:absolute;top:140px;left:40px;right:40px;text-align:center;font:900 96px/1 Fraunces;animation:pp .4s both}
@keyframes pp{from{transform:scale(.4);opacity:0}to{transform:none;opacity:1}}
.cal{position:absolute;top:360px;left:50%;margin-left:-300px;width:600px;height:620px;background:#fff4e3;border-radius:30px;color:#5a2412;box-shadow:0 30px 60px rgba(0,0,0,.35);overflow:hidden;animation:pp .4s both}
.cal::before{content:"";position:absolute;top:0;left:0;right:0;height:140px;background:#d43d1a}
.pg{position:absolute;top:140px;left:0;right:0;bottom:0;display:flex;flex-direction:column;align-items:center;justify-content:center;background:#fff4e3;font:900 300px/1 Fraunces;transform-origin:top;animation:flip .35s ease-in both}
.pg small{font:700 48px 'Space Grotesk';letter-spacing:.2em}
@keyframes flip{to{transform:rotateX(95deg);opacity:0}}
.big{position:absolute;top:1090px;left:40px;right:40px;text-align:center;font:700 64px/1.2 'Space Grotesk';animation:pp .4s both}
.big b{color:#ffd36b}
.stop{position:absolute;top:500px;left:50%;margin-left:-280px;width:560px;height:560px;border-radius:50%;background:#d43d1a;border:20px solid #fff4e3;display:flex;align-items:center;justify-content:center;text-align:center;font:900 92px/1 Fraunces;animation:pp .4s cubic-bezier(.2,1.7,.4,1) both;box-shadow:0 30px 60px rgba(0,0,0,.35)}
#sig{bottom:60px;left:0;right:0;text-align:center;font:700 28px 'Space Grotesk';color:#ffd9bf}
#cap{top:1440px}
#cap .w{font:900 86px/1.05 Fraunces;color:#fff4e3}
#cap .w.on{color:#ffd36b}
.info{position:absolute;top:900px;left:60px;right:60px;background:#fff4e3;color:#5a2412;border-radius:30px;padding:44px;text-align:center;font:700 48px/1.55 'Space Grotesk';animation:pp .4s both 1.2s}
.legal{color:#fff4e3;bottom:120px}
""",[
('data-impact="0.1"','<div class="ttl">TU HÉRITES ?</div><div class="hg"><div class="fr" style="top:0"></div><div class="glass"></div><div class="top"></div><div class="stream"></div><div class="bot"></div><div class="fr" style="bottom:0"></div></div>'),
('','<div class="ttl">LE DÉLAI</div><div class="cal"><div class="pg" style="z-index:6;animation-delay:.6s">1<small>MOIS</small></div><div class="pg" style="z-index:5;animation-delay:1.1s">2<small>MOIS</small></div><div class="pg" style="z-index:4;animation-delay:1.6s">3<small>MOIS</small></div><div class="pg" style="z-index:3;animation-delay:2.1s">4<small>MOIS</small></div><div class="pg" style="z-index:2;animation-delay:2.6s">5<small>MOIS</small></div><div class="pg" style="z-index:1;animation:none">6<small>MOIS</small></div></div><div class="big" style="animation-delay:3s">pour <b>accepter</b><br>ou <b>refuser</b></div>'),
('','<div class="stop" style="animation-delay:.2s">NE SIGNE<br>RIEN TROP<br>VITE ✋🏾</div>'),
('','<div class="ttl" style="top:240px;font-size:120px">Écris<br><span style="color:#ffd36b">« PROTÈGE »</span><br>en commentaire</div><div class="info">'+INFO+'</div>'+LEGAL),
])
# ---------- v27 sceau de cire
page(27,"Sceau de cire — volontés funéraires","enveloppe ivoire et sceau de cire bordeaux, papier vergé, plume, Instrument Serif + Caveat","""
#stage{background:radial-gradient(900px 1200px at 50% 40%,#2c1d1a,#0e0807 80%);font-family:'Instrument Serif',serif;color:#f3e7d3}
.env{position:absolute;top:470px;left:90px;right:90px;height:600px;background:linear-gradient(#efe4cf,#e2d3b6);border-radius:10px;box-shadow:0 40px 80px rgba(0,0,0,.6);overflow:visible}
.env::before{content:"";position:absolute;inset:0;background:linear-gradient(to top right,transparent 49.6%,rgba(0,0,0,.08) 50%,transparent 50.4%),linear-gradient(to top left,transparent 49.6%,rgba(0,0,0,.08) 50%,transparent 50.4%)}
.flap{position:absolute;top:0;left:0;right:0;height:340px;background:#e6d8bc;clip-path:polygon(0 0,100% 0,50% 100%);transform-origin:top;filter:drop-shadow(0 6px 4px rgba(0,0,0,.2))}
.seal{position:absolute;top:270px;left:50%;margin-left:-110px;width:220px;height:220px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#c23a3a,#7a0f17 70%);box-shadow:0 8px 16px rgba(0,0,0,.5),inset 0 0 0 14px rgba(0,0,0,.15);display:flex;align-items:center;justify-content:center;font:italic 400 110px 'Instrument Serif';color:#f0b9b0;animation:seal .45s cubic-bezier(.2,1.6,.4,1) both;z-index:3}
@keyframes seal{from{transform:scale(3) rotate(-30deg);opacity:0}to{transform:none;opacity:1}}
.addr{position:absolute;bottom:60px;left:0;right:0;text-align:center;font:400 64px Caveat;color:#4a2b22}
.ttl{position:absolute;top:150px;left:50px;right:50px;text-align:center;font:400 96px/1.02 'Instrument Serif';animation:fd .7s both}
.ttl em{color:#e0a07a}
@keyframes fd{from{opacity:0;transform:translateY(30px)}to{opacity:1;transform:none}}
.late{position:absolute;top:1120px;left:0;right:0;text-align:center;font:400 72px Caveat;color:#e0a07a;transform:rotate(-3deg);animation:fd .5s both}
.letter{position:absolute;top:240px;left:90px;right:90px;height:1060px;background:linear-gradient(#f6eddc,#ebdfc6);border-radius:8px;box-shadow:0 40px 80px rgba(0,0,0,.6);padding:80px 70px;color:#3a2420;animation:rise .7s both}
@keyframes rise{from{transform:translateY(300px);opacity:0}to{transform:none;opacity:1}}
.letter h3{font:italic 400 84px/1 'Instrument Serif';margin-bottom:40px}
.ln{font:400 66px/1.5 Caveat;opacity:0;animation:wr .5s both}
@keyframes wr{from{opacity:0;clip-path:inset(0 100% 0 0)}to{opacity:1;clip-path:inset(0 0 0 0)}}
.big{position:absolute;top:600px;left:60px;right:60px;text-align:center;font:italic 400 140px/1 'Instrument Serif';animation:fd .7s both}
#sig{bottom:60px;left:0;right:0;text-align:center;font:400 34px 'Instrument Serif';color:#b89a86}
#cap{top:1440px}
#cap .w{font:italic 400 92px/1 'Instrument Serif';color:#f3e7d3}
#cap .w.on{color:#e0a07a}
.info{position:absolute;top:920px;left:60px;right:60px;border:2px solid #e0a07a;padding:44px;text-align:center;font:400 58px/1.45 'Instrument Serif';animation:fd .5s both 1.2s}
.legal{color:#f3e7d3;bottom:120px}
""",[
('data-impact="0.1"','<div class="ttl">Tes dernières volontés…</div><div class="env"><div class="flap"></div><div class="seal">L</div><div class="addr">À ouvrir après les funérailles</div></div><div class="late" style="animation-delay:1.6s">…trop tard ?</div>'),
('','<div class="letter"><h3>Mes volontés funéraires</h3><div class="ln" style="animation-delay:1.8s">— Crémation ou inhumation</div><div class="ln" style="animation-delay:2.6s">— Cérémonie religieuse ?</div><div class="ln" style="animation-delay:3.4s">— Rapatriement au pays ?</div><div class="ln" style="animation-delay:4.2s">— La musique, les fleurs</div><div class="ln" style="animation-delay:5s;color:#9e2a2b">→ Dis-le à tes proches</div></div>'),
('','<div class="big" style="animation-delay:.2s">Personne<br>n\'aura à<br><span style="color:#e0a07a">deviner.</span></div>'),
('','<div class="ttl" style="top:240px;font-size:110px">Écris <em>« PROTÈGE »</em><br>en commentaire</div><div class="info">'+INFO+'</div>'+LEGAL),
])
# ---------- v28 étiquette de prix
page(28,"Étiquette de prix — le prix de ne rien faire","étiquette de supermarché jaune fluo, prix barrés, ticket de caisse, Archivo Black + IBM Plex Mono","""
#stage{background:#f2efe6;font-family:'IBM Plex Mono',monospace;color:#111}
.shelf{position:absolute;left:0;right:0;top:1180px;height:60px;background:#c9c3b3;box-shadow:0 20px 30px rgba(0,0,0,.2)}
.tag{position:absolute;top:420px;left:80px;right:80px;height:720px;background:#ffe600;border:10px solid #111;padding:50px;transform:rotate(-4deg);animation:slap .4s cubic-bezier(.2,1.6,.4,1) both;box-shadow:16px 16px 0 #111}
@keyframes slap{from{transform:scale(2) rotate(-15deg);opacity:0}to{transform:rotate(-4deg);opacity:1}}
.tag small{display:block;font:700 44px 'IBM Plex Mono';letter-spacing:.1em}
.tag b{display:block;font:400 104px/1 'Archivo Black';margin:30px 0}
.tag .p{font:400 200px/1 'Archivo Black';color:#e1001a}
.tag .p sup{font-size:90px}
.hole{position:absolute;top:30px;right:40px;width:60px;height:60px;border-radius:50%;background:#f2efe6;border:6px solid #111}
.rcpt{position:absolute;top:180px;left:150px;right:150px;background:#fff;padding:50px 50px 80px;box-shadow:0 20px 40px rgba(0,0,0,.15);font:500 44px/1.6 'IBM Plex Mono';clip-path:polygon(0 0,100% 0,100% 100%,95% 98%,90% 100%,85% 98%,80% 100%,75% 98%,70% 100%,65% 98%,60% 100%,55% 98%,50% 100%,45% 98%,40% 100%,35% 98%,30% 100%,25% 98%,20% 100%,15% 98%,10% 100%,5% 98%,0 100%);animation:print 1.2s steps(10) both}
@keyframes print{from{clip-path:inset(0 0 100% 0)}to{clip-path:inset(0 0 0 0)}}
.rcpt h4{text-align:center;font:400 54px 'Archivo Black';margin-bottom:20px}
.it{display:flex;justify-content:space-between;opacity:0;animation:op .2s both}
@keyframes op{to{opacity:1}}
.tot{border-top:4px dashed #111;margin-top:24px;padding-top:24px;font:400 60px 'Archivo Black';color:#e1001a;display:flex;justify-content:space-between;opacity:0;animation:op .2s both}
.sale{position:absolute;top:450px;left:60px;right:60px;text-align:center;background:#e1001a;color:#fff;font:400 120px/1.05 'Archivo Black';padding:60px 20px;transform:rotate(3deg);animation:slap2 .4s cubic-bezier(.2,1.6,.4,1) both;box-shadow:16px 16px 0 #111}
@keyframes slap2{from{transform:scale(2) rotate(15deg);opacity:0}to{transform:rotate(3deg);opacity:1}}
#sig{bottom:60px;left:0;right:0;text-align:center;font:700 28px 'IBM Plex Mono';color:#666}
#cap{top:1440px}
#cap .w{font:400 84px/1.05 'Archivo Black';color:#111}
#cap .w.on{color:#e1001a}
.info{position:absolute;top:900px;left:60px;right:60px;background:#fff;border:6px solid #111;box-shadow:12px 12px 0 #111;padding:44px;text-align:center;font:700 48px/1.55 'IBM Plex Mono';animation:op .3s both 1.2s}
.legal{color:#111;bottom:120px}
""",[
('data-impact="0.1"','<div class="shelf"></div><div class="tag"><div class="hole"></div><small>ARTICLE · RIEN FAIRE</small><b>LE PRIX DE<br>NE RIEN FAIRE</b><div class="p">???<sup>$</sup></div></div>'),
('','''<div class="rcpt" style="animation-delay:.2s"><h4>REÇU · TA FAMILLE</h4>
<div class="it" style="animation-delay:1.6s"><span>Pas de testament</span><span>✓</span></div><div class="it" style="animation-delay:2.2s"><span>Pas de mandat</span><span>✓</span></div><div class="it" style="animation-delay:3s"><span>Temps perdu</span><span>-$$$</span></div><div class="it" style="animation-delay:3.6s"><span>Frais, tribunal</span><span>-$$$</span></div><div class="it" style="animation-delay:4.2s"><span>La paix</span><span>-∞</span></div>
<div class="tot" style="animation-delay:4.8s"><span>TOTAL</span><span>TROP</span></div></div>'''),
('','<div class="sale" style="animation-delay:.2s">PRÉVOIR<br>COÛTE<br>MOINS CHER</div>'),
('','<div class="tag" style="top:180px;height:600px"><div class="hole"></div><small>OFFRE DU JOUR</small><b style="font-size:110px">Écris<br>« PROTÈGE »</b><small>en commentaire</small></div><div class="info">'+INFO+'</div>'+LEGAL),
])
# ---------- v29 terminal
page(29,"Terminal — actifs numériques","terminal vert phosphore — prompt qui tape, fichiers listés, barre de progression, VT323 + JetBrains Mono","""
#stage{background:#030a05;font-family:'JetBrains Mono',monospace;color:#39ff7a}
.scan{position:absolute;inset:0;background:repeating-linear-gradient(rgba(0,0,0,.25) 0 2px,transparent 2px 5px);pointer-events:none;z-index:9}
.glow{position:absolute;inset:0;background:radial-gradient(900px 1200px at 50% 45%,rgba(57,255,122,.10),transparent 70%)}
.win{position:absolute;top:150px;left:50px;right:50px;bottom:520px;border:3px solid #1f7a3d;border-radius:20px;padding:110px 40px 40px;font:400 78px/1.25 VT323;overflow:hidden}
.win::before{content:"● ● ●   ~/heritage";position:absolute;top:0;left:0;right:0;height:70px;background:#0b2614;font:400 44px/70px VT323;padding-left:30px;color:#39ff7a}
.l{white-space:nowrap;overflow:hidden;width:0;animation:ty steps(30) both}
@keyframes ty{to{width:100%}}
.cur::after{content:"█";animation:bk .6s steps(1) infinite}
@keyframes bk{50%{opacity:0}}
.big{font:400 120px/1 VT323;color:#fff;text-shadow:0 0 20px #39ff7a}
.warn{color:#ffcc00}.err{color:#ff4d4d}
.bar{height:60px;border:3px solid #39ff7a;margin-top:30px;position:relative}
.bar i{position:absolute;inset:6px;right:auto;width:0;background:#39ff7a;animation:br 2s steps(20) both}
@keyframes br{to{width:calc(100% - 12px)}}
#sig{bottom:60px;left:0;right:0;text-align:center;font:400 40px VT323;color:#1f9a4d}
#cap{top:1440px}
#cap .w{font:400 104px/1 VT323;color:#c8ffd9}
#cap .w.on{color:#39ff7a;text-shadow:0 0 16px #39ff7a}
.info{position:absolute;top:900px;left:60px;right:60px;border:3px solid #39ff7a;padding:44px;text-align:center;font:400 64px/1.4 VT323;animation:op .3s both 1.2s}
@keyframes op{from{opacity:0}to{opacity:1}}
.legal{color:#c8ffd9;bottom:120px;z-index:10}
""",[
('data-impact="0.1"','''<div class="glow"></div><div class="win"><div class="l" style="animation-duration:.6s">$ ls ~/ma-vie</div>
<div class="l" style="animation-delay:.7s;animation-duration:.4s">📷 photos/ (24 391)</div><div class="l" style="animation-delay:1.1s;animation-duration:.4s">📧 comptes/ (37)</div><div class="l" style="animation-delay:1.5s;animation-duration:.4s">₿ crypto-wallet.key</div>
<div class="l big" style="animation-delay:2.1s;animation-duration:.8s">QUI Y AURA ACCÈS ?</div><div class="l err cur" style="animation-delay:3s;animation-duration:.6s">&gt; héritier : introuvable</div></div>'''),
('','''<div class="glow"></div><div class="win"><div class="l" style="animation-duration:.8s">$ nano actifs-numeriques.txt</div>
<div class="l" style="animation-delay:1s;animation-duration:.5s">+ liste des comptes</div><div class="l" style="animation-delay:1.7s;animation-duration:.5s">+ où sont les accès</div><div class="l" style="animation-delay:2.4s;animation-duration:.5s">+ qui pourra gérer</div>
<div class="l warn" style="animation-delay:3.4s;animation-duration:.6s">&gt; lien : testament</div><div class="l warn" style="animation-delay:4.2s;animation-duration:.6s">&gt; lien : mandat</div><div class="bar"><i style="animation-delay:4.8s"></i></div></div>'''),
('','''<div class="glow"></div><div class="win"><div class="l" style="animation-duration:.5s">$ héritage --status</div><div class="l big cur" style="animation-delay:.6s;animation-duration:1s">EN LIGNE ✓</div></div>'''),
('','<div class="glow"></div><div class="win" style="bottom:1040px"><div class="l big cur" style="animation-duration:.8s">écris PROTÈGE</div><div class="l" style="animation-delay:.9s;animation-duration:.6s">en commentaire</div></div><div class="info">'+INFO+'</div>'+LEGAL),
],outside='<div class="scan"></div>')
# ---------- v30 poker
def card(r,s,red,x,y,rot,d):
    c="#c8102e" if red else "#111"
    return f'<div class="cd" style="left:{x}px;top:{y}px;--r:{rot}deg;animation-delay:{d}s;color:{c}"><span>{r}<br>{s}</span><b>{s}</b></div>'
page(30,"Poker — société d'acquêts","table de poker — feutre vert, cartes qui se distribuent, jetons, pot partagé, Bebas Neue + Fraunces","""
#stage{background:radial-gradient(800px 1100px at 50% 45%,#127a45,#063a20 70%,#021a0e);font-family:'Fraunces',serif;color:#fff}
.rail{position:absolute;inset:40px;border:30px solid #4a2611;border-radius:200px;box-shadow:inset 0 0 0 6px #c9a24a,0 0 0 6px #2a1408}
.cd{position:absolute;width:280px;height:400px;background:#fff;border-radius:22px;box-shadow:0 20px 30px rgba(0,0,0,.4);animation:deal .45s cubic-bezier(.2,1.2,.4,1) both}
.cd span{position:absolute;top:18px;left:24px;font:400 64px/0.9 'Bebas Neue';text-align:center}
.cd b{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:170px}
@keyframes deal{from{transform:translate(400px,-900px) rotate(200deg)}to{transform:rotate(var(--r))}}
.ttl{position:absolute;top:150px;left:60px;right:60px;text-align:center;font:400 104px/1 'Bebas Neue';letter-spacing:.02em;animation:pp .4s both}
.ttl em{font-style:normal;color:#ffd166}
@keyframes pp{from{transform:scale(.4);opacity:0}to{transform:none;opacity:1}}
.chip{position:absolute;width:150px;height:150px;border-radius:50%;background:repeating-conic-gradient(#c8102e 0 20deg,#fff 20deg 40deg);box-shadow:0 10px 0 #7a0a1c,0 16px 20px rgba(0,0,0,.4);animation:drop .4s cubic-bezier(.3,1.6,.5,1) both}
.chip::after{content:"";position:absolute;inset:26px;border-radius:50%;background:#c8102e;border:4px dashed #fff}
@keyframes drop{from{transform:translateY(-500px)}to{transform:none}}
.pot{position:absolute;top:640px;left:0;right:0;text-align:center;font:400 120px 'Bebas Neue';color:#ffd166}
.half{position:absolute;top:1000px;width:420px;text-align:center;font:400 90px/1 'Bebas Neue';animation:pp .4s both}
.split{position:absolute;top:560px;left:50%;width:8px;margin-left:-4px;height:620px;background:#ffd166;transform-origin:top;animation:sy .5s both}
@keyframes sy{from{transform:scaleY(0)}to{transform:none}}
#sig{bottom:90px;left:0;right:0;text-align:center;font:400 34px 'Bebas Neue';letter-spacing:.2em;color:#c9a24a}
#cap{top:1440px}
#cap .w{font:400 96px/1 'Bebas Neue';color:#fff}
#cap .w.on{color:#ffd166}
.info{position:absolute;top:900px;left:100px;right:100px;background:#fff;color:#063a20;border-radius:30px;padding:44px;text-align:center;font:700 46px/1.55 Fraunces;animation:pp .4s both 1.2s}
.legal{color:#fff;bottom:150px}
""",[
('data-impact="0.15"','<div class="ttl">MARIÉS SANS CONTRAT ?<br><em>VOICI VOS CARTES</em></div>'+card("A","♥",1,170,620,-12,.1)+card("A","♠",0,630,620,12,.35)+card("K","♦",1,400,700,0,.6)),
('','<div class="ttl">SOCIÉTÉ<br><em>D\'ACQUÊTS</em></div><div class="pot" style="animation:pp .4s both 1s">LE POT DU MARIAGE</div>'+"".join(f'<div class="chip" style="left:{x}px;top:{y}px;animation-delay:{d}s"></div>' for x,y,d in [(300,820,1.6),(470,800,1.9),(640,830,2.2),(380,880,2.5),(560,890,2.8)])+'<div class="split" style="animation-delay:4.2s"></div><div class="half" style="left:60px;animation-delay:4.6s">50 %<br>POUR TOI</div><div class="half" style="right:60px;animation-delay:4.8s">50 %<br>POUR L\'AUTRE</div>'),
('','<div class="ttl" style="top:300px">UN CONTRAT<br>DE MARIAGE<br><em>CHANGE LA DONNE</em></div>'+card("","📜",0,400,800,0,.3)),
('','<div class="ttl" style="top:220px;font-size:130px">ÉCRIS<br><em>« PROTÈGE »</em><br>EN COMMENTAIRE</div><div class="info">'+INFO+'</div>'+LEGAL),
],outside='<div class="rail"></div>')
