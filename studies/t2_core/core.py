"""T2: phrase alignment and conservation, built once to research vectors' page
(reports/research_vectors/T2_the_small_fixed_core.md, 868edc4c) and ALIGN_RULES.md.

It computes conservation and stops. T2a to T2d (the null, odds ratios, correlations,
the model) are judging research's run.

  python3 -I studies/t2_core/core.py selftest
  python3 -I studies/t2_core/core.py run /home/claude/corp/mtc OUT.jsonl.gz   (judging research)
"""
import gzip
import hashlib
import json
import os
import random
import sys
from fractions import Fraction

K = 8
DRAWS = 20
GAP = 3
W_COST = 2
CORE, LOOSE = 0.8, 0.4
MTC_FILE = "MTC-FS-INST-2.0_sequences-1.1.jsonl.gz"
MTC_MD5 = "2c5ef01870e9e202df392fed5b34b061"
PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def tonic_pc(t):
    if not t:
        return None
    pc = PC.get(t[0].upper())
    if pc is None:
        return None
    for ch in t[1:]:
        if ch in "#":
            pc += 1
        elif ch in "-b":
            pc -= 1
    return pc % 12


def weight_class(beatstrength, beatfraction):
    if beatstrength is not None and float(beatstrength) == 1.0:
        return 2
    try:
        on_beat = Fraction(str(beatfraction)) == 0
    except Exception:
        on_beat = False
    return 1 if on_beat else 0


def version_from_mtc(d):
    """A version as ALIGN_RULES step 1 to 3 read it, or None if left out (free metre, no tonic)."""
    if d.get("freemeter"):
        return None
    f = d["features"]
    n = len(f["midipitch"])
    tons = f.get("tonic") or [None] * n
    bs = f.get("beatstrength") or [None] * n
    # the onset's place within its beat ("0" on a beat). Not "beatfraction", which in MTCFeatures 1.1
    # is the note's length in beats (judging research found it, 12 Dec 2026, T2 run 1; amended after)
    bf = f.get("beat_fraction_str") or [None] * n
    pe = f.get("phrase_end") or [False] * n
    px = f.get("phrase_ix")
    if px is None:
        return None
    notes = []
    for i in range(n):
        t = tonic_pc(tons[i])
        if t is None:
            return None
        notes.append({
            "midi": f["midipitch"][i], "deg": (f["midipitch"][i] - t) % 12,
            "w": weight_class(bs[i], bf[i]), "phrase": px[i], "end": bool(pe[i]),
            "dur": f["duration"][i],
        })
    return {"id": d["id"], "notes": notes}


def phrases(v):
    out = []
    for nt in v["notes"]:
        if not out or out[-1][0] != nt["phrase"]:
            out.append((nt["phrase"], []))
        out[-1][1].append(nt)
    return [p for _, p in out]


def sub(a, b):
    d = abs(a["deg"] - b["deg"]) % 12
    return min(d, 12 - d) + W_COST * abs(a["w"] - b["w"])


def nw(A, B):
    """Global alignment of phrase A (medoid side) with phrase B. Returns (cost, match) where
    match[i] is the index in B aligned to A[i], or None for a gap. Ties: diagonal, then a gap
    in the version (A[i] unmatched), then a gap in the medoid (B[j] unmatched)."""
    n, m = len(A), len(B)
    D = [[0] * (m + 1) for _ in range(n + 1)]
    P = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        D[i][0] = i * GAP
        P[i][0] = 1
    for j in range(1, m + 1):
        D[0][j] = j * GAP
        P[0][j] = 2
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            best, p = D[i - 1][j - 1] + sub(A[i - 1], B[j - 1]), 0
            c = D[i - 1][j] + GAP
            if c < best:
                best, p = c, 1
            c = D[i][j - 1] + GAP
            if c < best:
                best, p = c, 2
            D[i][j], P[i][j] = best, p
    match = [None] * n
    i, j = n, m
    while i > 0 or j > 0:
        p = P[i][j]
        if p == 0:
            match[i - 1] = j - 1
            i, j = i - 1, j - 1
        elif p == 1:
            i -= 1
        else:
            j -= 1
    return D[n][m], match


def distance(a, b, pa=None, pb=None):
    pa = pa or phrases(a)
    pb = pb or phrases(b)
    cost = 0
    for k in range(max(len(pa), len(pb))):
        if k < len(pa) and k < len(pb):
            cost += nw(pa[k], pb[k])[0]
        else:
            cost += GAP * len(pa[k] if k < len(pa) else pb[k])
    return cost


