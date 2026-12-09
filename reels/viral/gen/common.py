import os
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CTA_VO="La vie est fragile. Protège ceux que tu aimes : écris PROTÈGE en commentaire, ou appelle Lexia Notaires."
LEGAL='<div class="legal">Information générale — ne remplace pas une consultation.</div>'
def vo(n):
    return [x.strip() for x in open(f"{ROOT}/v{n:02d}/script.txt").read().split("…")]
def page(n,title,ident,css,scenes,sig="Me Carenne Ahiba · Lexia Notaires",outside="",js=""):
    V=vo(n)
    body=""
    for i,(attrs,html) in enumerate(scenes):
        v=CTA_VO if i==3 else V[i]
        extra=' data-nocap' if i==3 else ''
        body+=f'<section class="scene" id="s{i}"{extra} {attrs} data-vo="{v}">\n{html}\n</section>\n'
    h=f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>{title}</title>
<link rel="stylesheet" href="../fonts.css"><link rel="stylesheet" href="../base.css"><script src="timing.js"></script>
<style>
/* IDENTITÉ : {ident} */
{css}
</style></head><body><div id="stage">
{outside}
{body}</div><script>window.SIG={sig!r};{js}</script><script src="../rt.js"></script></body></html>
'''
    open(f"{ROOT}/v{n:02d}/index.html","w").write(h)
