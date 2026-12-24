"""Build the inward-half proof instruments for 27 Dec (JOB_B_what_counts_as_proof.md, P1, P2, P3, P6).
Judging research, 24 Dec 2026, at the maintainer's word of 24 Dec 11:07 ("build the instruments; run nothing").

Made-up material only: no kept song, no corpus, no record of ours is read. Every song is built here by a stated rule from
a stated seed, so the instruments are the same on every machine. Nothing here reads any candidate system or measure.

A song (the record shape of studies/yardstick/clone_test.py, with harmony as in path_test.py, and a tempo):
  {"id", "key": 0, "beats": 4, "tempo_bpm": 90,
   "sections": [{"kind": "V", "lines": [[[dur_beats, midi], ...], ...], "chords": [[[beats, root_degree_0_to_6], ...], ...]}, ...],
   "meta": {...}}       # meta: how it was built; a system must not read meta

Instruments written to instruments.json:
  P2  crossed: 4 tunes (pitch plans, with their chords) x 4 rhythm plans = 16 songs; the 3 x 3 of the maintainer's ask is
      tunes A1..A3 x rhythms R1..R3 (9 songs); A4 and R4 extend it to the 4 x 4.
  P1  matches: 12 beginnings (4 lines) x 12 endings (4 lines) = 144 songs, for the Hankel table; the 12 beginnings are 6
      built pairs, each pair labelled by which plain note facts it holds equal (computed here from the notes).
  P3  ceiling: 240 songs drawn from a stated generator G (phrase length k in {2, 3, 4} lines; a phrase's last line ends on
      degree 1 with probability .85, any other line with .05), so the ideal listener for "is the next line the end of a
      phrase?" is exact at every memory span (ceiling.py), and no listener can beat it.
  P6  reversal: for each of the 16 crossed songs and the 12 beginnings joined to ending E01, the song with its line order
      reversed and the song played backwards (note order reversed in every line, lines reversed).
"""
import json, random, zlib, copy, hashlib, sys, os

SCALE = [0, 2, 4, 5, 7, 9, 11]
KEY, BEATS, TEMPO = 0, 4, 90
LINE_BEATS = 8          # every line two bars of 4/4: 5.33 s at 90 a minute
NOTES = 7               # every line seven notes, so any tune can wear any rhythm

