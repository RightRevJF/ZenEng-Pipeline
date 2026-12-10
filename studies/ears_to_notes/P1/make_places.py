"""make_places.py: the maintainer's 14:55 ask, 'for every pair give the place as data: section, line, bars'. The place is the one the chooser's
own words name (INDEX.md); lines are 1-based; bars are read from each side's record (1-based, first and last bar the line's notes touch).
Writes PLACES.json. Song 25's place is the lines the session's reason names: the set-aside side's lines whose last stressed syllable is off the beat."""
import os, sys, json, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "framework", "order_harmony")); import oh_measures as O
def L(R):
    d = collections.OrderedDict()
    for n in R.notes: d.setdefault((n["sec"], n["line"] + 1), []).append(n)
    return d
def bars(R, ns): return [R.bar_of(ns[0]["on"]) + 1, R.bar_of(ns[-1]["on"]) + 1]
def place(rej, kept, pick, why, key=None):
    A, B = O.Rec(O.load(os.path.join(HERE, rej)) if not rej.startswith("/") else O.load(rej), key), O.Rec(O.load(os.path.join(HERE, kept)) if not kept.startswith("/") else O.load(kept), key)
    LA, LB = L(A), L(B); out = []
    for k in pick(A, LA, B, LB):
        out.append(dict(section=k[0], line=k[1], bars_set_aside=bars(A, LA[k]) if k in LA else None, bars_kept=bars(B, LB[k]) if k in LB else None,
                        words=" ".join(dict.fromkeys(n["text"] for n in (LB.get(k) or LA[k])))))
    return dict(set_aside=rej, kept=kept, why_place=why, lines=out)
def secs(names, lines=None):
    return lambda A, LA, B, LB: [k for k in LB if any(k[0].startswith(s) for s in names) and (lines is None or k[1] in lines)]
def offbeat_key(A, LA, B, LB):
    out = []
    for k, ns in LA.items():
        st = [n for n in ns if n["stress"]]
        if st and (st[-1]["on"] - A.bstarts[A.bar_of(st[-1]["on"])]) % A.beat(st[-1]["on"]): out.append(k)
    return out
P60 = os.path.normpath(os.path.join(HERE, "../../../songs/p70"))
PL = {
 "1": place("song29_rejected_d0468c4ead05.song.json", "song29_kept_f10477ea1784.song.json", secs(["Verse 4", "Refrain"]), "verse 4's top against the refrains' (Window 90: 'kept the lifted verse below the refrains')"),
 "2": place("song29_rejected_f9f381fbf3e0.song.json", "song29_kept_f10477ea1784.song.json", secs(["Verse 4", "Refrain"]), "as pair 1"),
 "3": place("song25_rejected_290f374a7d5d.song.json", "song25_kept_255b01910113.song.json", offbeat_key, "the set-aside side's lines whose last stressed syllable is off the beat ('nine lines')"),
 "8": place("song29seed_rejected_f10477ea1784.song.json", "song29seed_kept_revision1.song.json", secs(["Verse 1", "Verse 2", "Verse 3"], {1}), "line 1 of verses 1 to 3 (the revisions table)"),
 "16": place(P60 + "/lyric60.nochant.song.json", P60 + "/lyric60.song.json", secs(["Verse", "Chorus", "Last Chorus"]), "both places the options name: the verses (talky, on one note, against verses that move) and the chorus (climbs to the top on 'groove', against a flatter chorus)"),
 "17": place("song51_rejected_b121d283f86f.song.json", "song51_kept_89e71513033a.song.json", secs(["Chorus", "Last Chorus"], {1, 2}), "the chorus's first two lines (A3 six times each in the set-aside side)"),
 "18": place("song49_rejected_625a95a05b1f.song.json", "song49_kept_e2b80cdc3a1c.song.json", lambda A, LA, B, LB: [k for k in LB if k[0] in ("Verse 1", "Verse 2")], "the verse windows (each verse's first eight bars; 713's ceiling): the set-aside side chants lines 1, 2 and 6 of each verse"),
 "18b": place("song49v4_rejected_eaf2dcc068b6.song.json", "song49v4_kept_e2b80cdc3a1c.song.json", lambda A, LA, B, LB: [k for k in LB if "Chorus" in k[0]], "the chorus (option A's words: 'the chorus lift is worth the chanted verse opening'); different engines, so the whole song differs"),
 "19": place("song45_rejected_10c3fce99da2.song.json", "song45_kept_10c3fce99da2_edited.song.json", lambda A, LA, B, LB: [k for k in LB if (k[0] == "Verse 2" and k[1] == 1) or (k[0] in ("Chorus 1", "Chorus 2", "Last Chorus") and k[1] == 2)], "the two hand edits: verse 2's opening line, and 'you're only in the next room' in each chorus"),
 "20": place("song43_rejected_840d7b4af214.song.json", "song43_kept_dc24946f27cb.song.json", secs(["Chorus", "Last Chorus"]), "the chorus figure (the judge's first, from G4); the set-aside side's fault, repeats of 51% and 48% of moves, is song-wide"),
 "21": place("song43_rejected_8c54529c4c9d.song.json", "song43_kept_dc24946f27cb.song.json", secs(["Chorus", "Last Chorus"]), "as pair 20"),
}
json.dump(PL, open(os.path.join(HERE, "PLACES.json"), "w"), indent=1)
for k, v in PL.items(): print(k, len(v["lines"]), "lines:", "; ".join(f"{l['section']} {l['line']} bars {l['bars_kept']}" for l in v["lines"][:6]))
