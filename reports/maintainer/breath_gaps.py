"""The maintainer's reading of 29 Dec 2026, made once, after the forecast of 28 Dec 22:04 in coord/maintainer.md.
For each of the engine's own songs (songs/p*/**/*.song.json; one file a title, the shortest path), the rest between
the last sung note of a line and the first of the next, in seconds, where it is a bar or less. No held-out song is opened."""
import json, glob, os
best = {}
for f in glob.glob('songs/p*/**/*.song.json', recursive=True):
    try: d = json.load(open(f))
    except Exception: continue
    if not d.get('bpm') or 'notes' not in d.get('melody', {}): continue
    t = d['title']
    if t not in best or len(f) < len(best[t][0]): best[t] = (f, d)
rows = []
for t, (f, d) in best.items():
    bl = d['beats'][1] - d['beats'][0] if len(d['beats']) > 1 else d['bar']
    spu = 60.0 / d['bpm'] / bl
    ns = sorted(d['melody']['notes'], key=lambda n: n['on'])
    gaps = [b['on'] - a['on'] - a['dur'] for a, b in zip(ns, ns[1:]) if (a['sec'], a['line']) != (b['sec'], b['line'])]
    gaps = [g for g in gaps if g <= d['bar']]
    if gaps: rows.append((d['bpm'], d['metre'], t, min(gaps) * spu, sum(g * spu < 0.7 for g in gaps), sum(g <= bl for g in gaps), len(gaps), f))
for r in sorted(rows): print(f"{r[0]:>4} {r[1]:>4} {r[2][:30]:30} least {r[3]:.2f}s  under 0.7s {r[4]:>2}/{r[6]:<2}  a beat or less {r[5]:>2}  {r[7]}")
