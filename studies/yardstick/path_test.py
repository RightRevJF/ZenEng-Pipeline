"""What a measure of the PATH must pass (ORDER_the_path.md, 17 Dec 13:13; PATH_YARDSTICK.md). Test songs, 17 Dec 2026.
Written before any path measure exists. Made-up songs only (clone_test.GEN with harmony added here); never our songs.

A song here is clone_test's song with harmony: each section carries "chords", parallel to its lines; a line's chords are
a list of (beats, root) covering the line, root a scale degree 0..6 from the song's home (key), or None for no chord.
A note's pitch may be None (a rest). A path measure module supplies:
    P(song) -> float          higher = a better path (only the direction matters for (b) and the clone test)
    optional MOVES             moves for the clone test (default: PATH_MOVES below)
    optional G(song) -> bool   the give-back stand-in (default: clone_test.default_G on sounding notes)

The tests (each with its mark, all written before any measure):
  T1 order, sections shuffled             must read differently
  T2 order, lines shuffled inside sections must read differently
  T3 the song backwards                   must read differently
  T4 harmony re-chosen under the same tune must read differently
  T5 harmony replaced by the home chord    must read differently
  T6 rhythm re-dealt inside each line      must read differently (melody, harmony and rhythm together)
     "Reads differently": over the 100 test songs, with s = the spread (SD) of P across them, at least 0.9 of the songs the
     change applies to move by more than 0.01 s, and the median |dP| is at least 0.10 s (the change matters at least a
     tenth as much as going to another song; a first draft asked a quarter, which presumes most orders are much worse paths,
     and was relaxed before any measure existed, on the demonstration measure below).
  T7 transposition (every part), exact     |dP| <= 1e-9 (1 + |P|) on every song
  T8 a bar of silence at the start and at the end, exact, as T7
  T9 not a count of returns: (i) twins with the same form and the same rhythm but new pitches and harmony move P by at
     least half as much as two unrelated songs do (medians); (ii) the five return counts explain at most half of P's
     variance over 200 songs (linear R^2 <= 0.5).
  T10 gross damage (pitches, lengths and chords all scrambled) lowers P on every song; each alone printed.
  T11 the clone test, with harmony and order added to the shape (parts: the six of clone_test, chord motion, home-chord
     share, chords a beat, section order), the path moves, and the room and flat-measure void rules.
The yardstick's (c) and (d) on records wait for judging research's benches with chords.
"""
import sys, json, math, random, copy, importlib.util, zlib
import numpy as np
import clone_test as CT

SCALE = CT.SCALE

# ------------------------------------------------------------------------------------------------ songs with harmony
def degree_of(m, key):
    pc = (m - 60 - key) % 12
    best = max(i for i, v in enumerate(SCALE) if v <= pc)
    return best

def _roots_for(deg): return [(deg - k) % 7 for k in (0, 2, 4)]     # triads on these roots contain the degree

def _chords_for_line(line, key, beats, rng, prev):
    out, t, i = [], 0.0, 0; total = sum(d for d, _ in line); start = 0.0
    while start < total - 1e-9:
        span = min(beats, total - start)
        acc, first = 0.0, None
        for d, m in line:                      # the note sounding at the chunk's start
            if acc + d > start + 1e-9: first = m; break
            acc += d
        if first is None: out.append((span, None)); start += span; continue
        cands = _roots_for(degree_of(first, key))
        if prev is not None and rng.random() < 0.5:   # lean to a fifth below or a step, half the time
            pref = [r for r in cands if (prev - r) % 7 in (3, 1, 6)]
            r = rng.choice(pref) if pref else rng.choice(cands)
        else: r = rng.choice(cands)
        out.append((span, r)); prev = r; start += span
    return out, prev

def add_harmony(song, rng):
    s = copy.deepcopy(song); memo = {}; prev = 0
    for sec in s["sections"]:
        sec["chords"] = []
        for ln in sec["lines"]:
            key_ = tuple(ln)
            if key_ not in memo: memo[key_], prev = _chords_for_line(ln, s["key"], s["beats"], rng, prev)
            sec["chords"].append(copy.deepcopy(memo[key_]))
    last = s["sections"][-1]["chords"][-1]          # a song's last chord is home, as most songs end
    last[-1] = (last[-1][0], 0)
    return s

