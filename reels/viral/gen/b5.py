from common import *
INFO='Me Carenne Ahiba · Lexia Notaires<br>📞 514-303-3272<br>info@lexianotaires.ca'
PP="@keyframes pp{from{transform:scale(.3);opacity:0}to{transform:none;opacity:1}}@keyframes fd{from{opacity:0;transform:translateY(40px)}to{opacity:1;transform:none}}"
# ---------- v31 BD pop art
page(31,"BD — convention d'indivision","bande dessinée pop art — trame de points, cases noires épaisses, bulles, onomatopées BAM, Bangers-like via Anton + Permanent Marker","""
#stage{background:#ffe23d radial-gradient(circle,#f2b705 2.2px,transparent 2.6px) 0 0/22px 22px;font-family:Anton,sans-serif;color:#111}
"""+PP+"""
.panel{position:absolute;background:#fff;border:12px solid #111;box-shadow:14px 14px 0 #111;overflow:hidden;animation:pp .35s cubic-bezier(.2,1.6,.4,1) both}
.panel.pink{background:#ff4f8b radial-gradient(circle,#ff86ad 3px,transparent 3.5px) 0 0/20px 20px}
.panel.blue{background:#3fb6ff radial-gradient(circle,#8fd5ff 3px,transparent 3.5px) 0 0/20px 20px}
.bam{position:absolute;font:400 210px/1 Anton;color:#ffe23d;-webkit-text-stroke:10px #111;paint-order:stroke;transform:rotate(-10deg);animation:pp .3s cubic-bezier(.2,2,.4,1) both;text-shadow:12px 12px 0 #e8112d}
.burst{position:absolute;width:560px;height:560px;background:#fff;clip-path:polygon(50% 0,61% 30%,95% 15%,72% 42%,100% 55%,70% 62%,85% 95%,55% 72%,40% 100%,35% 70%,5% 85%,25% 58%,0 40%,30% 35%,15% 5%,45% 28%);animation:pp .3s both}
.bub{position:absolute;background:#fff;border:8px solid #111;border-radius:60px;padding:40px 50px;font:400 64px/1.1 'Permanent Marker';animation:pp .35s cubic-bezier(.2,1.6,.4,1) both}
.bub::after{content:"";position:absolute;bottom:-60px;left:90px;border:30px solid transparent;border-top:40px solid #111}
.fig{position:absolute;font-size:260px;line-height:1}
.cap{position:absolute;background:#ffe23d;border:8px solid #111;padding:16px 30px;font:400 48px/1.1 Anton;text-transform:uppercase}
#sig{bottom:60px;left:0;right:0;text-align:center;font:400 34px Anton;letter-spacing:.06em}
#cap{top:1460px}
#cap .w{font:400 92px/1 Anton;color:#fff;-webkit-text-stroke:6px #111;paint-order:stroke;text-transform:uppercase}
#cap .w.on{color:#ff4f8b}
.info{position:absolute;top:980px;left:70px;right:70px;background:#fff;border:10px solid #111;box-shadow:14px 14px 0 #111;padding:40px;text-align:center;font:700 48px/1.5 Inter;animation:pp .35s both 1.2s}
.legal{color:#111;bottom:120px}
""",[
('data-impact="0.15"','''<div class="panel pink" style="top:150px;left:60px;right:60px;height:1150px;animation-delay:0s"><div class="cap" style="top:30px;left:30px">Un an plus tard…</div><div class="fig" style="top:420px;left:330px">🏠</div></div>
<div class="burst" style="top:240px;left:260px;animation-delay:.15s"></div><div class="bam" style="top:420px;left:270px;animation-delay:.15s">CRAC!</div>
<div class="bub" style="top:860px;left:120px;right:120px;animation-delay:1.1s">« Et la maison, on fait quoi ? »</div>'''),
('','''<div class="panel blue" style="top:150px;left:60px;right:60px;height:440px;animation-delay:.2s"><div class="cap" style="top:20px;left:20px">Convention d'indivision</div><div style="position:absolute;top:150px;left:40px;right:40px;font:400 100px/1.05 Anton;text-align:center;color:#fff;-webkit-text-stroke:5px #111;paint-order:stroke">PRÉPARÉE PAR<br>LE NOTAIRE ✍🏾</div></div>
<div class="panel" style="top:660px;left:60px;width:440px;height:620px;animation-delay:2.8s"><div class="cap" style="top:20px;left:20px">Qui garde ?</div><div class="fig" style="top:200px;left:100px">🔑</div></div>
<div class="panel pink" style="top:660px;right:60px;width:440px;height:620px;animation-delay:4.2s"><div class="cap" style="top:20px;left:20px">L'autre ?</div><div class="fig" style="top:200px;left:100px">💵</div></div>'''),
('','''<div class="burst" style="top:300px;left:260px;animation-delay:.1s"></div><div class="fig" style="top:440px;left:400px;font-size:240px;animation:pp .3s both .2s">🤝🏾</div>
<div class="bub" style="top:930px;left:100px;right:100px;animation-delay:.6s">Signez-la quand tout va bien !</div>'''),
('','<div class="panel" style="top:180px;left:60px;right:60px;height:700px"><div style="position:absolute;inset:60px;text-align:center;font:400 120px/1.05 Anton">ÉCRIS<br><span style="color:#e8112d">« PROTÈGE »</span><br>EN COMMENTAIRE</div></div><div class="info">'+INFO+'</div>'+LEGAL),
])
# ---------- v32 boîte-cadeau
page(32,"Cadeau — donation par acte notarié","boîte-cadeau — papier rayé rouge et blanc, gros ruban doré, couvercle qui saute, confettis, Fraunces + Inter","""
#stage{background:#fdf2e4;font-family:Inter,sans-serif;color:#3a1416}
"""+PP+"""
.gift{position:absolute;top:840px;left:50%;margin-left:-300px;width:600px;height:500px;background:repeating-linear-gradient(45deg,#d7263d 0 40px,#fff 40px 80px);border-radius:16px;box-shadow:0 30px 50px rgba(58,20,22,.3);animation:pp .4s cubic-bezier(.2,1.6,.4,1) both}
.gift::before{content:"";position:absolute;top:0;bottom:0;left:50%;width:90px;margin-left:-45px;background:#f2b705}
.lid{position:absolute;top:-110px;left:-30px;right:-30px;height:130px;background:repeating-linear-gradient(45deg,#b81d31 0 40px,#f5f5f5 40px 80px);border-radius:16px;box-shadow:0 10px 0 rgba(0,0,0,.1);animation:pop .6s cubic-bezier(.3,1.5,.5,1) both}
.lid::before{content:"";position:absolute;top:0;bottom:0;left:50%;width:90px;margin-left:-45px;background:#f2b705}
.lid::after{content:"🎀";position:absolute;top:-150px;left:50%;margin-left:-90px;font-size:180px}
@keyframes pop{0%{transform:none}50%{transform:translateY(-260px) rotate(-14deg)}100%{transform:translateY(-200px) rotate(-10deg)}}
.house{position:absolute;top:640px;left:0;right:0;text-align:center;font-size:220px;animation:fd .5s both}
.conf i{position:absolute;width:24px;height:40px;animation:cf 1.4s ease-out both}
@keyframes cf{from{transform:translate(0,0) rotate(0);opacity:1}to{transform:translate(var(--x),var(--y)) rotate(540deg);opacity:0}}
.ttl{position:absolute;top:140px;left:60px;right:60px;text-align:center;font:900 88px/1.05 Fraunces;animation:fd .4s both}
.ttl em{font-style:italic;color:#d7263d}
.letter{position:absolute;top:1160px;left:200px;right:200px;background:#fff;border:4px dashed #b9a28a;padding:24px;text-align:center;font:400 54px Caveat;color:#7a6a5a;transform:rotate(-4deg);animation:fd .4s both}
.x{position:absolute;top:1120px;left:0;right:0;text-align:center;font:900 200px/1 Inter;color:#d7263d;animation:pp .3s both}
.acte{position:absolute;top:440px;left:120px;right:120px;background:#fff;border-radius:16px;box-shadow:0 30px 50px rgba(58,20,22,.2);padding:60px 50px;text-align:center;font:900 76px/1.1 Fraunces;animation:fd .4s both}
.acte small{display:block;font:700 34px Inter;letter-spacing:.2em;color:#b9a28a;margin-bottom:24px}
.seal{position:absolute;top:900px;left:50%;margin-left:-130px;width:260px;height:260px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#e0485a,#9e1626);display:flex;align-items:center;justify-content:center;font:900 54px/1 Inter;color:#fff;text-align:center;box-shadow:0 14px 24px rgba(0,0,0,.3);animation:st .35s cubic-bezier(.2,1.8,.4,1) both}
@keyframes st{from{transform:scale(2.4) rotate(-20deg);opacity:0}to{transform:rotate(-8deg);opacity:1}}
.big{position:absolute;top:620px;left:60px;right:60px;text-align:center;font:900 140px/1 Fraunces;animation:pp .4s both}
.big em{font-style:italic;color:#d7263d}
#sig{bottom:60px;left:0;right:0;text-align:center;font:600 28px Inter;color:#9a7d6a}
#cap{top:1440px}
#cap .w{font:900 86px/1.05 Fraunces;color:#3a1416}
#cap .w.on{color:#d7263d;font-style:italic}
.info{position:absolute;top:940px;left:60px;right:60px;background:#fff;border-radius:24px;box-shadow:0 20px 40px rgba(58,20,22,.15);padding:40px;text-align:center;font:700 48px/1.55 Inter;animation:pp .35s both 1.2s}
.legal{color:#3a1416;bottom:120px}
""",[
('data-impact="0.5"','<div class="house" style="animation-delay:.6s">🏡</div><div class="gift"><div class="lid" style="animation-delay:.4s"></div></div><div class="conf">'+"".join(f'<i style="left:{x}px;top:820px;background:{c};--x:{dx}px;--y:{dy}px;animation-delay:.5s"></i>' for x,c,dx,dy in [(480,"#d7263d",-300,-400),(540,"#f2b705",-100,-500),(560,"#2e86ab",150,-480),(600,"#d7263d",320,-360),(520,"#f2b705",260,-200),(500,"#2e86ab",-260,-180)])+'</div><div class="ttl" style="animation-delay:1s">Donner ta maison<br><em>à ton enfant ?</em></div>'),
('','<div class="acte" style="animation-delay:.3s"><small>AU QUÉBEC</small>Donation<br>d\'un immeuble</div><div class="seal" style="animation-delay:2.2s">ACTE<br>NOTARIÉ</div><div class="letter" style="top:1250px;animation-delay:1.2s">simple lettre ✕</div>'),
('','<div class="big" style="animation-delay:.2s">Sinon,<br><em>elle ne<br>vaut rien.</em></div>'),
('','<div class="ttl" style="top:220px;font-size:116px">Écris<br><em>« PROTÈGE »</em><br>en commentaire</div><div class="info">'+INFO+'</div>'+LEGAL),
])
# ---------- v33 blocs de construction
def brick(x,y,w,c,d,txt=""):
    return f'<div class="br" style="left:{x}px;top:{y}px;width:{w}px;background:{c};animation-delay:{d}s">{txt}</div>'
