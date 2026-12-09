from common import *
INFO='Me Carenne Ahiba · Lexia Notaires<br>📞 514-303-3272<br>info@lexianotaires.ca'
# ---------- v21 tableau de bord
page(21,"Tableau de bord — testament à revoir","tableau de bord de voiture la nuit — cadrans, voyants orange et rouges, aiguilles, Bebas Neue + JetBrains Mono","""
#stage{background:radial-gradient(1000px 700px at 50% 45%,#1a1d24,#050608 75%);font-family:'JetBrains Mono',monospace;color:#fff}
.g{position:absolute;top:300px;width:470px;height:470px;border-radius:50%;background:radial-gradient(circle,#0c0e12 0 58%,#1f232b 59%);box-shadow:0 0 0 8px #2b3038,0 0 60px rgba(255,140,0,.15)}
.g::before{content:"";position:absolute;inset:30px;border-radius:50%;background:repeating-conic-gradient(from 225deg,#ff8c1a 0 1.5deg,transparent 1.5deg 13.5deg);-webkit-mask:radial-gradient(circle,transparent 80%,#000 81% 90%,transparent 91%);clip-path:polygon(0 0,100% 0,100% 80%,50% 50%,0 80%)}
.nd{position:absolute;left:50%;top:50%;width:8px;height:190px;margin-left:-4px;margin-top:-190px;background:#ff3b30;transform-origin:50% 100%;border-radius:4px;box-shadow:0 0 12px #ff3b30;animation:nd 1.2s cubic-bezier(.3,1.5,.5,1) both}
@keyframes nd{from{transform:rotate(-135deg)}to{transform:rotate(var(--a))}}
.g b{position:absolute;bottom:110px;left:0;right:0;text-align:center;font:400 70px 'Bebas Neue';color:#ff8c1a}
.lights{position:absolute;top:860px;left:60px;right:60px;display:grid;grid-template-columns:repeat(4,1fr);gap:24px}
.li{height:200px;border-radius:30px;background:#14171c;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;font:700 28px 'JetBrains Mono';color:#555;animation:on .3s steps(2) both}
.li span{font-size:90px;filter:grayscale(1) brightness(.4);animation:onf .3s steps(2) both;animation-delay:inherit}
@keyframes on{to{background:#2a1a08;color:#ffb35c;box-shadow:0 0 40px rgba(255,140,0,.45)}}
@keyframes onf{to{filter:none}}
.red{position:absolute;top:1140px;left:60px;right:60px;height:180px;border-radius:30px;background:#2a0a0a;border:4px solid #ff3b30;display:flex;align-items:center;justify-content:center;gap:30px;font:400 92px 'Bebas Neue';color:#ff3b30;text-shadow:0 0 20px #ff3b30;animation:bl .5s steps(2) infinite}
@keyframes bl{50%{opacity:.3}}
.ok{position:absolute;top:1140px;left:60px;right:60px;height:180px;border-radius:30px;background:#0a2a14;border:4px solid #30d158;display:flex;align-items:center;justify-content:center;font:400 92px 'Bebas Neue';color:#30d158;text-shadow:0 0 20px #30d158;animation:pp .4s both}
@keyframes pp{from{transform:scale(.5);opacity:0}to{transform:none;opacity:1}}
.title{position:absolute;top:130px;left:0;right:0;text-align:center;font:400 96px 'Bebas Neue';letter-spacing:.04em}
#sig{bottom:60px;left:0;right:0;text-align:center;font:700 28px 'JetBrains Mono';color:#8a8f98}
#cap{top:1440px}
#cap .w{font:400 96px/1 'Bebas Neue';color:#fff;letter-spacing:.02em}
#cap .w.on{color:#ff8c1a}
.info{position:absolute;top:900px;left:60px;right:60px;border:4px solid #ff8c1a;border-radius:30px;padding:44px;text-align:center;font:700 48px/1.55 'JetBrains Mono';animation:pp .4s both 1.2s}
.legal{color:#ddd;bottom:120px}
""",[
('data-impact="0.6"','''<div class="title">TESTAMENT · TABLEAU DE BORD</div>
<div class="g" style="left:50px"><div class="nd" style="--a:95deg"></div><b>ANNÉES</b></div><div class="g" style="right:50px"><div class="nd" style="--a:120deg;animation-delay:.2s"></div><b>CHANGEMENTS</b></div>
<div class="red" style="animation-delay:.6s">⚠ VÉRIFIER TESTAMENT</div>'''),
('','''<div class="title">CE QUI ALLUME LE VOYANT</div>
<div class="g" style="left:50px"><div class="nd" style="--a:95deg;animation:none;transform:rotate(95deg)"></div><b>ANNÉES</b></div><div class="g" style="right:50px"><div class="nd" style="--a:120deg;animation:none;transform:rotate(120deg)"></div><b>CHANGEMENTS</b></div>
<div class="lights"><div class="li" style="animation-delay:.3s"><span>👶🏾</span>BÉBÉ</div><div class="li" style="animation-delay:1.2s"><span>🏠</span>MAISON</div><div class="li" style="animation-delay:2s"><span>💔</span>SÉPARATION</div><div class="li" style="animation-delay:2.9s"><span>📦</span>DÉMÉNAGEMENT</div></div>'''),
('','''<div class="title">C'EST LE MOMENT</div><div class="g" style="left:50px"><div class="nd" style="--a:0deg"></div><b>ANNÉES</b></div><div class="g" style="right:50px"><div class="nd" style="--a:0deg"></div><b>CHANGEMENTS</b></div>
<div class="ok" style="animation-delay:.6s">✓ RÉVISION À FAIRE</div>'''),
('','<div class="title" style="top:240px;font-size:130px;line-height:1">ÉCRIS<br><span style="color:#ff8c1a">« PROTÈGE »</span><br>EN COMMENTAIRE</div><div class="info">'+INFO+'</div>'+LEGAL),
])
# ---------- v22 post-it frigo
page(22,"Post-it — directives médicales anticipées","porte de frigo — blanc émaillé, aimants colorés, post-it jaune au marqueur, formulaire officiel, Permanent Marker + Inter","""
#stage{background:linear-gradient(90deg,#e9edf0,#ffffff 40%,#dfe4e8);font-family:Inter,sans-serif;color:#1d2228}
.handle{position:absolute;top:200px;right:50px;width:40px;height:900px;border-radius:20px;background:linear-gradient(90deg,#b8c0c8,#eef1f4,#9aa3ad);box-shadow:0 10px 20px rgba(0,0,0,.2)}
.mag{position:absolute;width:110px;height:110px;border-radius:50%;box-shadow:0 8px 14px rgba(0,0,0,.3)}
.pi{position:absolute;top:330px;left:100px;width:760px;height:700px;background:#ffe94d;box-shadow:0 30px 40px rgba(0,0,0,.25);padding:70px 60px;font:400 96px/1.1 'Permanent Marker';color:#1d2228;transform:rotate(-3deg);animation:slap .35s cubic-bezier(.2,1.6,.4,1) both}
@keyframes slap{from{transform:scale(1.8) rotate(-12deg);opacity:0}to{transform:rotate(-3deg);opacity:1}}
.pi small{display:block;font:400 54px 'Permanent Marker';color:#c4161c;margin-top:40px}
.q{position:absolute;top:1100px;left:0;right:0;text-align:center;font:400 120px 'Permanent Marker';color:#c4161c;transform:rotate(-2deg);animation:slap .35s both}
.form{position:absolute;top:220px;left:70px;right:70px;background:#fff;border-radius:20px;box-shadow:0 20px 50px rgba(0,0,0,.15);padding:50px;border-top:20px solid #1f5fa8;animation:up .4s both}
.form h2{font:800 56px/1.1 Inter;color:#1f5fa8;margin-bottom:30px}
.row{display:flex;justify-content:space-between;align-items:center;font:600 50px Inter;padding:24px 0;border-bottom:2px solid #e6e9ec;animation:up .3s both}
.row b{font:400 70px 'Permanent Marker'}.y{color:#1aa260}.n{color:#c4161c}
@keyframes up{from{opacity:0;transform:translateY(40px)}to{opacity:1;transform:none}}
.reg{position:absolute;top:500px;left:120px;right:120px;text-align:center;border:12px solid #1f5fa8;border-radius:30px;padding:50px 20px;font:800 80px/1.1 Inter;color:#1f5fa8;transform:rotate(-5deg);animation:slap .4s both}
#sig{bottom:60px;left:0;right:0;text-align:center;font:600 30px Inter;color:#6b7580}
#cap{top:1440px}
#cap .w{font:400 82px/1.12 'Permanent Marker';color:#1d2228}
#cap .w.on{color:#c4161c}
.info{position:absolute;top:900px;left:70px;right:70px;background:#fff;border-radius:20px;box-shadow:0 20px 50px rgba(0,0,0,.15);padding:44px;text-align:center;font:700 50px/1.55 Inter;animation:up .4s both 1.2s}
.legal{color:#1d2228;bottom:120px}
""",[
('data-impact="0.1"','''<div class="handle"></div><div class="mag" style="top:180px;left:160px;background:#ff5a5f"></div><div class="mag" style="top:1250px;left:700px;background:#3d8bff"></div>
<div class="pi">Pas d'acharnement pour moi.<small>— moi</small></div><div class="q" style="animation-delay:1.8s">Qui le sait ?</div>'''),
('','''<div class="form"><h2>Directives médicales anticipées</h2>
<div class="row" style="animation-delay:.6s">Réanimation<b class="n">✕</b></div><div class="row" style="animation-delay:1.3s">Respirateur<b class="n">✕</b></div><div class="row" style="animation-delay:2s">Alimentation forcée<b class="n">✕</b></div><div class="row" style="animation-delay:2.7s">Soins de confort<b class="y">✓</b></div>
<div style="font:600 40px/1.3 Inter;color:#6b7580;margin-top:30px">Si tu ne peux plus parler</div></div>'''),
('','''<div class="reg" style="animation-delay:.3s">INSCRITES AU<br>REGISTRE<br>RAMQ ✓</div>'''),
('','<div class="pi" style="top:240px;height:560px;font-size:84px">Écris « PROTÈGE » en commentaire ♥</div><div class="info">'+INFO+'</div>'+LEGAL),
])
# ---------- v23 cinéma
page(23,"Bande-annonce — tuteur","bande-annonce de cinéma — bandes noires, grain, compte à rebours, titres dorés, Instrument Serif + Bebas Neue","""
#stage{background:#000;font-family:'Instrument Serif',serif;color:#f5e6c4}
.bars::before,.bars::after{content:"";position:absolute;left:0;right:0;height:240px;background:#000;z-index:20}
.bars::before{top:0}.bars::after{bottom:0}
.grain{position:absolute;inset:0;background:repeating-radial-gradient(circle at 17% 32%,rgba(255,255,255,.04) 0 1px,transparent 1px 3px);animation:gr .2s steps(2) infinite;z-index:19;pointer-events:none}
@keyframes gr{50%{transform:translate(6px,-4px)}}
.cd{position:absolute;top:560px;left:50%;margin-left:-300px;width:600px;height:600px;border-radius:50%;border:10px solid #f5e6c4;display:flex;align-items:center;justify-content:center;font:400 380px 'Bebas Neue';color:#f5e6c4;background:conic-gradient(rgba(245,230,196,.25) var(--p,0%),transparent 0)}
.cd{animation:cdo .25s 1.25s both}
@keyframes cdo{to{opacity:0;transform:scale(1.6)}}
.cd span{position:absolute;opacity:0;animation:cdn .45s steps(1)}
@keyframes cdn{0%,99.9%{opacity:1}}
@keyframes cdx{0%,99.9%{opacity:1}100%{opacity:0}}
.ttl{position:absolute;top:620px;left:40px;right:40px;text-align:center;animation:fd .6s ease-out both}
.ttl small{display:block;font:400 64px 'Bebas Neue';letter-spacing:.4em;color:#c9a24a}
.ttl b{display:block;font:italic 400 130px/1 'Instrument Serif';margin-top:30px}
@keyframes fd{from{opacity:0;transform:scale(1.15)}to{opacity:1;transform:none}}
.hl{position:absolute;top:560px;left:60px;right:60px;text-align:center;font:400 104px/1.05 'Instrument Serif';animation:fd .6s both}
.hl em{color:#c9a24a}
.gav{position:absolute;top:980px;left:0;right:0;text-align:center;font-size:220px;animation:fd .4s both}
#sig{bottom:120px;left:0;right:0;text-align:center;font:400 34px 'Bebas Neue';letter-spacing:.3em;color:#c9a24a;z-index:21}
#cap{top:1440px;z-index:22}
#cap .w{font:italic 400 92px/1 'Instrument Serif';color:#fff}
#cap .w.on{color:#c9a24a}
.cred{position:absolute;top:400px;left:60px;right:60px;text-align:center;font:400 54px/1.6 'Bebas Neue';letter-spacing:.12em;animation:fd .6s both}
.cred b{display:block;font:italic 400 110px/1 'Instrument Serif';letter-spacing:0;color:#c9a24a;margin:20px 0 50px}
.legal{color:#f5e6c4;bottom:50px;z-index:21}
""",[
('data-impact="1.4"','''<div class="cd"><span style="animation:cdx .45s steps(1) both">3</span><span style="animation-delay:.45s">2</span><span style="animation-delay:.9s">1</span></div>
<div class="ttl" style="animation-delay:1.4s"><small>PROCHAINEMENT</small><b>Qui élèvera<br>tes enfants ?</b></div>'''),
('','''<div class="hl" style="animation-delay:.2s">Si les deux parents décèdent<br><em>sans tuteur nommé…</em></div><div class="gav" style="animation-delay:2.8s">⚖️</div>
<div class="hl" style="top:1240px;font-size:84px;animation-delay:3.2s">le tribunal décide.</div>'''),
('','''<div class="ttl" style="animation-delay:.2s"><small>LE CHOIX T'APPARTIENT</small><b>Dans ton<br>testament.</b></div>'''),
('','''<div class="cred">UNE PRODUCTION<b>Lexia Notaires</b>ÉCRIS « PROTÈGE » EN COMMENTAIRE<br><br>Me Carenne Ahiba<br>514-303-3272<br>info@lexianotaires.ca</div>'''+LEGAL),
],outside='<div class="bars"></div><div class="grain"></div>')
# ---------- v24 karaoké
def lyr(lines):
    return "".join(f'<div class="ly" style="top:{t}px"><span class="bg">{x}</span><span class="fg" style="animation-delay:{d}s;animation-duration:{du}s">{x}</span></div>' for t,x,d,du in lines)
