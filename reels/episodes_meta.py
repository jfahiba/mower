import json, os, subprocess

_ROOT = os.path.dirname(os.path.abspath(__file__))
_meta = json.loads(subprocess.run(
    ['node', '-e', 'const {EPISODES}=require("./episodes.js");console.log(JSON.stringify(EPISODES.map(e=>[e.n,e.slug])))'],
    cwd=_ROOT, capture_output=True, text=True, check=True).stdout)
_slugs = {n: s for n, s in _meta}


def slug_of(n):
    return _slugs[n]