def conservation(draw):
    """One draw of versions: the medoid, the 7 x n matrix c, C per site, kappa, lambda, mu, S,
    and each site's features from the medoid alone (ALIGN_RULES step 10)."""
    ph = [phrases(v) for v in draw]
    n = len(draw)
    dist = [[0] * n for _ in range(n)]
    for a in range(n):
        for b in range(a + 1, n):
            dist[a][b] = dist[b][a] = distance(draw[a], draw[b], ph[a], ph[b])
    tot = [(sum(dist[a]), draw[a]["id"], a) for a in range(n)]
    m = min(tot)[2]
    med = draw[m]
    mph = ph[m]
    sites = [nt for p in mph for nt in p]
    rows = []
    for b in range(n):
        if b == m:
            continue
        row = []
        for k, P in enumerate(mph):
            if k < len(ph[b]):
                _, match = nw(P, ph[b][k])
                for i, a_nt in enumerate(P):
                    j = match[i]
                    if j is None:
                        row.append(0)
                    else:
                        o = ph[b][k][j]
                        row.append(1 if (o["deg"] == a_nt["deg"] and o["w"] == a_nt["w"]) else 0)
            else:
                row.extend([0] * len(P))
        rows.append(row)
    ns = len(sites)
    C = [sum(r[i] for r in rows) / len(rows) for i in range(ns)]
    kappa = sum(c >= CORE for c in C) / ns
    lam = sum(c <= LOOSE for c in C) / ns
    mu = 1 - kappa - lam
    first_after = next((i for i, s in enumerate(sites) if s["w"] == 2), None)
    feats = []
    idx = 0
    for P in mph:
        mean_dur = sum(nt["dur"] for nt in P) / len(P)
        for q, nt in enumerate(P):
            prev = sites[idx - 1]["midi"] if idx > 0 else None
            nxt = sites[idx + 1]["midi"] if idx + 1 < ns else None
            feats.append({
                "phrase_final": nt["end"], "downbeat": nt["w"] == 2,
                "first_after_pickup": idx == first_after, "w": nt["w"],
                "phrase_pos": q / (len(P) - 1) if len(P) > 1 else 0.0,
                "dur_rel": nt["dur"] / mean_dur if mean_dur else 0.0, "deg": nt["deg"],
                "int_in": (nt["midi"] - prev) if prev is not None else 0,
                "int_out": (nxt - nt["midi"]) if nxt is not None else 0,
            })
            idx += 1
    return {"medoid": med["id"], "ids": [v["id"] for v in draw], "c": rows, "C": C,
            "kappa": kappa, "lambda": lam, "mu": mu, "S": 1 - mu, "sites": feats}


def draws_for(family, versions):
    out = []
    for d in range(DRAWS):
        seed = int(hashlib.md5((family + ":" + str(d)).encode()).hexdigest()[:8], 16)
        out.append(random.Random(seed).sample(versions, K))
    return out


