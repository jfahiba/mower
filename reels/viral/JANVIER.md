# Lots 2 et 3 (v11–v50) : finir les vidéos (voix + MP4)

Scripts, visuels et identités sont prêts (`v11/` à `v50/` : `script.txt`, `index.html`, `timing.js` provisoire).
Il manque seulement la voix de Carenne, faute de crédits ElevenLabs en décembre 2026 (réinitialisation vers le 6 janvier 2027).

## Étapes (dans `reels/viral/`)
1. **Crédits** : `account_get_usage` ; il faut environ 3 600 caractères par lot de 20 voix, soit environ 7 200 pour v11–v50.
2. **Voix** : pour chaque `vNN`, `creative_generate_speech`
   - texte = contenu de `vNN/script.txt` (les segments sont séparés par « … »)
   - voice_id `2mKBTbY0l488i1XZBHuM`, modèle `eleven_v4`, `generations_count` 1, flow `JhiLHd8x3yIFxYj4YfHR`
   - interroger `creative_get_flow_run_status`, puis télécharger le MP3 dans `vNN/full.mp3`.
3. **Coupes** : remplir `gaps.json`
   - de préférence avec l'horodatage des mots : `{"11": [[fin_seg1, debut_seg2], [fin_seg2, debut_seg3]]}` ;
   - sinon `{"11": "auto", ...}` ;
   - puis `python3 gen/cuts.py gaps.json --write`. Écouter les coupes en `auto`.
4. **Rendu** : `python3 build.py 11 12 … 50`. Ce script remplace `timing.js` par les vraies durées et produit `out/vNN-<slug>.mp4`.
5. **Contrôle** : `node snap.js vNN /tmp/x.png 0.15 1.5 3 6.5 9.5 12.5 16`, puis commit.

## Modifier un visuel
Les pages sont générées par `gen/b1.py` (v11–15), `gen/b2.py` (v16–20), `gen/b3.py` (v21–25) `gen/b4.py` (v26–30), puis `gen/b5.py` à `gen/b8.py` (v31–50, par blocs de 5), avec les helpers de `gen/common.py`. Modifier le générateur, puis lancer `python3 gen/bN.py`.
Attention : un « … » dans une phrase casse le découpage en segments ; ne l'utiliser que comme séparateur.
