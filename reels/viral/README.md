# Reels viraux (série 2) : une identité visuelle par vidéo

Chaque vidéo a sa propre page `vNN/index.html`, avec ses polices, ses couleurs et sa mise en scène. Toutes reposent sur le même moteur.

| Fichier | Rôle |
|---|---|
| `rt.js` | Moteur commun : durées des scènes (voix + 0,25 s d'avance), sous-titres dynamiques par groupes de 3 mots, signature, rendu image par image |
| `base.css` | Gabarit 1080×1920, scènes, emplacement des sous-titres |
| `fonts.css` + `fonts/` | Polices embarquées (Anton, Archivo Black, Bebas Neue, Caveat, Monoton, Press Start 2P, VT323, etc.) |
| `build.py` | Découpe de la voix, `timing.js`, rendu, mixage (impact + voix + CTA commun `../vo/cta.mp3`), loudnorm −14 LUFS |
| `render.js` | Rendu Playwright vers ffmpeg |
| `snap.js` | Planche de captures de contrôle : `node snap.js v01 out.png 0.2 3 8` |

## Écrire une page

- Chaque scène est une `<section class="scene" data-vo="texte dit">`, dans l'ordre : hook, valeur…, puis le CTA en dernier.
- Toutes les animations CSS d'une scène partent du début de cette scène. On fixe le moment avec `animation-delay`, en secondes.
- Un élément hors scène portant `data-s="k"` démarre au début de la scène k et reste visible ensuite (exemple : le fil de discussion de v03).
- `data-impact="0.15"` sur la scène 0 place le son d'impact du hook.
- `data-nocap` désactive les sous-titres d'une scène.
- `window.onFrame(t, scène, local)` sert aux effets scriptés (exemple : la saisie de v08).
- Ne pas animer `visibility` : cela rend un élément visible hors de sa scène. Animer `opacity` à la place.

## Voix

La voix est celle de Carenne (voir `../voice.json`). On la génère en une seule prise par vidéo, avec les scènes séparées par « … ».
Les coupes vont dans `vNN/cuts.json` : chaque coupe est placée sur la fenêtre de 20 ms la plus silencieuse entre deux mots.

```
python3 build.py 1 2 3   # écrit out/vNN-<slug>.mp4
```

## Lots 2 et 3 : v11–v50
Visuels et scripts prêts ; voix et MP4 à faire en janvier 2027 : voir `JANVIER.md`. Générateurs : `gen/` ; slugs : `slugs.json` ; légendes : `LEGENDES.md`.
