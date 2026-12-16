"""The hook crossing's pairs, as records only (test songs, 16 Dec 2026; PROTOCOL.md amendments 03:06 and 04:07; the maintainer's
05:07: rule first, then the dry count, then records). Rules written here before it ran. Default is --dry (counts only).

The law (FORMULAS v6, 8.3; PROTOCOL 04:07): of two sound versions of one song, the one with a bolder step in a kept line is the
better, and the gain follows the number of hearings: the reading of record is the ORDER of three levels in one song.
Three levels, by how many times a line's tune is heard (its count = the lines in the song with the same pitches and lengths):
  ONCE: a verse line whose tune is heard once;  FEW: a line whose tune is heard 2 or 3 times;  MOST: the song's most-heard tune,
  heard 5 times or more.
The change (the same at each level of one song): one step (an interval of 1 or 2 semitones between two notes of the line) becomes
a leap UP of L semitones, L in {7, 8, 9} (a fifth or a sixth), by raising the step's second note. The raised note must:
  be stressed, or held (at least 1.5 times the line's median length); land on a pitch class of home's triad (from the record's
  tonic and mode); not exceed the song's highest sung note (the top is never raised); not be the line's last note; and be turned
  back after (the next note is lower than it). Rhythm, words, stresses and every other note are unchanged. Where the line's tune
  is heard more than once, the change is made in EVERY hearing of that tune, so the bold line is what returns.
L is the smallest of 7, 8, 9 that gives a site at all three levels. The site in each line is its first qualifying step.
Pairs: for each level, PLAIN (the record) against BOLD (that one line's tune changed). A or B by a seeded coin (3000 + song*10 +
level). Key: KEY_HOOK.json. Songs: the ten usable records; never 65, 67, 69 to 75, 77 to 79; hold-outs 49, 59 out.
--dry prints, per song, the counts of each level's candidate lines and whether a full triple exists; it writes nothing.
--build (only after the dry count is posted) writes the pairs and the key."""
import json, copy, random, statistics, collections, os, sys
SONGS = {50: "songs/p60/lyric50.song.json", 52: "songs/p62/lyric52.song.json", 54: "songs/p64/lyric54.song.json",
         55: "songs/p65/lyric55.song.json", 58: "songs/p68/lyric58.song.json", 60: "songs/p70/lyric60.song.json",
         61: "songs/p71/lyric61.song.json", 66: "songs/p76/lyric66.song.json", 68: "songs/p78/lyric68.run.song.json",
         76: "songs/p86/lyric76.run.song.json"}
OUT = os.path.dirname(os.path.abspath(__file__))
MAJ, MIN = [0, 4, 7], [0, 3, 7]

def lines_of(r):
    L = collections.defaultdict(list)
    for i, n in enumerate(r["melody"]["notes"]):
        if n.get("dur", 0) > 0 and n.get("sec") is not None: L[(n["sec"], n.get("line", 0))].append(i)
    for k in L: L[k].sort(key=lambda i: r["melody"]["notes"][i]["on"])
    return L

def tune(N, ix): return tuple((N[i]["midi"], N[i]["dur"]) for i in ix)

def triad(r):
    t = r["key"]["tonic_midi"] % 12; minor = "minor" in str(r.get("mode", r["key"].get("mode", ""))).lower() or str(r["key"].get("key", "")).endswith("m")
    return {(t + x) % 12 for x in (MIN if minor else MAJ)}

def site(r, N, ix, L, top, tri):
    med = statistics.median(N[i]["dur"] for i in ix)
    for j in range(1, len(ix) - 1):
        a, b, c = N[ix[j - 1]], N[ix[j]], N[ix[j + 1]]
        if abs(b["midi"] - a["midi"]) not in (1, 2): continue
        nb = a["midi"] + L
        if not (b.get("stress") or b["dur"] >= 1.5 * med): continue
        if nb % 12 not in tri or nb > top or c["midi"] >= nb or b.get("melisma"): continue
        return j, nb
    return None

def main(build):
    key = {}
    for s, f in SONGS.items():
        r = json.load(open(f)); N = r["melody"]["notes"]; L = lines_of(r); kinds = {x[0]: x[1] for x in r.get("form") or []}
        top = max(n["midi"] for n in N if n.get("dur", 0) > 0); tri = triad(r)
        cnt = collections.Counter(tune(N, ix) for ix in L.values())
        order = sorted(L, key=lambda k: N[L[k][0]]["on"])
        most = max(cnt.values())
        lev = {"ONCE": [k for k in order if kinds.get(k[0]) == "verse" and cnt[tune(N, L[k])] == 1],
               "FEW": [k for k in order if cnt[tune(N, L[k])] in (2, 3)],
               "MOST": [k for k in order if cnt[tune(N, L[k])] == most and most >= 5]}
        chosen = None
        for Lp in (7, 8, 9):
            pick = {}
            for name, ks in lev.items():
                for k in ks:
                    st = site(r, N, L[k], Lp, top, tri)
                    if st: pick[name] = (k, st); break
            if len(pick) == 3: chosen = (Lp, pick); break
        counts = {name: len(ks) for name, ks in lev.items()}
        print(f"song {s}: candidate lines ONCE {counts['ONCE']}, FEW {counts['FEW']}, MOST {counts['MOST']} (most-heard tune {most} times); "
              + (f"full triple at a leap of {chosen[0]}" if chosen else "no full triple"))
        if not (build and chosen): key[s] = {"triple": bool(chosen)}; continue
        Lp, pick = chosen; key[s] = {"leap": Lp, "levels": {}}
        for li, (name, (k, (j, nb))) in enumerate(pick.items()):
            T = tune(N, L[k]); B = copy.deepcopy(r); NB = B["melody"]["notes"]; LB = lines_of(B); changed = 0
            for kk, ix in LB.items():
                if tune(NB, ix) == T: NB[ix[j]]["midi"] = nb; changed += 1
            B["planted"] = f"judge test, hook crossing: level {name}, one step made a leap of {Lp} (see KEY_HOOK.json)"
            rng = random.Random(3000 + s * 10 + li); boldA = rng.random() < 0.5
            A_, B_ = (B, r) if boldA else (r, B)
            for rec, lab in ((A_, "A"), (B_, "B")): json.dump(rec, open(os.path.join(OUT, f"HOOK_song{s}_{name}_{lab}.song.json"), "w"))
            key[s]["levels"][name] = {"A": "bold" if boldA else "plain", "B": "plain" if boldA else "bold", "line": [k[0], k[1] + 1],
                                      "note": j + 1, "new_midi": nb, "hearings": cnt[T], "lines_changed": changed}
    if build: json.dump(key, open(os.path.join(OUT, "KEY_HOOK.json"), "w"), indent=1)

if __name__ == "__main__": main("--build" in sys.argv)