_GEN0 = CT.GEN
def bar_align(song):
    """each line made a whole number of bars by lengthening its last note (amendment 17 Dec 17:3x): real phrases sit in
    whole bars, and a path measure that reads downbeats and cadences cannot be read on lines that drift across the bar"""
    s = copy.deepcopy(song); b = s["beats"]
    for sec in s["sections"]:
        for j, ln in enumerate(sec["lines"]):
            tot = sum(d for d, _ in ln); pad = (-tot) % b
            if pad > 1e-9: d, m = ln[-1]; sec["lines"][j] = ln[:-1] + [(d + pad, m)]
    return s
def GEN_H(seed): return add_harmony(bar_align(_GEN0(seed)), random.Random(seed + 77_000_000))

def events(song):
    """(onset, dur, midi or None, chord root or None) for each note, in time order; rests carried."""
    out, t = [], 0.0
    for sec in song["sections"]:
        for ln, chs in zip(sec["lines"], sec.get("chords", [[]] * len(sec["lines"]))):
            bounds, a = [], 0.0
            for d, r in chs: bounds.append((a, a + d, r)); a += d
            u = 0.0
            for d, m in ln:
                r = next((rr for (a0, a1, rr) in bounds if a0 - 1e-9 <= u < a1 - 1e-9), None)
                out.append((t + u, d, m, r)); u += d
            t += u
    return out

def sounding(song): return [e for e in events(song) if e[2] is not None]

# ------------------------------------------------------------------------------------------------ the changes
def _same(a, b): return json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)

def shuffle_sections(song, rng):
    s = copy.deepcopy(song); idx = list(range(len(s["sections"])))
    for _ in range(20):
        rng.shuffle(idx); t = {**s, "sections": [copy.deepcopy(s["sections"][i]) for i in idx]}
        if not _same(t, song): return t
    return None

def shuffle_lines(song, rng):
    for _ in range(20):
        s = copy.deepcopy(song)
        for sec in s["sections"]:
            idx = list(range(len(sec["lines"]))); rng.shuffle(idx)
            sec["lines"] = [sec["lines"][i] for i in idx]; sec["chords"] = [sec["chords"][i] for i in idx]
        if not _same(s, song): return s
    return None

def backwards(song, rng=None):
    s = copy.deepcopy(song); s["sections"] = s["sections"][::-1]
    for sec in s["sections"]:
        sec["lines"] = [ln[::-1] for ln in sec["lines"][::-1]]; sec["chords"] = [c[::-1] for c in sec["chords"][::-1]]
    return None if _same(s, song) else s

def harmony_rechosen(song, rng):
    s = copy.deepcopy(song); memo = {}
    for sec in s["sections"]:
        for j, ln in enumerate(sec["lines"]):
            k = tuple(ln)
            if k not in memo:
                new, a = [], 0.0
                for d, r in sec["chords"][j]:
                    acc, first = 0.0, None
                    for dd, m in ln:
                        if acc + dd > a + 1e-9: first = m; break
                        acc += dd
                    if first is None or r is None: new.append((d, r))
                    else:
                        c = [x for x in _roots_for(degree_of(first, s["key"])) if x != r]
                        new.append((d, rng.choice(c) if c else r))
                    a += d
                memo[k] = new
            sec["chords"][j] = copy.deepcopy(memo[k])
    return None if _same(s, song) else s

def harmony_home(song, rng=None):
    s = copy.deepcopy(song)
    for sec in s["sections"]: sec["chords"] = [[(d, (0 if r is not None else None)) for d, r in c] for c in sec["chords"]]
    return None if _same(s, song) else s

def rhythm_redealt(song, rng):
    s = copy.deepcopy(song); memo = {}
    for sec in s["sections"]:
        for j, ln in enumerate(sec["lines"]):
            k = tuple(ln)
            if k not in memo:
                ds = [d for d, _ in ln]
                for _ in range(10):
                    rng.shuffle(ds)
                    if ds != [d for d, _ in ln]: break
                memo[k] = [(d, m) for d, (_, m) in zip(ds, ln)]
            sec["lines"][j] = list(memo[k])
    return None if _same(s, song) else s

