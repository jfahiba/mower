from common import *
INFO='Me Carenne Ahiba · Lexia Notaires<br>📞 514-303-3272<br>info@lexianotaires.ca'
PP="@keyframes pp{from{transform:scale(.3);opacity:0}to{transform:none;opacity:1}}@keyframes fd{from{opacity:0;transform:translateY(40px)}to{opacity:1;transform:none}}"
# ---------- v41 petites annonces
col="".join(f'<p>{t}</p>' for t in ["À VENDRE : vélo, bon état. 80 $.","CHERCHE colocataire, Rosemont.","PERDU chat gris, répond à Mimi.","COURS de piano, tous niveaux.","À DONNER : sofa trois places."])
page(41,"Petites annonces — liquidateur peut refuser","page de petites annonces de journal — papier jaunâtre, colonnes serrées, annonce encadrée au marqueur rouge, Fraunces + IBM Plex Mono","""
#stage{background:#efe7d2;font-family:'IBM Plex Mono',monospace;color:#1d1a14}
"""+PP+"""
.mast{position:absolute;top:80px;left:50px;right:50px;border-bottom:8px double #1d1a14;text-align:center;font:900 110px/1 Fraunces;padding-bottom:16px}
.mast small{display:block;font:500 30px 'IBM Plex Mono';letter-spacing:.3em;margin-top:10px}
.cols{position:absolute;top:300px;left:50px;right:50px;bottom:520px;columns:3;column-gap:30px;column-rule:2px solid #1d1a14;font:500 30px/1.35 'IBM Plex Mono';color:#5a5244}
.cols p{margin-bottom:22px;break-inside:avoid}
.ad{position:absolute;top:520px;left:120px;right:120px;background:#fffbe9;border:6px solid #1d1a14;padding:40px;font:600 50px/1.25 'IBM Plex Mono';box-shadow:0 20px 40px rgba(0,0,0,.25);animation:pp .4s cubic-bezier(.2,1.6,.4,1) both}
.ad h3{font:900 76px/1 Fraunces;margin-bottom:20px}
.ring{position:absolute;top:470px;left:70px;right:70px;height:520px;border:12px solid #d4241c;border-radius:50%;transform:rotate(-4deg);clip-path:inset(0 100% 0 0);animation:ri .8s ease-out both}
@keyframes ri{to{clip-path:inset(0 0 0 0)}}
.stamp{position:absolute;border:12px solid #d4241c;color:#d4241c;padding:20px 40px;font:900 110px/1 Fraunces;transform:rotate(-10deg);animation:st .35s cubic-bezier(.2,1.8,.4,1) both;background:rgba(239,231,210,.85)}
@keyframes st{from{transform:scale(2.5) rotate(-10deg);opacity:0}to{transform:rotate(-10deg);opacity:1}}
.note{position:absolute;font:900 64px/1.1 Fraunces;animation:fd .4s both}
#sig{bottom:60px;left:0;right:0;text-align:center;font:600 28px 'IBM Plex Mono';color:#6b6354}
#cap{top:1440px}
#cap .w{font:900 88px/1.05 Fraunces;color:#1d1a14}
#cap .w.on{color:#d4241c}
.info{position:absolute;top:960px;left:60px;right:60px;background:#fffbe9;border:6px solid #1d1a14;padding:40px;text-align:center;font:700 46px/1.55 'IBM Plex Mono';animation:pp .35s both 1.2s}
.legal{color:#1d1a14;bottom:120px}
""",[
('data-impact="0.3"','<div class="mast">LE QUOTIDIEN<small>PETITES ANNONCES</small></div><div class="cols">'+col*3+'</div><div class="ad" style="animation-delay:.1s"><h3>POSTE OFFERT</h3>Liquidateur de succession.<br>Nommé : TOI.<br>Expérience : aucune.</div><div class="ring" style="animation-delay:.6s"></div><div class="note" style="top:1140px;left:60px;right:60px;text-align:center;color:#d4241c;animation-delay:1.4s">Tu es obligé ?</div>'),
('','<div class="mast">LE QUOTIDIEN<small>PETITES ANNONCES</small></div><div class="cols" style="opacity:.35">'+col*3+'</div><div class="stamp" style="top:420px;left:170px;animation-delay:.2s">NON.</div><div class="note" style="top:700px;left:80px;right:80px;animation-delay:1s">Tu peux <span style="color:#d4241c">refuser</span> la charge.</div><div class="note" style="top:930px;left:80px;right:80px;animation-delay:3s">Si tu acceptes : tes frais sont <span style="color:#d4241c">remboursés</span> 🧾</div>'),
('','<div class="mast">LE QUOTIDIEN<small>PETITES ANNONCES</small></div><div class="ad" style="top:480px;text-align:center;animation-delay:.2s"><h3>AVIS</h3>Parles-en<br>AVANT<br>d\'accepter.</div>'),
('','<div class="mast">LE QUOTIDIEN<small>ÉDITION SPÉCIALE</small></div><div class="ad" style="top:330px;text-align:center"><h3>Écris « PROTÈGE »</h3>en commentaire</div><div class="info">'+INFO+'</div>'+LEGAL),
])
# ---------- v42 film noir
page(42,"Film noir — recherche testamentaire","film noir en noir et blanc — stores vénitiens, fumée, loupe, dossier « confidentiel », Instrument Serif + Special typewriter (IBM Plex Mono)","""
#stage{background:#0c0c0c;font-family:'IBM Plex Mono',monospace;color:#e9e6df;filter:grayscale(1) contrast(1.15)}
"""+PP+"""
.blinds{position:absolute;inset:0;background:repeating-linear-gradient(-20deg,rgba(255,255,255,.13) 0 46px,transparent 46px 110px);animation:bl 6s ease-in-out infinite alternate}
@keyframes bl{to{transform:translateX(60px)}}
.smoke{position:absolute;width:500px;height:500px;border-radius:50%;background:radial-gradient(rgba(255,255,255,.12),transparent 70%);animation:sm 4s ease-in-out infinite alternate}
@keyframes sm{to{transform:translate(80px,-120px) scale(1.4)}}
.file{position:absolute;top:520px;left:120px;right:120px;height:640px;background:#cfc6b2;color:#1a1a1a;border-radius:6px 30px 6px 6px;padding:60px 50px;font:600 46px/1.4 'IBM Plex Mono';box-shadow:0 30px 60px rgba(0,0,0,.8);transform:rotate(-3deg);animation:fd .5s both}
.file::before{content:"DOSSIER";position:absolute;top:-60px;left:0;width:300px;height:70px;background:#cfc6b2;border-radius:16px 16px 0 0;font:700 34px/70px 'IBM Plex Mono';padding-left:30px}
.conf{position:absolute;top:400px;right:40px;border:8px solid #1a1a1a;padding:10px 20px;font:900 54px Inter;transform:rotate(12deg)}
.lens{position:absolute;top:620px;left:300px;width:360px;height:360px;border-radius:50%;border:28px solid #333;box-shadow:inset 0 0 40px rgba(255,255,255,.35),0 20px 40px rgba(0,0,0,.8);background:rgba(255,255,255,.08);animation:ln 2.4s ease-in-out infinite alternate}
.lens::after{content:"";position:absolute;bottom:-190px;right:-90px;width:44px;height:220px;background:#222;border-radius:20px;transform:rotate(-45deg)}
@keyframes ln{to{transform:translate(140px,180px)}}
.ttl{position:absolute;top:150px;left:60px;right:60px;text-align:center;font:400 100px/1 'Instrument Serif';animation:fd .6s both}
.reg{position:absolute;left:100px;right:100px;border:4px solid #e9e6df;padding:36px;font:600 52px/1.3 'IBM Plex Mono';text-align:center;animation:fd .5s both}
.big{position:absolute;top:600px;left:60px;right:60px;text-align:center;font:400 150px/1 'Instrument Serif';animation:pp .5s both}
#sig{bottom:60px;left:0;right:0;text-align:center;font:400 34px 'Instrument Serif';color:#999}
#cap{top:1460px}
#cap .w{font:400 96px/1 'Instrument Serif';color:#e9e6df}
#cap .w.on{font-style:italic;text-decoration:underline}
.info{position:absolute;top:940px;left:60px;right:60px;border:4px solid #e9e6df;padding:40px;text-align:center;font:600 46px/1.55 'IBM Plex Mono';animation:pp .35s both 1.2s}
.legal{color:#e9e6df;bottom:120px}
""",[
('data-impact="1"','<div class="blinds"></div><div class="smoke" style="top:900px;left:600px"></div><div class="ttl">Un proche est décédé.</div><div class="file" style="animation-delay:.2s"><div class="conf">CONFIDENTIEL</div>Affaire : succession<br><br>Testament : <b>???</b></div><div class="lens" style="animation-delay:1s"></div>'),
('','<div class="blinds"></div><div class="ttl" style="font-size:84px">L\'enquête commence ici :</div><div class="reg" style="top:520px;animation-delay:.8s">🔎 Registre de la<br>Chambre des notaires</div><div class="reg" style="top:820px;animation-delay:2.2s">🔎 Registre du<br>Barreau du Québec</div>'),
('','<div class="blinds"></div><div class="smoke" style="top:500px;left:200px"></div><div class="big" style="animation-delay:.2s">Première<br><i>étape.</i></div>'),
('','<div class="blinds"></div><div class="ttl" style="top:240px;font-size:110px">Écris<br>« PROTÈGE »<br><i>en commentaire</i></div><div class="info">'+INFO+'</div>'+LEGAL),
])
# ---------- v43 tableau de pointage hockey
page(43,"Pointage — enfants égaux","tableau de pointage d'aréna — LED ambre, chiffres segmentés, glace bleutée, sirène, Oswald + VT323","""
#stage{background:linear-gradient(#0b0f17 0 55%,#cfe6f5 55%,#eaf5fc);font-family:Oswald,sans-serif;color:#fff}
"""+PP+"""
.ice{position:absolute;left:0;right:0;top:1056px;height:20px;background:#d1001f}
.board{position:absolute;top:150px;left:50px;right:50px;height:760px;background:#151515;border:14px solid #2a2a2a;border-radius:30px;box-shadow:0 30px 60px rgba(0,0,0,.6)}
.team{position:absolute;top:60px;width:440px;text-align:center;font:700 52px/1.1 Oswald;letter-spacing:.06em;color:#ffb300}
.sc{position:absolute;top:200px;width:440px;text-align:center;font:400 380px/1 VT323;color:#ff3b1f;text-shadow:0 0 30px #ff3b1f}
.sc span{display:inline-block;animation:pp .3s steps(3) both}
.mid{position:absolute;top:260px;left:50%;margin-left:-60px;width:120px;text-align:center;font:400 130px VT323;color:#ffb300}
.per{position:absolute;bottom:40px;left:0;right:0;text-align:center;font:400 70px VT323;color:#ffb300}
.q{position:absolute;top:1120px;left:60px;right:60px;text-align:center;font:700 92px/1 Oswald;color:#0b0f17;text-transform:uppercase;animation:fd .4s both}
.siren{position:absolute;top:60px;left:50%;margin-left:-60px;width:120px;height:80px;border-radius:60px 60px 0 0;background:#d1001f;box-shadow:0 0 60px #ff3b1f;animation:sr .4s steps(2) infinite}
@keyframes sr{50%{opacity:.2}}
.msg{position:absolute;top:300px;left:40px;right:40px;text-align:center;font:400 120px/1.05 VT323;color:#ffb300;text-shadow:0 0 20px #ffb300}
#sig{bottom:60px;left:0;right:0;text-align:center;font:500 30px Oswald;letter-spacing:.1em;color:#4a6a80}
#cap{top:1460px}
#cap .w{font:700 92px/1 Oswald;color:#0b0f17;text-transform:uppercase}
#cap .w.on{color:#d1001f}
.info{position:absolute;top:1100px;left:60px;right:60px;background:#151515;border:8px solid #2a2a2a;border-radius:24px;padding:30px;text-align:center;font:400 58px/1.3 VT323;color:#ffb300;animation:pp .35s both 1.2s}
.legal{color:#0b0f17;bottom:120px}
""",[
('data-impact="1.1"','<div class="ice"></div><div class="board"><div class="team" style="left:20px">NÉ DANS<br>LE MARIAGE</div><div class="team" style="right:20px">NÉ HORS<br>MARIAGE</div><div class="sc" style="left:20px"><span>3</span></div><div class="mid">-</div><div class="sc" style="right:20px"><span style="animation-delay:1.1s">1</span></div><div class="per">HÉRITAGE · 1re</div></div><div class="q" style="animation-delay:1.4s">Il hérite moins ?</div>'),
('','<div class="ice"></div><div class="siren"></div><div class="board"><div class="team" style="left:20px">NÉ DANS<br>LE MARIAGE</div><div class="team" style="right:20px">NÉ HORS<br>MARIAGE</div><div class="sc" style="left:20px"><span style="animation-delay:.6s">2</span></div><div class="mid">-</div><div class="sc" style="right:20px"><span style="animation-delay:.9s">2</span></div><div class="per">MÊMES DROITS</div></div><div class="q" style="animation-delay:2.4s;font-size:76px">Au Québec, tous les enfants ont les mêmes droits</div>'),
('','<div class="ice"></div><div class="siren"></div><div class="board"><div class="msg">ÉGALITÉ<br>TOTALE</div></div>'),
('','<div class="ice"></div><div class="board"><div class="msg" style="top:150px;font-size:110px">ÉCRIS<br>« PROTÈGE »<br>EN COMMENTAIRE</div></div><div class="info">'+INFO+'</div>'+LEGAL),
])
# ---------- v44 carte donneur risographie
page(44,"Carte de donneur — don d'organes","affiche en risographie — rose fluo et bleu, trame décalée, cœur qui bat, carte de donneur, Archivo Black + Inter","""
#stage{background:#fff6ee;font-family:Inter,sans-serif;color:#1d3fcf}
"""+PP+"""
.dots{position:absolute;inset:0;background:radial-gradient(circle,rgba(255,72,176,.35) 2px,transparent 2.5px) 0 0/16px 16px}
.heart{position:absolute;top:300px;left:50%;margin-left:-260px;width:520px;height:520px;animation:beat .8s ease-in-out infinite}
.heart svg{width:100%;height:100%}
.heart .a{fill:#ff48b0;mix-blend-mode:multiply}.heart .b{fill:#1d3fcf;mix-blend-mode:multiply;transform:translate(14px,10px)}
@keyframes beat{0%,100%{transform:scale(1)}15%{transform:scale(1.12)}30%{transform:scale(.98)}45%{transform:scale(1.08)}}
.ttl{position:absolute;top:120px;left:60px;right:60px;text-align:center;font:400 88px/1 'Archivo Black';color:#1d3fcf;text-shadow:6px 4px 0 #ff48b0;animation:fd .4s both}
.card{position:absolute;top:880px;left:110px;right:110px;height:380px;background:#fff;border:6px solid #1d3fcf;border-radius:30px;padding:40px;font:800 50px/1.3 Inter;box-shadow:16px 12px 0 #ff48b0;animation:pp .4s both}
.card .ck{display:inline-block;width:60px;height:60px;border:6px solid #1d3fcf;margin-right:16px;vertical-align:middle;text-align:center;line-height:44px;color:#ff48b0;font:900 60px/44px Inter}
.reg{position:absolute;left:90px;right:90px;background:#1d3fcf;color:#fff;border-radius:24px;padding:34px;text-align:center;font:400 62px/1.1 'Archivo Black';box-shadow:12px 10px 0 #ff48b0;animation:fd .4s both}
.big{position:absolute;top:880px;left:60px;right:60px;text-align:center;font:400 120px/1 'Archivo Black';color:#ff48b0;text-shadow:8px 6px 0 #1d3fcf;animation:pp .4s both}
#sig{bottom:60px;left:0;right:0;text-align:center;font:700 28px Inter;color:#1d3fcf}
#cap{top:1440px}
#cap .w{font:400 86px/1.05 'Archivo Black';color:#1d3fcf}
#cap .w.on{color:#ff48b0}
.info{position:absolute;top:960px;left:60px;right:60px;background:#fff;border:6px solid #1d3fcf;border-radius:24px;box-shadow:12px 10px 0 #ff48b0;padding:40px;text-align:center;font:800 46px/1.55 Inter;animation:pp .35s both 1.2s}
.legal{color:#1d3fcf;bottom:120px}
""",[
('data-impact="0.1"','<div class="dots"></div><div class="heart"><svg viewBox="0 0 100 100"><path class="b" d="M50 88 L12 50 A22 22 0 0 1 50 18 A22 22 0 0 1 88 50 Z"/><path class="a" d="M50 88 L12 50 A22 22 0 0 1 50 18 A22 22 0 0 1 88 50 Z"/></svg></div><div class="ttl" style="animation-delay:.6s">TU VEUX DONNER<br>TES ORGANES ?</div><div class="card" style="animation-delay:1.4s">DON D\'ORGANES<br><span class="ck">✓</span>OUI<br><span style="font-size:36px">… dis-le officiellement</span></div>'),
('','<div class="dots"></div><div class="ttl">INSCRIS<br>TON CONSENTEMENT</div><div class="reg" style="top:420px;animation-delay:.8s">REGISTRE<br>RAMQ</div><div class="reg" style="top:700px;animation-delay:1.8s;background:#ff48b0">OU REGISTRE<br>CHAMBRE DES NOTAIRES</div><div class="reg" style="top:1000px;animation-delay:3.6s;background:#fff;color:#1d3fcf;border:6px solid #1d3fcf">+ parles-en à tes proches 💬</div>'),
('','<div class="dots"></div><div class="heart" style="top:260px"><svg viewBox="0 0 100 100"><path class="b" d="M50 88 L12 50 A22 22 0 0 1 50 18 A22 22 0 0 1 88 50 Z"/><path class="a" d="M50 88 L12 50 A22 22 0 0 1 50 18 A22 22 0 0 1 88 50 Z"/></svg></div><div class="big" style="animation-delay:.2s">UN OUI QUI<br>SAUVE DES VIES</div>'),
('','<div class="dots"></div><div class="ttl" style="top:220px;font-size:116px">ÉCRIS<br>« PROTÈGE »<br>EN COMMENTAIRE</div><div class="info">'+INFO+'</div>'+LEGAL),
])
# ---------- v45 pizza
def slice_(a0,a1,c,d,txt="",dx=0,dy=0):
    return f'<div class="sl" style="background:conic-gradient(from {a0}deg,{c} 0 {a1-a0}deg,transparent 0);--dx:{dx}px;--dy:{dy}px;animation-delay:{d}s"></div>'
