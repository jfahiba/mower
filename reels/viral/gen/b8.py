from common import *
INFO='Me Carenne Ahiba · Lexia Notaires<br>📞 514-303-3272<br>info@lexianotaires.ca'
PP="@keyframes pp{from{transform:scale(.3);opacity:0}to{transform:none;opacity:1}}@keyframes fd{from{opacity:0;transform:translateY(40px)}to{opacity:1;transform:none}}"
# ---------- v46 origami
page(46,"Origami — héritage et divorce","origami en papier plié — facettes triangulaires, ombres douces, fond papier crème, Fraunces + Inter","""
#stage{background:#f3ece0;font-family:Inter,sans-serif;color:#2b2420}
"""+PP+"""
.tri{position:absolute;width:0;height:0;animation:fold .5s cubic-bezier(.3,1.4,.5,1) both;transform-origin:center}
@keyframes fold{from{transform:rotateY(90deg) scale(.6);opacity:0}to{transform:none;opacity:1}}
.crane{position:absolute;top:360px;left:50%;margin-left:-330px;width:660px;height:560px}
.crane i{position:absolute;inset:0;animation:fold .5s cubic-bezier(.3,1.4,.5,1) both}
.ttl{position:absolute;top:130px;left:60px;right:60px;text-align:center;font:900 82px/1.05 Fraunces;animation:fd .4s both}
.ttl em{font-style:italic;color:#d1495b}
.tear{position:absolute;top:400px;left:50%;width:10px;margin-left:-5px;height:600px;background:repeating-linear-gradient(#d1495b 0 30px,transparent 30px 50px);transform-origin:top;animation:tr .6s both}
@keyframes tr{from{transform:scaleY(0)}to{transform:none}}
.half{position:absolute;top:1050px;width:440px;text-align:center;font:900 64px/1.05 Fraunces;animation:fd .4s both}
.badge{position:absolute;left:90px;right:90px;background:#fff;border-radius:20px;padding:34px;text-align:center;font:800 54px/1.2 Inter;box-shadow:0 14px 0 #e2d6c3;animation:fd .4s both}
.badge b{color:#2e86ab}
.big{position:absolute;top:980px;left:60px;right:60px;text-align:center;font:900 130px/1 Fraunces;animation:pp .4s both}
#sig{bottom:60px;left:0;right:0;text-align:center;font:600 28px Inter;color:#8a7c6c}
#cap{top:1440px}
#cap .w{font:900 86px/1.05 Fraunces;color:#2b2420}
#cap .w.on{color:#d1495b;font-style:italic}
.info{position:absolute;top:940px;left:60px;right:60px;background:#fff;border-radius:24px;box-shadow:0 14px 0 #e2d6c3;padding:40px;text-align:center;font:700 48px/1.55 Inter;animation:pp .35s both 1.2s}
.legal{color:#2b2420;bottom:120px}
""",[
('data-impact="0.5"','''<div class="crane"><i style="background:#d1495b;clip-path:polygon(50% 20%,0 70%,50% 60%);animation-delay:.05s"></i><i style="background:#a83246;clip-path:polygon(50% 20%,100% 70%,50% 60%);animation-delay:.15s"></i><i style="background:#e5737f;clip-path:polygon(50% 60%,20% 100%,80% 100%);animation-delay:.25s"></i><i style="background:#8e2a3b;clip-path:polygon(0 70%,0 30%,25% 52%);animation-delay:.35s"></i><i style="background:#f08a95;clip-path:polygon(100% 70%,100% 15%,75% 52%);animation-delay:.45s"></i></div>
<div class="tear" style="animation-delay:.5s"></div><div class="ttl" style="animation-delay:.8s">Tu hérites… puis tu divorces.<br><em>Ton ex prend la moitié ?</em></div>'''),
('','<div class="ttl">En général, <em>non.</em></div><div class="crane" style="top:300px;transform:scale(.7)"><i style="background:#2e86ab;clip-path:polygon(50% 20%,0 70%,50% 60%)"></i><i style="background:#1f6a8a;clip-path:polygon(50% 20%,100% 70%,50% 60%);animation-delay:.1s"></i><i style="background:#5aa9c9;clip-path:polygon(50% 60%,20% 100%,80% 100%);animation-delay:.2s"></i></div><div class="badge" style="top:820px;animation-delay:1.4s">🎁 Biens reçus par <b>succession</b> ou <b>donation</b></div><div class="badge" style="top:1060px;animation-delay:3s;background:#2e86ab;color:#fff;box-shadow:0 14px 0 #1f6a8a">exclus du partage du patrimoine familial</div>'),
('','<div class="crane" style="top:320px;transform:scale(.8)"><i style="background:#d1495b;clip-path:polygon(50% 20%,0 70%,50% 60%)"></i><i style="background:#a83246;clip-path:polygon(50% 20%,100% 70%,50% 60%);animation-delay:.1s"></i><i style="background:#e5737f;clip-path:polygon(50% 60%,20% 100%,80% 100%);animation-delay:.2s"></i></div><div class="big" style="animation-delay:.3s">Garde les<br><em style="color:#d1495b;font-style:italic">preuves.</em> 📁</div>'),
('','<div class="ttl" style="top:220px;font-size:116px">Écris<br><em>« PROTÈGE »</em><br>en commentaire</div><div class="info">'+INFO+'</div>'+LEGAL),
])
# ---------- v47 blueprint
page(47,"Plan d'architecte — changer de régime","plan d'architecte bleu — grille blanche fine, traits techniques, cotes, tampon de révision, JetBrains Mono + Oswald","""
#stage{background:#0f4c9c;font-family:'JetBrains Mono',monospace;color:#eaf2ff}
"""+PP+"""
.grid{position:absolute;inset:0;background:linear-gradient(rgba(255,255,255,.12) 1px,transparent 1px) 0 0/40px 40px,linear-gradient(90deg,rgba(255,255,255,.12) 1px,transparent 1px) 0 0/40px 40px,linear-gradient(rgba(255,255,255,.22) 2px,transparent 2px) 0 0/200px 200px,linear-gradient(90deg,rgba(255,255,255,.22) 2px,transparent 2px) 0 0/200px 200px}
svg{position:absolute;inset:0}
.dr{fill:none;stroke:#fff;stroke-width:8;stroke-dasharray:4000;stroke-dashoffset:4000;animation:dr 1.6s ease-out both}
.th{stroke-width:4;stroke-dasharray:14 10;animation:none;stroke-dashoffset:0;opacity:.7}
@keyframes dr{to{stroke-dashoffset:0}}
.ttl{position:absolute;top:120px;left:60px;right:60px;font:700 92px/1.02 Oswald;text-transform:uppercase;animation:fd .4s both}
.ttl em{font-style:normal;color:#ffd84d}
.lbl{position:absolute;font:700 40px 'JetBrains Mono';background:#0f4c9c;padding:6px 14px;border:3px solid #fff;animation:fd .3s both}
.stamp{position:absolute;border:10px solid #ffd84d;color:#ffd84d;padding:20px 34px;font:700 76px/1.05 Oswald;text-transform:uppercase;transform:rotate(-8deg);animation:st .35s cubic-bezier(.2,1.8,.4,1) both;background:rgba(15,76,156,.85)}
@keyframes st{from{transform:scale(2.4) rotate(-8deg);opacity:0}to{transform:rotate(-8deg);opacity:1}}
.cart{position:absolute;right:50px;bottom:520px;width:520px;border:4px solid #fff;font:500 30px/1.5 'JetBrains Mono';background:#0f4c9c}
.cart div{border-top:2px solid #fff;padding:6px 16px}.cart div:first-child{border:0;font-weight:800}
#sig{bottom:60px;left:0;right:0;text-align:center;font:600 28px 'JetBrains Mono';color:#a9c6ef}
#cap{top:1460px}
#cap .w{font:700 92px/1.02 Oswald;color:#fff;text-transform:uppercase}
#cap .w.on{color:#ffd84d}
.info{position:absolute;top:960px;left:60px;right:60px;border:4px solid #fff;padding:40px;text-align:center;font:700 46px/1.55 'JetBrains Mono';background:#0f4c9c;animation:pp .35s both 1.2s}
.legal{color:#fff;bottom:120px}
""",[
('data-impact="1.2"','''<div class="grid"></div><svg viewBox="0 0 1080 1920"><path class="dr" d="M200 1100 V650 L540 400 L880 650 V1100 Z M440 1100 V880 H640 V1100"/><path class="dr th" d="M140 1180 H940 M140 1160 V1200 M940 1160 V1200"/></svg>
<div class="lbl" style="top:1210px;left:420px;animation-delay:1s">RÉGIME : ???</div><div class="ttl">Déjà mariés ?</div><div class="stamp" style="top:640px;left:240px;animation-delay:1.2s">PAS COULÉ<br>DANS LE BÉTON</div>'''),
('','''<div class="grid"></div><svg viewBox="0 0 1080 1920"><path class="dr" d="M200 1100 V650 L540 400 L880 650 V1100 Z" style="opacity:.35"/><path class="dr" d="M200 1100 V650 H880 V1100 Z M200 650 L540 450 L880 650" style="stroke:#ffd84d;animation-delay:1.4s"/></svg>
<div class="ttl">Changer de régime<br><em>pendant le mariage</em></div><div class="lbl" style="top:1140px;left:120px;animation-delay:3s;border-color:#ffd84d;color:#ffd84d">✎ par contrat de mariage notarié</div>'''),
('','<div class="grid"></div><div class="stamp" style="top:620px;left:150px;font-size:110px;animation-delay:.2s">LE PLAN<br>PEUT CHANGER</div><div class="cart"><div>RÉVISION</div><div>v2 · chez le notaire</div><div>approuvé : vous deux</div></div>'),
('','<div class="grid"></div><div class="ttl" style="top:220px;font-size:116px;text-align:center">Écris<br><em>« PROTÈGE »</em><br>en commentaire</div><div class="info">'+INFO+'</div>'+LEGAL),
])
# ---------- v48 vinyle
page(48,"Vinyle — modifier son testament","platine vinyle — disque noir qui tourne, étiquette orange, bras de lecture, ambiance lounge violette, Monoton + Inter","""
#stage{background:radial-gradient(900px 1200px at 50% 40%,#3b1f5c,#120820 80%);font-family:Inter,sans-serif;color:#fff}
"""+PP+"""
.deck{position:absolute;top:360px;left:60px;right:60px;height:820px;border-radius:40px;background:linear-gradient(#2a2a30,#17171b);box-shadow:0 40px 80px rgba(0,0,0,.6)}
.rec{position:absolute;top:80px;left:60px;width:660px;height:660px;border-radius:50%;background:repeating-radial-gradient(circle,#111 0 4px,#1d1d1d 4px 8px);box-shadow:0 0 0 10px #0a0a0a;animation:spin 1.8s linear infinite}
.rec::before{content:"";position:absolute;inset:0;border-radius:50%;background:conic-gradient(from 30deg,transparent 0 40deg,rgba(255,255,255,.12) 50deg,transparent 60deg 220deg,rgba(255,255,255,.08) 230deg,transparent 240deg)}
.lab{position:absolute;top:50%;left:50%;width:240px;height:240px;margin:-120px;border-radius:50%;background:#ff7a1a;display:flex;align-items:center;justify-content:center;text-align:center;font:800 30px/1.1 Inter;color:#2a1200}
@keyframes spin{to{transform:rotate(360deg)}}
.arm{position:absolute;top:60px;right:70px;width:30px;height:520px;background:linear-gradient(90deg,#bbb,#eee,#999);border-radius:15px;transform-origin:50% 30px;animation:arm .8s ease-out both}
.arm::after{content:"";position:absolute;bottom:-20px;left:-20px;width:70px;height:90px;background:#ddd;border-radius:10px}
@keyframes arm{from{transform:rotate(-30deg)}to{transform:rotate(18deg)}}
.ttl{position:absolute;top:110px;left:40px;right:40px;text-align:center;font:400 84px/1.15 Monoton;word-spacing:.35em;color:#ffb36b;text-shadow:0 0 20px #ff7a1a;animation:fd .5s both}
.track{position:absolute;left:80px;right:80px;background:rgba(255,255,255,.08);border-left:10px solid #ff7a1a;padding:24px 34px;font:700 52px/1.2 Inter;animation:fd .4s both}
.track small{display:block;font:500 36px Inter;color:#d6c3ef}
.big{position:absolute;top:1150px;left:40px;right:40px;text-align:center;font:400 92px/1.1 Monoton;word-spacing:.35em;color:#ffb36b;text-shadow:0 0 20px #ff7a1a;animation:pp .4s both}
#sig{bottom:60px;left:0;right:0;text-align:center;font:600 28px Inter;color:#b9a3d6}
#cap{top:1440px}
#cap .w{font:900 84px/1.05 Inter;color:#fff}
#cap .w.on{color:#ff7a1a}
.info{position:absolute;top:960px;left:60px;right:60px;background:#2a2a30;border:4px solid #ff7a1a;border-radius:24px;padding:40px;text-align:center;font:700 48px/1.55 Inter;animation:pp .35s both 1.2s}
.legal{color:#fff;bottom:120px}
""",[
('data-impact="0.8"','<div class="deck"><div class="rec"><div class="lab">TESTAMENT<br>version<br>2015</div></div><div class="arm"></div></div><div class="ttl" style="animation-delay:.9s">pas gravé<br>pour toujours</div>'),
('','<div class="ttl">tant que tu es apte</div><div class="track" style="top:420px;animation-delay:.5s">♪ 01 · Le modifier<small>nouveau bébé, séparation…</small></div><div class="track" style="top:680px;animation-delay:2s">♪ 02 · En faire un nouveau<small>une nouvelle version</small></div><div class="track" style="top:940px;animation-delay:3.4s">♪ 03 · À tout moment<small>⏱️</small></div>'),
('','<div class="deck" style="top:300px;height:820px"><div class="rec"><div class="lab">NOUVELLE<br>VERSION</div></div><div class="arm" style="animation:none;transform:rotate(18deg)"></div></div><div class="big" style="animation-delay:.3s">change de disque</div>'),
('','<div class="ttl" style="top:220px;font-size:96px">écris<br>« protège »<br>en commentaire</div><div class="info">'+INFO+'</div>'+LEGAL),
])
# ---------- v49 bracelet de naissance
page(49,"Bracelet de naissance — déclaration","maternité — bracelet d'hôpital pour bébé, fond pastel bleu et rose, formulaire de naissance, stylo, Caveat + Inter","""
#stage{background:linear-gradient(160deg,#cfe8ff,#ffe0ec);font-family:Inter,sans-serif;color:#23324a}
"""+PP+"""
.band{position:absolute;top:500px;left:60px;right:60px;height:220px;background:#fff;border-radius:110px;box-shadow:0 20px 40px rgba(35,50,74,.18);display:flex;align-items:center;padding:0 60px;gap:30px;animation:pp .45s cubic-bezier(.2,1.6,.4,1) both}
.band .snap{width:90px;height:90px;border-radius:50%;background:#ff8fb1;box-shadow:inset 0 -8px 0 rgba(0,0,0,.12)}
.band .t{font:700 46px/1.2 Inter}.band .t b{display:block;font:400 64px Caveat;color:#2c6fd1}
.baby{position:absolute;top:840px;left:0;right:0;text-align:center;font-size:220px;animation:pp .4s both}
.ttl{position:absolute;top:150px;left:60px;right:60px;text-align:center;font:900 84px/1.05 Inter;letter-spacing:-.02em;animation:fd .4s both}
.ttl em{font-style:normal;color:#2c6fd1}
.form{position:absolute;top:420px;left:80px;right:80px;background:#fff;border-radius:24px;padding:50px;box-shadow:0 20px 40px rgba(35,50,74,.18);animation:fd .4s both}
.form h4{font:800 46px Inter;color:#2c6fd1;margin-bottom:30px}
.row{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:3px solid #d6e2f2;padding:22px 0;font:600 44px Inter}
.row b{font:400 70px Caveat;color:#23324a}
.sigl{font:400 90px Caveat;color:#2c6fd1;clip-path:inset(0 100% 0 0);animation:wr 1.2s steps(14) both}
@keyframes wr{to{clip-path:inset(0 0 0 0)}}
.warn{position:absolute;top:1170px;left:80px;right:80px;background:#ff8fb1;color:#fff;border-radius:20px;padding:26px;text-align:center;font:800 46px/1.2 Inter;animation:fd .4s both}
.big{position:absolute;top:600px;left:60px;right:60px;text-align:center;font:400 170px/1 Caveat;color:#2c6fd1;animation:pp .4s both}
#sig{bottom:60px;left:0;right:0;text-align:center;font:600 28px Inter;color:#6a7c96}
#cap{top:1440px}
#cap .w{font:900 82px/1.05 Inter;color:#23324a;letter-spacing:-.02em}
#cap .w.on{color:#2c6fd1}
.info{position:absolute;top:940px;left:60px;right:60px;background:#fff;border-radius:24px;box-shadow:0 20px 40px rgba(35,50,74,.18);padding:40px;text-align:center;font:700 48px/1.55 Inter;animation:pp .35s both 1.2s}
.legal{color:#23324a;bottom:120px}
""",[
('data-impact="0.15"','<div class="band"><div class="snap"></div><div class="t">BÉBÉ · née aujourd\'hui<b>Père : ______ ?</b></div></div><div class="baby" style="animation-delay:.3s">👶🏾</div><div class="ttl" style="animation-delay:.9s">Papa pas marié ?<br><em>Ta signature compte.</em></div>'),
('','<div class="ttl" style="font-size:72px">Parents <em>pas mariés</em></div><div class="form" style="animation-delay:.4s"><h4>Déclaration de naissance</h4><div class="row">Mère <b>✓ signé</b></div><div class="row">Père <span class="sigl" style="animation-delay:2.4s">Moussa D.</span></div></div><div class="warn" style="animation-delay:3.8s">Sans sa signature, il n\'est pas inscrit comme parent</div>'),
('','<div class="big" style="animation-delay:.2s">Signe,<br>dès la<br>naissance ✍🏾</div>'),
('','<div class="ttl" style="top:220px;font-size:110px">Écris<br><em>« PROTÈGE »</em><br>en commentaire</div><div class="info">'+INFO+'</div>'+LEGAL),
])
# ---------- v50 machine à écrire
page(50,"Machine à écrire — témoin du testament","machine à écrire ancienne — feuille qui sort, frappe lettre par lettre, encre rouge, IBM Plex Mono + Instrument Serif","""
#stage{background:radial-gradient(900px 1200px at 50% 30%,#4a3a2a,#17110b 80%);font-family:'IBM Plex Mono',monospace;color:#2a2018}
"""+PP+"""
.paper{position:absolute;top:120px;left:130px;right:130px;height:1060px;background:#f6f0e2;box-shadow:0 30px 60px rgba(0,0,0,.6);padding:80px 70px;font:500 46px/1.5 'IBM Plex Mono';animation:feed .8s steps(8) both}
@keyframes feed{from{transform:translateY(400px)}to{transform:none}}
.mach{position:absolute;left:30px;right:30px;top:1100px;height:300px;background:linear-gradient(#2b2b2b,#111);border-radius:50px 50px 20px 20px;box-shadow:0 30px 60px rgba(0,0,0,.7)}
.mach::before{content:"";position:absolute;top:-40px;left:60px;right:60px;height:60px;background:#3a3a3a;border-radius:30px}
.keys{position:absolute;top:110px;left:60px;right:60px;display:grid;grid-template-columns:repeat(10,1fr);gap:14px}
.keys i{height:60px;border-radius:50%;background:#e8e2d0;box-shadow:0 6px 0 #888}
.ty{white-space:nowrap;overflow:hidden;width:0;animation:ty steps(26) both}
@keyframes ty{to{width:100%}}
.red{color:#c3201b}
.x{position:absolute;font:900 140px 'Instrument Serif';color:#c3201b;animation:pp .3s steps(2) both}
.ok{position:absolute;bottom:90px;left:70px;right:70px;border:6px solid #2e7d32;color:#2e7d32;padding:20px;text-align:center;font:700 48px 'IBM Plex Mono';transform:rotate(-3deg);animation:pp .35s both}
#sig{bottom:60px;left:0;right:0;text-align:center;font:400 34px 'Instrument Serif';color:#c9b79c}
#cap{top:1460px}
#cap .w{font:400 96px/1 'Instrument Serif';color:#f6f0e2}
#cap .w.on{color:#ff6a5e;font-style:italic}
.info{position:absolute;top:880px;left:60px;right:60px;background:#f6f0e2;padding:40px;text-align:center;font:600 46px/1.55 'IBM Plex Mono';box-shadow:0 20px 40px rgba(0,0,0,.5);animation:pp .35s both 1.2s}
.legal{color:#f6f0e2;bottom:120px}
""",[
('data-impact="1.6"','<div class="paper"><div class="ty" style="animation-delay:.6s;animation-duration:.6s">TESTAMENT</div><br><div class="ty" style="animation-delay:1.1s;animation-duration:.5s">Témoin : mon frère</div><div class="ty red" style="animation-delay:1.6s;animation-duration:.4s">⚠ ATTENTION</div></div><div class="mach"><div class="keys">'+'<i></i>'*20+'</div></div>'),
('','<div class="paper" style="animation:none"><div class="ty" style="animation-duration:.6s">Testament devant témoins</div><br><div class="ty" style="animation-delay:1.2s;animation-duration:.6s">Legs au témoin : 5 000 $</div><div class="x" style="top:330px;left:520px;animation-delay:2.4s">✕</div><div class="ty red" style="animation-delay:2.6s;animation-duration:.6s">→ peut être annulé</div><div class="ok" style="animation-delay:4.4s">✓ LE TESTAMENT RESTE VALIDE</div></div><div class="mach"><div class="keys">'+'<i></i>'*20+'</div></div>'),
('','<div class="paper" style="animation:none"><div style="font:400 120px/1.05 \'Instrument Serif\';margin-top:180px;text-align:center" class="ty">Témoins</div><div style="font:italic 400 120px/1.05 \'Instrument Serif\';text-align:center;animation-delay:.5s" class="ty red">neutres.</div></div><div class="mach"><div class="keys">'+'<i></i>'*20+'</div></div>'),
('','<div class="paper" style="height:680px;animation:none"><div style="font:400 100px/1.1 \'Instrument Serif\';text-align:center;margin-top:40px">Écris<br>« PROTÈGE »<br><i>en commentaire</i></div></div><div class="info">'+INFO+'</div>'+LEGAL),
])
