"""Late is cheaper: pairs as records only (test songs, 15 Dec 2026; PROTOCOL.md amendment 18:42; FORMULAS v2 L5 step 4 and its
section 12 requirements; test songs' v2 check). Rules written here before it ran.

Prediction under test (FORMULAS L5 step 4): the same fault late in a line costs less than early. FRAMEWORK's product form
predicts no difference; weight-of-the-ending accounts predict early is better.
Written before any reading: a judge reads a score and loses no thread, so its indifference says nothing about L5; a preference
for the late fault supports L5; a preference for the early fault, with a reason naming the place, is evidence against it.

The fault (the yardstick's rung 5, as Z's STRESS): a stressed syllable on a beat, longer than an eighth, no melisma: its onset
moves an eighth (6 ticks) later and it loses those 6 ticks; the note before gains them if it ends where the syllable starts,
otherwise a short rest opens. Pitch unchanged.
Version 2 (20:5x): the form chosen by the formulas window at 20:41 (FORMULAS section 12): mirror by stressed syllables.
(Version 1's sites, the 2nd note against the 2nd from last, built on no line: WHY_NO_PAIRS_YET.md.)
A line qualifies when (all):
  it is a verse line (heard once with its words); it has 6 notes or more;
  its stressed syllables are S1..Sk in order (k >= 3); EARLY site = S2, LATE site = S(k-1); the last stressed syllable Sk is
    never a site (it is the re-set);
  each site can take the fault (on a beat, longer than an eighth, no melisma) and is neither the line's first nor last note;
  the two sites are at least 3 notes apart, and of equal metric strength (both on the bar's first beat, or both on another);
  the line's last word is one syllable, so the late site is not the rhyme word (the last note's word differs from the note before's).
Version 3 (22:3x; the maintainer's 22:00 choice, written now, NOT TO BE RUN until P11 passes B2 (PREDICTION_P11.md)):
  the fault is P11's swap: the site (a stressed syllable on a beat) trades places in time with the unstressed note after it in
  its line, which must not be a melisma; each keeps its own length; pitches stay with their syllables. So "can take the fault"
  becomes: stressed, on a beat, no melisma, followed in the line by an unstressed note that is not a melisma. Every other rule of
  version 2 stands. If P11 fails, this version is not run, and the sixteenth's own probe and version follow.
Version 4 (16 Dec 00:1x; FORMULAS v5 section 12's wide form, chosen by its own rule written first: the dry count gave 6 songs
with beats of equal strength and 8 in all, so it replaces v3's sites). Still guarded until P11 passes B2. Sites: the earliest
against the latest stressed syllable in the line that can take the swap, never the line's first note or its last stressed
syllable, at least 3 notes apart. ("Last word one syllable" and "2nd against 2nd-from-last" are dropped, as the formulas window
wrote.) One pair a song: the first such line in song order whose two beats are of equal strength; if none, the first line whose
beats differ, marked "strength differs" in the key and read apart.
Version 5 (16 Dec 02:5x; P11 passed B2 at 02:23). v4 was run once, and its pairs were checked note by note before any
print: in 5 of 16 versions the swap traded two syllables of ONE word (kit-chen, go-ing, ...). A score printed from them may
reverse a word's syllables, or put the stressed syllable back on the beat; either way it is not the planted fault. v4's
pairs are kept in superseded_v4/, never printed. The one change: the note after a site must belong to a different word
(its text differs from the site's). Nothing else changes.
Version 6 (16 Dec 03:0x): v5's pairs, checked note by note before any print, still split a word where the site was a
word's second syllable (song 66: a-CROSS became "a- the -cross"). The one change: the note BEFORE a site, if any in its line,
must also belong to a different word. Then the swap moves whole one-syllable words or a word's lone stressed syllable only.
v5's pairs are kept in superseded_v5/, never printed.
Version 7 (16 Dec 03:1x): v6, checked before any print, still split a word when the note after a site was a word's first
syllable (song 66: down + a-cross became "a- down -cross"). The rule now says plainly what the swap needs: the site and the
note after it are each a whole one-note word (the notes before and after the pair carry other words). v6 kept apart.
Version EARLY: the fault on the EARLY site. Version LATE: the same fault on the LATE site. Nothing else differs.
Printed for every pair before any reading: both sites' note numbers, the line's length, each site's distance from the nearer end
of the line (in notes), and the share L5 says each version carries (notes before the fault over the line's notes).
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

def can(r, n): return n.get("stress") and (n["on"] % r["bar"]) in set(r["beats"]) and not n.get("melisma")
def can_site(r, ix, j):
    N = r["melody"]["notes"]
    return (can(r, N[ix[j]]) and j + 1 < len(ix) and not N[ix[j + 1]].get("stress") and not N[ix[j + 1]].get("melisma")
            and (N[ix[j + 1]].get("text") or "").lower() != (N[ix[j]].get("text") or "").lower()
            and (j == 0 or (N[ix[j - 1]].get("text") or "").lower() != (N[ix[j]].get("text") or "").lower())
            and (j + 2 >= len(ix) or (N[ix[j + 2]].get("text") or "").lower() != (N[ix[j + 1]].get("text") or "").lower()))

def plant(r, ix, j):
    N = r["melody"]["notes"]; a, b = N[ix[j]], N[ix[j + 1]]
    t0 = a["on"]; gap = b["on"] - (a["on"] + a["dur"])
    b["on"] = t0; a["on"] = t0 + b["dur"] + gap

import sys
if "--after-P11-passed" not in sys.argv: sys.exit("version 3 runs only after P11 passes B2: pass --after-P11-passed")
key = {}
for s, f in SONGS.items():
    r = json.load(open(f)); L = lines_of(r); N = r["melody"]["notes"]; kinds = {x[0]: x[1] for x in r.get("form") or []}
    found = None; marked = None
    for k in sorted(L, key=lambda k: N[L[k][0]]["on"]):
        if kinds.get(k[0]) != "verse": continue
        ix = L[k]; n_ = len(ix)
        if n_ < 6: continue
        S = [j for j in range(n_) if N[ix[j]].get("stress")]
        if len(S) < 2: continue
        sites = [j for j in S if j != 0 and j != S[-1] and can_site(r, ix, j)]
        if len(sites) < 2 or sites[-1] - sites[0] < 3: continue
        je, jl = sites[0], sites[-1]
        same = ((N[ix[je]]["on"] % r["bar"]) == 0) == ((N[ix[jl]]["on"] % r["bar"]) == 0)
        if same: found = (k, je, jl); break
        if marked is None: marked = (k, je, jl)
    strength_differs = False
    if not found and marked: found = marked; strength_differs = True
    if not found: key[s] = {"pair": None}; print(f"song {s}: none"); continue
    k, je, jl = found; n_ = len(L[k])
    E = copy.deepcopy(r); La = copy.deepcopy(r)
    plant(E, lines_of(E)[k], je); plant(La, lines_of(La)[k], jl)
    for rec, name in ((E, "early"), (La, "late")): rec["planted"] = "judge test, late is cheaper: fault " + name + " (see KEY_LATE.json)"
    rng = random.Random(2000 + s); lateA = rng.random() < 0.5
    A_, B_ = (La, E) if lateA else (E, La)
    for rec, lab in ((A_, "A"), (B_, "B")): json.dump(rec, open(os.path.join(OUT, f"LATE_song{s}_{lab}.song.json"), "w"))
    key[s] = {"A": "late" if lateA else "early", "B": "early" if lateA else "late", "line": [k[0], k[1] + 1], "notes_in_line": n_,
              "early_note": je + 1, "late_note": jl + 1,
              "early_distance_from_nearer_end": min(je, n_ - 1 - je), "late_distance_from_nearer_end": min(jl, n_ - 1 - jl),
              "L5_share_carried_early": round(je / n_, 3), "L5_share_carried_late": round(jl / n_, 3),
              "strength_differs": strength_differs, "prediction": "late is better (FORMULAS L5 step 4)", "seed": 2000 + s}
    print(f"song {s}: pair made on {k[0]} line {k[1] + 1}: {n_} notes, sites {je + 1} and {jl + 1}, distances from the nearer end {min(je, n_ - 1 - je)} and {min(jl, n_ - 1 - jl)}, L5 shares {je / n_:.2f} and {jl / n_:.2f}")
json.dump(key, open(os.path.join(OUT, "KEY_LATE.json"), "w"), indent=1)