def rng_for(*parts): return random.Random(zlib.crc32("|".join(map(str, parts)).encode()))
def midi(d0): return 60 + KEY + 12 * (d0 // 7) + SCALE[d0 % 7]          # d0: scale degree index, 0 = the home note

def walk_to(rng, start, target, n=NOTES, lo=-3, hi=9):
    """n degrees from start to target, steps of at most 2, the last note on target (always reachable by construction)"""
    out = [start]; cur = start
    for i in range(1, n):
        r = n - 1 - i
        opts = [s for s in (-2, -1, -1, 0, 1, 1, 2) if lo <= cur + s <= hi and abs(cur + s - target) <= 2 * r]
        if r == 0: opts = [target - cur] if abs(target - cur) <= 2 else opts
        cur = cur + rng.choice(opts); out.append(cur)
    out[-1] = target
    return out

def tune(name, endings, repeats=None, starts=None):
    """eight (or four) lines of degrees; endings in 1-based scale degrees (1 = home); repeats: {line: earlier line} copies
    the earlier line's interior with its own ending; starts: optional first degree of each line (1-based)"""
    lines, prev_end = [], 0
    for i, e in enumerate(endings):
        t = e - 1
        if repeats and i in repeats:
            src = lines[repeats[i]][:]
            # the earlier line's notes, its last two remade to reach this line's ending
            lines.append(src[:-2] + walk_to(rng_for(name, i, "tail"), src[-3], t, n=3)[1:]); prev_end = t; continue
        s = (starts[i] - 1) if starts else max(-1, min(7, prev_end + rng_for(name, i, "start").choice([-1, 0, 1, 2])))
        lines.append(walk_to(rng_for(name, i), s, t)); prev_end = t
    return lines

def roots_for(d0): return [(d0 - k) % 7 for k in (0, 2, 4)]
def chords_for(lines):
    """two chords a line, one a bar, fixed by the tune alone (never by the rhythm): bar 1 a triad holding the line's first
    note, bar 2 a triad holding its last note; a line ending on the home note ends on the home chord; preference order
    I, V, IV, vi, ii, iii, vii among the candidates"""
    pref = [0, 4, 3, 5, 1, 2, 6]
    out = []
    for ln in lines:
        a = min(roots_for(ln[0] % 7), key=pref.index)
        b = 0 if ln[-1] % 7 == 0 else min(roots_for(ln[-1] % 7), key=pref.index)
        out.append([[4.0, a], [4.0, b]])
    return out

# ----------------------------------------------------------------------------------------- rhythm plans (8 lines each)
R_LINES = {
    "even":      [1, 1, 1, 1, 1, 1, 2],
    "dotted":    [1.5, .5, 1, 1, 1.5, .5, 2],
    "front":     [1, 1, .5, .5, 1, 2, 2],
    "syncopate": [.5, 1, 1, .5, 1, 1, 3],
    "push":      [1, .5, 1.5, 1, .5, 1.5, 2],
    "long_head": [2, 1, 1, 1, 1, 1, 1],
    "run_end":   [2, 1, 1, 1, 1, 1.5, .5],
}
for k, v in R_LINES.items(): assert len(v) == NOTES and abs(sum(v) - LINE_BEATS) < 1e-9, k
RHYTHMS = {
    "R1": ["even"] * 8,                                                         # steady, a long note at every line end
    "R2": ["dotted", "front"] * 4,                                              # varied, the long end kept
    "R3": ["syncopate", "push"] * 4,                                            # off the beat, longest end
    "R4": ["long_head", "long_head", "run_end", "even"] * 2,                    # weight at the line's head, ends cut short
}
TUNES = {   # 1-based line-ending degrees; A1 is JOB_B's worked song (endings 5 2 5 1 6 4 2 1)
    "A1": dict(endings=[5, 2, 5, 1, 6, 4, 2, 1], repeats={4: 0}),             # closes in halves; line 5 returns line 1
    "A2": dict(endings=[3, 5, 2, 6, 3, 5, 2, 1], repeats={4: 0, 5: 1}),       # closes once, at the end; lines 5, 6 return 1, 2
    "A3": dict(endings=[3, 5, 2, 6, 4, 5, 6, 5]),                             # never closes; no return
    "A4": dict(endings=[1, 5, 1, 5, 1, 5, 2, 1], repeats={2: 0, 4: 0, 6: 0}), # closes every other line; much return
}

def song(sid, tune_lines, rhythm_names, meta, kinds=("V", "V")):
    lines = []
    for degs, rn in zip(tune_lines, rhythm_names):
        lines.append([[float(d), midi(g)] for d, g in zip(R_LINES[rn], degs)])
    ch = chords_for(tune_lines)
    h = len(lines) // 2
    secs = [{"kind": kinds[0], "lines": lines[:h], "chords": ch[:h]}, {"kind": kinds[1], "lines": lines[h:], "chords": ch[h:]}]
    return {"id": sid, "key": KEY, "beats": BEATS, "tempo_bpm": TEMPO, "sections": secs, "meta": meta}

def all_lines(s): return [ln for sec in s["sections"] for ln in sec["lines"]]
def all_chords(s): return [c for sec in s["sections"] for c in sec["chords"]]
def from_lines(sid, lines, chords, meta):
    h = len(lines) // 2
    return {"id": sid, "key": KEY, "beats": BEATS, "tempo_bpm": TEMPO,
            "sections": [{"kind": "V", "lines": lines[:h], "chords": chords[:h]}, {"kind": "V", "lines": lines[h:], "chords": chords[h:]}],
            "meta": meta}

# ----------------------------------------------------------------------------------------- P2: the crossed songs
def build_P2():
    out = []
    for a, spec in TUNES.items():
        tl = tune(a, spec["endings"], spec.get("repeats"))
        for r, rn in RHYTHMS.items():
            out.append(song(f"P2_{a}_{r}", tl, rn, {"tune": a, "rhythm": r, "in_3x3": a != "A4" and r != "R4"}))
    return out

# ----------------------------------------------------------------------------------------- P1: beginnings x endings
def build_P1():
    B = {}
    # pair 1: the same line endings, other interiors (holds: endings, rhythm, the JOB_B open count)
    B["B01"] = (tune("B01", [5, 2, 5, 1]), ["even"] * 4)
    B["B02"] = (tune("B02", [5, 2, 5, 1]), ["even"] * 4)
    # pair 2: B01's lines 2 and 3 swapped (holds: the pitch multiset, the last ending, the open count; not the order)
    t = B["B01"][0]; B["B03"] = ([t[0], t[2], t[1], t[3]], ["even"] * 4)
    B["B04"] = (copy.deepcopy(t), ["even"] * 4)                       # B01 itself, a control: rows must be equal for any system
    # pair 3: one note apart, the last: line 4 ends on 1 or on 5 (a pair that should separate for most systems)
    t5 = copy.deepcopy(t); t5[3] = t5[3][:-2] + walk_to(rng_for("B05", "tail"), t5[3][-3], 4, n=3)[1:]
    B["B05"] = (t5, ["even"] * 4)
    # pair 4: B01's pitches in another rhythm (holds every pitch; not time)
    B["B06"] = (copy.deepcopy(t), ["dotted", "front"] * 2)
    # pair 5: the same closed state at line 4 (ends on 1), another history of endings
    B["B07"] = (tune("B07", [5, 2, 5, 1]), ["syncopate", "push"] * 2)
    B["B08"] = (tune("B08", [3, 6, 4, 1]), ["syncopate", "push"] * 2)
    # pair 6: the same open state at line 4 (three open by the JOB_B count, ending on 6), different endings before
    B["B09"] = (tune("B09", [1, 5, 2, 6]), ["even"] * 4)
    B["B10"] = (tune("B10", [1, 3, 7, 6]), ["even"] * 4)
    # pair 7: the same degrees, line 3 an octave up (holds the degree sequence; not the leaps)
    t11 = tune("B11", [3, 5, 2, 1]); t12 = copy.deepcopy(t11); t12[2] = [d + 7 for d in t12[2]]
    B["B11"] = (t11, ["even"] * 4); B["B12"] = (t12, ["even"] * 4)
    E = {
        "E01": (tune("E01", [6, 4, 2, 1]), ["even"] * 4),            # closes at the last line
        "E02": (tune("E02", [6, 4, 2, 5]), ["even"] * 4),            # left open
        "E03": (tune("E03", [1, 1, 1, 1]), ["even"] * 4),            # closes every line
        "E04": (tune("E04", [7, 2, 7, 5]), ["even"] * 4),            # never near home
        "E05": (tune("E05", [3, 2, 7, 1], starts=[8, 8, 6, 3]), ["even"] * 4),   # high, then down to close
        "E06": (tune("E06", [5, 2, 5, 1]), ["long_head"] * 4),       # B01's ending plan, other notes, head-weighted
        "E07": (copy.deepcopy(B["B01"][0]), ["even"] * 4),           # B01 again: a return for B01 and its kin, new for others
        "E08": (tune("E08", [4, 3, 2, 1]), ["dotted", "front"] * 2), # a falling close, varied rhythm
        "E09": (tune("E09", [5, 5, 5, 5]), ["run_end"] * 4),         # stuck on the fifth, short ends
        "E10": (tune("E10", [2, 4, 6, 1]), ["syncopate", "push"] * 2),
        "E11": (copy.deepcopy(B["B11"][0]), ["even"] * 4),           # B11 again
        "E12": (tune("E12", [6, 6, 2, 1]), ["even"] * 4),
    }
    def mk(lines_rh):
        tl, rh = lines_rh
        return [[[float(d), midi(g)] for d, g in zip(R_LINES[rn], degs)] for degs, rn in zip(tl, rh)], chords_for(tl)
    beg = {k: mk(v) for k, v in B.items()}; end = {k: mk(v) for k, v in E.items()}
    songs = []
    for b in B:
        for e in E:
            songs.append(from_lines(f"P1_{b}_{e}", beg[b][0] + end[e][0], beg[b][1] + end[e][1], {"beginning": b, "ending": e}))
    pairs = [("B01", "B02", "same endings, other interiors"), ("B03", "B04", "lines 2 and 3 swapped (B04 = B01)"),
             ("B04", "B05", "last note of line 4: 1 or 5"), ("B04", "B06", "same pitches, other rhythm"),
             ("B07", "B08", "both closed at line 4, other history"), ("B09", "B10", "both three open at line 4, other history"),
             ("B11", "B12", "same degrees, line 3 an octave up"), ("B01", "B04", "identical (control)")]
    return songs, pairs, beg

def facts(lines):
    """plain note facts a pair may hold equal; they are labels for the instrument, not measures of anything"""
    ends = [ln[-1][1] for ln in lines]
    degs_end = [SCALE.index((m - 60 - KEY) % 12) + 1 for m in ends]
    open_ = 0
    for d in degs_end: open_ = 0 if d == 1 else open_ + 1
    pitches = sorted(m for ln in lines for _, m in ln)
    ivs = sorted(b[1] - a[1] for ln in lines for a, b in zip(ln, ln[1:]))
    rh = [tuple(d for d, _ in ln) for ln in lines]
    return {"ending_degrees": degs_end, "open_count_JOB_B": open_, "last_ending": degs_end[-1],
            "pitch_multiset_equal_key": hashlib.md5(str(pitches).encode()).hexdigest()[:8],
            "interval_multiset_within_lines_key": hashlib.md5(str(ivs).encode()).hexdigest()[:8],
            "rhythm_key": hashlib.md5(str(rh).encode()).hexdigest()[:8],
            "notes_key": hashlib.md5(str(lines).encode()).hexdigest()[:8]}

# ----------------------------------------------------------------------------------------- P3: songs from a stated G
G = {"k_values": [2, 3, 4], "k_prior": [1/3, 1/3, 1/3], "phase_prior": "uniform over 0..k-1 (the song may start mid-phrase)",
     "lines": 8, "final": "line t (0-based) ends a phrase when (t + phase) % k == k - 1",
     "q_final_on_1": 0.85, "q_other_on_1": 0.05,
     "endings": "a phrase-final line ends on degree 1 with probability q_final_on_1, any other line with q_other_on_1; "
                "otherwise the ending is uniform over degrees 2..7",
     "rhythm": "R1 (even) on every line", "interiors": "walk_to from near the last ending, seeded by song and line; "
                "they carry nothing about k or phase"}
def build_P3(n=240, tag="P3"):
    out = []
    for i in range(n):
        r = rng_for(tag, i); k = r.choice(G["k_values"]); ph = r.randrange(k)
        endings, final = [], []
        for t in range(G["lines"]):
            fin = (t + ph) % k == k - 1; final.append(fin)
            on1 = r.random() < (G["q_final_on_1"] if fin else G["q_other_on_1"])
            endings.append(1 if on1 else r.choice([2, 3, 4, 5, 6, 7]))
        tl = tune(f"{tag}_{i}", endings)
        out.append(song(f"{tag}_{i:03d}", tl, RHYTHMS["R1"], {"k": k, "phase": ph, "endings": endings, "final": final}))
    return out

# ----------------------------------------------------------------------------------------- P6: reversals
def reverse_lines(s, tag):
    L, C = all_lines(s), all_chords(s)
    return from_lines(s["id"] + "_" + tag, L[::-1], C[::-1], dict(s["meta"], made_from=s["id"], change="line order reversed"))
def backwards(s, tag):
    L, C = all_lines(s), all_chords(s)
    return from_lines(s["id"] + "_" + tag, [ln[::-1] for ln in L[::-1]], [c[::-1] for c in C[::-1]],
                      dict(s["meta"], made_from=s["id"], change="played backwards (notes and lines)"))

def main(path):
    P2 = build_P2(); P1, pairs, beg = build_P1(); P3 = build_P3()
    base6 = P2 + [s for s in P1 if s["meta"]["ending"] == "E01"]
    P6 = []
    for s in base6: P6 += [reverse_lines(s, "LR"), backwards(s, "BW")]
    pair_facts = []
    for a, b, what in pairs:
        fa, fb = facts(beg[a][0]), facts(beg[b][0])
        pair_facts.append({"a": a, "b": b, "built_as": what, "equal": sorted(k for k in fa if fa[k] == fb[k]),
                           "differ": sorted(k for k in fa if fa[k] != fb[k])})
    # structural self-checks (shape only; nothing about any system)
    for s in P2 + P1 + P3 + P6:
        for ln in all_lines(s): assert len(ln) == NOTES and abs(sum(d for d, _ in ln) - LINE_BEATS) < 1e-9, s["id"]
        assert len(all_lines(s)) == 8 and len(all_chords(s)) == 8, s["id"]
    a1r1 = [s for s in P2 if s["id"] == "P2_A1_R1"][0]
    assert facts(all_lines(a1r1))["ending_degrees"] == [5, 2, 5, 1, 6, 4, 2, 1]
    for t in ("A1", "A2", "A3", "A4"):   # the tune is the same under every rhythm
        ps = [[m for ln in all_lines(s) for _, m in ln] for s in P2 if s["meta"]["tune"] == t]
        assert all(p == ps[0] for p in ps), t
    for r in RHYTHMS:                    # the rhythm is the same under every tune
        rs = [[d for ln in all_lines(s) for d, _ in ln] for s in P2 if s["meta"]["rhythm"] == r]
        assert all(x == rs[0] for x in rs), r
    out = {"built": "24 Dec 2026, judging research; build_instruments.py; made-up material only",
           "song_shape": "studies/yardstick clone_test/path_test shape, plus tempo_bpm; meta is not for systems to read",
           "P2_crossed": P2, "P1_matches": P1, "P1_pairs": pair_facts, "P3_generator": G, "P3_ceiling": P3, "P6_reversal": P6}
    txt = json.dumps(out, separators=(",", ":"))
    with open(path, "w") as f: f.write(txt)
    print(f"P2 {len(P2)}  P1 {len(P1)} ({len(pairs)} pairs)  P3 {len(P3)}  P6 {len(P6)}  bytes {len(txt)}  sha256 {hashlib.sha256(txt.encode()).hexdigest()}")
    for p in pair_facts: print(f"  {p['a']}-{p['b']}: {p['built_as']}; equal: {', '.join(p['equal']) or '-'}")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "instruments.json"))
