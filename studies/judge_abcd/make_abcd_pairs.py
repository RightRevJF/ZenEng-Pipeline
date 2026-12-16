"""A B C D against A A B A: pairs as records only (test songs, 16 Dec 2026; PROTOCOL.md amendments 03:06 and 04:07; FRAMEWORK
v21 to v23; FORMULAS v6 8.4). Rules written here before it ran. Default is --dry (counts only); --build only after the count is posted.

Law: in a chorus that returns 4 times or more, four different line tunes (A B C D) are better than the first line's tune repeated
(A A B A): line A heard twice in every chorus passes n*. The sign holds at full and half credit at k >= 4 (research vectors 03:28).
Both pages say A B C D; the hook-repeat advice says A A B A. Only A B C D choices are evidence.

The transform (A B C D to A A B A; the reverse would need new tunes written, which no window does):
  In each hearing of the chorus, lines 2 and 4 are sung to line 1's tune: line 1's pitches, and its onsets and lengths relative to
  its first note, are copied onto lines 2 and 4, which keep their own words and start where they started.
A song qualifies when:
  its chorus (sections of kind chorus) has k >= 4 sung hearings;
  in EVERY hearing, lines 1, 2 and 4 exist, have the same number of notes, the same span (first onset to last end), and the same
    stress pattern (so the copied rhythm keeps every stressed syllable where line 1 has its stresses: the stress floor stays met);
  in the first hearing, lines 1, 2 and 4 have three different tunes (it is A B C D, or at least A B x D with A, B, D different);
  no copied note is a melisma.
One pair a song. A or B by a seeded coin (4000 + song). Key: KEY_ABCD.json. Songs: the ten usable records; never 65, 67, 69 to 75,
77 to 79; hold-outs 49, 59 out."""
import json, copy, random, collections, os, sys
SONGS = {50: "songs/p60/lyric50.song.json", 52: "songs/p62/lyric52.song.json", 54: "songs/p64/lyric54.song.json",
         55: "songs/p65/lyric55.song.json", 58: "songs/p68/lyric58.song.json", 60: "songs/p70/lyric60.song.json",
         61: "songs/p71/lyric61.song.json", 66: "songs/p76/lyric66.song.json", 68: "songs/p78/lyric68.run.song.json",
         76: "songs/p86/lyric76.run.song.json"}
OUT = os.path.dirname(os.path.abspath(__file__))

def lines_by_section(r):
    N = r["melody"]["notes"]; S = collections.defaultdict(lambda: collections.defaultdict(list))
    for i, n in enumerate(N):
        if n.get("dur", 0) > 0 and n.get("sec") is not None: S[n["sec"]][n.get("line", 0)].append(i)
    for s in S:
        for l in S[s]: S[s][l].sort(key=lambda i: N[i]["on"])
    return S

def shape(N, ix):
    o = N[ix[0]]["on"]; return tuple((N[i]["midi"], N[i]["on"] - o, N[i]["dur"]) for i in ix)

def ok_hearing(N, ls):
    keys = sorted(ls)
    if len(keys) < 4: return False
    l1, l2, l4 = ls[keys[0]], ls[keys[1]], ls[keys[3]]
    if not (len(l1) == len(l2) == len(l4)): return False
    span = lambda ix: N[ix[-1]]["on"] + N[ix[-1]]["dur"] - N[ix[0]]["on"]
    if not (span(l1) == span(l2) == span(l4)): return False
    st = lambda ix: tuple(bool(N[i].get("stress")) for i in ix)
    if not (st(l1) == st(l2) == st(l4)): return False
    if any(N[i].get("melisma") for i in l1 + l2 + l4): return False
    return True

def main(build):
    key = {}
    for s, f in SONGS.items():
        r = json.load(open(f)); N = r["melody"]["notes"]; S = lines_by_section(r)
        kinds = {x[0]: x[1] for x in r.get("form") or []}
        hear = [sec for sec in [x[0] for x in r.get("form") or []] if kinds.get(sec) == "chorus" and sec in S]
        k = len(hear)
        why = None
        if k < 4: why = f"chorus heard {k} times"
        elif not all(ok_hearing(N, S[h]) for h in hear): why = "a hearing's lines 1, 2, 4 differ in notes, span or stresses"
        else:
            ls = S[hear[0]]; keys = sorted(ls)
            if len({shape(N, ls[keys[0]]), shape(N, ls[keys[1]]), shape(N, ls[keys[3]])}) < 3: why = "already repeats a tune inside"
        print(f"song {s}: chorus heard {k} times; " + (f"no pair ({why})" if why else "qualifies"))
        if why or not build: key[s] = {"pair": None, "why": why}; continue
        B = copy.deepcopy(r); NB = B["melody"]["notes"]; SB = lines_by_section(B)
        for h in hear:
            keys = sorted(SB[h]); src = shape(NB, SB[h][keys[0]])
            for kk in (keys[1], keys[3]):
                ix = SB[h][kk]; o = NB[ix[0]]["on"]
                for i, (m, d_on, du) in zip(ix, src): NB[i]["midi"], NB[i]["on"], NB[i]["dur"] = m, o + d_on, du
        B["planted"] = "judge test, A B C D against A A B A: this is A A B A (see KEY_ABCD.json)"
        rng = random.Random(4000 + s); aabaA = rng.random() < 0.5
        A_, B_ = (B, r) if aabaA else (r, B)
        for rec, lab in ((A_, "A"), (B_, "B")): json.dump(rec, open(os.path.join(OUT, f"ABCD_song{s}_{lab}.song.json"), "w"))
        key[s] = {"A": "AABA" if aabaA else "ABCD", "B": "ABCD" if aabaA else "AABA", "chorus_hearings": k, "prediction": "ABCD is better"}
    if build: json.dump(key, open(os.path.join(OUT, "KEY_ABCD.json"), "w"), indent=1)

if __name__ == "__main__": main("--build" in sys.argv)
