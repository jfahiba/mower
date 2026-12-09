"""Points de coupe entre les 3 segments d'une voix off (vNN/full.mp3 -> vNN/cuts.json).

Usage (depuis reels/viral/) :
  python3 gen/cuts.py gaps.json            # affiche
  python3 gen/cuts.py gaps.json --write    # écrit vNN/cuts.json
gaps.json = {"11": [[fin_dernier_mot_seg1, debut_premier_mot_seg2], [fin_seg2, debut_seg3]], ...}
  (horodatage des mots, ex. creative_transcribe_audio d'ElevenLabs)
  ou {"11": "auto", ...} : plus longue pause près de la position attendue (d'après script.txt) (vérifier à l'oreille).
Coupe = fenêtre de 20 ms la plus silencieuse dans chaque intervalle.
"""
import subprocess, array, json, sys
SR = 16000; W = SR // 50
G = json.load(open(sys.argv[1])); write = "--write" in sys.argv
for ep, gaps in G.items():
    ep = int(ep)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f"v{ep:02d}/full.mp3", "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    pcm = array.array('h', raw)
    en = lambda s: (sum(x * x for x in pcm[s:s + W]) / W) ** .5
    frames = [en(s) for s in range(0, len(pcm) - W, W)]
    med = sorted(frames)[len(frames) // 2]
    if gaps == "auto":
        quiet = [e < med * 0.08 for e in frames]; runs = []; i = 0
        while i < len(quiet):
            if quiet[i]:
                j = i
                while j < len(quiet) and quiet[j]: j += 1
                if i > 0 and j < len(quiet): runs.append((j - i, i * W / SR, j * W / SR))
                i = j
            else: i += 1
        segs = [x.strip() for x in open(f"v{ep:02d}/script.txt").read().split("…")]
        dur = len(frames) * W / SR; tot = sum(map(len, segs)); gaps = []; c = 0
        for k in range(len(segs) - 1):
            c += len(segs[k]); exp = dur * c / tot
            cand = [r for r in runs if abs((r[1] + r[2]) / 2 - exp) < dur * 0.2] or runs
            _, a, b = max(cand, key=lambda r: r[0] - 20 * abs((r[1] + r[2]) / 2 - exp) / dur)
            gaps.append((a, b))
    cuts = []; rel = []
    for a, b in gaps:
        lo, hi = int((a - 0.03) * SR), int((b + 0.03) * SR); best = None
        for s in range(lo, max(hi - W, lo + 1), SR // 400):
            e = en(s)
            if best is None or e < best: best, bt = e, (s + W / 2) / SR
        cuts.append(round(bt - 0.03, 3)); rel.append(round(best / med, 3))
    print(ep, gaps, "->", cuts, "énergie relative", rel)
    if write: json.dump(cuts, open(f"v{ep:02d}/cuts.json", "w"))
