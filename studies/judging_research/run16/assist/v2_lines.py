"""Notes only, at the maintainer's 14:05 ask: song 32's 15 exact lines against the engine's V2 (third reading) on the same lines, line by
line, with I1 (self_cloze.score on the line's pitches; whole-song context also given) and measures that read direction:
  steps    share of moves of 0 to 2 semitones          turns   direction changes / non-zero moves - 1
  travel   |last - first| / sum |moves| (1 = straight, 0 = back where it began)
  recip    share of moves whose reverse also occurs in the line (run 17's gr_recip: shuttling)
  peak_out 1 if the move after the line's (first) highest note is a step down (1 or 2), 0 if a leap or up; NaN if the peak ends the line
  leaps    moves of a fourth or more
Usage: python3 v2_lines.py <song32_notes.json> <third_reading.song.json> -> v2_lines.json"""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "r16_7_self_cloze")); import self_cloze as S
s32 = json.load(open(sys.argv[1])); rec = json.load(open(sys.argv[2]))
def meas(p):
    p = list(map(int, p)); iv = np.diff(p); a = np.abs(iv); nz = iv[iv != 0]; sg = np.sign(nz)
    k = int(np.argmax(p)); po = np.nan if k >= len(p) - 1 else float(-2 <= p[k + 1] - p[k] <= -1)
    T = [(p[i], p[i + 1]) for i in range(len(p) - 1) if p[i] != p[i + 1]]
    return dict(n=len(p), i1=S.score(p), steps=float(np.mean(a <= 2)) if len(a) else np.nan, turns=float(np.mean(sg[1:] != sg[:-1])) if len(sg) > 1 else np.nan,
                travel=float(abs(p[-1] - p[0]) / a.sum()) if a.sum() else np.nan, recip=float(np.mean([(b, c) in T for c, b in T])) if T else np.nan,
                peak_out=po, leaps=int((a >= 5).sum()), pitches=p)
v2 = {}
for n in rec["melody"]["notes"]: v2.setdefault((n["sec"], n["line"]), []).append((n["on"], n["midi"]))
rows = []
for l in s32["lines"]:
    if l["kind"] != "exact": continue
    o = [n["midi"] for n in sorted(l["notes"], key=lambda n: n["on"])]; e = [p for _, p in sorted(v2.get((l["section"], l["line"] - 1), []))]
    if len(e) < 2: continue
    rows.append(dict(section=l["section"], line=l["line"], words=l["words"], original=meas(o), v2=meas(e)))
out = dict(lines=rows)
for k in ("i1", "steps", "turns", "travel", "recip", "peak_out", "leaps"):
    a = [(r["original"][k], r["v2"][k]) for r in rows if r["original"][k] is not None and r["v2"][k] is not None and np.isfinite(r["original"][k]) and np.isfinite(r["v2"][k])]
    better = dict(i1=lambda x, y: x > y, steps=lambda x, y: x > y, turns=lambda x, y: x < y, travel=lambda x, y: x > y, recip=lambda x, y: x < y, peak_out=lambda x, y: x > y, leaps=lambda x, y: x < y)[k]
    out[k] = dict(lines=len(a), original_mean=float(np.mean([x for x, _ in a])), v2_mean=float(np.mean([y for _, y in a])),
                  original_ahead=sum(better(x, y) for x, y in a), v2_ahead=sum(better(y, x) for x, y in a))
json.dump(out, open(os.path.join(HERE, "v2_lines.json"), "w"), indent=1, default=float)
for r in rows:
    o, e = r["original"], r["v2"]; print(f"{r['section']} {r['line']}: {r['words'][:40]!r}")
    print("   orig", o["pitches"], {k: (round(o[k], 2) if isinstance(o[k], float) else o[k]) for k in ("i1", "steps", "turns", "travel", "recip", "peak_out", "leaps")})
    print("   V2  ", e["pitches"], {k: (round(e[k], 2) if isinstance(e[k], float) else e[k]) for k in ("i1", "steps", "turns", "travel", "recip", "peak_out", "leaps")})
for k in ("i1", "steps", "turns", "travel", "recip", "peak_out", "leaps"): print(k, out[k])
