from common import *
INFO='Me Carenne Ahiba · Lexia Notaires<br>📞 514-303-3272<br>info@lexianotaires.ca'
PP="@keyframes pp{from{transform:scale(.3);opacity:0}to{transform:none;opacity:1}}@keyframes fd{from{opacity:0;transform:translateY(40px)}to{opacity:1;transform:none}}"
# ---------- v31 BD pop art
page(31,"BD — assurance-vie et ex","bande dessinée pop art — trame de points, cases noires épaisses, bulles, onomatopées BAM, Bangers-like via Anton + Permanent Marker","""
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
('data-impact="0.15"','''<div class="panel pink" style="top:150px;left:60px;right:60px;height:1150px;animation-delay:0s"><div class="cap" style="top:30px;left:30px">Plus tard…</div><div class="fig" style="top:420px;left:330px">💰</div></div>
<div class="burst" style="top:240px;left:260px;animation-delay:.15s"></div><div class="bam" style="top:420px;left:290px;animation-delay:.15s">BAM!</div>
<div class="bub" style="top:860px;left:120px;right:120px;animation-delay:1.1s">« Ton ex encaisse ton assurance-vie. »</div>'''),
('','''<div class="panel blue" style="top:150px;left:60px;width:440px;height:560px;animation-delay:.2s"><div class="cap" style="top:20px;left:20px">Conjoints de fait</div><div class="fig" style="top:180px;left:90px">💔</div></div>
<div class="panel" style="top:150px;right:60px;width:440px;height:560px;animation-delay:1.6s"><div class="cap" style="top:20px;left:20px">Séparés</div><div style="position:absolute;top:170px;left:30px;right:30px;font:400 80px/1.05 Anton;text-align:center">BÉNÉFICIAIRE :<br><span style="color:#e8112d">TOUJOURS L'EX</span></div></div>
<div class="panel pink" style="top:780px;left:60px;right:60px;height:520px;animation-delay:4.2s"><div class="cap" style="top:20px;left:20px">Mariés</div><div style="position:absolute;top:150px;left:40px;right:40px;font:400 110px/1.05 Anton;text-align:center;color:#fff;-webkit-text-stroke:5px #111;paint-order:stroke">LE DIVORCE<br>L'ANNULE ✓</div></div>'''),
('','''<div class="burst" style="top:300px;left:260px;animation-delay:.1s"></div><div class="fig" style="top:440px;left:400px;font-size:240px;animation:pp .3s both .2s">🔍</div>
<div class="bub" style="top:930px;left:100px;right:100px;animation-delay:.6s">Vérifie tes bénéficiaires… aujourd'hui !</div>'''),
('','<div class="panel" style="top:180px;left:60px;right:60px;height:700px"><div style="position:absolute;inset:60px;text-align:center;font:400 120px/1.05 Anton">ÉCRIS<br><span style="color:#e8112d">« PROTÈGE »</span><br>EN COMMENTAIRE</div></div><div class="info">'+INFO+'</div>'+LEGAL),
])
# ---------- v32 ticker bourse
tick=" ".join(f"<span>{a} <b class='{c}'>{b}</b></span>" for a,b,c in [("REER","▲ 4,2 %","u"),("CELI","▲ 2,8 %","u"),("FERR","▼ 0,6 %","d"),("CRI","▲ 1,1 %","u")]*3)
page(32,"Bourse — REER et bénéficiaire","écran de courtage — fond bleu nuit, chandeliers verts et rouges, bandeau défilant, Inter + JetBrains Mono","""
#stage{background:linear-gradient(#06101f,#0b1c35);font-family:Inter,sans-serif;color:#e8eef7}
"""+PP+"""
.grid{position:absolute;inset:0;background:linear-gradient(rgba(255,255,255,.05) 1px,transparent 1px) 0 0/100% 120px,linear-gradient(90deg,rgba(255,255,255,.05) 1px,transparent 1px) 0 0/120px 100%}
.tk{position:absolute;top:110px;left:0;right:0;height:90px;background:#0f2748;border-block:2px solid #1e3d6b;overflow:hidden;white-space:nowrap;font:600 46px/90px 'JetBrains Mono'}
.tk div{display:inline-block;animation:tk 8s linear infinite}
@keyframes tk{to{transform:translateX(-50%)}}
.tk span{margin-right:60px}.u{color:#22d37a}.d{color:#ff4d5e}
.chart{position:absolute;left:60px;right:60px;top:300px;height:700px}
.c{position:absolute;bottom:0;width:56px;border-radius:6px;transform-origin:bottom;animation:grow .3s both}
.c::before{content:"";position:absolute;left:26px;width:4px;top:-40px;bottom:-40px;background:inherit;opacity:.7}
@keyframes grow{from{transform:scaleY(0)}to{transform:none}}
.ttl{position:absolute;top:240px;left:60px;right:60px;font:900 92px/1.02 Inter;letter-spacing:-.02em;animation:fd .4s both}
.ttl em{font-style:normal;color:#22d37a}
.q{position:absolute;top:1060px;left:60px;right:60px;font:900 120px/1 Inter;color:#ffd23f;animation:pp .35s both}
.form{position:absolute;top:580px;left:60px;width:440px;height:520px;border-radius:24px;background:#13294a;border:3px solid #2a4f86;padding:36px;font:600 40px/1.4 Inter;animation:fd .4s both}
.form .x{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:900 300px Inter;color:#ff4d5e;animation:pp .3s both}
.test{position:absolute;top:580px;right:60px;width:440px;height:520px;border-radius:24px;background:#0f3a2a;border:3px solid #22d37a;padding:36px;font:600 40px/1.4 Inter;animation:fd .4s both}
.test b{display:block;font:900 200px/1 Inter;color:#22d37a;text-align:center;margin-top:30px}
.lbl{font:800 34px 'JetBrains Mono';color:#8fb3e8;margin-bottom:20px}
.alert{position:absolute;top:520px;left:80px;right:80px;border:6px solid #ffd23f;border-radius:30px;padding:50px;text-align:center;font:900 96px/1.05 Inter;color:#ffd23f;animation:pp .35s both}
#sig{bottom:60px;left:0;right:0;text-align:center;font:600 28px 'JetBrains Mono';color:#6f8fbf}
#cap{top:1440px}
#cap .w{font:900 86px/1.05 Inter;color:#fff;letter-spacing:-.02em}
#cap .w.on{color:#22d37a}
.info{position:absolute;top:960px;left:60px;right:60px;background:#13294a;border:3px solid #22d37a;border-radius:24px;padding:40px;text-align:center;font:700 48px/1.55 Inter;animation:pp .35s both 1.2s}
.legal{color:#e8eef7;bottom:120px}
""",[
('data-impact="1.2"','<div class="grid"></div><div class="tk"><div>'+tick+' '+tick+'</div></div><div class="chart">'+"".join(f'<div class="c" style="left:{k*80}px;height:{h}px;background:{"#22d37a" if g else "#ff4d5e"};animation-delay:{.05+k*.07:.2f}s"></div>' for k,(h,g) in enumerate([(200,1),(260,1),(230,0),(330,1),(380,1),(340,0),(450,1),(520,1),(480,0),(600,1),(650,1),(700,1)]))+'</div><div class="q" style="animation-delay:1.2s">BÉNÉFICIAIRE : ???</div>'),
('','<div class="grid"></div><div class="ttl">REER · CELI <em>en banque</em><br>au Québec</div><div class="form" style="animation-delay:1s"><div class="lbl">FORMULAIRE</div>Bénéficiaire :<br>__________<div class="x" style="animation-delay:2.4s">✕</div></div><div class="test" style="animation-delay:3.4s"><div class="lbl">TESTAMENT</div>Désignation<b>✓</b></div>'),
('','<div class="grid"></div><div class="alert" style="animation-delay:.2s">SAUF<br>PRODUITS<br>D\'ASSURANCE</div><div class="q" style="top:1100px;font-size:84px;text-align:center;animation-delay:1.4s">Vérifie le tien 🔎</div>'),
('','<div class="grid"></div><div class="ttl" style="text-align:center;font-size:120px;top:220px">Écris<br><em>« PROTÈGE »</em><br>en commentaire</div><div class="info">'+INFO+'</div>'+LEGAL),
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
('','<div class="ttl" style="font-size:84px">SON TUTEUR…</div>'+brick(120,1180,840,"#0055bf",.4,"+ 40 000 $")+'<div class="tag" style="top:430px;left:80px;animation-delay:1.6s">📋 inventaire</div><div class="tag" style="top:560px;left:300px;animation-delay:2s">📑 rapports</div><div class="tag" style="top:690px;left:120px;animation-delay:2.4s">👥 conseil de tutelle</div>'+brick(220,1040,640,"#00a650",3.6,"ADMINISTRATEUR")+'<div class="tag" style="top:850px;left:230px;right:230px;text-align:center;background:#00a650;color:#fff;border-color:#00a650;animation-delay:4.2s">nommé dans ton testament</div>'),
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
('','<div class="lock" style="animation-delay:.2s"></div><div class="two" style="animation-delay:.8s">Mariés :<br><em>consentement</em><br>de ton époux</div><div class="two" style="top:1180px;font-size:60px;animation-delay:3.4s">pour vendre 🏷️ · pour hypothéquer 🏦</div>'),
('','<div class="big" style="animation-delay:.2s">Elle protège<br><em>toute</em><br>la famille 🏡</div>'),
('','<div class="big" style="top:220px;font-size:110px">Écris<br><em>« PROTÈGE »</em><br>en commentaire</div><div class="info">'+INFO+'</div>'+LEGAL),
])
# ---------- v35 guichet automatique
page(35,"Guichet — procuration vs mandat","écran de guichet automatique générique — boutons latéraux, écran bleu pixelisé, clavier, VT323 + Inter","""
#stage{background:linear-gradient(#5d6670,#2e343a);font-family:Inter,sans-serif;color:#fff}
"""+PP+"""
.atm{position:absolute;top:120px;left:50px;right:50px;bottom:470px;background:linear-gradient(#3a4148,#20252a);border-radius:40px;box-shadow:inset 0 4px 0 rgba(255,255,255,.15),0 30px 60px rgba(0,0,0,.5)}
.scr{position:absolute;top:70px;left:130px;right:130px;height:900px;background:#0d3fa6;border:14px solid #111;border-radius:16px;box-shadow:inset 0 0 60px rgba(0,0,0,.5);padding:50px 40px;font:400 70px/1.1 VT323;overflow:hidden}
.scr::after{content:"";position:absolute;inset:0;background:repeating-linear-gradient(rgba(0,0,0,.15) 0 3px,transparent 3px 6px)}
.btn{position:absolute;width:80px;height:70px;background:#c9ced4;border-radius:10px;box-shadow:inset 0 -8px 0 #8b9198}
.opt{display:flex;justify-content:space-between;background:#fff;color:#0d3fa6;padding:14px 24px;margin-top:34px;font:400 64px VT323;animation:fd .3s both}
.opt.sel{background:#ffd23f}
.hd{font:400 84px VT323;text-align:center;color:#ffd23f}
.err{position:absolute;inset:0;background:#b3001b;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;font:400 96px/1.05 VT323;animation:pp .3s steps(3) both}
.slot{position:absolute;bottom:60px;left:200px;right:200px;height:40px;background:#111;border-radius:20px}
.card{position:absolute;bottom:80px;left:50%;margin-left:-170px;width:340px;height:210px;border-radius:20px;background:linear-gradient(135deg,#ffd23f,#e09a00);animation:ins .6s both}
@keyframes ins{from{transform:translateY(200px)}to{transform:none}}
#sig{bottom:60px;left:0;right:0;text-align:center;font:600 28px Inter;color:#c9ced4}
#cap{top:1490px}
#cap .w{font:400 104px/1 VT323;color:#fff}
#cap .w.on{color:#ffd23f}
.info{position:absolute;top:960px;left:60px;right:60px;background:#0d3fa6;border:8px solid #111;border-radius:20px;padding:40px;text-align:center;font:400 66px/1.3 VT323;animation:pp .35s both 1.2s}
.legal{color:#fff;bottom:120px}
""",[
('data-impact="1.3"','<div class="atm">'+"".join(f'<div class="btn" style="left:30px;top:{300+k*130}px"></div><div class="btn" style="right:30px;top:{300+k*130}px"></div>' for k in range(4))+'<div class="scr"><div class="hd">BIENVENUE</div><div class="opt" style="animation-delay:.3s">PROCURATION <span>✓</span></div><div class="opt sel" style="animation-delay:.6s">C\'EST ASSEZ ? <span>?</span></div><div class="err" style="animation-delay:1.3s">⚠<br>OPÉRATION<br>REFUSÉE</div></div></div>'),
('','<div class="atm"><div class="scr"><div class="hd">SI TU DEVIENS INAPTE</div><div class="opt" style="animation-delay:.4s">PROCURATION <span style="color:#b3001b">✕</span></div><div class="opt" style="animation-delay:1.2s">PEUT NE PLUS <span></span></div><div class="opt" style="animation-delay:1.6s">SUFFIRE <span></span></div><div class="opt sel" style="animation-delay:3.2s">MANDAT DE <span></span></div><div class="opt sel" style="animation-delay:3.4s">PROTECTION <span>✓</span></div></div></div>'),
('','<div class="atm"><div class="scr"><div class="hd" style="margin-top:200px;font-size:120px">LES DEUX<br>ONT LEUR<br>RÔLE</div></div><div class="slot"></div><div class="card" style="animation-delay:.3s"></div></div>'),
('','<div class="atm" style="bottom:1000px"><div class="scr" style="height:620px"><div class="hd" style="font-size:100px;margin-top:40px">ÉCRIS<br>« PROTÈGE »<br>EN COMMENTAIRE</div></div></div><div class="info">'+INFO+'</div>'+LEGAL),
])