page(33,"Blocs — administrateur pour enfant mineur","blocs de construction en plastique — couleurs primaires, tenons ronds, empilement, Archivo Black + Inter","""
#stage{background:#f4f1ea;font-family:Inter,sans-serif;color:#1b1b1b}
"""+PP+"""
.br{position:absolute;height:120px;border-radius:10px;box-shadow:inset 0 -14px 0 rgba(0,0,0,.18),0 8px 0 rgba(0,0,0,.12);display:flex;align-items:center;justify-content:center;font:400 46px 'Archivo Black';color:#fff;text-shadow:0 3px 0 rgba(0,0,0,.25);animation:drop .45s cubic-bezier(.3,1.5,.5,1) both}
.br::before{content:"";position:absolute;top:-30px;left:20px;right:20px;height:32px;background:radial-gradient(ellipse 34px 30px at 50% 100%,currentColor 0 98%,transparent 100%) 0 0/110px 32px repeat-x;color:inherit;filter:brightness(1);opacity:.0}
.br .st{position:absolute;top:-28px;width:70px;height:30px;border-radius:12px 12px 0 0;background:inherit;box-shadow:inset 0 -6px 0 rgba(0,0,0,.15)}
@keyframes drop{from{transform:translateY(-1700px)}to{transform:none}}
.ttl{position:absolute;top:140px;left:60px;right:60px;text-align:center;font:400 96px/1.02 'Archivo Black';animation:fd .4s both}
.ttl em{font-style:normal;color:#e3000b}
.kid{position:absolute;top:400px;left:0;right:0;text-align:center;font-size:260px;animation:pp .4s both}
.q{position:absolute;top:730px;left:60px;right:60px;text-align:center;font:400 104px/1 'Archivo Black';color:#0055bf;animation:pp .35s both}
.tag{position:absolute;background:#fff;border:6px solid #1b1b1b;border-radius:20px;padding:20px 30px;font:800 46px/1.2 Inter;animation:pp .35s both}
#sig{bottom:60px;left:0;right:0;text-align:center;font:700 28px Inter;color:#777}
#cap{top:1440px}
#cap .w{font:400 84px/1.05 'Archivo Black';color:#1b1b1b}
#cap .w.on{color:#e3000b}
.info{position:absolute;top:940px;left:60px;right:60px;background:#fff;border:6px solid #1b1b1b;border-radius:24px;padding:40px;text-align:center;font:700 48px/1.55 Inter;animation:pp .35s both 1.2s}
.legal{color:#1b1b1b;bottom:120px}
""",[
('data-impact="0.6"','<div class="ttl">TON ENFANT<br><em>HÉRITE</em></div><div class="kid" style="animation-delay:.1s">🧒🏾</div>'+brick(140,1140,380,"#e3000b",.4,"$$$")+brick(560,1140,380,"#0055bf",.55,"$$$")+brick(340,1010,400,"#ffcf00",.7,"$$$")+'<div class="q" style="animation-delay:1.4s">Qui gère ?</div>'),
('','<div class="ttl" style="font-size:84px">SANS PRÉCISION :<br><em>SON TUTEUR</em></div>'+brick(120,1180,840,"#0055bf",.4,"JUSQU'À 18 ANS")+'<div class="tag" style="top:430px;left:180px;right:180px;text-align:center;animation-delay:1.6s">🧑🏾 tuteur → gère ses biens</div>'+brick(220,1040,640,"#00a650",3.2,"ADMINISTRATEUR")+'<div class="tag" style="top:820px;left:150px;right:150px;text-align:center;background:#00a650;color:#fff;border-color:#00a650;animation-delay:4s">ta personne de confiance,<br>nommée dans ton testament</div>'),
('','<div class="ttl" style="top:300px;font-size:130px">CHOISIS<br><em>QUI.</em><br>ET COMMENT.</div>'+brick(120,1180,400,"#e3000b",.3)+brick(560,1180,400,"#ffcf00",.45)+brick(340,1050,400,"#00a650",.6)),
('','<div class="ttl" style="top:220px;font-size:120px">ÉCRIS<br><em>« PROTÈGE »</em><br>EN COMMENTAIRE</div><div class="info">'+INFO+'</div>'+LEGAL),
])
# ---------- v34 trousseau de clés
page(34,"Clés — résidence familiale","trousseau de clés en laiton sur cuir sombre, serrure, étiquette porte-clés, Fraunces + Inter","""
#stage{background:radial-gradient(900px 1200px at 50% 40%,#3a2a20,#120c08 80%);font-family:Inter,sans-serif;color:#f4e9d8}
"""+PP+"""
.ring{position:absolute;top:300px;left:50%;margin-left:-160px;width:320px;height:320px;border-radius:50%;border:22px solid #c9a34a;box-shadow:0 0 0 4px #7d5e1e inset,0 20px 40px rgba(0,0,0,.6);transform-origin:50% 0;animation:sw 1.6s ease-in-out infinite alternate}
@keyframes sw{from{transform:rotate(-8deg)}to{transform:rotate(8deg)}}
.key{position:absolute;top:240px;left:120px;font-size:280px;transform-origin:50% 0;filter:drop-shadow(0 20px 20px rgba(0,0,0,.6))}
.tagk{position:absolute;top:700px;left:50%;margin-left:-300px;width:600px;padding:40px;background:#f4e9d8;color:#2b1d14;border-radius:30px 30px 30px 30px;text-align:center;font:900 72px/1.05 Fraunces;box-shadow:0 30px 40px rgba(0,0,0,.5);transform:rotate(-4deg);animation:pp .4s both}
.tagk small{display:block;font:700 34px Inter;letter-spacing:.2em;color:#9a6b2f;margin-bottom:14px}
.sold{position:absolute;top:1080px;left:0;right:0;text-align:center;font:900 96px Fraunces;color:#ff5a4e;animation:pp .35s both}
.lock{position:absolute;top:330px;left:50%;margin-left:-230px;width:460px;height:420px;border-radius:50px;background:linear-gradient(#d7b45e,#9a7428);box-shadow:0 30px 50px rgba(0,0,0,.6);animation:pp .4s both}
.lock::before{content:"";position:absolute;top:-220px;left:80px;right:80px;height:280px;border:44px solid #b8bcc4;border-bottom:0;border-radius:150px 150px 0 0;z-index:-1}
.lock::after{content:"";position:absolute;top:140px;left:50%;margin-left:-40px;width:80px;height:150px;background:#2b1d14;border-radius:40px 40px 10px 10px}
.two{position:absolute;top:820px;left:60px;right:60px;text-align:center;font:900 84px/1.1 Fraunces;animation:fd .4s both}
.two em{font-style:italic;color:#e7c46f}
.big{position:absolute;top:520px;left:60px;right:60px;text-align:center;font:900 130px/1 Fraunces;animation:pp .4s both}
.big em{font-style:italic;color:#e7c46f}
#sig{bottom:60px;left:0;right:0;text-align:center;font:600 28px Inter;color:#a8927a}
#cap{top:1440px}
#cap .w{font:900 84px/1.05 Fraunces;color:#f4e9d8}
#cap .w.on{color:#e7c46f}
.info{position:absolute;top:940px;left:60px;right:60px;background:#f4e9d8;color:#2b1d14;border-radius:24px;padding:40px;text-align:center;font:700 48px/1.55 Inter;animation:pp .35s both 1.2s}
.legal{color:#f4e9d8;bottom:120px}
""",[
('data-impact="1.6"','<div class="ring"></div><div class="key" style="animation:sw 1.6s ease-in-out infinite alternate">🔑</div><div class="tagk" style="animation-delay:.2s"><small>MAISON</small>À MON NOM</div><div class="sold" style="animation-delay:1.6s">À VENDRE… seul ?</div>'),
('','<div class="lock" style="animation-delay:.2s"></div><div class="two" style="animation-delay:.8s">Mariés :<br><em>consentement</em><br>de ton époux</div><div class="two" style="top:1180px;font-size:60px;animation-delay:3.4s">pour vendre 🏷️ · pour hypothéquer 📝</div>'),
('','<div class="big" style="animation-delay:.2s">Elle protège<br><em>toute</em><br>la famille 🏡</div>'),
('','<div class="big" style="top:220px;font-size:110px">Écris<br><em>« PROTÈGE »</em><br>en commentaire</div><div class="info">'+INFO+'</div>'+LEGAL),
])
# ---------- v35 pancarte immobilière
page(35,"Pancarte — premier achat de maison","pancarte immobilière plantée dans la pelouse — « À VENDRE » qui bascule en « VENDU », ciel bleu, maison en aplats, Bebas Neue + Inter","""
#stage{background:linear-gradient(#8fd3ff 0 62%,#5cbf5a 62%);font-family:Inter,sans-serif;color:#1b2a3a}
"""+PP+"""
.sun{position:absolute;top:120px;right:120px;width:180px;height:180px;border-radius:50%;background:#ffd23f;box-shadow:0 0 80px #ffd23f}
.house{position:absolute;top:420px;left:520px;width:440px;height:360px;background:#f4ede1;box-shadow:0 20px 0 rgba(0,0,0,.08)}
.house::before{content:"";position:absolute;top:-200px;left:-40px;right:-40px;height:200px;background:#c0392b;clip-path:polygon(50% 0,100% 100%,0 100%)}
.house::after{content:"";position:absolute;bottom:0;left:170px;width:100px;height:170px;background:#7a4a2a}
.win{position:absolute;top:60px;width:90px;height:90px;background:#8fd3ff;border:8px solid #fff}
.post{position:absolute;top:640px;left:200px;width:26px;height:560px;background:#7a4a2a}
.sign{position:absolute;top:660px;left:70px;width:440px;height:280px;background:#fff;border:12px solid #d7263d;border-radius:16px;display:flex;align-items:center;justify-content:center;flex-direction:column;font:400 110px/1 'Bebas Neue';color:#d7263d;transform-origin:50% 0;box-shadow:0 20px 30px rgba(0,0,0,.2);animation:sw 1.6s ease-in-out infinite alternate}
.sign small{font:700 30px Inter;color:#1b2a3a;letter-spacing:.1em}
@keyframes sw{from{transform:rotate(-3deg)}to{transform:rotate(3deg)}}
.sold{position:absolute;top:720px;left:60px;width:460px;background:#1b2a3a;color:#ffd23f;text-align:center;font:400 110px/1.1 'Bebas Neue';transform:rotate(-12deg);animation:st .35s cubic-bezier(.2,1.8,.4,1) both}
@keyframes st{from{transform:scale(2.4) rotate(-12deg);opacity:0}to{transform:rotate(-12deg);opacity:1}}
.ttl{position:absolute;top:120px;left:60px;right:300px;font:400 104px/1 'Bebas Neue';color:#1b2a3a;animation:fd .4s both}
.ttl em{font-style:normal;color:#d7263d}
.chk{position:absolute;left:60px;right:60px;background:#fff;border-radius:20px;padding:26px 34px;font:800 48px/1.2 Inter;box-shadow:0 12px 0 rgba(0,0,0,.12);animation:fd .4s both}
.chk b{color:#2e9e4f;margin-right:16px}
.big{position:absolute;top:520px;left:60px;right:60px;text-align:center;font:400 170px/1 'Bebas Neue';color:#1b2a3a;animation:pp .4s both}
.big em{font-style:normal;color:#d7263d}
#sig{bottom:60px;left:0;right:0;text-align:center;font:700 28px Inter;color:#1b4a1a}
#cap{top:1440px}
#cap .w{font:400 104px/1 'Bebas Neue';color:#fff;text-shadow:0 6px 0 rgba(0,0,0,.35)}
#cap .w.on{color:#ffd23f}
.info{position:absolute;top:960px;left:60px;right:60px;background:#fff;border-radius:24px;padding:40px;text-align:center;font:700 48px/1.55 Inter;box-shadow:0 12px 0 rgba(0,0,0,.12);animation:pp .35s both 1.2s}
.legal{color:#1b2a3a;bottom:120px}
""",[
('data-impact="1.3"','<div class="sun"></div><div class="house"><div class="win" style="left:50px"></div><div class="win" style="right:50px"></div></div><div class="post"></div><div class="sign">À VENDRE<small>PREMIÈRE MAISON</small></div><div class="sold" style="animation-delay:1.3s">VENDU !</div><div class="ttl">Ta première<br><em>maison ?</em></div>'),
('','<div class="sun"></div><div class="ttl" style="right:60px">Le notaire<br><em>vérifie avant les clés</em></div><div class="chk" style="top:520px;animation-delay:.8s"><b>✓</b>Le vendeur est bien le propriétaire</div><div class="chk" style="top:720px;animation-delay:2.6s"><b>✓</b>Pas de mauvaise surprise au registre foncier</div><div class="chk" style="top:980px;animation-delay:4.6s"><b>✓</b>Il publie ton acte de vente</div>'),
('','<div class="sun"></div><div class="big" style="animation-delay:.2s">Ta maison,<br><em>bien à toi</em> 🔑</div>'),
('','<div class="sun"></div><div class="ttl" style="top:220px;right:60px;text-align:center;font-size:130px">Écris<br><em>« PROTÈGE »</em><br>en commentaire</div><div class="info">'+INFO+'</div>'+LEGAL),
])