def transpose(song, k):
    s = copy.deepcopy(song); s["key"] = (s["key"] + k) % 12
    for sec in s["sections"]: sec["lines"] = [[(d, (m + k if m is not None else None)) for d, m in ln] for ln in sec["lines"]]
    for sec in s["sections"]:
        if "key" in sec: sec["key"] = (sec["key"] + k) % 12          # a section's own key moves with it (18 Dec 20:1x; the maintainer's note)
    return s

def silence_bars(song):
    s = copy.deepcopy(song); b = s["beats"]
    rest = {"kind": "_rest", "lines": [[(b, None)]], "chords": [[(b, None)]]}
    s["sections"] = [copy.deepcopy(rest)] + s["sections"] + [copy.deepcopy(rest)]
    return s

def damage(song, rng, which=("pitch", "length", "chord")):
    s = copy.deepcopy(song)
    ps = [m for sec in s["sections"] for ln in sec["lines"] for _, m in ln if m is not None]
    ds = [d for sec in s["sections"] for ln in sec["lines"] for d, _ in ln]
    rs = [r for sec in s["sections"] for c in sec["chords"] for _, r in c]
    if "pitch" in which: rng.shuffle(ps)
    if "length" in which: rng.shuffle(ds)
    if "chord" in which: rng.shuffle(rs)
    ip, idd, ir = iter(ps), iter(ds), iter(rs)
    for sec in s["sections"]:
        sec["lines"] = [[(next(idd), (next(ip) if m is not None else None)) for _, m in ln] for ln in sec["lines"]]
        sec["chords"] = [[(d, next(ir)) for d, _ in c] for c in sec["chords"]]
    # chords re-timed to the new line lengths: each line keeps its chord roots, spread over bars of the new total
    for sec in s["sections"]:
        for j, ln in enumerate(sec["lines"]):
            tot = sum(d for d, _ in ln); roots = [r for _, r in sec["chords"][j]]; out, a, i = [], 0.0, 0
            while a < tot - 1e-9:
                span = min(s["beats"], tot - a); out.append((span, roots[min(i, len(roots) - 1)])); a += span; i += 1
            sec["chords"][j] = out
    return s

def twin(song, rng):
    """the same form and rhythm, new pitches and harmony: each distinct line's pitches redrawn as a fresh walk"""
    s = copy.deepcopy(song); memo = {}
    for sec in s["sections"]:
        for j, ln in enumerate(sec["lines"]):
            k = tuple(ln)
            if k not in memo:
                degs = CT._walk(rng, len(ln), rng.randint(0, 6), -3, 10)
                memo[k] = [(d, CT._deg2midi(g, s["key"])) for (d, _), g in zip(ln, degs)]
            sec["lines"][j] = list(memo[k])
    for sec in s["sections"]: sec.pop("chords", None)
    return add_harmony(s, rng)

def home_arrivals(song):
    """onsets of the home chord (root 0): a count of returns home, as distinct from returns of material (T9 iii, 17:1x)"""
    return sum(1 for sec in song["sections"] for c in sec["chords"] for i, (d, r) in enumerate(c) if r == 0)

def return_counts(song):
    lines = [tuple(ln) for sec in song["sections"] for ln in sec["lines"]]
    secs = [tuple(map(tuple, sec["lines"])) for sec in song["sections"]]
    return [len(lines) / max(len(set(lines)), 1), len(set(lines)), 1 - len(set(lines)) / max(len(lines), 1),
            len(secs) / max(len(set(secs)), 1), len(lines)]

