"""Judging research, 28 Dec 2026, the 02:17 pass: the records of the second reading, part B1 (P3 with teeth on 56-note
records; RULES_B1.md). Building reads no object. Four generators, 120 songs each, eight lines of seven notes:
  G    phrase ends on the home degree (a phrase-final line ends on degree 0 with .85, any other line with .05)
  G_S  phrase ends signed by a silence (a one-beat rest after the line's last note: .85 phrase-final, .05 any other)
  G_R  phrase ends carried by returns (P_teeth sketch_p3_returns.gen, unchanged: the last line brings back the phrase's
       opening line whole with .85, a line inside the phrase with .05)
  G_0  nothing: each line ends a phrase with chance 1/4, memoryless; nothing marks it
Phrases are 2 to 6 lines, uniform, and a song may start mid-phrase (G, G_S, G_R), as in the sketch. Every line is seven
notes, six of one beat and the last of two beats (so every line end is marked alike in every generator). Notes are C
major degrees 0..13 (cents = scale + 1200 * octave). A fresh line is a walk of six steps from {-3,-2,-1,1,2,3}; within a
song no two different lines share a run of three steps (so no line is a moved copy of another, and no figure of four
notes returns except inside a returned line). End degree: G as above; G_S, G_R, G_0 uniform over the seven degrees.
Also computes, from the generator alone, the ideal listener's hearing d' at M = 7 (every line held) and its bootstrap SE
over songs, and the like-place notes (which lines are alike in each song, from the notes). Writes records_b1.json,
ideal_b1.json, like_places_b1.md."""
import random, math, json, hashlib, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "P_proof_instruments"))
from ceiling import auc, dprime
K = (2, 3, 4, 5, 6); NL = 8; Q, R = .85, .05; P0 = 0.25; NSONG = 120
SCALE = [0, 200, 400, 500, 700, 900, 1100]
SEEDS = {"G": 20261228, "G_S": 20261229, "G_R": 20261230, "G_0": 20261231}
def plan(rng, kind):
    """returns per line: (id or ('ret', j)), final flag, cue flag"""
    lines, final, cue = [], [], []
    if kind == "G_0":
        for j in range(NL): f = rng.random() < P0; lines.append(("L", j)); final.append(f); cue.append(False)
        return lines, final, cue
    k = rng.choice(K); pos = rng.randrange(k); open_idx = None; uid = [0]
    def fresh(): uid[0] += 1; return ("L", uid[0])
    for j in range(NL):
        fin = pos == k - 1
        if kind == "G_R":     # sketch_p3_returns.gen, unchanged in its draws' order
            if pos == 0: open_idx = j; ln = fresh()
            elif fin: ln = lines[open_idx] if (open_idx is not None and rng.random() < Q) else fresh()
            else: ln = lines[open_idx] if (open_idx is not None and rng.random() < R) else fresh()
            c = False
        else:
            ln = fresh(); c = rng.random() < (Q if fin else R)
        lines.append(ln); final.append(fin); cue.append(c)
        pos += 1
        if pos == k: pos = 0; k = rng.choice(K)
    return lines, final, cue
def runs3(st): return {tuple(st[i:i + 3]) for i in range(len(st) - 2)}
def make_line(rng, end_deg, used_runs):
    for _ in range(10000):
        st = [rng.choice((-3, -2, -1, 1, 2, 3)) for _ in range(6)]
        if runs3(st) & used_runs: continue
        rel = [0]
        for s in st: rel.append(rel[-1] + s)
        lo, hi = min(rel), max(rel)
        starts = [s0 for s0 in range(-lo, 14 - hi) if (s0 + rel[-1]) % 7 == end_deg]
        if not starts: continue
        s0 = rng.choice(starts); return [s0 + r for r in rel], st
    raise RuntimeError("no line")