page(24,"Karaoké — union parentale","karaoké — violet profond, paroles qui se remplissent en jaune, boule rebondissante, micro, Archivo Black + Inter","""
#stage{background:linear-gradient(#1a0533,#3a0b6b 60%,#12002a);font-family:Inter,sans-serif;color:#fff}
.disco{position:absolute;inset:0;background:radial-gradient(circle at 20% 20%,rgba(255,0,200,.25),transparent 30%),radial-gradient(circle at 80% 30%,rgba(0,220,255,.22),transparent 30%);animation:dc 2s ease-in-out infinite alternate}
@keyframes dc{to{filter:hue-rotate(80deg)}}
.mic{position:absolute;top:150px;left:0;right:0;text-align:center;font-size:220px;animation:mc .6s ease-in-out infinite alternate}
@keyframes mc{to{transform:rotate(-12deg) scale(1.06)}}
.tag{position:absolute;top:430px;left:0;right:0;text-align:center;font:800 36px Inter;letter-spacing:.4em;color:#ff7ad9}
.ly{position:absolute;left:50px;right:50px;text-align:center;font:400 84px/1.1 'Archivo Black'}
.ly span{display:block}
.fg{position:absolute;inset:0;color:#ffe14d;text-shadow:0 0 20px rgba(255,225,77,.6);animation:fill linear both;clip-path:inset(0 100% 0 0)}
@keyframes fill{to{clip-path:inset(0 0 0 0)}}
.bg{color:rgba(255,255,255,.85)}
.ball{position:absolute;width:50px;height:50px;border-radius:50%;background:#ffe14d;box-shadow:0 0 20px #ffe14d;animation:bounce .35s ease-in-out infinite alternate}
@keyframes bounce{from{transform:translateY(0)}to{transform:translateY(-60px)}}
.stage2{position:absolute;top:1180px;left:0;right:0;text-align:center;font-size:150px}
#sig{bottom:60px;left:0;right:0;text-align:center;font:700 30px Inter;color:#d7b8ff}
#cap{top:1700px;display:none}
.info{position:absolute;top:1000px;left:60px;right:60px;border:5px solid #ff7ad9;border-radius:36px;padding:44px;text-align:center;font:700 50px/1.55 Inter;animation:pp .4s both 1.2s}
@keyframes pp{from{transform:scale(.6);opacity:0}to{transform:none;opacity:1}}
.legal{color:#e9d6ff;bottom:120px}
""",[
('data-impact="0.1"','<div class="mic">🎤</div><div class="tag">♪ KARAOKÉ ♪</div>'+lyr([(620,"Union parentale :",.25,1.2),(760,"tu connais",1.5,.7),(870,"les paroles ?",2.2,.9)])+'<div class="ball" style="top:560px;left:515px"></div>'),
('','<div class="mic" style="font-size:150px">🎤</div>'+lyr([(450,"Vous pouvez",.25,.8),(560,"vous retirer",1.05,.8),(670,"du patrimoine",1.9,.9),(780,"d\'union parentale,",2.8,1.1),(940,"mais seulement",4.1,.8),(1050,"par acte notarié.",4.9,1.2)])),
('','<div class="mic" style="font-size:150px">🎤🎤</div>'+lyr([(560,"Parlez-en à deux,",.25,1),(700,"puis chez",1.4,.5),(810,"le notaire.",1.9,.8)])+'<div class="stage2">👩🏾‍❤️‍👨🏾</div>'),
('','<div class="mic">🎤</div><div class="tag">♪ BIS ♪</div>'+lyr([(560,"Écris « PROTÈGE »",.4,1.4),(680,"en commentaire",2,1)])+'<div class="info">'+INFO+'</div>'+LEGAL),
],sig="Lexia Notaires")
# ---------- v25 billets
bills="".join(f'<i style="left:{(k*97)%1000}px;animation-delay:{0.1+(k%11)*0.09:.2f}s;animation-duration:{1.1+(k%4)*0.25:.2f}s">💵</i>' for k,_ in enumerate(range(34)))
page(25,"Pluie de billets — fiducie pour enfants","pluie de billets — vert dollar, gâteau 18 ans, escalier d'étapes, Anton + IBM Plex Mono","""
#stage{background:radial-gradient(900px 900px at 50% 35%,#1f6b3a,#0b2a16 75%);font-family:'IBM Plex Mono',monospace;color:#fff}
.rain i{position:absolute;top:-200px;font-size:120px;font-style:normal;animation:fall linear both}
@keyframes fall{to{transform:translateY(2200px) rotate(300deg)}}
.cake{position:absolute;top:520px;left:0;right:0;text-align:center;font-size:300px;animation:pp .4s cubic-bezier(.2,1.8,.4,1) both}
.age{position:absolute;top:240px;left:0;right:0;text-align:center;font:400 260px/1 Anton;color:#ffd84d;text-shadow:0 10px 0 #0b2a16;animation:pp .4s both}
@keyframes pp{from{transform:scale(.2);opacity:0}to{transform:none;opacity:1}}
.boom{position:absolute;top:960px;left:60px;right:60px;text-align:center;font:400 96px/1 Anton;text-transform:uppercase;animation:pp .4s both}
.steps{position:absolute;left:60px;right:60px;bottom:560px;height:620px}
.st{position:absolute;bottom:0;width:300px;background:#ffd84d;color:#0b2a16;border-radius:20px 20px 0 0;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;padding-top:24px;font:400 64px/1 Anton;transform-origin:bottom;animation:gr .4s cubic-bezier(.2,1.3,.4,1) both}
.st small{font:700 30px 'IBM Plex Mono';margin-top:10px}
@keyframes gr{from{transform:scaleY(0)}to{transform:none}}
.ttl{position:absolute;top:180px;left:60px;right:60px;font:400 104px/1 Anton;text-transform:uppercase;animation:pp .4s both}
.ttl em{font-style:normal;color:#ffd84d}
.big{position:absolute;top:620px;left:60px;right:60px;text-align:center;font:400 160px/1 Anton;text-transform:uppercase;color:#ffd84d;animation:pp .4s both}
#sig{bottom:60px;left:0;right:0;text-align:center;font:700 28px 'IBM Plex Mono';color:#bfe6c9}
#cap{top:1440px}
#cap .w{font:400 92px/1 Anton;color:#fff;text-transform:uppercase}
#cap .w.on{color:#ffd84d}
.info{position:absolute;top:900px;left:60px;right:60px;background:#fff;color:#0b2a16;border-radius:30px;padding:44px;text-align:center;font:700 48px/1.55 'IBM Plex Mono';animation:pp .4s both 1.2s}
.legal{color:#fff;bottom:120px}
""",[
('data-impact="0.15"','<div class="age">18 ANS</div><div class="cake" style="animation-delay:.1s">🎂</div><div class="rain">'+bills+'</div><div class="boom" style="animation-delay:1.6s">Tout l\'héritage,<br>d\'un coup ?</div>'),
('','''<div class="ttl">Avec une <em>fiducie</em><br>dans ton testament</div><div class="steps">
<div class="st" style="left:0;height:240px;animation-delay:2.4s">25 ANS<small>1re étape</small></div><div class="st" style="left:330px;height:420px;animation-delay:3.2s">30 ANS<small>2e étape</small></div><div class="st" style="left:660px;height:600px;animation-delay:4s">35 ANS<small>le reste</small></div></div>'''),
('','<div class="big" style="animation-delay:.2s">Tu décides<br>du rythme.</div>'),
('','<div class="ttl" style="text-align:center;font-size:130px">Écris<br><em>« PROTÈGE »</em><br>en commentaire</div><div class="info">'+INFO+'</div>'+LEGAL),
])