page(45,"Pizza — marié sans enfant","pizza vue de dessus sur planche de bois — parts qui se détachent, pepperoni, nappe à carreaux verts, Bebas Neue + Caveat","""
#stage{background:repeating-linear-gradient(0deg,rgba(255,255,255,.14) 0 60px,transparent 60px 120px),#1f6b45;font-family:'Bebas Neue',sans-serif;color:#fff}
#stage::before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(90deg,rgba(255,255,255,.12) 0 60px,transparent 60px 120px)}
"""+PP+"""
.board{position:absolute;top:420px;left:50%;margin-left:-450px;width:900px;height:900px;border-radius:50%;background:radial-gradient(#c58a4c,#8a5527);box-shadow:0 40px 60px rgba(0,0,0,.5)}
.pz{position:absolute;top:470px;left:50%;margin-left:-400px;width:800px;height:800px}
.sl{position:absolute;inset:0;border-radius:50%;-webkit-mask:radial-gradient(circle,#000 0 99%,transparent 100%);animation:out .6s cubic-bezier(.3,1.4,.5,1) both}
@keyframes out{from{transform:none}to{transform:translate(var(--dx),var(--dy))}}
.crust{position:absolute;inset:0;border-radius:50%;background:radial-gradient(circle,transparent 0 86%,#d99a4e 87% 100%);pointer-events:none}
.pep{position:absolute;inset:0;border-radius:50%;background:radial-gradient(circle at 30% 30%,#b3261e 0 34px,transparent 36px),radial-gradient(circle at 65% 25%,#b3261e 0 34px,transparent 36px),radial-gradient(circle at 70% 60%,#b3261e 0 34px,transparent 36px),radial-gradient(circle at 35% 70%,#b3261e 0 34px,transparent 36px),radial-gradient(circle at 50% 48%,#b3261e 0 34px,transparent 36px)}
.ttl{position:absolute;top:120px;left:60px;right:60px;text-align:center;font:400 104px/1 'Bebas Neue';text-shadow:0 6px 0 rgba(0,0,0,.35);animation:fd .4s both}
.ttl em{font-style:normal;color:#ffd23f}
.lb{position:absolute;background:#fff;color:#1d1d1d;border-radius:20px;padding:16px 30px;font:400 64px/1 'Bebas Neue';box-shadow:0 10px 20px rgba(0,0,0,.3);animation:pp .35s both}
.lb small{display:block;font:400 44px Caveat;color:#b3261e}
#sig{bottom:60px;left:0;right:0;text-align:center;font:400 34px 'Bebas Neue';letter-spacing:.15em;color:#d8f0e2}
#cap{top:1440px}
#cap .w{font:400 100px/1 'Bebas Neue';color:#fff;text-shadow:0 6px 0 rgba(0,0,0,.35)}
#cap .w.on{color:#ffd23f}
.info{position:absolute;top:960px;left:60px;right:60px;background:#fff;color:#1d1d1d;border-radius:24px;padding:40px;text-align:center;font:700 46px/1.55 Inter;animation:pp .35s both 1.2s}
.legal{color:#fff;bottom:120px}
""",[
('data-impact="0.1"','<div class="board"></div><div class="pz" style="animation:pp .4s cubic-bezier(.2,1.6,.4,1) both">'+slice_(0,360,"#f2c14e",99)+'<div class="pep"></div><div class="crust"></div></div><div class="ttl" style="animation-delay:.5s">Marié · sans enfant<br><em>sans testament</em></div><div class="lb" style="top:1260px;left:300px;right:300px;text-align:center;animation-delay:1.5s">Qui reçoit quoi ?</div>'),
('','<div class="board"></div><div class="pz">'+slice_(0,240,"#f2c14e",99,dx=-60,dy=30)+slice_(240,360,"#ff8a3d",1.6,dx=110,dy=-90)+'</div><div class="ttl">2/3 · 1/3</div><div class="lb" style="top:1000px;left:70px;animation-delay:.6s">ÉPOUX : 2/3<small>ton conjoint marié</small></div><div class="lb" style="top:380px;right:60px;animation-delay:2s">PARENTS : 1/3<small>même s\'ils vivent au pays ✈️</small></div>'),
('','<div class="board"></div><div class="pz">'+slice_(0,360,"#f2c14e",99)+'<div class="pep"></div><div class="crust"></div></div><div class="ttl">Ton testament<br><em>peut décider autrement</em></div>'),
('','<div class="ttl" style="top:220px;font-size:130px">Écris<br><em>« PROTÈGE »</em><br>en commentaire</div><div class="info">'+INFO+'</div>'+LEGAL),
])
