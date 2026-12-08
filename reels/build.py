#!/usr/bin/env python3
"""Assemble un épisode : découpe la voix off, écrit timing.js, rend les images, mixe l'audio.

Usage : python3 build.py 19        (ou plusieurs : python3 build.py 1 2 3)
Prérequis par épisode : vo/epNN/full.mp3 (voix complète, scènes séparées par « … »)
                        vo/epNN/cuts.json (instants des « … » donnés par ElevenLabs)
Commun : vo/cta.mp3, assets/impact.wav
"""
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
FPS = 30


def sh(cmd):
    subprocess.run(cmd, shell=True, check=True)


def dur(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path],
                         capture_output=True, text=True, check=True).stdout
    return float(out.strip())


def build(n):
    pad = f"{n:02d}"
    d = os.path.join(ROOT, 'vo', f'ep{pad}')
    full = os.path.join(d, 'full.mp3')
    cuts = json.load(open(os.path.join(d, 'cuts.json')))
    total = dur(full)
    bounds = [0.0] + cuts + [total]
    segs, durs = [], []
    for k in range(len(bounds) - 1):
        a, b = bounds[k], bounds[k + 1]
        # coupe juste avant le « … » ; le segment suivant démarre juste après
        a2 = a + (0.06 if k else 0)
        seg = os.path.join(d, f'seg{k}.wav')
        sh(f'ffmpeg -v error -y -i "{full}" -af "atrim={a2}:{b},asetpts=N/SR/TB,'
           f'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse" '
           f'-ar 44100 -ac 1 "{seg}"')
        segs.append(seg)
        durs.append(round(dur(seg), 3))
    cta = os.path.join(ROOT, 'vo', 'cta.mp3')
    durs.append(round(dur(cta), 3))
    segs.append(cta)
    with open(os.path.join(d, 'timing.js'), 'w') as f:
        f.write(f'window.TIMING = {json.dumps({"durs": durs})};\n')

    # rendu image par image -> MP4 muet + timeline
    silent = os.path.join(d, 'silent.mp4')
    tl_path = os.path.join(d, 'timeline.json')
    sh(f'node "{os.path.join(ROOT, "render.js")}" {n} "{silent}" "{tl_path}" {FPS}')
    tl = json.load(open(tl_path))

    # mixage : chaque réplique au début de sa scène (+ LEAD), impact au moment du tampon du hook
    inputs, filt, labels = [], [], []
    for k, seg in enumerate(segs):
        inputs.append(f'-i "{seg}"')
        t = int(round((tl['scenes'][k]['start'] + tl['lead']) * 1000))
        filt.append(f'[{k}:a]aresample=44100,adelay={t}:all=1[v{k}]')
        labels.append(f'[v{k}]')
    imp = tl['scenes'][0]['impact'] or 1.4
    inputs.append(f'-i "{os.path.join(ROOT, "assets", "impact.wav")}"')
    k = len(segs)
    filt.append(f'[{k}:a]volume=0.8,adelay={int(imp * 1000)}:all=1[v{k}]')
    labels.append(f'[v{k}]')
    T = tl['total']
    filt.append(f'{"".join(labels)}amix=inputs={len(labels)}:normalize=0,apad=whole_dur={T},atrim=0:{T},'
                f'loudnorm=I=-14:TP=-1.5:LRA=11[out]')
    mix = os.path.join(d, 'mix.m4a')
    sh(f'ffmpeg -v error -y {" ".join(inputs)} -filter_complex "{";".join(filt)}" -map "[out]" -ac 2 -c:a aac -b:a 192k "{mix}"')

    from episodes_meta import slug_of
    out = os.path.join(ROOT, 'out', f'ep{pad}-{slug_of(n)}.mp4')
    sh(f'ffmpeg -v error -y -i "{silent}" -i "{mix}" -map 0:v -map 1:a -c:v copy -c:a copy -shortest -movflags +faststart "{out}"')
    os.remove(silent)
    print(f'OK ep{pad} {T:.1f}s -> {out}')


if __name__ == '__main__':
    for a in sys.argv[1:]:
        build(int(a))
