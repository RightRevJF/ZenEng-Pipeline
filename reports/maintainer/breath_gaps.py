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

# Added 29 Dec 05:15, at deep reading's ask (04:20; ledger A30), after its forecast and research vectors' check (04:25, 04:56).
# THE ACCOUNT: a reserve of T seconds of singing; a sung note spends its length; a rest of p seconds brings back i*p, never over T.
# Only rests at a line's border, or of 0.2 s and more, are counted as breaths. Read once with T = 6 and i = 10 and 8.
print("\nTHE ACCOUNT (T = 6 s). Longest stretch sung between breaths; lowest reserve with i = 10 and with i = 8 (under 0 = out of air)")
for t, (f, d) in sorted(best.items(), key=lambda kv: kv[1][1]['bpm']):
    bl = d['beats'][1] - d['beats'][0] if len(d['beats']) > 1 else d['bar']
    spu = 60.0 / d['bpm'] / bl
    ns = sorted(d['melody']['notes'], key=lambda n: n['on'])
    out = []
    for i in (10, 8):
        r, low, run, longest = 6.0, 6.0, 0.0, 0.0
        for k, n in enumerate(ns):
            r -= n['dur'] * spu; run += n['dur'] * spu; low = min(low, r); longest = max(longest, run)
            if k + 1 < len(ns):
                g = (ns[k + 1]['on'] - n['on'] - n['dur']) * spu; b = ns[k + 1]
                if g > 0 and (g >= 0.2 or (n['sec'], n['line']) != (b['sec'], b['line'])): r = min(6.0, r + i * g); run = 0.0
        out.append(low)
    print(f"{d['bpm']:>4} {d['metre']:>4} {t[:30]:30} longest {longest:5.1f}s  lowest {out[0]:6.1f}  {out[1]:6.1f}")