def realise(rng, kind, lines, cue):
    ids = {}; used = set(); degs = []; nts = []
    for j, ln in enumerate(lines):
        if ln not in ids:
            if kind == "G": e = 0 if cue[j] else rng.choice(range(1, 7))
            else: e = rng.randrange(7)
            d, st = make_line(rng, e, used); used |= runs3(st); ids[ln] = d
        d = ids[ln]; degs.append(d)
        for i, x in enumerate(d):
            last = i == 6
            rest = 1.0 if (last and kind == "G_S" and cue[j]) else 0.0
            nts.append([2.0 if last else 1.0, float(SCALE[x % 7] + 1200 * (x // 7)), rest])
    return nts, degs
# ---------- the ideal (exact Bayes over the hidden phrase plan; hearing, every line held) ----------
def ideal_cue(cue, t):
    """G and G_S: P(line t final | cues of lines 0..t)"""
    st = {}
    for k in K:
        for ph in range(k): st[(k, ph)] = st.get((k, ph), 0) + 1 / len(K) / k
    for j in range(t + 1):
        st = {(k, p): w * ((Q if p == k - 1 else R) if cue[j] else (1 - (Q if p == k - 1 else R))) for (k, p), w in st.items()}
        if j == t: break
        nx = {}
        for (k, p), w in st.items():
            if p + 1 < k: nx[(k, p + 1)] = nx.get((k, p + 1), 0) + w
            else:
                for k2 in K: nx[(k2, 0)] = nx.get((k2, 0), 0) + w / len(K)
        st = nx
    return sum(w for (k, p), w in st.items() if p == k - 1) / sum(st.values())
def ideal_ret(lines, t):
    """G_R: sketch_p3_returns.ideal(lines, t, M=7, hear=True), the same recursion"""
    lo, last = 0, t; st = {}
    for k in K:
        for ph in range(k):
            key = (k, ph, None if ph > 0 else 0); st[key] = st.get(key, 0) + 1 / len(K) / k
    def lik(j, kk, pos, op):
        match = [i for i in range(lo, j) if lines[i] == lines[j]]
        vis = op is not None and op >= lo and op < j
        pr = 0 if pos == 0 else (Q if pos == kk - 1 else R)
        if not vis: pr = 0
        if match: return pr if (op in match) else 1e-12
        return 1 - pr
    for j in range(t + 1):
        st = {s: w * lik(j, *s) for s, w in st.items()}
        if j == t: break
        nx = {}
        for (kk, pos, op), w in st.items():
            if pos + 1 < kk: s = (kk, pos + 1, op); nx[s] = nx.get(s, 0) + w
            else:
                for k2 in K: s = (k2, 0, j + 1); nx[s] = nx.get(s, 0) + w / len(K)
        st = nx
    return sum(w for (kk, pos, op), w in st.items() if pos == kk - 1) / sum(st.values())
def build():
    recs, ideal = {}, {}
    for kind, seed in SEEDS.items():
        rng = random.Random(seed); songs = []
        for s in range(NSONG):
            lines, final, cue = plan(rng, kind); nts, degs = realise(rng, kind, lines, cue)
            assert len(nts) == 56
            names = {}; let = "".join(names.setdefault(tuple(d), chr(65 + len(names))) for d in degs)
            key = f"{kind}_{s:03d}"; sj = json.dumps(nts)
            recs[key] = dict(kind=kind, notes=nts, sha256=hashlib.sha256(sj.encode()).hexdigest(),
                             meta=dict(final=final, cue=cue, letters=let))   # meta: never given to an object
            songs.append((key, let, final, cue))
        qs = [(key, t) for key, let, final, cue in songs for t in range(1, NL)]
        byk = {key: (let, final, cue) for key, let, final, cue in songs}
        def p_ideal(key, t):
            let, final, cue = byk[key]
            if kind in ("G", "G_S"): return ideal_cue(cue, t)
            if kind == "G_R": return ideal_ret(list(let), t)
            return P0
        sc = {q: p_ideal(*q) for q in qs}; tr = {q: byk[q[0]][1][q[1]] for q in qs}
        d = dprime(auc([sc[q] for q in qs], [tr[q] for q in qs])) if kind != "G_0" else 0.0
        # bootstrap SE over songs (200 resamples, fixed seed)
        br = random.Random(seed + 1); keys = [k for k, *_ in songs]; bs = []
        for _ in range(200):
            pick = [keys[br.randrange(len(keys))] for _ in keys]
            qq = [(k, t) for k in pick for t in range(1, NL)]
            bs.append(dprime(auc([sc[q] for q in qq], [tr[q] for q in qq])) if kind != "G_0" else 0.0)
        m = sum(bs) / len(bs); se = (sum((x - m) ** 2 for x in bs) / (len(bs) - 1)) ** .5
        # knee split for G_R: phrase-final questions by distance from the phrase's opening (k - 1 lines)
        ideal[kind] = dict(d_ideal=d, se_ideal_boot=se, n_songs=NSONG, n_questions=len(qs), n_yes=sum(tr.values()))
    return recs, ideal
def like_places(recs):
    out = ["# Like places in the part B1 records, written from the notes before any reading (maintainer, 27 Dec 20:10)", "",
           "A letter names a line by its notes (the same seven degrees, the same letter). By the build, two different letters never",
           "share a run of three steps, so no line is a moved copy of another and no four-note figure comes back except inside a",
           "returned line. Cues are not shown here (they are meta). Per generator: how many songs have any line twice, and the list.", ""]
    for kind in SEEDS:
        ks = [k for k in recs if recs[k]["kind"] == kind]
        rep = [(k, recs[k]["meta"]["letters"]) for k in ks if len(set(recs[k]["meta"]["letters"])) < NL]
        out.append(f"## {kind}: {len(ks)} songs; {len(rep)} with a line heard twice or more")
        if rep:
            for i in range(0, len(rep), 6): out.append("- " + "; ".join(f"{k[-3:]} {l}" for k, l in rep[i:i + 6]))
        out.append("")
    return "\n".join(out)
if __name__ == "__main__":
    recs, ideal = build()
    json.dump(recs, open(os.path.join(HERE, "records_b1.json"), "w"))
    json.dump(ideal, open(os.path.join(HERE, "ideal_b1.json"), "w"), indent=1)
    open(os.path.join(HERE, "like_places_b1.md"), "w").write(like_places(recs) + "\n")
    for k, v in ideal.items(): print(k, {a: (round(b, 3) if isinstance(b, float) else b) for a, b in v.items()})
    print("records_b1.json sha256", hashlib.sha256(open(os.path.join(HERE, "records_b1.json"), "rb").read()).hexdigest())
