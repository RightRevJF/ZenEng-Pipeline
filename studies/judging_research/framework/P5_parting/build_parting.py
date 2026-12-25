"""Build P5's parting instrument: made-up songs built so that each pair of routes the windows call ONE quantity
(INTERFACE.md section 3, R1 to R6) is made to part if the two are not one. Judging research, 25 Dec 2026.

Made-up material only: no kept song, corpus or record is read; no window's system or quantity is read or run here.
Every song is built by a stated rule from a stated seed. Record shape as ../P_proof_instruments (a note is
[length_in_beats, midi] or [length, None] for a silence), plus tempo_bpm. `meta` says how a song was built and which
contrast it belongs to; a system must not read meta (adapters.py never passes it).

Families (8 seeds each), and the plain fact each varies with all else held (RETURN, ENDSIGN and REVERSED were added
on 25 Dec at the maintainer's 10:26 word, before any system was read, because only 14 of the first instruments' 400
songs repeat a line and 338 end every line on a two-beat note, so returns and the finding of ends were hardly tested):
  MOVE   (parts R2 Paid~L, R3, R4): lines 5-8 relate to lines 1-4 as  exact | chromatic (+2 semitones, same intervals,
         new pitches, out of the scale) | diatonic (one scale step up: same degrees+1, semitone intervals change) |
         octave (+12) | fresh (new walks to the same endings).                              5 levels x 8 = 40
  SIGNS  (parts R1 s~Omega, R6 ends): the line's long note at its END (signed) | at its HEAD | in its MIDDLE (a false
         sign), crossed with lines that RETURN (A B A C A B A D plan, exact copies) | are all FRESH.  3 x 2 x 8 = 48
  ORDER  (parts R3 learned, R1, R2, R4): the same eight lines, four kinds twice each, in three orders: paired
         (A A B B C C D D) | rotated (A B C D A B C D) | nested (A B A B C D C D).        3 x 8 = 24
  TEMPO  (parts R4 held: slot-seconds against bits and rule counts): one song at 60 | 90 | 135 a minute.  3 x 8 = 24
  REST   (parts R5 the rest: length-weighted against least-open): long mid-line notes and line ends on the same degree
         (agree: both on 1) | long notes on 5, every line ending on 1 by a short note and a silence (part) | the swap
         (long notes on 1, ends on 5 by a short note and a silence).                      3 x 8 = 24
  RETURN (parts R1, R2, R3, R4, R6; the centre of test songs' learner and research vectors' return sign): an A B A C A B A D
         plan whose returns are none (all fresh) | whole | changed early (note 2 moved one step) | changed late (note 6
         moved one step; never the last note, so the end degree holds).                  4 x 8 = 32
  ENDSIGN (parts R1, R6; the finding of ends): every line's end signed by a long note | a silence | a return (each
         line opens with the same three-note figure, notes all equal) | no sign (eight equal notes, no silence, no
         figure) | mixed (long, silence, none in turn). Same line-end degrees under every level.  5 x 8 = 40
  REVERSED: every RETURN and ENDSIGN song with its line order reversed and played backwards (silences kept at the
         ends of lines), for P6.                                                           144
"""
import json, random, zlib, hashlib, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "P_proof_instruments"))
from build_instruments import walk_to, SCALE

