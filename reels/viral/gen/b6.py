from common import *
INFO='Me Carenne Ahiba · Lexia Notaires<br>📞 514-303-3272<br>info@lexianotaires.ca'
PP="@keyframes pp{from{transform:scale(.3);opacity:0}to{transform:none;opacity:1}}@keyframes fd{from{opacity:0;transform:translateY(40px)}to{opacity:1;transform:none}}"
# ---------- v36 plan de métro
page(36,"Plan de métro — biens à l'étranger","plan de métro stylisé — lignes colorées épaisses, stations rondes, correspondances, fond blanc cassé, Space Grotesk","""
#stage{background:#f7f5ef;font-family:'Space Grotesk',sans-serif;color:#1a1a1a}
"""+PP+"""
svg{position:absolute;inset:0}
.ln{fill:none;stroke-width:34;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:3000;stroke-dashoffset:3000;animation:dr 1.4s ease-out both}
@keyframes dr{to{stroke-dashoffset:0}}
.stn{fill:#fff;stroke:#1a1a1a;stroke-width:10;animation:pp .3s both;transform-box:fill-box;transform-origin:center}
.lab{position:absolute;font:700 46px 'Space Grotesk';background:#f7f5ef;padding:4px 14px;animation:fd .3s both}
.ttl{position:absolute;top:120px;left:60px;right:60px;font:700 92px/1 'Space Grotesk';letter-spacing:-.03em;animation:fd .4s both}
.ttl em{font-style:normal;background:#e2231a;color:#fff;padding:0 16px}
.sign{position:absolute;left:60px;right:60px;top:1100px;background:#1a1a1a;color:#fff;border-radius:20px;padding:30px 40px;font:700 58px/1.15 'Space Grotesk';animation:fd .4s both}
.sign b{display:inline-block;width:70px;height:70px;border-radius:50%;background:#009ee0;color:#fff;text-align:center;line-height:70px;margin-right:20px}
#sig{bottom:60px;left:0;right:0;text-align:center;font:700 28px 'Space Grotesk';color:#777}
#cap{top:1440px}
#cap .w{font:700 86px/1.05 'Space Grotesk';color:#1a1a1a;letter-spacing:-.02em}
#cap .w.on{color:#e2231a}
.info{position:absolute;top:940px;left:60px;right:60px;background:#1a1a1a;color:#fff;border-radius:24px;padding:40px;text-align:center;font:700 48px/1.55 'Space Grotesk';animation:pp .35s both 1.2s}
.legal{color:#1a1a1a;bottom:120px}
""",[
('data-impact="1.3"','''<svg viewBox="0 0 1080 1920"><path class="ln" stroke="#e2231a" d="M140 1000 H520 L760 760 V420" style="animation-delay:.05s"/><path class="ln" stroke="#009ee0" d="M140 600 H460 L520 660 V1000 H940" style="animation-delay:.3s"/>
<circle class="stn" cx="140" cy="1000" r="40" style="animation-delay:.3s"/><circle class="stn" cx="520" cy="1000" r="54" style="animation-delay:.9s"/><circle class="stn" cx="760" cy="420" r="40" style="animation-delay:1.3s"/><circle class="stn" cx="940" cy="1000" r="40" style="animation-delay:1.3s"/></svg>
<div class="lab" style="top:900px;left:60px;animation-delay:.4s">🇨🇦 Québec</div><div class="lab" style="top:330px;left:600px;animation-delay:1.3s">🏠 Au pays</div>
<div class="ttl">Ta maison <em>au pays</em></div><div class="sign" style="animation-delay:1.4s"><b>?</b>Ton testament québécois suffit ?</div>'''),
('','''<svg viewBox="0 0 1080 1920"><path class="ln" stroke="#e2231a" d="M140 700 H940" style="animation-delay:.2s"/><path class="ln" stroke="#00a651" d="M540 700 V1050" style="animation-delay:1.4s"/>
<circle class="stn" cx="140" cy="700" r="40" style="animation-delay:.4s"/><circle class="stn" cx="540" cy="700" r="54" style="animation-delay:1.2s"/><circle class="stn" cx="940" cy="700" r="40" style="animation-delay:1.4s"/><circle class="stn" cx="540" cy="1050" r="40" style="animation-delay:2.6s"/></svg>
<div class="ttl">Pas toujours.</div><div class="lab" style="top:600px;left:60px;animation-delay:.6s">Québec</div><div class="lab" style="top:600px;left:780px;animation-delay:1.5s">Pays</div>
<div class="sign" style="top:1130px;animation-delay:2.8s"><b>⚖</b>Un immeuble suit souvent les règles du pays où il se trouve</div>'''),
('','''<svg viewBox="0 0 1080 1920"><path class="ln" stroke="#e2231a" d="M200 800 H880" style="animation-delay:.1s"/><path class="ln" stroke="#009ee0" d="M200 900 H880" style="animation-delay:.3s"/>
<circle class="stn" cx="200" cy="850" r="80" style="animation-delay:.6s"/><circle class="stn" cx="880" cy="850" r="80" style="animation-delay:.8s"/></svg><div class="ttl" style="top:420px;font-size:120px">Vérifie<br><em>des deux côtés</em></div>'''),
('','<div class="ttl" style="top:220px;font-size:116px;text-align:center">Écris<br><em>« PROTÈGE »</em><br>en commentaire</div><div class="info">'+INFO+'</div>'+LEGAL),
])
# ---------- v37 talkie-walkie
page(37,"Talkie-walkie — mesure d'assistance","talkie-walkie orange — ondes radio, écran LCD vert, grésillement, Oswald + VT323","""
#stage{background:linear-gradient(#0e2a3a,#081820);font-family:Oswald,sans-serif;color:#fff}
"""+PP+"""
.tw{position:absolute;width:360px;height:760px;border-radius:60px;background:linear-gradient(#ff8a1f,#d65f00);box-shadow:inset 0 -20px 0 rgba(0,0,0,.2),0 30px 50px rgba(0,0,0,.5);animation:pp .4s both}
.tw::before{content:"";position:absolute;top:-170px;left:60px;width:40px;height:200px;border-radius:20px;background:#222}
.lcd{position:absolute;top:60px;left:40px;right:40px;height:200px;background:#9fd18a;border:10px solid #222;border-radius:16px;font:400 64px/1 VT323;color:#163a10;display:flex;align-items:center;justify-content:center;text-align:center}
.grill{position:absolute;top:320px;left:50px;right:50px;height:360px;border-radius:20px;background:repeating-linear-gradient(#222 0 16px,#3a3a3a 16px 30px)}
.wave{position:absolute;width:200px;height:200px;border:12px solid #9fd18a;border-radius:50%;border-left-color:transparent;border-bottom-color:transparent;opacity:0;animation:wv 1.2s ease-out infinite}
@keyframes wv{0%{transform:scale(.4) rotate(45deg);opacity:1}100%{transform:scale(1.6) rotate(45deg);opacity:0}}
.ttl{position:absolute;top:120px;left:60px;right:60px;text-align:center;font:700 92px/1.02 Oswald;text-transform:uppercase;animation:fd .4s both}
.ttl em{font-style:normal;color:#ff8a1f}
.box{position:absolute;left:60px;right:60px;border:5px solid #9fd18a;border-radius:24px;padding:30px 40px;font:400 70px/1.15 VT323;color:#9fd18a;background:rgba(0,0,0,.3);animation:fd .4s both}
#sig{bottom:60px;left:0;right:0;text-align:center;font:500 30px Oswald;letter-spacing:.1em;color:#7fa7b8}
#cap{top:1460px}
#cap .w{font:700 90px/1.05 Oswald;color:#fff;text-transform:uppercase}
#cap .w.on{color:#ff8a1f}
.info{position:absolute;top:940px;left:60px;right:60px;border:5px solid #ff8a1f;border-radius:24px;padding:40px;text-align:center;font:400 64px/1.35 VT323;animation:pp .35s both 1.2s}
.legal{color:#fff;bottom:120px}
""",[
('data-impact="0.15"','<div class="tw" style="left:360px;top:440px"><div class="lcd">AIDE ?<br>CANAL 1</div><div class="grill"></div></div><div class="wave" style="left:700px;top:330px"></div><div class="wave" style="left:700px;top:330px;animation-delay:.4s"></div><div class="ttl" style="animation-delay:1s">Besoin d\'aide<br><em>sans perdre tes droits ?</em></div>'),
('','<div class="tw" style="left:60px;top:480px;transform:scale(.8)"><div class="lcd">TOI</div><div class="grill"></div></div><div class="tw" style="right:60px;top:480px;transform:scale(.8);animation-delay:1.4s"><div class="lcd">ASSISTANT</div><div class="grill"></div></div><div class="wave" style="left:440px;top:600px"></div><div class="wave" style="left:440px;top:600px;animation-delay:.6s"></div><div class="ttl">Mesure<br><em>d\'assistance</em></div><div class="box" style="top:1250px;font-size:58px;animation-delay:3.2s">✓ reconnue · Curateur public</div>'),
('','<div class="tw" style="left:360px;top:560px"><div class="lcd">C\'EST TOI<br>QUI DÉCIDES</div><div class="grill"></div></div><div class="ttl" style="top:200px;font-size:120px"><em>Toi</em> aux<br>commandes</div>'),
('','<div class="ttl" style="top:220px;font-size:116px">Écris<br><em>« PROTÈGE »</em><br>en commentaire</div><div class="info">'+INFO+'</div>'+LEGAL),
])
# ---------- v38 miroir split-screen
page(38,"Miroir — testament conjoint interdit","écran partagé en miroir — moitié gauche ivoire, moitié droite noire, symétrie parfaite, Instrument Serif + Inter","""
#stage{background:linear-gradient(90deg,#f3eee4 50%,#111 50%);font-family:Inter,sans-serif;color:#111}
"""+PP+"""
.half{position:absolute;top:0;bottom:0;width:540px;overflow:hidden}
.L{left:0;color:#111}.R{right:0;color:#f3eee4}
.doc{position:absolute;top:520px;width:380px;height:520px;border-radius:14px;padding:40px 34px;font:400 64px/1 'Instrument Serif';box-shadow:0 20px 40px rgba(0,0,0,.25);animation:fd .5s both}
.doc i{display:block;height:14px;border-radius:7px;margin-top:26px;opacity:.35;background:currentColor}
.L .doc{left:100px;background:#fff}.R .doc{right:100px;background:#222}
.ttl{position:absolute;top:120px;left:40px;right:40px;text-align:center;font:400 104px/1 'Instrument Serif';mix-blend-mode:difference;color:#fff;animation:fd .5s both}
.ban{position:absolute;top:620px;left:50%;margin-left:-330px;width:660px;height:300px;background:#d7261e;color:#fff;transform:rotate(-8deg);display:flex;align-items:center;justify-content:center;font:900 96px Inter;letter-spacing:.04em;box-shadow:0 20px 40px rgba(0,0,0,.4);animation:pp .35s cubic-bezier(.2,1.8,.4,1) both;z-index:4}
.crack{position:absolute;top:0;bottom:0;left:534px;width:12px;background:#d7261e;transform-origin:top;animation:cr .6s both}
@keyframes cr{from{transform:scaleY(0)}to{transform:none}}
.lbl{position:absolute;top:1120px;width:540px;text-align:center;font:800 54px Inter;animation:fd .4s both}
.big{position:absolute;top:640px;left:40px;right:40px;text-align:center;font:400 140px/1 'Instrument Serif';mix-blend-mode:difference;color:#fff;animation:pp .4s both}
#sig{bottom:60px;left:0;right:0;text-align:center;font:600 28px Inter;color:#888;mix-blend-mode:difference}
#cap{top:1460px;mix-blend-mode:difference}
#cap .w{font:400 100px/1 'Instrument Serif';color:#fff}
#cap .w.on{font-style:italic}
.info{position:absolute;top:940px;left:60px;right:60px;background:#d7261e;color:#fff;border-radius:20px;padding:40px;text-align:center;font:700 48px/1.55 Inter;animation:pp .35s both 1.2s}
.legal{color:#fff;bottom:120px;mix-blend-mode:difference}
""",[
('data-impact="1.2"','<div class="half L"><div class="doc">Testament<i></i><i></i><i></i><i style="width:60%"></i></div></div><div class="half R"><div class="doc">Testament<i></i><i></i><i></i><i style="width:60%"></i></div></div><div class="ttl">Un seul testament<br>pour vous deux ?</div><div class="ban" style="animation-delay:1.2s">INTERDIT</div>'),
('','<div class="half L"><div class="doc" style="animation-delay:.3s">Le sien<i></i><i></i><i></i><i style="width:60%"></i></div></div><div class="half R"><div class="doc" style="animation-delay:.5s">Le tien<i></i><i></i><i></i><i style="width:60%"></i></div></div><div class="crack" style="animation-delay:1.4s"></div><div class="lbl" style="left:0;animation-delay:3s">pareils ✓</div><div class="lbl" style="right:0;color:#f3eee4;animation-delay:3.6s">séparés ✓</div><div class="ttl">Chacun<br>le sien</div>'),
('','<div class="big" style="animation-delay:.2s">Deux<br>personnes.<br><i>Deux testaments.</i></div>'),
('','<div class="ttl" style="top:220px;font-size:116px">Écris<br>« PROTÈGE »<br>en commentaire</div><div class="info">'+INFO+'</div>'+LEGAL),
])
# ---------- v39 écrin à bijoux
page(39,"Écrin — legs particulier","écrin en velours bordeaux, collier doré scintillant, étiquette calligraphiée, Fraunces italique + Caveat","""
#stage{background:radial-gradient(900px 1200px at 50% 45%,#5a0f22,#1a0309 80%);font-family:Fraunces,serif;color:#f7e6c8}
"""+PP+"""
.box{position:absolute;top:520px;left:120px;right:120px;height:560px;background:linear-gradient(#7d1430,#4a0819);border-radius:30px;box-shadow:0 40px 80px rgba(0,0,0,.6),inset 0 0 0 16px #3a0613}
.lid{position:absolute;top:-360px;left:0;right:0;height:380px;background:linear-gradient(#5a0e22,#7d1430);border-radius:30px 30px 10px 10px;transform-origin:bottom;animation:op 1s cubic-bezier(.3,1.3,.5,1) both;box-shadow:inset 0 0 0 16px #3a0613}
@keyframes op{from{transform:rotateX(-88deg) scaleY(.1)}to{transform:none}}
.neck{position:absolute;top:110px;left:50%;margin-left:-220px;width:440px;height:300px;border:12px dotted #f0c75e;border-top:0;border-radius:0 0 220px 220px;filter:drop-shadow(0 0 12px #f0c75e)}
.gem{position:absolute;top:360px;left:50%;margin-left:-50px;width:100px;height:100px;background:linear-gradient(135deg,#7ad7ff,#1c6fd1);transform:rotate(45deg);box-shadow:0 0 40px #7ad7ff}
.spk{position:absolute;color:#fff;font-size:70px;animation:spk 1s ease-in-out infinite}
@keyframes spk{50%{transform:scale(.3);opacity:.2}}
.ttl{position:absolute;top:150px;left:60px;right:60px;text-align:center;font:italic 700 92px/1.05 Fraunces;animation:fd .5s both}
.lbl{position:absolute;top:1170px;left:50%;margin-left:-320px;width:640px;background:#f7e6c8;color:#3a0613;padding:30px 40px;text-align:center;font:400 76px/1.1 Caveat;transform:rotate(-3deg);box-shadow:0 20px 30px rgba(0,0,0,.4);animation:pp .4s both}
.pile{position:absolute;top:500px;left:0;right:0;text-align:center;font-size:150px;line-height:1.2;animation:fd .4s both}
.big{position:absolute;top:560px;left:60px;right:60px;text-align:center;font:italic 700 150px/1 Fraunces;animation:pp .4s both}
.big em{color:#f0c75e}
#sig{bottom:60px;left:0;right:0;text-align:center;font:italic 700 32px Fraunces;color:#c9a07a}
#cap{top:1440px}
#cap .w{font:italic 700 88px/1.05 Fraunces;color:#f7e6c8}
#cap .w.on{color:#f0c75e}
.info{position:absolute;top:940px;left:60px;right:60px;border:3px solid #f0c75e;border-radius:24px;padding:40px;text-align:center;font:700 50px/1.5 Fraunces;animation:pp .35s both 1.2s}
.legal{color:#f7e6c8;bottom:120px}
""",[
('data-impact="0.9"','<div class="box"><div class="lid"></div><div class="neck"></div><div class="gem"></div><div class="spk" style="top:60px;left:120px">✦</div><div class="spk" style="top:200px;right:110px;animation-delay:.4s">✦</div></div><div class="ttl" style="animation-delay:.6s">Le collier<br>de grand-mère</div><div class="lbl" style="animation-delay:1.4s">qui le reçoit ?</div>'),
('','<div class="ttl">Sans précision…</div><div class="pile" style="animation-delay:.6s">💍📿🪙<br>🏠🚗💵</div><div class="lbl" style="top:880px;animation-delay:1.8s">→ dans le partage</div><div class="lbl" style="top:1130px;background:#f0c75e;animation-delay:3.4s">Legs particulier : <b>« à ma petite-fille Awa »</b></div>'),
('','<div class="big" style="animation-delay:.2s">Un objet.<br><em>Un nom.</em></div>'),
('','<div class="ttl" style="top:220px;font-size:116px">Écris<br>« PROTÈGE »<br>en commentaire</div><div class="info">'+INFO+'</div>'+LEGAL),
])
# ---------- v40 médaille animal
page(40,"Médaille — animal de compagnie","médaille d'animal en forme d'os, empreintes de pattes, turquoise et jaune, Archivo Black + Caveat","""
#stage{background:#2bc4b4;font-family:Inter,sans-serif;color:#10302c}
"""+PP+"""
.paws i{position:absolute;font-style:normal;font-size:90px;opacity:0;animation:pw .3s both}
@keyframes pw{to{opacity:.35}}
.cat{position:absolute;top:340px;left:0;right:0;text-align:center;font-size:360px;line-height:1;animation:pp .4s cubic-bezier(.2,1.7,.4,1) both}
.bone{position:absolute;top:820px;left:50%;margin-left:-360px;width:720px;height:260px;background:#ffd23f;border-radius:130px;display:flex;align-items:center;justify-content:center;flex-direction:column;font:400 72px/1 'Archivo Black';box-shadow:0 16px 0 #c99a00;animation:sw .5s cubic-bezier(.3,1.6,.5,1) both}
.bone small{font:400 56px Caveat}
@keyframes sw{from{transform:rotate(-30deg) scale(.4);opacity:0}to{transform:none;opacity:1}}
.q{position:absolute;top:150px;left:60px;right:60px;text-align:center;font:400 104px/1 'Archivo Black';color:#fff;text-shadow:0 8px 0 #10302c;animation:fd .4s both}
.no{position:absolute;top:500px;left:110px;right:110px;background:#fff;border-radius:40px;padding:40px;text-align:center;font:400 64px/1.1 'Archivo Black';animation:pp .4s both}
.no b{color:#e8434b}
.card{position:absolute;top:880px;left:90px;right:90px;background:#ffd23f;border-radius:40px;padding:40px;font:400 66px/1.25 Caveat;box-shadow:0 16px 0 #c99a00;animation:pp .4s both}
.card b{font:400 54px 'Archivo Black'}
.big{position:absolute;top:620px;left:60px;right:60px;text-align:center;font:400 130px/1 'Archivo Black';color:#fff;text-shadow:0 10px 0 #10302c;animation:pp .4s both}
#sig{bottom:60px;left:0;right:0;text-align:center;font:700 28px Inter;color:#10302c}
#cap{top:1440px}
#cap .w{font:400 86px/1.05 'Archivo Black';color:#fff;text-shadow:0 6px 0 #10302c}
#cap .w.on{color:#ffd23f}
.info{position:absolute;top:940px;left:60px;right:60px;background:#fff;border-radius:30px;padding:40px;text-align:center;font:700 48px/1.55 Inter;animation:pp .35s both 1.2s}
.legal{color:#10302c;bottom:120px}
""",[
('data-impact="0.6"','<div class="paws">'+"".join(f'<i style="left:{x}px;top:{y}px;transform:rotate({r}deg);animation-delay:{d}s">🐾</i>' for x,y,r,d in [(80,1250,-20,.1),(240,1150,-10,.25),(380,1260,0,.4),(560,1150,10,.55),(720,1260,20,.7),(880,1150,25,.85)])+'</div><div class="cat" style="animation-delay:.05s">🐈</div><div class="bone" style="animation-delay:.6s">MINOU<small>si je ne suis plus là ?</small></div><div class="q" style="animation-delay:1.2s">Il ira où ?</div>'),
('','<div class="no" style="animation-delay:.3s">Un animal<br><b>ne peut pas hériter</b> 🚫</div><div class="card" style="animation-delay:2.4s"><b>Dans ton testament :</b><br>→ « Je confie Minou à Fatou »<br>→ + une somme pour ses soins 🩺</div>'),
('','<div class="big" style="animation-delay:.2s">Pense à lui<br>aussi 🐾</div>'),
('','<div class="q" style="top:220px;font-size:116px">Écris<br>« PROTÈGE »<br>en commentaire</div><div class="info">'+INFO+'</div>'+LEGAL),
])
