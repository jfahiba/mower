from common import *
# ---------- v11 météo
page(11,"Alerte météo — régime matrimonial","bulletin météo télé — bleu studio, carte, nuages d'orage, bandeau rouge d'alerte, Oswald + Inter","""
#stage{background:linear-gradient(#0a3d91,#0b5cc7 55%,#3fa0ff);font-family:Inter,sans-serif;color:#fff}
.flash{position:absolute;inset:0;background:#fff;animation:fl .5s steps(1) both;z-index:30}
@keyframes fl{0%{opacity:.9}20%{opacity:0}40%{opacity:.6}60%,100%{opacity:0}}
.alert{position:absolute;top:150px;left:0;right:0;background:#e3122a;font:700 78px Oswald;text-align:center;padding:18px 0;letter-spacing:.06em;animation:sl .4s cubic-bezier(.2,1.4,.4,1) both;box-shadow:0 10px 30px rgba(0,0,0,.4)}
@keyframes sl{from{transform:translateX(-1100px)}to{transform:none}}
.map{position:absolute;top:340px;left:60px;right:60px;height:760px;border-radius:40px;background:linear-gradient(135deg,#2e8b57,#3cb371 40%,#2e8b57);overflow:hidden;box-shadow:inset 0 0 0 6px rgba(255,255,255,.4)}
.map::before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(45deg,rgba(255,255,255,.06) 0 20px,transparent 20px 40px)}
.cl{position:absolute;font-size:200px;animation:drift 4s ease-in-out infinite alternate}
@keyframes drift{to{transform:translateX(60px)}}
.bolt{position:absolute;font-size:170px;animation:bl .5s steps(2) infinite}
@keyframes bl{50%{opacity:0}}
.pin{position:absolute;left:50%;top:430px;margin-left:-110px;width:220px;text-align:center;font:700 40px Oswald;background:#fff;color:#0a3d91;border-radius:20px;padding:10px;animation:pp .4s cubic-bezier(.2,1.8,.4,1) both}
@keyframes pp{from{transform:scale(0)}to{transform:none}}
.two{position:absolute;top:340px;left:60px;right:60px;display:flex;gap:30px}
.two div{flex:1;border-radius:36px;padding:40px 20px;text-align:center;font:700 54px/1.1 Oswald;animation:pp .4s both}
.two span{display:block;font-size:170px;margin-bottom:20px}
.card{position:absolute;top:900px;left:60px;right:60px;background:rgba(255,255,255,.95);color:#0a3d91;border-radius:36px;padding:40px;font:700 56px/1.2 Inter;animation:up .4s both}
.card em{font-style:normal;color:#e3122a}
@keyframes up{from{opacity:0;transform:translateY(60px)}to{opacity:1;transform:none}}
.umb{position:absolute;top:360px;left:0;right:0;text-align:center;font-size:420px;animation:pp .5s cubic-bezier(.2,1.6,.4,1) both}
.big{position:absolute;top:900px;left:60px;right:60px;text-align:center;font:700 120px/1 Oswald;text-transform:uppercase;animation:up .4s both}
#sig{bottom:60px;left:0;right:0;text-align:center;font:600 30px Inter;color:#e6f0ff}
#cap{top:1440px}
#cap .w{font:700 82px/1.1 Oswald;color:#fff;text-transform:uppercase;text-shadow:0 6px 0 #062a66}
#cap .w.on{color:#ffd23f}
.cta{position:absolute;top:340px;left:60px;right:60px;text-align:center;font:700 130px/1 Oswald;text-transform:uppercase;animation:up .4s both .1s}
.cta em{font-style:normal;color:#ffd23f}
.info{position:absolute;top:900px;left:60px;right:60px;background:#fff;color:#0a3d91;border-radius:36px;padding:44px;text-align:center;font:700 50px/1.55 Inter;animation:up .4s both 1.2s}
.legal{color:#fff;bottom:120px}
""",[
('data-impact="0.1"','''<div class="flash"></div><div class="alert">⚠ ALERTE MÉTÉO</div>
<div class="map"><div class="cl" style="top:60px;left:60px">⛈️</div><div class="cl" style="top:250px;left:500px;animation-delay:-1s">🌩️</div><div class="bolt" style="top:330px;left:180px">⚡</div>
<div class="pin" style="animation-delay:1.2s">COUPLES<br>MARIÉS<br>AU PAYS</div></div>'''),
('','''<div class="alert" style="animation:none">PRÉVISIONS</div>
<div class="two"><div style="background:#ffb547;color:#7a3b00;animation-delay:.2s"><span>☀️</span>MARIÉS<br>AU PAYS</div><div style="background:#e8f4ff;color:#0a3d91;animation-delay:.8s"><span>❄️</span>INSTALLÉS<br>AU QUÉBEC</div></div>
<div class="card" style="animation-delay:2.4s">Votre régime matrimonial suit <em>souvent la loi de votre domicile</em> au moment du mariage.</div>'''),
('','''<div class="umb">☂️</div><div class="big" style="animation-delay:.5s">Faites-le<br>vérifier</div>'''),
('','''<div class="cta">Écris<br><em>« PROTÈGE »</em><br>en commentaire</div><div class="info">Me Carenne Ahiba · Lexia Notaires<br>📞 514-303-3272<br>info@lexianotaires.ca</div>'''+LEGAL),
])
# ---------- v12 swipe
page(12,"Swipe — convention de vie commune","appli de rencontre (générique) — rose corail, cartes de profil, cœurs, swipe, Fraunces italique + Inter","""
#stage{background:linear-gradient(160deg,#ff5f6d,#ffc371);font-family:Inter,sans-serif;color:#2b0f1a}
.phone{position:absolute;top:150px;left:90px;right:90px;bottom:430px;background:#fff;border-radius:70px;box-shadow:0 40px 80px rgba(120,0,40,.35);overflow:hidden}
.bar{height:120px;display:flex;align-items:center;justify-content:center;font:700 italic 60px Fraunces;color:#ff4f6d}
.pc{position:absolute;top:140px;left:40px;right:40px;height:900px;border-radius:50px;background:linear-gradient(#ffd1dc,#ff8fa3);display:flex;flex-direction:column;justify-content:flex-end;padding:50px;box-shadow:0 20px 40px rgba(0,0,0,.15)}
.pc .em{position:absolute;top:120px;left:0;right:0;text-align:center;font-size:300px}
.pc b{font:700 italic 80px/1 Fraunces;color:#fff;text-shadow:0 4px 20px rgba(0,0,0,.25)}
.pc span{font:600 40px Inter;color:#fff}
.sw{animation:sw .6s cubic-bezier(.5,0,.3,1) both}
@keyframes sw{to{transform:translateX(1200px) rotate(30deg)}}
.like{position:absolute;top:200px;left:60px;font:900 90px Inter;color:#2ecc71;border:10px solid #2ecc71;border-radius:20px;padding:4px 24px;transform:rotate(-15deg);animation:pp .25s both}
@keyframes pp{from{transform:scale(2) rotate(-15deg);opacity:0}to{opacity:1;transform:rotate(-15deg)}}
.match{position:absolute;top:350px;left:0;right:0;text-align:center;font:700 italic 150px/1 Fraunces;color:#ff4f6d;text-shadow:0 0 0 #fff,6px 6px 0 #fff;z-index:5;animation:mt .5s cubic-bezier(.2,1.8,.4,1) both}
@keyframes mt{from{transform:scale(.2);opacity:0}to{transform:none;opacity:1}}
.hearts i{position:absolute;bottom:-100px;font-size:90px;font-style:normal;animation:rise 2.2s ease-out both}
@keyframes rise{to{transform:translateY(-2000px) rotate(20deg);opacity:0}}
.msg{position:absolute;top:560px;left:70px;right:70px;background:#fff;border-radius:40px;padding:40px;font:700 62px/1.15 Inter;text-align:center;box-shadow:0 20px 40px rgba(0,0,0,.15);animation:mt .4s both}
.warn{position:absolute;top:150px;left:70px;right:70px;background:#fff;border-radius:50px;padding:50px;box-shadow:0 30px 60px rgba(0,0,0,.2);animation:mt .45s both}
.warn h2{font:700 italic 70px/1 Fraunces;color:#ff4f6d;margin-bottom:24px}
.warn p{font:600 54px/1.3 Inter}
.warn em{font-style:normal;background:#ffe14d;padding:0 8px}
.ok{position:absolute;top:900px;left:70px;right:70px;background:#2b0f1a;color:#fff;border-radius:50px;padding:50px;text-align:center;font:700 italic 84px/1.05 Fraunces;animation:mt .45s both}
#sig{bottom:60px;left:0;right:0;text-align:center;font:700 30px Inter;color:#fff}
#cap{top:1530px}
#cap .w{font:900 76px/1.12 Inter;color:#fff;text-shadow:0 6px 18px rgba(150,0,50,.5)}
#cap .w.on{color:#2b0f1a}
.cta{position:absolute;top:240px;left:70px;right:70px;text-align:center;font:700 italic 130px/1 Fraunces;color:#fff;animation:mt .45s both .1s}
.info{position:absolute;top:900px;left:70px;right:70px;background:#fff;border-radius:50px;padding:44px;text-align:center;font:700 50px/1.55 Inter;animation:mt .4s both 1.2s}
.legal{color:#fff;bottom:120px}
""",[
('data-impact="0.75"','''<div class="phone"><div class="bar">match ♥</div>
<div class="pc" style="background:linear-gradient(#ffe0b3,#ffb36b)"><div class="em">🏠📦</div><b>Votre appart</b><span>Bail à deux noms ?</span></div>
<div class="pc sw" style="animation-delay:.7s"><div class="em">👩🏾‍❤️‍👨🏾</div><b>Vous deux</b><span>Prêts à emménager ensemble</span><div class="like" style="animation-delay:.45s">J'AIME</div></div></div>
<div class="match" style="animation-delay:1.2s">C'est un<br>match !</div>
<div class="hearts">'''+"".join(f'<i style="left:{x}px;animation-delay:{1.2+k*0.12:.2f}s">{h}</i>' for k,(x,h) in enumerate([(80,'💖'),(300,'❤️'),(520,'💕'),(760,'💗'),(920,'❤️'),(180,'💞'),(640,'💖')]))+'''</div>
<div class="msg" style="animation-delay:2.1s">Mais lis ça avant ⚠️</div>'''),
('','''<div class="warn" style="animation-delay:.2s"><h2>Conjoints de fait<br>sans enfant</h2><p>En cas de rupture :<br><em>pas de partage automatique</em> de vos biens.</p></div>'''),
('','''<div class="ok" style="animation-delay:.3s">Convention<br>de vie commune ✓</div>'''),
('','''<div class="cta">Écris<br>« PROTÈGE »<br>en commentaire</div><div class="info">Me Carenne Ahiba · Lexia Notaires<br>📞 514-303-3272<br>info@lexianotaires.ca</div>'''+LEGAL),
],sig="Lexia Notaires")
# ---------- v13 dominos
dom="".join(f'<div class="d" style="left:{60+k*100}px;animation-delay:{0.15+k*0.11:.2f}s"><span>{t}</span></div>' for k,t in enumerate(["MAISON","PAPIERS","IMPÔTS","DETTES","AUTO","MEUBLES","BIENS","FAMILLE","CHICANE","?"]))
page(13,"Dominos — liquidateur","dominos sur table de bois sombre — ivoire, noir, points rouges, chute en cascade, Archivo Black + Space Grotesk","""
#stage{background:radial-gradient(900px 700px at 50% 40%,#5a3a24,#1d120b 75%);font-family:'Space Grotesk',sans-serif;color:#f4ecdf}
.table{position:absolute;left:0;right:0;top:980px;height:30px;background:#3a2516;box-shadow:0 10px 30px #000}
.d{position:absolute;top:560px;width:80px;height:420px;background:linear-gradient(90deg,#fffaf0,#e8dcc6);border-radius:14px;box-shadow:6px 6px 0 #0006;transform-origin:100% 100%;animation:fall .35s cubic-bezier(.6,0,.9,.6) both;display:flex;align-items:center;justify-content:center}
.d span{writing-mode:vertical-rl;transform:rotate(180deg);font:400 40px 'Archivo Black';color:#1d120b;letter-spacing:.06em}
.d::before{content:"";position:absolute;top:50%;left:10px;right:10px;height:6px;background:#1d120b}
@keyframes fall{to{transform:rotate(68deg)}}
.t1{position:absolute;z-index:5;top:150px;left:60px;right:60px;font:400 104px/1 'Archivo Black';text-transform:uppercase;animation:up .35s both}
.t1 em{font-style:normal;color:#ff3b30}
@keyframes up{from{opacity:0;transform:translateY(60px)}to{opacity:1;transform:none}}
.who{position:absolute;top:560px;left:60px;right:60px;display:grid;grid-template-columns:repeat(3,1fr);gap:24px}
.who div{background:#fffaf0;color:#1d120b;border-radius:24px;padding:30px 10px;text-align:center;font:700 40px 'Space Grotesk';animation:up .35s both}
.who div span{display:block;font-size:110px}
.stop{position:absolute;top:500px;left:50%;margin-left:-70px;width:140px;height:520px;background:linear-gradient(90deg,#ff3b30,#c41e14);border-radius:18px;box-shadow:8px 8px 0 #0008;display:flex;align-items:center;justify-content:center;animation:up .4s cubic-bezier(.2,1.5,.4,1) both}
.stop span{writing-mode:vertical-rl;transform:rotate(180deg);font:400 54px 'Archivo Black';color:#fff;letter-spacing:.08em}
.lean{position:absolute;top:560px;width:80px;height:420px;background:#fffaf0;border-radius:14px;transform-origin:100% 100%;transform:rotate(18deg)}
#sig{bottom:60px;left:0;right:0;text-align:center;font:700 30px 'Space Grotesk';color:#d9c6a8}
#cap{top:1430px}
#cap .w{font:400 80px/1.08 'Archivo Black';color:#fffaf0;text-transform:uppercase}
#cap .w.on{color:#ff3b30}
.cta{position:absolute;top:240px;left:60px;right:60px;font:400 120px/.98 'Archivo Black';text-transform:uppercase;animation:up .4s both .1s}
.cta em{font-style:normal;color:#ff3b30}
.info{position:absolute;top:900px;left:60px;right:60px;background:#fffaf0;color:#1d120b;border-radius:30px;padding:44px;font:700 50px/1.55 'Space Grotesk';animation:up .4s both 1.2s}
.legal{color:#f4ecdf;bottom:120px}
""",[
('data-impact="0.2"','<div class="t1" style="animation-delay:.05s">Une seule erreur,<br><em>et tout tombe.</em></div><div class="table"></div>'+dom),
('','''<div class="t1" style="font-size:88px;animation-delay:.1s">Sans liquidateur<br><em>nommé :</em></div>
<div class="who"><div style="animation-delay:1.6s"><span>👩🏾</span>Héritier 1</div><div style="animation-delay:1.8s"><span>👨🏾</span>Héritier 2</div><div style="animation-delay:2s"><span>🧑🏾</span>Héritier 3</div></div>
<div class="t1" style="top:1000px;font-size:64px;animation-delay:3s">Tous doivent gérer<br><em>ensemble.</em></div>'''),
('','''<div class="t1" style="animation-delay:.1s">Nomme ton<br><em>liquidateur.</em></div><div class="table"></div>
<div class="lean" style="left:260px"></div><div class="lean" style="left:340px"></div><div class="stop" style="animation-delay:.4s"><span>LIQUIDATEUR</span></div>
<div class="d" style="left:720px;animation:none"><span>REMPLAÇANT</span></div>'''),
('','''<div class="cta">Écris<br><em>« PROTÈGE »</em><br>en commentaire</div><div class="info">Me Carenne Ahiba · Lexia Notaires<br>📞 514-303-3272<br>info@lexianotaires.ca</div>'''+LEGAL),
],sig="Lexia Notaires")
# ---------- v14 passeport
page(14,"Passeport — testament fait au pays","passeport — couverture bordeaux et or, pages guillochées, tampons de visa, Instrument Serif + IBM Plex Mono","""
#stage{background:radial-gradient(900px 900px at 50% 40%,#2a3b4d,#0e1720 75%);font-family:'IBM Plex Mono',monospace;color:#f3ead7}
.cover{position:absolute;top:300px;left:140px;width:800px;height:1060px;background:linear-gradient(135deg,#6d1424,#4a0c18);border-radius:30px 50px 50px 30px;box-shadow:0 40px 80px #000;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:40px;color:#e8c26b;transform-origin:left;animation:dp .5s cubic-bezier(.2,1.4,.4,1) both,op .7s cubic-bezier(.6,0,.3,1) 1.4s both;z-index:3}
.cover b{font:400 110px/1 'Instrument Serif';letter-spacing:.08em}.cover i{font-style:normal;font-size:220px}.cover span{font:500 40px 'IBM Plex Mono';letter-spacing:.3em}
@keyframes op{to{transform:perspective(2000px) rotateY(-100deg);opacity:0}}
.drop{animation:dp .5s cubic-bezier(.2,1.4,.4,1) both}
@keyframes dp{from{transform:translateY(-1500px) rotate(-14deg)}to{transform:none}}
.page{position:absolute;top:300px;left:140px;width:800px;height:1060px;background:repeating-radial-gradient(circle at 30% 30%,#f6efe0 0 14px,#efe5cf 14px 16px);border-radius:24px;box-shadow:0 40px 80px #000;color:#2b1d12}
.stamp{position:absolute;border:8px solid;border-radius:20px;padding:20px 26px;font:700 44px/1.15 'IBM Plex Mono';text-align:center;transform:rotate(var(--r));mix-blend-mode:multiply;animation:st .3s cubic-bezier(.2,1.8,.4,1) both}
.stamp.round{border-radius:50%;width:330px;height:330px;display:flex;align-items:center;justify-content:center}
@keyframes st{from{transform:scale(2.5) rotate(var(--r));opacity:0}to{transform:rotate(var(--r));opacity:.9}}
.top{position:absolute;top:120px;left:60px;right:60px;text-align:center;font:400 96px/1 'Instrument Serif';animation:up .4s both}
.top em{color:#e8c26b}
@keyframes up{from{opacity:0;transform:translateY(50px)}to{opacity:1;transform:none}}
#sig{bottom:60px;left:0;right:0;text-align:center;font:500 28px 'IBM Plex Mono';color:#c9b79c;letter-spacing:.1em}
#cap{top:1440px}
#cap .w{font:400 96px/1 'Instrument Serif';color:#fff;text-shadow:0 4px 18px #000}
#cap .w.on{color:#e8c26b;font-style:italic}
.info{position:absolute;top:900px;left:140px;right:140px;font:500 44px/1.6 'IBM Plex Mono';color:#2b1d12;text-align:center;animation:up .4s both 1.2s}
.legal{color:#f3ead7;bottom:110px}
""",[
('data-impact="0.45"','''<div class="page"><div class="stamp" style="--r:-8deg;top:120px;left:60px;color:#1a5fb4;animation-delay:2.1s">TESTAMENT<br>FAIT AU PAYS</div>
<div class="stamp round" style="--r:10deg;top:520px;left:360px;color:#c0262d;font-size:70px;animation-delay:2.6s">?</div></div>
<div class="cover"><i>🌍</i><b>PASSEPORT</b><span>TESTAMENT</span></div>'''),
('','''<div class="top">Valide au <em>Québec ?</em></div><div class="page">
<div class="stamp" style="--r:-6deg;top:90px;left:60px;color:#1f8a4c;animation-delay:.3s">PEUT ÊTRE<br>VALIDE ✓</div>
<div class="stamp" style="--r:7deg;top:400px;left:250px;color:#d97706;animation-delay:2.2s">VÉRIFICATION<br>SOUVENT REQUISE</div>
<div class="stamp" style="--r:-4deg;top:720px;left:90px;color:#c0262d;animation-delay:4.2s">BIENS AU QUÉBEC :<br>COUVERTS ?</div></div>'''),
('','''<div class="top">Montre-le à<br><em>un notaire.</em></div><div class="page" style="top:420px;height:900px">
<div class="stamp round" style="--r:-10deg;top:240px;left:220px;color:#1f8a4c;font-size:52px;animation-delay:.4s">VU PAR<br>NOTAIRE<br>✓</div></div>'''),
('','''<div class="top">Écris <em>« PROTÈGE »</em><br>en commentaire</div><div class="page" style="top:420px;height:900px">
<div class="stamp" style="--r:-5deg;top:100px;left:110px;color:#6d1424;font-size:56px;animation-delay:.4s">LEXIA NOTAIRES<br>Me Carenne Ahiba</div></div>
<div class="info">📞 514-303-3272<br>info@lexianotaires.ca</div>'''+LEGAL),
])
# ---------- v15 recette
ing=[("🧑🏾‍⚖️","Un liquidateur",0.4),("👨🏾‍👩🏾‍👧🏾","Tes héritiers",1.6),("🧸","Un tuteur pour tes enfants",2.7),("🔁","Des remplaçants pour chacun",4.3)]
page(15,"Recette — testament","fiche recette de cuisine — nappe vichy rouge, carte crème, ingrédients qui tombent dans le bol, Fraunces + Instrument Serif","""
#stage{background:repeating-linear-gradient(0deg,rgba(200,30,40,.55) 0 60px,transparent 60px 120px),repeating-linear-gradient(90deg,rgba(200,30,40,.55) 0 60px,#fff4ec 60px 120px);font-family:'Instrument Serif',serif;color:#3a2215}
.cardr{position:absolute;top:140px;left:60px;right:60px;height:1220px;background:#fffaf0;border-radius:30px;box-shadow:0 30px 60px rgba(60,10,0,.35);padding:60px}
.cardr::before{content:"";position:absolute;left:0;right:0;top:230px;height:4px;background:#e2b4a0}
.cardr h1{font:900 104px/1 Fraunces;color:#b3261e}
.cardr h1 small{display:block;font:italic 400 54px 'Instrument Serif';color:#3a2215;margin-top:10px}
.bowl{position:absolute;top:840px;left:50%;margin-left:-260px;width:520px;height:260px;background:linear-gradient(#e9e3d6,#b9b1a1);border-radius:0 0 260px 260px;box-shadow:inset 0 20px 0 #8e8677}
.ing{position:absolute;font-size:150px;animation:dropin .7s cubic-bezier(.5,0,1,.6) both}
@keyframes dropin{from{transform:translateY(-900px) rotate(-20deg)}to{transform:translateY(0) rotate(10deg);opacity:0}}
.steam{position:absolute;top:700px;left:50%;margin-left:-60px;font-size:120px;animation:stm 1.6s ease-out infinite;opacity:.6}
@keyframes stm{from{transform:translateY(40px);opacity:0}50%{opacity:.7}to{transform:translateY(-120px);opacity:0}}
.li{display:flex;align-items:center;gap:30px;font:400 64px/1.1 'Instrument Serif';padding:26px 0;border-bottom:3px dotted #e2b4a0;animation:up .35s both}
.li span{font-size:84px}
@keyframes up{from{opacity:0;transform:translateX(-60px)}to{opacity:1;transform:none}}
.tip{position:absolute;top:600px;left:60px;right:60px;text-align:center;font:900 96px/1.05 Fraunces;color:#b3261e;animation:up .4s both}
.chef{position:absolute;top:300px;left:0;right:0;text-align:center;font-size:300px;animation:pop .45s cubic-bezier(.2,1.8,.4,1) both}
@keyframes pop{from{transform:scale(.2);opacity:0}to{transform:none;opacity:1}}
#sig{bottom:60px;left:0;right:0;text-align:center;font:italic 400 40px 'Instrument Serif';color:#fff;text-shadow:0 2px 6px #000}
#cap{top:1440px}
#cap .w{font:900 76px/1.1 Fraunces;color:#fffaf0;background:#3a2215;padding:2px 14px;margin:4px}
#cap .w.on{background:#b3261e}
.legal{color:#3a2215;bottom:600px;font-size:32px}
""",[
('data-impact="0.6"','<div class="cardr"><h1>LA RECETTE<small>d\'un testament qui protège vraiment</small></h1></div><div class="bowl"></div><div class="steam" style="animation-delay:1.2s">♨️</div>'+"".join(f'<div class="ing" style="top:900px;left:{x}px;animation-delay:{d}s">{e}</div>' for e,x,d in [("🧑🏾‍⚖️",300,.25),("👨🏾‍👩🏾‍👧🏾",470,.55),("🧸",640,.85),("🔁",420,1.15)])),
('','<div class="cardr"><h1 style="font-size:80px">Ingrédients</h1><div style="margin-top:90px">'+"".join(f'<div class="li" style="animation-delay:{d}s"><span>{e}</span>{t}</div>' for e,t,d in ing)+'</div></div>'),
('','<div class="cardr"><div class="chef" style="animation-delay:.2s">👩🏾‍🍳</div><div class="tip" style="animation-delay:.9s">Bien dosé,<br>ça évite<br>les chicanes.</div></div>'),
('','<div class="cardr"><h1>À TON TOUR<small>Écris « PROTÈGE » en commentaire</small></h1><div style="margin-top:110px;font:400 60px/1.6 \'Instrument Serif\'">👩🏾‍⚖️ Me Carenne Ahiba<br>🏛 Lexia Notaires<br>📞 514-303-3272<br>✉️ info@lexianotaires.ca</div></div>'+LEGAL),
])
