#!/usr/bin/env python3
"""Assemble un reel viral : découpe la voix, écrit timing.js, rend les images, mixe.
Usage : python3 build.py 1 2 3   (dossiers v01, v02…)
Par vidéo : vNN/full.mp3 (voix, scènes séparées par « … »), vNN/cuts.json, vNN/index.html
Commun : ../vo/cta.mp3, ../assets/impact.wav"""
import json, os, subprocess, sys
ROOT = os.path.dirname(os.path.abspath(__file__)); REELS = os.path.dirname(ROOT); FPS = 30
SLUGS = {1: 'flash-union-parentale', 2: 'recu-conjoint-de-fait', 3: 'groupe-famille-testament', 4: 'moniteur-mandat',
         5: 'game-over-testament', 6: 'polaroid-famille-recomposee', 7: 'un-tiers-deux-tiers-zero', 8: 'recherche-proteger-famille',
         9: 'carte-embarquement', 10: 'vrai-ou-faux'}
def sh(c): subprocess.run(c, shell=True, check=True)
def dur(p): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True, check=True).stdout)
def build(n):
    d = os.path.join(ROOT, f'v{n:02d}'); full = os.path.join(d, 'full.mp3')
    cuts = json.load(open(os.path.join(d, 'cuts.json'))); b = [0.0] + cuts + [dur(full)]
    segs, durs = [], []
    for k in range(len(b) - 1):
        a2 = b[k] + (0.06 if k else 0); seg = os.path.join(d, f'seg{k}.wav')
        sh(f'ffmpeg -v error -y -i "{full}" -af "atrim={a2}:{b[k+1]},asetpts=N/SR/TB,silenceremove=start_periods=1:start_threshold=-45dB,'
           f'areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse" -ar 44100 -ac 1 "{seg}"')
        segs.append(seg); durs.append(round(dur(seg), 3))
    cta = os.path.join(REELS, 'vo', 'cta.mp3'); segs.append(cta); durs.append(round(dur(cta), 3))
    open(os.path.join(d, 'timing.js'), 'w').write(f'window.TIMING = {json.dumps({"durs": durs})};\n')
    silent, tlp = os.path.join(d, 'silent.mp4'), os.path.join(d, 'timeline.json')
    sh(f'node "{os.path.join(ROOT, "render.js")}" v{n:02d} "{silent}" "{tlp}" {FPS}')
    tl = json.load(open(tlp)); inputs, filt, labels = [], [], []
    for k, seg in enumerate(segs):
        inputs.append(f'-i "{seg}"'); t = int(round((tl['scenes'][k]['start'] + tl['lead']) * 1000))
        filt.append(f'[{k}:a]aresample=44100,adelay={t}:all=1[v{k}]'); labels.append(f'[v{k}]')
    k = len(segs); imp = tl['scenes'][0]['impact'] or 0.15
    inputs.append(f'-i "{os.path.join(REELS, "assets", "impact.wav")}"')
    filt.append(f'[{k}:a]volume=0.8,adelay={int(imp*1000)}:all=1[v{k}]'); labels.append(f'[v{k}]')
    T = tl['total']
    filt.append(f'{"".join(labels)}amix=inputs={len(labels)}:normalize=0,apad=whole_dur={T},atrim=0:{T},loudnorm=I=-14:TP=-1.5:LRA=11[out]')
    mix = os.path.join(d, 'mix.m4a')
    sh(f'ffmpeg -v error -y {" ".join(inputs)} -filter_complex "{";".join(filt)}" -map "[out]" -ac 2 -c:a aac -b:a 192k "{mix}"')
    os.makedirs(os.path.join(ROOT, 'out'), exist_ok=True); out = os.path.join(ROOT, 'out', f'v{n:02d}-{SLUGS[n]}.mp4')
    sh(f'ffmpeg -v error -y -i "{silent}" -i "{mix}" -map 0:v -map 1:a -c:v copy -c:a copy -shortest -movflags +faststart "{out}"')
    os.remove(silent); print(f'OK v{n:02d} {T:.1f}s -> {out}')
if __name__ == '__main__':
    for a in sys.argv[1:]: build(int(a))