# ------------------------------------------------------------------------------------------------ shape with harmony and order (T11)
ORDER_BIGRAMS = [a + b for a in "VCB" for b in "VCB"]
_SHAPE0, _DIST0, _PV0, _PN0 = CT.SHAPE, CT.DIST, CT.PART_VALUES, CT.PART_NAMES
def SHAPE_H(song):
    sh = _SHAPE0(song)
    rs = [r for sec in song["sections"] for c in sec["chords"] for _, r in c if r is not None]
    mot = np.zeros(7)
    for a, b in zip(rs, rs[1:]): mot[(b - a) % 7] += 1
    beats = sum(d for sec in song["sections"] for c in sec["chords"] for d, _ in c)
    kinds = "".join(sec["kind"] for sec in song["sections"])
    big = np.zeros(len(ORDER_BIGRAMS))
    for a, b in zip(kinds, kinds[1:]):
        if a + b in ORDER_BIGRAMS: big[ORDER_BIGRAMS.index(a + b)] += 1
    sh.update({"mot": mot, "home": (sum(r == 0 for r in rs) / max(len(rs), 1)), "cpb": len(rs) / max(beats, 1e-9), "big": big})
    return sh

def DIST_H(a, b):
    m0, parts = _DIST0(a, b)
    parts = parts + [CT._js(a["mot"], b["mot"]), CT._sd(a["home"], b["home"]), CT._sd(a["cpb"], b["cpb"]), CT._js(a["big"], b["big"])]
    return float(np.mean(parts)), parts

PART_NAMES_H = _PN0 + ["chord motion", "home-chord share", "chords a beat", "section order"]
def PART_VALUES_H(sh):
    mot = sh["mot"] / max(sh["mot"].sum(), 1); big = sh["big"] / max(sh["big"].sum(), 1)
    same = big[ORDER_BIGRAMS.index("VV")] + big[ORDER_BIGRAMS.index("CC")] + big[ORDER_BIGRAMS.index("BB")]
    return _PV0(sh) + [float(np.dot(mot, [0, 1, 2, 3, 3, 2, 1])), float(sh["home"]), float(sh["cpb"]), float(same)]

def mv_repeat_h(song, rng):
    s = copy.deepcopy(song); sec = rng.choice(s["sections"])
    if len(sec["lines"]) < 2: return None
    a, b = rng.sample(range(len(sec["lines"])), 2)
    sec["lines"][b] = copy.deepcopy(sec["lines"][a]); sec["chords"][b] = copy.deepcopy(sec["chords"][a]); return s

def mv_chord(song, rng):
    s = copy.deepcopy(song); sec = rng.choice(s["sections"]); j = rng.randrange(len(sec["chords"])); c = sec["chords"][j]
    i = rng.randrange(len(c)); d, r = c[i]
    if r is None: return None
    c[i] = (d, (r + rng.choice([1, 2, 3, 4, 5, 6])) % 7); return s

PATH_MOVES = [CT.mv_pitch, CT.mv_durs, mv_repeat_h, CT.mv_order, mv_chord]

def G_path(song):
    s = copy.deepcopy(song)
    for sec in s["sections"]: sec["lines"] = [[x for x in ln if x[1] is not None] for ln in sec["lines"]]
    s["sections"] = [sec for sec in s["sections"] if any(sec["lines"])]
    return CT.default_G(s)

def clone_run(P, G=G_path, moves=PATH_MOVES, steps=500, cands=50, n_seeds=CT.N_SEEDS, verbose=False):
    saved = (CT.GEN, CT.SHAPE, CT.DIST, CT.PART_VALUES, CT.PART_NAMES)
    CT.GEN, CT.SHAPE, CT.DIST, CT.PART_VALUES, CT.PART_NAMES = GEN_H, SHAPE_H, DIST_H, PART_VALUES_H, PART_NAMES_H
    try: return CT.run(P, G, moves, steps, cands, n_seeds=n_seeds, verbose=verbose)
    finally: CT.GEN, CT.SHAPE, CT.DIST, CT.PART_VALUES, CT.PART_NAMES = saved

# ------------------------------------------------------------------------------------------------ the reading
CHANGES = [("T1 sections shuffled", shuffle_sections), ("T2 lines shuffled inside sections", shuffle_lines),
           ("T3 backwards", backwards), ("T4 harmony re-chosen", harmony_rechosen), ("T5 harmony all home", harmony_home),
           ("T6 rhythm re-dealt", rhythm_redealt)]

