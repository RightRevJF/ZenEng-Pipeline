"""Z's ten pairs, as records only (test songs, 15 Dec 2026; PROTOCOL.md amendment 17:38). Rules written here before it ran.

Law under test (FRAMEWORK v10): the same two planted faults cost less on ONE line than on two lines of equal weight
(sub-additivity of the product form P = prod(1 - l_k f_k)). It tests the cues' independence, not the ranking quantity.

The two faults (rung 5 and rung 4; transforms of the built record, never hand-written notes; pitches never change):
  STRESS: one stressed syllable on a beat, in the line's first part (not its last two notes), preceded in the same line by a
          note that ends where it starts: its onset moves an eighth (6 ticks) later and it loses those 6 ticks; the note
          before gains them. The stressed syllable is now off the beat and shorter.
  END:    the line's last note, held at least 1.5 times the line's median and followed at once by the next sung note (no
          rest, so lengthening is the end's only cue): its onset moves later so that it lasts the line's median; the note
          before gains the time. The end loses its lengthening; the line ends where it did.
A pair is one song, two lines a, b of one verse (s2_and_z_candidates.py's Z rule) that can each take both faults.
  TOGETHER: both faults on one line (a or b, by coin).   APART: STRESS on one line, END on the other (by coin).
Which version is A and which is B: a seeded coin (seed 1000 + song). The key goes to KEY_Z.json; the writer is not told.
Songs: the ten usable records (50, 52, 54, 55, 58, 60, 61, 66, 68, 76); never 65, 67, 69 to 75, 77 to 79; hold-outs 49, 59 out."""
import json, copy, random, statistics, collections, os, sys
SONGS = {50: "songs/p60/lyric50.song.json", 52: "songs/p62/lyric52.song.json", 54: "songs/p64/lyric54.song.json",
         55: "songs/p65/lyric55.song.json", 58: "songs/p68/lyric58.song.json", 60: "songs/p70/lyric60.song.json",
         61: "songs/p71/lyric61.song.json", 66: "songs/p76/lyric66.song.json", 68: "songs/p78/lyric68.run.song.json",
         76: "songs/p86/lyric76.run.song.json"}
SH = 6
OUT = os.path.dirname(os.path.abspath(__file__))

def lines_of(r):
    L = collections.defaultdict(list)
    for i, n in enumerate(r["melody"]["notes"]):
        if n.get("dur", 0) > 0 and n.get("sec") is not None: L[(n["sec"], n.get("line", 0))].append(i)
    for k in L: L[k].sort(key=lambda i: r["melody"]["notes"][i]["on"])
    return L

def stress_site(r, ix):
    N = r["melody"]["notes"]; bar = r["bar"]; beats = set(r["beats"])
    for j in range(1, len(ix) - 2):
        n, p = N[ix[j]], N[ix[j - 1]]
        if n.get("stress") and (n["on"] % bar) in beats and n["dur"] > SH and p["on"] + p["dur"] == n["on"] and not n.get("melisma") and not p.get("melisma"):
            return j
    return None

def end_site(r, ix, nxt_on):
    N = r["melody"]["notes"]; last, pen = N[ix[-1]], N[ix[-2]]
    med = statistics.median(N[i]["dur"] for i in ix)
    if last["dur"] >= 1.5 * med and last["on"] + last["dur"] == nxt_on and pen["on"] + pen["dur"] == last["on"] and med < last["dur"] and not last.get("melisma"):
        return med
    return None

def plant(r, ix, which, med=None, j=None):
    N = r["melody"]["notes"]
    if which == "STRESS":
        n, p = N[ix[j]], N[ix[j - 1]]; n["on"] += SH; n["dur"] -= SH; p["dur"] += SH
    else:
        last, pen = N[ix[-1]], N[ix[-2]]; cut = last["dur"] - med; last["on"] += cut; last["dur"] = med; pen["dur"] += cut

key = {}
for s, f in SONGS.items():
    r = json.load(open(f)); L = lines_of(r); N = r["melody"]["notes"]
    kinds = {x[0]: x[1] for x in r.get("form") or []}
    starts = sorted(N[ix[0]]["on"] for ix in L.values())
    count = collections.Counter(tuple(N[i]["midi"] for i in ix) for ix in L.values())
    secs = collections.defaultdict(list)
    for k in sorted(L, key=lambda k: N[L[k][0]]["on"]): secs[k[0]].append(k[1])
    ok = []
    for sec, ls in secs.items():
        if kinds.get(sec) != "verse": continue
        for a in ls[:-1]:
            for b in ls[:-1]:
                if b <= a: continue
                A, B = L[(sec, a)], L[(sec, b)]
                if len(A) != len(B) or count[tuple(N[i]["midi"] for i in A)] != count[tuple(N[i]["midi"] for i in B)]: continue
                nA = min(o for o in starts if o > N[A[-1]]["on"]); nB = min(o for o in starts if o > N[B[-1]]["on"])
                sa, sb = stress_site(r, A), stress_site(r, B); ea, eb = end_site(r, A, nA), end_site(r, B, nB)
                if None in (sa, sb, ea, eb): continue
                if sa >= len(A) - 2 or sb >= len(B) - 2: continue
                ok.append((sec, a, b, sa, sb, ea, eb))
    if not ok: key[s] = {"pair": None, "why": "no two lines of one verse take both faults"}; print(f"song {s}: none"); continue
    rng = random.Random(1000 + s); sec, a, b, sa, sb, ea, eb = ok[0]
    tog_line = rng.choice([a, b]); stress_apart = rng.choice([a, b]); end_apart = b if stress_apart == a else a
    T = copy.deepcopy(r); P = copy.deepcopy(r); LT = lines_of(T); LP = lines_of(P)
    st = {a: sa, b: sb}; en = {a: ea, b: eb}
    plant(T, LT[(sec, tog_line)], "STRESS", j=st[tog_line]); plant(T, LT[(sec, tog_line)], "END", med=en[tog_line])
    plant(P, LP[(sec, stress_apart)], "STRESS", j=st[stress_apart]); plant(P, LP[(sec, end_apart)], "END", med=en[end_apart])
    togA = rng.random() < 0.5
    for rec, name in ((T, "together"), (P, "apart")):
        rec["planted"] = "judge test Z: two faults, " + name + " (see KEY_Z.json; not for any reading but the judge's)"
    A_, B_ = (T, P) if togA else (P, T)
    for rec, lab in ((A_, "A"), (B_, "B")):
        json.dump(rec, open(os.path.join(OUT, f"Z_song{s}_{lab}.song.json"), "w"))
    key[s] = {"A": "together" if togA else "apart", "B": "apart" if togA else "together", "section": sec,
              "lines": [a + 1, b + 1], "together_on": tog_line + 1, "stress_apart_on": stress_apart + 1, "end_apart_on": end_apart + 1,
              "prediction": "together is better (FRAMEWORK v10, sub-additivity)", "seed": 1000 + s, "pairs_available": len(ok)}
    print(f"song {s}: pair made ({len(ok)} line pairs took both faults)")
json.dump(key, open(os.path.join(OUT, "KEY_Z.json"), "w"), indent=1)
