"""chant_cases.py: the maintainer's 14:55 ask. For every run of 5 or more notes on one pitch, in both sides of every pair with records (and song 60),
what goes with it: section, line, bars, words, the rhythm under the pitch (distinct lengths among the run's notes; the onsets on or off beats),
the chords under it (how many changes), where the run's last note sits (stressed? the line's key word?), and where the line goes after
(the interval to the next note; is that note stressed; on a beat). One row per run; the kept/set-aside label from the file name."""
import os, sys, glob, json, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "framework", "order_harmony")); import oh_measures as O
FILES = sorted(glob.glob(os.path.join(HERE, "song*_*.song.json")))
EXT = {"song60_kept_chanting": "../../../songs/p70/lyric60.song.json", "song60_rejected_nochant": "../../../songs/p70/lyric60.nochant.song.json"}
def runs(R):
    out = []; L = collections.OrderedDict()
    for n in R.notes: L.setdefault((n["sec"], n["line"]), []).append(n)
    for (sec, li), ns in L.items():
        i = 0
        while i < len(ns):
            j = i
            while j + 1 < len(ns) and ns[j + 1]["midi"] == ns[i]["midi"]: j += 1
            if j - i + 1 >= 5:
                rn = ns[i:j + 1]; nxt = ns[j + 1] if j + 1 < len(ns) else None
                st = [n for n in ns if n["stress"]]; key = st[-1] if st else ns[-1]
                durs = sorted(set(n["dur"] for n in rn)); onb = sum((n["on"] - R.bstarts[R.bar_of(n["on"])]) % R.beat(n["on"]) == 0 for n in rn)
                chords = []
                for n in rn:
                    c = R.chord_at(n["on"]); c = c and tuple(sorted(c[1]))
                    if not chords or chords[-1] != c: chords.append(c)
                words = " ".join(dict.fromkeys(n["text"] for n in ns))
                if nxt: after = f"{nxt['midi'] - rn[-1]['midi']:+d} to '{nxt['text']}'{' (stressed)' if nxt['stress'] else ''}{', on a beat' if (nxt['on'] - R.bstarts[R.bar_of(nxt['on'])]) % R.beat(nxt['on']) == 0 else ''}"
                else: after = "ends the line on the pitch"
                out.append(dict(sec=sec, line=li + 1, bar=R.bar_of(rn[0]["on"]) + 1, n=len(rn), of=len(ns), words=words, durs=durs, onbeat=onb,
                                chords=len(chords) - 1, ends_key=rn[-1] is key or key in rn, after=after, pitch=rn[0]["midi"]))
            i = j + 1
    return out
if __name__ == "__main__":
    items = [(os.path.basename(f)[:-10], f) for f in FILES] + [(k, os.path.normpath(os.path.join(HERE, v))) for k, v in EXT.items()]
    for lab, f in items:
        if not os.path.exists(f): continue
        rs = runs(O.Rec(O.load(f), None)); print(f"== {lab}: {len(rs)} runs of 5+")
        for r in rs: print(f"  {r['sec']} {r['line']} (bar {r['bar']}): {r['n']} of {r['of']} on {r['pitch']} | lengths {r['durs']} | {r['onbeat']} on beats | chord changes under it {r['chords']} | key word in run {r['ends_key']} | after: {r['after']} | {r['words'][:50]}")
