"""Z's ten pairs, as records only (test songs, 15 Dec 2026; PROTOCOL.md amendment 17:38). Rules written here before it ran.
Version 2 (18:4x), after version 1 made no pair (WHY_NO_PAIRS_YET.md); the pitch-cue fault agreed by research vectors at 18:10.
Version 3 (18:5x): version 2 also made no pair (make_z_pairs_v2_output.txt): lines that take both faults exist (54: 5, 55: 4,
61: 4, 76: 6 ...) but no two of them in one verse had equal note counts. The pair rule is widened, nothing else: the two lines
may be in different verses, and equal note count is dropped. Equal weight under F3 is the tune's return count, which stays.
A pair is still two verse lines, neither its verse's last; the first in song order (same verse preferred) is used.
Version 4 (19:0x): v3's pairs, checked note by note before any print, planted PITCH on different notes on the two sides, so its
size differed (song 55: 5 semitones together, 2 apart; song 61: 2 together, 7 apart). Fixed, nothing else changed:
  PITCH goes on the SAME note in both versions (line x's site, x by coin). STRESS (always 6 ticks) goes on line x (TOGETHER)
  or on line y (APART). So A and B differ in one thing only: which line's stressed syllable is delayed.

Law under test (FRAMEWORK v10): the same two planted faults, on two DIFFERENT cues, cost less on ONE line than on two lines of
equal weight (sub-additivity of the product form). It decides between two of the framework's premises: cues independent (the
product form: together is better) against one shared resource (F2: the faults compound, apart is better).

The two faults (transforms of the built record, never hand-written notes):
  STRESS (F1's metrical cue; rung 5): a stressed syllable on a beat, not the line's first note and not in its last two, longer
          than an eighth, no melisma: its onset moves an eighth (6 ticks) later and it loses those 6 ticks. If the note before
          ends where it starts, that note gains the 6 ticks; otherwise a short rest opens. Pitch unchanged.
  PITCH  (F1's local-pitch cue; FIT_ACCENT): a stressed syllable that is a strict local peak in its line (higher than both
          neighbours), not the line's first or last note, no melisma, and not the STRESS syllable: its pitch is set to the lower
          of its two neighbours' pitches, so it is no longer a peak. Timing unchanged.
(v2's pair rule, superseded by v3's above: two lines of one verse with equal note counts.)
  TOGETHER: both faults on one line (a or b, by coin).   APART: STRESS on one line, PITCH on the other (by coin).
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
        n = N[ix[j]]
        if n.get("stress") and (n["on"] % bar) in beats and n["dur"] > SH and not n.get("melisma"):
            return j
    return None

def pitch_site(r, ix, avoid):
    N = r["melody"]["notes"]
    for j in range(1, len(ix) - 1):
        if j == avoid: continue
        n, p, q = N[ix[j]], N[ix[j - 1]], N[ix[j + 1]]
        if n.get("stress") and not n.get("melisma") and n["midi"] > p["midi"] and n["midi"] > q["midi"]:
            return j
    return None

def plant(r, ix, which, j):
    N = r["melody"]["notes"]
    if which == "STRESS":
        n, p = N[ix[j]], N[ix[j - 1]]
        if p["on"] + p["dur"] == n["on"]: p["dur"] += SH
        n["on"] += SH; n["dur"] -= SH
    else:
        n = N[ix[j]]; n["midi"] = min(N[ix[j - 1]]["midi"], N[ix[j + 1]]["midi"])

key = {}
for s, f in SONGS.items():
    r = json.load(open(f)); L = lines_of(r); N = r["melody"]["notes"]
    kinds = {x[0]: x[1] for x in r.get("form") or []}
    starts = sorted(N[ix[0]]["on"] for ix in L.values())
    count = collections.Counter(tuple(N[i]["midi"] for i in ix) for ix in L.values())
    secs = collections.defaultdict(list)
    for k in sorted(L, key=lambda k: N[L[k][0]]["on"]): secs[k[0]].append(k[1])
    cand = []
    for sec, ls in secs.items():
        if kinds.get(sec) != "verse": continue
        for a in ls[:-1]:
            A = L[(sec, a)]; sa = stress_site(r, A)
            if sa is None: continue
            pa = pitch_site(r, A, sa)
            if pa is None: continue
            cand.append(((sec, a), sa, pa, count[tuple(N[i]["midi"] for i in A)]))
    ok = []
    for x in range(len(cand)):
        for y in range(x + 1, len(cand)):
            (ka, sa, pa, ca), (kb, sb, pb, cb) = cand[x], cand[y]
            if ca != cb: continue
            ok.append((0 if ka[0] == kb[0] else 1, x, y, ka, kb, sa, sb, pa, pb))
    ok.sort()
    if not ok: key[s] = {"pair": None, "why": "no two lines of one verse take both faults"}; print(f"song {s}: none"); continue
    rng = random.Random(1000 + s); _, _, _, ka, kb, sa, sb, pa, pb = ok[0]; a, b = ka, kb
    tog_line = rng.choice([a, b]); pitch_apart = tog_line; stress_apart = b if tog_line == a else a
    T = copy.deepcopy(r); P = copy.deepcopy(r); LT = lines_of(T); LP = lines_of(P)
    st = {a: sa, b: sb}; pt = {a: pa, b: pb}
    plant(T, LT[tog_line], "PITCH", pt[tog_line]); plant(T, LT[tog_line], "STRESS", st[tog_line])
    plant(P, LP[pitch_apart], "PITCH", pt[pitch_apart]); plant(P, LP[stress_apart], "STRESS", st[stress_apart])
    togA = rng.random() < 0.5
    for rec, name in ((T, "together"), (P, "apart")):
        rec["planted"] = "judge test Z: two faults, " + name + " (see KEY_Z.json; not for any reading but the judge's)"
    A_, B_ = (T, P) if togA else (P, T)
    for rec, lab in ((A_, "A"), (B_, "B")):
        json.dump(rec, open(os.path.join(OUT, f"Z_song{s}_{lab}.song.json"), "w"))
    key[s] = {"A": "together" if togA else "apart", "B": "apart" if togA else "together",
              "lines": [[a[0], a[1] + 1], [b[0], b[1] + 1]], "together_on": [tog_line[0], tog_line[1] + 1], "stress_apart_on": [stress_apart[0], stress_apart[1] + 1], "pitch_apart_on": [pitch_apart[0], pitch_apart[1] + 1],
              "prediction": "together is better (FRAMEWORK v10, sub-additivity)", "seed": 1000 + s, "pairs_available": len(ok)}
    print(f"song {s}: pair made ({len(ok)} line pairs took both faults)")
json.dump(key, open(os.path.join(OUT, "KEY_Z.json"), "w"), indent=1)