def songs(n, base=70_000_000, G=G_path):
    out, s = [], 0
    while len(out) < n:
        x = GEN_H(base + s); s += 1
        if G(x): out.append(x)
    return out

def read(P, G=G_path, moves=PATH_MOVES, n=100, n_reg=200, clone=True, clone_steps=500, clone_cands=50, verbose=True, clone_seeds=CT.N_SEEDS):
    X = songs(n, G=G); v = np.array([P(x) for x in X]); sd = float(v.std()) or 1e-12
    res, marks = {"P_sd_over_songs": sd}, {}
    for name, f in CHANGES:
        rng = random.Random(zlib.crc32(name.encode())); d = []   # stable seed (str hash is salted)
        for x, px in zip(X, v):
            y = f(x, rng)
            if y is not None: d.append(abs(P(y) - px))
        d = np.array(d); ok = len(d) > 0 and np.median(d) >= 0.10 * sd and np.mean(d > 0.01 * sd) >= 0.9
        res[name] = {"applies_to": int(len(d)), "median_dP_over_sd": float(np.median(d) / sd) if len(d) else None,
                     "share_moved": float(np.mean(d > 0.01 * sd)) if len(d) else None}
        marks[name + " reads differently"] = bool(ok)
    for name, f in [("T7 transposition exact", lambda x: transpose(x, 5)), ("T8 bars of silence exact", silence_bars)]:
        d = [abs(P(f(x)) - px) <= 1e-9 * (1 + abs(px)) for x, px in zip(X, v)]
        res[name] = {"exact_on": float(np.mean(d))}; marks[name] = all(d)
    rng = random.Random(9_090_909)
    tw = np.array([abs(P(twin(x, rng)) - px) for x, px in zip(X, v)])
    pr = np.array([abs(v[i] - v[(i + 1 + rng.randrange(n - 1)) % n]) for i in range(n)])
    Xr = songs(n_reg, base=71_000_000, G=G); vr = np.array([P(x) for x in Xr]); F = np.array([return_counts(x) for x in Xr])
    A = np.c_[np.ones(len(F)), F]; coef, *_ = np.linalg.lstsq(A, vr, rcond=None)
    r2 = 1 - float(np.sum((vr - A @ coef) ** 2)) / max(float(np.sum((vr - vr.mean()) ** 2)), 1e-12)
    F2 = np.c_[F, [home_arrivals(x) for x in Xr]]; A2 = np.c_[np.ones(len(F2)), F2]; c2, *_ = np.linalg.lstsq(A2, vr, rcond=None)
    r2h = 1 - float(np.sum((vr - A2 @ c2) ** 2)) / max(float(np.sum((vr - vr.mean()) ** 2)), 1e-12)
    res["T9 not a count of returns"] = {"twin_median_over_pair_median": float(np.median(tw) / max(np.median(pr), 1e-12)), "R2_on_return_counts": r2,
                                        "R2_on_return_counts_and_home_arrivals": r2h}
    marks["T9 not a count of returns"] = bool(np.median(tw) >= 0.5 * np.median(pr) and r2 <= 0.5 and r2h <= 0.5)
    rng = random.Random(5_151_515); low = {k: [] for k in ("all", "pitch", "length", "chord")}
    for x, px in zip(X, v):
        low["all"].append(P(damage(x, rng)) < px)
        for k in ("pitch", "length", "chord"): low[k].append(P(damage(x, rng, (k,))) < px)
    res["T10 gross damage lowers"] = {k: float(np.mean(w)) for k, w in low.items()}
    marks["T10 gross damage lowers on every song"] = all(low["all"])
    if clone:
        c = clone_run(P, G, moves, clone_steps, clone_cands, n_seeds=clone_seeds)
        res["T11 clone test"] = {k: c[k] for k in c if k not in ("ends",)}
        if c.get("VOID"): res["T11 clone test"]["reading"] = "VOID (room or flat rule): no mark read"
        else: marks["T11 clone test"] = bool(c.get("PASS"))
    out = {"results": res, "marks": marks, "PASS": all(marks.values()), "T11_void": bool(clone and c.get("VOID"))}
    if verbose: print(json.dumps(out, indent=1, default=float))
    return out

