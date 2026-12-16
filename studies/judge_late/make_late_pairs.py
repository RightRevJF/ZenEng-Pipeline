"""Late is cheaper: pairs as records only (test songs, 15 Dec 2026; PROTOCOL.md amendment 18:42; FORMULAS v2 L5 step 4 and its
section 12 requirements; test songs' v2 check). Rules written here before it ran.

Prediction under test (FORMULAS L5 step 4): the same fault late in a line costs less than early. FRAMEWORK's product form
predicts no difference; weight-of-the-ending accounts predict early is better.
Written before any reading: a judge reads a score and loses no thread, so its indifference says nothing about L5; a preference
for the late fault supports L5; a preference for the early fault, with a reason naming the place, is evidence against it.

The fault (the yardstick's rung 5, as Z's STRESS): a stressed syllable on a beat, longer than an eighth, no melisma: its onset
moves an eighth (6 ticks) later and it loses those 6 ticks; the note before gains them if it ends where the syllable starts,
otherwise a short rest opens. Pitch unchanged.
A line qualifies when (all, from FORMULAS section 12 and the check):
  it is a verse line (heard once with its words); it has 6 notes or more;
  its 2nd note (early) and its 2nd-from-last note (late) can each take the fault;
  the two are of equal metric strength (both on the bar's first beat, or both on another beat);
  the line's last word is one syllable, so the late note is not the rhyme word (the last note's word differs from the late note's);
  neither site is the line's first or last note (by construction).
Version EARLY: the fault on the 2nd note. Version LATE: the same fault on the 2nd-from-last note. Nothing else differs.
One pair a song: the first qualifying line in song order. A or B by a seeded coin (seed 2000 + song). Key: KEY_LATE.json.
Songs: the ten usable records (50, 52, 54, 55, 58, 60, 61, 66, 68, 76); never 65, 67, 69 to 75, 77 to 79; hold-outs 49, 59 out."""
import json, copy, random, collections, os
SONGS = {50: "songs/p60/lyric50.song.json", 52: "songs/p62/lyric52.song.json", 54: "songs/p64/lyric54.song.json",
         55: "songs/p65/lyric55.song.json", 58: "songs/p68/lyric58.song.json", 60: "songs/p70/lyric60.song.json",
         61: "songs/p71/lyric61.song.json", 66: "songs/p76/lyric66.song.json", 68: "songs/p78/lyric68.run.song.json",
         76: "songs/p86/lyric76.run.song.json"}
SH = 6; OUT = os.path.dirname(os.path.abspath(__file__))

def lines_of(r):
    L = collections.defaultdict(list)
    for i, n in enumerate(r["melody"]["notes"]):
        if n.get("dur", 0) > 0 and n.get("sec") is not None: L[(n["sec"], n.get("line", 0))].append(i)
    for k in L: L[k].sort(key=lambda i: r["melody"]["notes"][i]["on"])
    return L

def can(r, n): return n.get("stress") and (n["on"] % r["bar"]) in set(r["beats"]) and n["dur"] > SH and not n.get("melisma")

def plant(r, ix, j):
    N = r["melody"]["notes"]; n, p = N[ix[j]], N[ix[j - 1]]
    if p["on"] + p["dur"] == n["on"]: p["dur"] += SH
    n["on"] += SH; n["dur"] -= SH

key = {}
for s, f in SONGS.items():
    r = json.load(open(f)); L = lines_of(r); N = r["melody"]["notes"]; kinds = {x[0]: x[1] for x in r.get("form") or []}
    found = None
    for k in sorted(L, key=lambda k: N[L[k][0]]["on"]):
        if kinds.get(k[0]) != "verse": continue
        ix = L[k]
        if len(ix) < 6: continue
        e, l = N[ix[1]], N[ix[-2]]
        if not (can(r, e) and can(r, l)): continue
        if ((e["on"] % r["bar"]) == 0) != ((l["on"] % r["bar"]) == 0): continue
        if (N[ix[-1]].get("text") or "").lower() == (l.get("text") or "").lower(): continue
        found = k; break
    if not found: key[s] = {"pair": None}; print(f"song {s}: none"); continue
    E = copy.deepcopy(r); La = copy.deepcopy(r)
    plant(E, lines_of(E)[found], 1); plant(La, lines_of(La)[found], len(L[found]) - 2)
    for rec, name in ((E, "early"), (La, "late")): rec["planted"] = "judge test, late is cheaper: fault " + name + " (see KEY_LATE.json)"
    rng = random.Random(2000 + s); lateA = rng.random() < 0.5
    A_, B_ = (La, E) if lateA else (E, La)
    for rec, lab in ((A_, "A"), (B_, "B")): json.dump(rec, open(os.path.join(OUT, f"LATE_song{s}_{lab}.song.json"), "w"))
    key[s] = {"A": "late" if lateA else "early", "B": "early" if lateA else "late", "line": [found[0], found[1] + 1],
              "early_note": 2, "late_note": len(L[found]) - 1, "notes_in_line": len(L[found]),
              "prediction": "late is better (FORMULAS L5 step 4)", "seed": 2000 + s}
    print(f"song {s}: pair made on {found[0]} line {found[1] + 1} ({len(L[found])} notes)")
json.dump(key, open(os.path.join(OUT, "KEY_LATE.json"), "w"), indent=1)
