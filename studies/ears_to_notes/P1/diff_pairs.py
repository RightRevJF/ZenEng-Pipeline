"""diff_pairs.py: for each P1 pair, exactly which notes differ (PLAN_ears_to_notes.md, "list exactly which notes differ ... and sort the
differences into kinds"). Lines are matched by section and line; within a line the syllables are matched in order. For each changed line
it prints the line's words and, side by side, the two sides' readings that a songwriter would look at first:
  top      the line's highest pitch and the word it falls on (stressed or not)
  range    the line's span in semitones; distinct pitches
  run      the longest run of one repeated pitch
  end      the last syllable's length in ticks (12 = a quarter)
  key      the last stressed syllable: on a beat? its length; a chord tone?
  rhythm   onsets changed (count)
Then a tally by kind over all changed lines of the pair. Kinds are read, not fitted: they are the questions the writer's own reasons name
(a line that goes nowhere = run and distinct pitches; a key word as a passing note = key; sections out of order by height = section tops).

    python3 diff_pairs.py            (every pair named in PAIRS below)"""
import os, sys, json, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "framework", "order_harmony")); import oh_measures as O

PAIRS = [("song29_rejected_d0468c4ead05", "song29_kept_f10477ea1784", "Db"), ("song29_rejected_f9f381fbf3e0", "song29_kept_f10477ea1784", "Db"),
         ("song25_rejected_290f374a7d5d", "song25_kept_255b01910113", None), ("song29seed_rejected_f10477ea1784", "song29seed_kept_revision1", "Db"),
         ("song51_rejected_b121d283f86f", "song51_kept_89e71513033a", None), ("song45_rejected_10c3fce99da2", "song45_kept_10c3fce99da2_edited", None),
         ("song43_rejected_840d7b4af214", "song43_kept_dc24946f27cb", None), ("song43_rejected_8c54529c4c9d", "song43_kept_dc24946f27cb", None)]
EXTERNAL = [("../../framework/../../songs/p70/lyric60.nochant.song.json", "../../framework/../../songs/p70/lyric60.song.json", None, "song60")]

def lines(R):
    d = collections.OrderedDict()
    for n in R.notes: d.setdefault((n["sec"], n["line"]), []).append(n)
    return d

def read_line(R, ns):
    ps = [n["midi"] for n in ns]; top = max(ps); tn = next(n for n in ns if n["midi"] == top)
    run = best = 1
    for a, b in zip(ps, ps[1:]):
        run = run + 1 if a == b else 1; best = max(best, run)
    st = [n for n in ns if n["stress"]]; k = st[-1] if st else ns[-1]
    off = (k["on"] - R.bstarts[R.bar_of(k["on"])]) % R.beat(k["on"]); c = R.chord_at(k["on"])
    return dict(top=(top, tn["text"], bool(tn["stress"])), range=max(ps) - min(ps), distinct=len(set(ps)), run=best, end=ns[-1]["dur"],
                key=(k["text"], off == 0, k["dur"], bool(c and k["midi"] % 12 in c[1])), onsets=[n["on"] - ns[0]["on"] for n in ns], pitches=ps)

def diff(ra, rb, key, label):
    A, B = O.Rec(ra, key), O.Rec(rb, key); LA, LB = lines(A), lines(B); out = []; tally = collections.Counter(); changed = 0
    for k in LB:
        if k not in LA: continue
        a, b = read_line(A, LA[k]), read_line(B, LB[k])
        if a["pitches"] == b["pitches"] and a["onsets"] == b["onsets"] and LA[k][-1]["dur"] == LB[k][-1]["dur"]: continue
        changed += 1; words = " ".join(dict.fromkeys(n["text"] for n in LB[k]))
        kinds = []
        if b["top"][0] != a["top"][0]: kinds.append("top " + ("up" if b["top"][0] > a["top"][0] else "down"))
        if b["top"][2] and not a["top"][2]: kinds.append("top onto a stress")
        if b["run"] < a["run"]: kinds.append("shorter repeated run")
        if b["run"] > a["run"]: kinds.append("longer repeated run")
        if b["distinct"] > a["distinct"]: kinds.append("more pitches")
        if b["distinct"] < a["distinct"]: kinds.append("fewer pitches")
        if b["range"] > a["range"]: kinds.append("wider")
        if b["range"] < a["range"]: kinds.append("narrower")
        if b["key"][1] and not a["key"][1]: kinds.append("key syllable onto the beat")
        if a["key"][1] and not b["key"][1]: kinds.append("key syllable off the beat")
        if b["key"][2] > a["key"][2]: kinds.append("key syllable longer")
        if b["end"] > a["end"]: kinds.append("line end longer")
        if b["end"] < a["end"]: kinds.append("line end shorter")
        if b["onsets"] != a["onsets"]: kinds.append("rhythm changed")
        tally.update(kinds)
        out.append(f"  {k[0]} {k[1] + 1}: {words[:60]}\n     set aside: top {a['top'][0]} on '{a['top'][1]}'{' (stressed)' if a['top'][2] else ''}, range {a['range']}, pitches {a['distinct']}, run {a['run']}, end {a['end']}, key '{a['key'][0]}' {'on' if a['key'][1] else 'off'} the beat {a['key'][2]}\n     kept:      top {b['top'][0]} on '{b['top'][1]}'{' (stressed)' if b['top'][2] else ''}, range {b['range']}, pitches {b['distinct']}, run {b['run']}, end {b['end']}, key '{b['key'][0]}' {'on' if b['key'][1] else 'off'} the beat {b['key'][2]}\n     kinds: {', '.join(kinds) or '(only the rhythm of unstressed notes)'}")
    secA = {s: max(n["midi"] for n in ns) for s, ns in A.sections()}; secB = {s: max(n["midi"] for n in ns) for s, ns in B.sections()}
    tops = [f"{s} {secA.get(s)}->{secB[s]}" for s in secB if secA.get(s) != secB[s]]
    head = f"== {label}: {changed} of {len(LB)} lines differ; section tops changed: {', '.join(tops) or 'none'}"
    return head, out, tally

if __name__ == "__main__":
    allt = collections.Counter(); report = []
    for a, b, key in PAIRS:
        ra, rb = O.load(os.path.join(HERE, a + ".song.json")), O.load(os.path.join(HERE, b + ".song.json"))
        h, o, t = diff(ra, rb, key, a.split("_")[0] + " (" + a.split("_", 2)[2] + " set aside, " + b.split("_", 2)[2] + " kept)"); report += [h] + o + ["  tally: " + ", ".join(f"{k} {v}" for k, v in t.most_common())]; allt.update(t)
    for a, b, key, lab in EXTERNAL:
        pa, pb = os.path.normpath(os.path.join(HERE, a)), os.path.normpath(os.path.join(HERE, b))
        if os.path.exists(pa) and os.path.exists(pb):
            h, o, t = diff(O.load(pa), O.load(pb), key, lab + " (the re-pick without chant set aside; the chanting pick kept)"); report += [h] + o + ["  tally: " + ", ".join(f"{k} {v}" for k, v in t.most_common())]
    report.append("\n== every pair but song 60 (whose choice went the other way), changed lines by kind: " + ", ".join(f"{k} {v}" for k, v in allt.most_common()))
    print("\n".join(report))