# ------------------------------------------------------------------------------------------------ stand-ins for the self-test (none is offered)
def _home_dist(m, key): return min((m - 60 - key) % 12, 12 - (m - 60 - key) % 12)
def P_blind(song):        # order-blind, harmony-blind: mean distance of the tune from home
    e = sounding(song); return -float(np.mean([_home_dist(m, song["key"]) for _, _, m, _ in e]))
def P_absolute(song):     # reads absolute pitch: must fail transposition
    e = sounding(song); return float(np.mean([m for _, _, m, _ in e]))
def P_returns(song): return return_counts(song)[0]
def P_tune_path(song):    # order-sensitive, harmony-blind
    e = sounding(song); T = sum(d for _, d, _, _ in e); t = 0.0; tot = 0.0
    for _, d, m, _ in e: tot += d * math.sin(math.pi * (t + d / 2) / T) * _home_dist(m, song["key"]); t += d
    return tot / T
FIFTHS = {0: 0, 4: 1, 3: 1, 1: 2, 5: 3, 2: 4, 6: 5}
def P_demo(song):         # order-, harmony- and rhythm-sensitive, home-relative, on sounding time only; a demonstration that
    e = sounding(song)    # the sensitivity and exactness tests can be met, not a proposal
    T = sum(d for _, d, _, _ in e); t = 0.0; tot = 0.0; b = song["beats"]
    for on, d, m, r in e:
        ten = (FIFTHS.get(r, 0) if r is not None else 0) + (0 if r is None or (degree_of(m, song["key"]) - r) % 7 in (0, 2, 4) else 2)
        ten += 3 * (abs(on % b) > 1e-9) * (d >= 1)              # a long note off the bar's first beat (a push)
        tot += d * ten * (2 * (t + d / 2) / T - 1); t += d       # tension late counts for, early against
    ends, ns = 0.0, 0                                             # each section's close: its last note and chord at home
    for sec in song["sections"]:
        ln = [x for x in sec["lines"][-1] if x[1] is not None]
        if ln: ends += (degree_of(ln[-1][1], song["key"]) == 0) + (sec["chords"][-1][-1][1] == 0); ns += 1
    return tot / T + ends / max(ns, 1)

def selftest():
    q = dict(n=40, n_reg=60, clone=False, verbose=False); ok = []
    a = read(P_blind, **q)["marks"];    ok.append(not a["T1 sections shuffled reads differently"] and not a["T4 harmony re-chosen reads differently"])
    print("order- and harmony-blind: fails T1 and T4", ok[-1])
    b = read(P_absolute, **q)["marks"]; ok.append(not b["T7 transposition exact"]); print("absolute pitch: fails T7", ok[-1])
    c = read(P_returns, **q)["marks"];  ok.append(not c["T9 not a count of returns"] and not c["T1 sections shuffled reads differently"]); print("returns: fails T9 and T1", ok[-1])
    d = read(P_tune_path, **q)["marks"]; ok.append(not d["T3 backwards reads differently"] and not d["T4 harmony re-chosen reads differently"])
    print("tune path weighted symmetrically in time: fails T3 (a time-symmetric weight cannot tell a path from its reverse) and T4", ok[-1])
    e = read(P_demo, **q)
    keys = [k for k in e["marks"] if k.split()[0] in ("T1", "T2", "T3", "T4", "T5", "T6", "T7", "T8")]
    ok.append(all(e["marks"][k] for k in keys)); print("demo: passes T1 to T8", ok[-1], {k: e["marks"][k] for k in keys})
    print("selftest", f"{sum(ok)} of {len(ok)}"); return all(ok)

if __name__ == "__main__":
    if sys.argv[1:2] == ["--selftest"]: selftest()
    elif sys.argv[1:2] == ["--measure"]:
        spec = importlib.util.spec_from_file_location("pm", sys.argv[2]); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        read(m.P, getattr(m, "G", G_path), getattr(m, "MOVES", PATH_MOVES), clone_steps=getattr(m, "STEPS", 500),
             clone_cands=getattr(m, "CANDIDATES", 50), clone_seeds=getattr(m, "N_SEEDS", CT.N_SEEDS))