def read_family(family, versions):
    res = [conservation(dr) for dr in draws_for(family, versions)]
    mean = lambda k: sum(r[k] for r in res) / len(res)
    lens = sorted(len(r["C"]) for r in res)
    return {"family": family, "size": len(versions), "kappa": mean("kappa"), "lambda": mean("lambda"),
            "mu": mean("mu"), "S": mean("S"), "medoid_len_median": lens[len(lens) // 2], "draws": res}


def load_mtc(path):
    fp = os.path.join(path, MTC_FILE)
    md5 = hashlib.md5(open(fp, "rb").read()).hexdigest()
    if md5 != MTC_MD5:
        raise SystemExit("md5 mismatch: " + md5)
    fams = {}
    with gzip.open(fp, "rt") as fh:
        for line in fh:
            d = json.loads(line)
            fam = d.get("tunefamily")
            if not fam:
                continue
            v = version_from_mtc(d)
            if v is not None:
                fams.setdefault(fam, []).append(v)
    return {k: sorted(v, key=lambda x: x["id"]) for k, v in fams.items() if len(v) >= K}


def run(path, out):
    fams = load_mtc(path)
    with gzip.open(out, "wt") as fh:
        for fam in sorted(fams):
            fh.write(json.dumps(read_family(fam, fams[fam])) + "\n")
    print("families read", len(fams), "->", out)


def _mk(id_, degs, ws, phrase_len=4):
    notes = []
    for i, (dg, w) in enumerate(zip(degs, ws)):
        notes.append({"midi": 60 + dg, "deg": dg % 12, "w": w, "phrase": i // phrase_len,
                      "end": (i % phrase_len) == phrase_len - 1 or i == len(degs) - 1, "dur": 1.0})
    return {"id": id_, "notes": notes}


def selftest():
    """Made-up families only. No MTC version is read."""
    base = [0, 2, 4, 5, 7, 5, 4, 2, 0, 4, 7, 12, 7, 4, 2, 0]
    ws = [2, 0, 1, 0] * 4
    # 1. identical versions: every site C = 1, kappa 1, S 1
    r = conservation([_mk("v%d" % i, base, ws) for i in range(8)])
    assert all(c == 1.0 for c in r["C"]) and r["kappa"] == 1.0 and r["S"] == 1.0, r["C"]
    # 2. a core on the downbeats, everything else changed in every version: downbeats C = 1,
    #    others C = 0 (each version shifts them by its own amount), so S = 1 with kappa 0.25
    vs = []
    for i in range(8):
        d = [x if w == 2 else (x + i + 1) for x, w in zip(base, ws)]
        vs.append(_mk("w%d" % i, d, ws))
    r = conservation(vs)
    dn = [c for c, f in zip(r["C"], r["sites"]) if f["downbeat"]]
    ot = [c for c, f in zip(r["C"], r["sites"]) if not f["downbeat"]]
    assert all(c == 1.0 for c in dn), dn
    assert max(ot) == 0.0 and r["kappa"] == 0.25 and r["S"] == 1.0, (ot, r["kappa"], r["S"])
    # 3. an inserted note in one version is aligned around: the rest of that phrase still counts
    ins = base[:1] + [11] + base[1:]
    ws_ins = ws[:1] + [0] + ws[1:]
    v_ins = {"id": "x", "notes": []}
    for i, (dg, w) in enumerate(zip(ins, ws_ins)):
        ph_ = 0 if i < 5 else (i - 1) // 4
        v_ins["notes"].append({"midi": 60 + dg, "deg": dg % 12, "w": w, "phrase": ph_, "end": False, "dur": 1.0})
    vs = [_mk("a%d" % i, base, ws) for i in range(7)] + [v_ins]
    r = conservation(vs)
    assert all(c == 1.0 for c in r["C"]), r["C"]
    # 4. a version with one phrase fewer: the medoid's last phrase gets c = 0 from it
    short = _mk("s", base[:12], ws[:12])
    r = conservation([_mk("b%d" % i, base, ws) for i in range(7)] + [short])
    assert r["C"][-1] == 6 / 7 and r["C"][0] == 1.0, r["C"]
    # 5. draws are fixed by the family's name
    fam = [_mk("f%02d" % i, base, ws) for i in range(12)]
    a = [[v["id"] for v in d] for d in draws_for("F", fam)]
    b = [[v["id"] for v in d] for d in draws_for("F", fam)]
    assert a == b and len(a) == DRAWS and all(len(x) == K for x in a)
    # 6. scale degree and weight class readers
    assert tonic_pc("B-") == 10 and tonic_pc("F#") == 6 and tonic_pc("G") == 7
    assert weight_class(1.0, "0") == 2 and weight_class(0.5, "0") == 1 and weight_class(0.25, "1/2") == 0
    # 7. the MTC reader takes the onset's place in the beat from beat_fraction_str, not beatfraction
    d = {"id": "t", "freemeter": False, "features": {
        "midipitch": [60, 62, 64], "tonic": ["C"] * 3, "beatstrength": [1.0, 0.25, 0.5],
        "beatfraction": ["1/2", "1/2", "1"], "beat_fraction_str": ["0", "1/2", "0"],
        "phrase_ix": [0, 0, 0], "phrase_end": [False, False, True], "duration": [0.5, 0.5, 1.0]}}
    assert [nt["w"] for nt in version_from_mtc(d)["notes"]] == [2, 0, 1]
    print("selftest: 7 of 7 passed (made-up families only)")


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "selftest":
        selftest()
    elif len(sys.argv) >= 4 and sys.argv[1] == "run":
        run(sys.argv[2], sys.argv[3])
    else:
        print(__doc__)
