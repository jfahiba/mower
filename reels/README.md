# Moteur de reels — Notaire Carenne Ahiba · Lexia Notaires

Reels verticaux 1080×1920, 30 i/s, animés en HTML/CSS, avec voix off ElevenLabs (« la voix de Carenne », voir `voice.json`).

## Fichiers
| Fichier | Rôle |
|---|---|
| `episodes.js` | Contenu des 19 épisodes (hook, scènes, textes, légendes) + CTA commun |
| `engine.html` | Moteur d'animation (`engine.html?ep=N`), icônes SVG, scènes `myth`, `checks`, `duo`, `tip`, `grid`, `steps` |
| `render.js` | Rendu image par image (Playwright) → MP4 muet + `timeline.json` |
| `build.py` | Découpe la voix off, synchronise, rend et mixe → `out/epNN-<slug>.mp4` |
| `vo/epNN/script.txt` | Texte envoyé à ElevenLabs (parties séparées par « … ») |
| `vo/epNN/full.mp3`, `cuts.json` | Voix off complète et instants de coupe entre scènes |
| `vo/cta.mp3` | Appel à l'action final commun |
| `assets/impact.wav` | Bruit d'impact du hook |
| `LEGENDES.md` | Légendes et hashtags prêts à publier |

## Ajouter / refaire un épisode
1. Écrire l'épisode dans `episodes.js` et son texte dans `vo/epNN/script.txt` (une partie par scène : hook, scènes…, séparées par `\n\n…\n\n`).
2. Générer la voix : ElevenLabs, voice_id `2mKBTbY0l488i1XZBHuM`, modèle `eleven_v4`, 1 prise. Enregistrer en `vo/epNN/full.mp3`.
3. Écrire `vo/epNN/cuts.json` : un instant (s) par « … », placé dans le silence entre deux phrases (les horodatages de mots d'ElevenLabs donnent la zone).
4. `python3 build.py N` → `out/epNN-<slug>.mp4` (~1 min par épisode).

Aperçu dans un navigateur : servir le dossier et ouvrir `engine.html?ep=N`.

## Rappels
- Mention « Information générale — ne remplace pas une consultation » affichée dans chaque reel.
- Faire valider le contenu juridique par la notaire avant publication.
- Voix de synthèse : cocher l'étiquette « contenu généré par IA » sur Instagram/TikTok/YouTube.