SEEDS = range(8)
def rng_for(*parts): return random.Random(zlib.crc32("|".join(map(str, parts)).encode()))
def midi(d0, shift=0): return 60 + 12 * (d0 // 7) + SCALE[d0 % 7] + shift

EVEN, HEAD, MID = [1, 1, 1, 1, 1, 1, 2], [2, 1, 1, 1, 1, 1, 1], [1, 1, 1, 2, 1, 1, 1]

def song(sid, lines, tempo=90, meta=None):
    """lines: list of [[beats, midi_or_None], ...]; one section of 8 lines (two sections of 4), chords left plain"""
    for ln in lines: assert abs(sum(d for d, _ in ln) - 8) < 1e-9, (sid, ln)
    secs = [{"kind": "V", "lines": lines[i:i + 4], "chords": [[[4.0, 0], [4.0, 0]] for _ in lines[i:i + 4]]} for i in (0, 4)]
    return {"id": sid, "key": 0, "beats": 4, "tempo_bpm": tempo, "sections": secs, "meta": meta or {}}

def dress(degs, rhythm, shift=0, diat=0):
    return [[float(d), midi(g + diat, shift)] for d, g in zip(rhythm, degs)]

def walks(seed, tag, endings, start=2):
    out, prev = [], start
    for i, e in enumerate(endings):
        r = rng_for(tag, seed, i); s = max(-1, min(7, prev + r.choice([-1, 0, 1, 2])))
        out.append(walk_to(r, s, e - 1)); prev = e - 1
    return out

def build():
    S = []
    for k in SEEDS:                                                   # MOVE
        first = walks(k, "move", [5, 2, 6, 3])
        fresh = walks(k, "move_fresh", [5, 2, 6, 3], start=first[-1][-1])
        for lev in ("exact", "chromatic", "diatonic", "octave", "fresh"):
            back = {"exact": [dress(l, EVEN) for l in first], "chromatic": [dress(l, EVEN, shift=2) for l in first],
                    "diatonic": [dress(l, EVEN, diat=1) for l in first], "octave": [dress(l, EVEN, shift=12) for l in first],
                    "fresh": [dress(l, EVEN) for l in fresh]}[lev]
            S.append(song(f"MOVE_{lev}_s{k}", [dress(l, EVEN) for l in first] + back,
                          meta={"family": "MOVE", "level": lev, "seed": k}))
    for k in SEEDS:                                                   # SIGNS
        kinds = walks(k, "signs", [5, 2, 3, 6, 4, 1, 2, 1])
        plans = {"return": [0, 1, 0, 2, 0, 1, 0, 3], "fresh": list(range(8))}
        for rname, rh in (("end", EVEN), ("head", HEAD), ("mid", MID)):
            for pname, plan in plans.items():
                S.append(song(f"SIGNS_{rname}_{pname}_s{k}", [dress(kinds[j], rh) for j in plan],
                              meta={"family": "SIGNS", "sign": rname, "lines": pname, "seed": k}))
    for k in SEEDS:                                                   # ORDER
        kinds = walks(k, "order", [5, 2, 6, 1])
        for lev, plan in (("paired", [0, 0, 1, 1, 2, 2, 3, 3]), ("rotated", [0, 1, 2, 3, 0, 1, 2, 3]),
                          ("nested", [0, 1, 0, 1, 2, 3, 2, 3])):
            S.append(song(f"ORDER_{lev}_s{k}", [dress(kinds[j], EVEN) for j in plan],
                          meta={"family": "ORDER", "level": lev, "seed": k}))
    for k in SEEDS:                                                   # TEMPO
        lines = [dress(l, EVEN) for l in walks(k, "tempo", [5, 2, 5, 1, 6, 4, 2, 1])]
        for bpm in (60, 90, 135):
            S.append(song(f"TEMPO_{bpm}_s{k}", lines, tempo=bpm, meta={"family": "TEMPO", "level": bpm, "seed": k}))
    for k in SEEDS:                                                   # REST
        for lev, (long_d, end_d) in (("agree", (0, 0)), ("part", (4, 0)), ("swap", (0, 4))):
            lines, r = [], rng_for("rest", k)
            for i in range(8):
                # six notes: two steps, the long note (3 beats), two steps, the end note (1 beat) and a 1-beat silence,
                # except "agree", where the end note is 2 beats and there is no silence (lengths sum to 8)
                a = long_d + r.choice([-2, -1, 1, 2]); b = long_d + r.choice([-1, 1])
                c = end_d + r.choice([-2, -1, 1, 2]); d = end_d + r.choice([-1, 1])
                if lev == "agree":
                    ln = [[1.0, midi(a)], [1.0, midi(b)], [3.0, midi(long_d)], [.5, midi(c)], [.5, midi(d)], [2.0, midi(end_d)]]
                else:
                    ln = [[1.0, midi(a)], [1.0, midi(b)], [3.0, midi(long_d)], [.5, midi(c)], [.5, midi(d)], [1.0, midi(end_d)], [1.0, None]]
                lines.append(ln)
                r = rng_for("rest", k, i)                             # the same interiors under every level of one seed
            S.append(song(f"REST_{lev}_s{k}", lines, meta={"family": "REST", "level": lev, "seed": k}))
    # ---- added 25 Dec at the maintainer's 10:26 word, before any system was read: returns and the signing of ends
    ONE = [1] * 8
    for k in SEEDS:                                                   # RETURN
        kinds = walks(k, "ret", [5, 2, 3, 6, 4, 1, 2, 1]); plan = [0, 1, 0, 2, 0, 1, 0, 3]
        for lev in ("none", "whole", "changed_early", "changed_late"):
            if lev == "none": lines = [dress(kinds[j], EVEN) for j in range(8)]
            else:
                lines, seen = [], set()
                for j in plan:
                    degs = kinds[j][:]
                    if j in seen and lev != "whole":
                        at = 1 if lev == "changed_early" else 5       # never the last note, so the line's end degree holds
                        degs[at] += rng_for("ret_change", k, len(lines)).choice([-1, 1])
                    seen.add(j); lines.append(dress(degs, EVEN))
            S.append(song(f"RETURN_{lev}_s{k}", lines, meta={"family": "RETURN", "level": lev, "seed": k}))
    for k in SEEDS:                                                   # ENDSIGN
        ends = [5, 2, 3, 6, 4, 1, 2, 1]; r0 = rng_for("endsign_fig", k)
        fig = [4, 4 + r0.choice([-1, 1]), 4 + r0.choice([-2, 2])]                # the opening figure of "return"
        def line_for(sign, i):
            r = rng_for("endsign", k, i); prev = 4 if i == 0 else ends[i - 1] - 1
            if sign == "long": return dress(walk_to(r, prev, ends[i] - 1), EVEN)
            if sign == "silence": return dress(walk_to(r, prev, ends[i] - 1), [1] * 7) + [[1.0, None]]
            if sign == "return": return dress(fig + walk_to(r, fig[-1], ends[i] - 1, n=6)[1:], ONE)
            return dress(walk_to(r, prev, ends[i] - 1, n=8), ONE)                 # none: even notes, no silence, no figure
        for lev in ("long", "silence", "return", "none", "mixed"):
            signs = [lev] * 8 if lev != "mixed" else ["long", "silence", "none", "long", "silence", "none", "long", "silence"]
            S.append(song(f"ENDSIGN_{lev}_s{k}", [line_for(sg, i) for i, sg in enumerate(signs)],
                          meta={"family": "ENDSIGN", "level": lev, "seed": k, "signs": signs}))
    base = [s for s in S if s["meta"]["family"] in ("RETURN", "ENDSIGN")]
    for b in base:                                                    # their reversed copies, for P6
        L = [ln for sec in b["sections"] for ln in sec["lines"]]
        notes_bk = lambda ln: [n for n in ln if n[1] is not None][::-1] + [n for n in ln if n[1] is None]
        for ch, lines in (("line order reversed", L[::-1]), ("played backwards", [notes_bk(ln) for ln in L[::-1]])):
            S.append(song(b["id"] + ("_LR" if ch.startswith("line") else "_BK"), [[list(n) for n in ln] for ln in lines],
                          tempo=b["tempo_bpm"], meta={"family": "REVERSED", "made_from": b["id"], "change": ch}))
    return S

CONTRASTS = {   # (family, level against, base level): the contrasts the verdict rule reads, fixed with the build
    "MOVE": [("exact", "fresh"), ("chromatic", "fresh"), ("diatonic", "fresh"), ("octave", "fresh")],
    "SIGNS": [("end/return", "end/fresh"), ("head/fresh", "end/fresh"), ("mid/fresh", "end/fresh"), ("head/return", "head/fresh")],
    "ORDER": [("rotated", "paired"), ("nested", "paired")],
    "TEMPO": [("60", "90"), ("135", "90")],
    "REST": [("part", "agree"), ("swap", "agree")],
    "RETURN": [("whole", "none"), ("changed_early", "whole"), ("changed_late", "whole")],
    "ENDSIGN": [("long", "none"), ("silence", "none"), ("return", "none"), ("mixed", "none")],
}
ROUTE_FAMILIES = {"R1": ["SIGNS", "ORDER", "RETURN", "ENDSIGN"], "R2": ["MOVE", "ORDER", "RETURN"],
                  "R3": ["ORDER", "MOVE", "RETURN"], "R4": ["TEMPO", "ORDER", "MOVE", "RETURN"], "R5": ["REST"],
                  "R6": ["SIGNS", "REST", "RETURN", "ENDSIGN"]}

def check(S):
    """assert, from the notes, that each contrast varies what it says and holds what it says"""
    B = {s["id"]: s for s in S}
    L = lambda s: [ln for sec in s["sections"] for ln in sec["lines"]]
    iv = lambda ln: tuple(b[1] - a[1] for a, b in zip(ln, ln[1:]) if a[1] is not None and b[1] is not None)
    for k in SEEDS:
        ex, ch, di, oc, fr = (L(B[f"MOVE_{v}_s{k}"]) for v in ("exact", "chromatic", "diatonic", "octave", "fresh"))
        for x in (ex, ch, di, oc, fr): assert x[:4] == ex[:4]
        assert [iv(l) for l in ch[4:]] == [iv(l) for l in ex[:4]] == [iv(l) for l in oc[4:]]    # same intervals
        assert any(iv(a) != iv(b) for a, b in zip(di[4:], ex[:4]))                              # diatonic moves change semitones
        for v in ("end", "head", "mid"):
            a, b = L(B[f"SIGNS_{v}_return_s{k}"]), L(B[f"SIGNS_{v}_fresh_s{k}"])
            assert len({tuple(map(tuple, l)) for l in a}) == 4 and len({tuple(map(tuple, l)) for l in b}) == 8
        o = [L(B[f"ORDER_{v}_s{k}"]) for v in ("paired", "rotated", "nested")]
        assert all(sorted(map(str, x)) == sorted(map(str, o[0])) for x in o)                    # same multiset of lines
        t = [L(B[f"TEMPO_{v}_s{k}"]) for v in (60, 90, 135)]; assert t[0] == t[1] == t[2]
        r = [L(B[f"REST_{v}_s{k}"]) for v in ("agree", "part", "swap")]
        for x in r: assert all(abs(sum(d for d, _ in ln) - 8) < 1e-9 for ln in x)
        offs = lambda x, base: [[p - 60 - base if p else None for _, p in ln[:2]] for ln in x]
        assert offs(r[0], 0) == offs(r[2], 0)                                                   # same interior shapes
        w, e, l8 = (L(B[f"RETURN_{v}_s{k}"]) for v in ("whole", "changed_early", "changed_late"))
        assert len({tuple(map(tuple, x)) for x in w}) == 4                                       # four kinds, returned whole
        for x, at in ((e, 1), (l8, 5)):
            for i in (2, 4, 6, 5):                                                               # every return differs by one note
                src = {2: 0, 4: 0, 6: 0, 5: 1}[i]
                dif = [j for j in range(7) if x[i][j] != w[src][j]]; assert dif == [at], (k, i, dif)
                assert x[i][-1] == w[src][-1]
        for v in ("long", "silence", "return", "none", "mixed"):
            x = L(B[f"ENDSIGN_{v}_s{k}"])
            last = [[p for _, p in ln if p is not None][-1] for ln in x]
            assert [(p - 60) % 12 for p in last] == [(SCALE[(e - 1) % 7]) for e in [5, 2, 3, 6, 4, 1, 2, 1]], (v, last)
            if v == "none": assert all(len(ln) == 8 and all(d == 1 for d, _ in ln) for ln in x)
            if v == "return": assert len({tuple(p for _, p in ln[:3]) for ln in x}) == 1
    rev = [s for s in S if s["meta"]["family"] == "REVERSED"]; assert len(rev) == 2 * 72

if __name__ == "__main__":
    S = build(); assert len({s["id"] for s in S}) == len(S); check(S)
    out = {"built": "judging research 25 Dec 2026, build_parting.py; made-up; meta is not for systems",
           "contrasts": CONTRASTS, "route_families": ROUTE_FAMILIES, "songs": S}
    txt = json.dumps(out, sort_keys=True)
    here = os.path.dirname(os.path.abspath(__file__))
    open(os.path.join(here, "parting.json"), "w").write(txt)
    open(os.path.join(here, "PARTING_SHA256"), "w").write(hashlib.sha256(txt.encode()).hexdigest() + "  parting.json\n")
    from collections import Counter
    print(len(S), "songs;", dict(Counter(s["meta"]["family"] for s in S)), "; sha256", hashlib.sha256(txt.encode()).hexdigest()[:12])
