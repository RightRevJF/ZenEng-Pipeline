"""J6 (PREDICTION.md): the events as moments on CoCoPops' real-time ratings, within song, scored by the rule file.
The guard runs first and refuses, before any rating value is read, unless PREDICTION.md and this file are committed, unmodified and pushed on
judging-research. --dry replaces every rating and rms value with seeded noise (no outcome read) to test the code.
Usage: python3 run.py [--dry]   (expects the CoCoPops clone at /home/claude/corp/CoCoPops, outside the repository; CC BY-NC 4.0)."""
import os, sys, re, glob, json, math, random, collections
import numpy as np
from scipy import stats
HERE = os.path.dirname(os.path.abspath(__file__)); FW = os.path.dirname(HERE); JR = os.path.dirname(FW)
sys.path[:0] = [os.path.join(JR, "run12", "experiments")]
import common12 as C12
DRY = "--dry" in sys.argv
if not DRY:
    for p in (os.path.join(HERE, "PREDICTION.md"), os.path.join(HERE, "run.py")):
        if not C12._pushed_clean(p): raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed: no rating read")
import cmudict
CMU = cmudict.dict()
DATA = "/home/claude/corp/CoCoPops/Billboard/Data"
K = 16; ALPHA = 0.05 / K; DEFF = 3.0; EFFECT = 0.25; EFFECT_AXES = 0.10; T0 = 15.0
NPC = {"c": 0, "d": 2, "e": 4, "f": 5, "g": 7, "a": 9, "b": 11}
FUNC = set("""a an the and but or nor so if then than of to in on at by for with from up down out off over into onto upon as like is am are was were be been being
i i'm i'll i've i'd you you're you'll you've you'd he he's she she's it it's we we're they they're me him her us them my your his its our their mine yours
this that these those there here what who whom whose which when where why how do does did don't doesn't didn't have has had will would can can't could
shall should may might must won't wouldn't couldn't shouldn't ain't isn't aren't wasn't weren't not no yes just all some any each every one ones
oh ooh ah aah yeah ya yeh la na da whoa woah hey uh mm hmm ha o wo wah doo dum ba ay""".split())
EVENTS = ["SILENCE_BEFORE_WORD", "SILENCE_AFTER_WORD", "LIFT_START", "TURN_PREPARED", "AXES_COUNT", "LOUD_STEP", "PEAK_TITLE_PREPARED",
          "RETURN_AFTER_CONTRAST", "P1_BREATH", "P2_CLIMB", "P3_HELD_DOWN", "P4_OPEN_CHORD", "P5_PLANT", "P6_EMPTYING", "LAST_LINE_RESOLVES", "CALL_FALLS"]
assert len(EVENTS) == K


def recip(tok):
    t = tok.lstrip("[({&")
    if "q" in t: return 0.0
    m = re.match(r"(\d+)(%(\d+))?(\.*)", t)
    if not m: return None
    n = int(m.group(1)); base = 8.0 if n == 0 else 4.0 / n
    if m.group(3): base = 4.0 * int(m.group(3)) / n if n else base
    tot, add = base, base
    for _ in range(len(m.group(4))): add /= 2; tot += add
    return tot


def kpitch(tok):
    m = re.search(r"([a-gA-G]+)([#-]*)", tok)
    if not m: return None
    L = m.group(1); a = m.group(2)
    octv = 3 + len(L) if L[0].islower() else 4 - len(L)
    return 12 * (octv + 1) + NPC[L[0].lower()] + a.count("#") - a.count("-")


def roman(tok):
    t = re.sub(r"^\d+\.*", "", tok).replace("[", "").replace("]", "").replace("_", "")
    m = re.match(r"^([#-]*)(VII|VI|IV|V|III|II|I|vii|vi|iv|v|iii|ii|i)(.*)$", t)
    if not m: return None
    return dict(acc=m.group(1), deg={"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7}[m.group(2).upper()], minor=m.group(2).islower(), sym=t)


def parse(path, rng):
    lines = open(path, errors="ignore").read().splitlines()
    title = next((re.sub(r"^!!!OTL:\s*", "", l) for l in lines if l.startswith("!!!OTL")), "")
    types = None; clock = 0.0; nxt = {}; bars = []; notes = []; chords = []; rows = []
    meter = (4, 4); tonic = None; inst = -1; labels = []; pending_label = None
    for l in lines:
        if not l or l.startswith("!"): continue
        c = l.split("\t")
        if l.startswith("**"):
            types = c; H = types.index("**harm"); KN = types.index("**kern"); DS = [i for i, t in enumerate(types) if t in ("**kern", "**harm")]
            SI = KN + 1 if KN + 1 < len(types) and types[KN + 1] == "**silbe" else None
            RH = types.index("**rhyme") if "**rhyme" in types else None; TS = types.index("**timestamp")
            VA, AR, RM = types.index("**valence"), types.index("**arousal"), types.index("**rms"); continue
        if types is None or len(c) != len(types): continue
        if l.startswith("*"):
            for x in c:
                m = re.match(r"^\*M(\d+)/(\d+)$", x)
                if m: meter = (int(m.group(1)), int(m.group(2)))
            m = re.match(r"^\*([A-Ga-g][#-]*):$", c[H])
            if m: k = m.group(1); tonic = (NPC[k[0].lower()] + k.count("#") - k.count("-")) % 12
            m = re.match(r"^\*>+Label>+(.+)$", c[0])
            if m: pending_label = m.group(1).lower()
            continue
        if l.startswith("="):
            bars.append(dict(start=clock, meter=meter, rows=[], ts=None, inst=None)); continue
        if not bars: bars.append(dict(start=clock, meter=meter, rows=[], ts=None, inst=None))
        if pending_label is not None:
            inst += 1; labels.append(pending_label); pending_label = None
        b = len(bars) - 1
        if bars[b]["inst"] is None: bars[b]["inst"] = inst
        for i in DS:
            if c[i] not in (".", "") and not c[i].startswith("!"):
                d = recip(c[i].split()[0])
                if d is not None and d > 0: nxt[i] = clock + d
        if c[TS] not in (".", "") and bars[b]["ts"] is None:
            try: bars[b]["ts"] = float(c[TS])                       # the first stamp in the bar (rule: a bar's first time stamp)
            except ValueError: pass
        h = c[H]
        if h not in (".", "") and "r" not in re.sub(r"^\d+\.*", "", h)[:1]:
            r = roman(h)
            if r: chords.append(dict(t=clock, bar=b, **r))
        k = c[KN]
        if k not in (".", ""):
            tok = k.split()[0]; d = recip(tok)
            if d and d > 0 and "r" not in tok:
                p = kpitch(tok); syl = c[SI] if SI is not None else "."
                rh = RH is not None and c[RH] not in (".", "")
                if ("]" in tok or "_" in tok) and notes and notes[-1]["midi"] == p and abs(notes[-1]["on"] + notes[-1]["dur"] - clock) < 1e-6:
                    notes[-1]["dur"] += d
                elif p is not None:
                    notes.append(dict(on=clock, dur=d, midi=p, bar=b, inst=inst, syl=syl if syl not in (".", "") else None, rhyme=rh, tonic=tonic))
        def vals(i):
            try: v = [float(x) for x in c[i].split()]
            except ValueError: return None
            return v if len(v) == 4 else None
        a, v = vals(AR), vals(VA)
        try: rm = float(c[RM])
        except ValueError: rm = None
        if DRY:
            a = None if a is None else [rng.uniform(0, 127) for _ in range(4)]; v = None if v is None else [rng.uniform(0, 127) for _ in range(4)]
            rm = None if rm is None else rng.uniform(-30, 80)
        bars[b]["rows"].append(dict(a=a, v=v, rms=rm))
        if nxt:
            fut = [t for t in nxt.values() if t > clock + 1e-9]
            if fut: clock = min(fut)
    # bar ends, times (interpolated), rms, ratings
    for i, b in enumerate(bars): b["end"] = bars[i + 1]["start"] if i + 1 < len(bars) else clock
    known = [(i, b["ts"]) for i, b in enumerate(bars) if b["ts"] is not None]
    for i, b in enumerate(bars):
        if b["ts"] is None and len(known) >= 2:
            lo = max([k for k in known if k[0] < i], default=None, key=lambda k: k[0]); hi = min([k for k in known if k[0] > i], default=None, key=lambda k: k[0])
            if lo and hi: b["ts"] = lo[1] + (hi[1] - lo[1]) * (i - lo[0]) / (hi[0] - lo[0])
            elif lo: b["ts"] = lo[1]
        rr = [r["rms"] for r in b["rows"] if r["rms"] is not None and r["rms"] > -100]
        b["rms"] = float(np.mean(rr)) if rr else None
        A = [r["a"] for r in b["rows"] if r["a"] is not None]; V = [r["v"] for r in b["rows"] if r["v"] is not None]
        b["A"] = np.mean(A, axis=0) if A else None; b["V"] = np.mean(V, axis=0) if V else None
        b["ok"] = b["A"] is not None and b["V"] is not None and b["ts"] is not None and b["ts"] >= T0
        b["beat"] = 1.5 if b["meter"][1] == 8 else 1.0
    return dict(name=os.path.basename(path).replace(".varms.hum", ""), title=title, bars=bars, notes=notes, chords=chords, labels=labels)


def words_and_stress(S):
    """syllables joined at hyphens into words; stress from CMUdict as the rule says (None = unknown)"""
    ns = [n for n in S["notes"] if n["syl"] and n["syl"] not in ("_",)]
    words = []; cur = None
    for n in ns:
        s = n["syl"]
        if s.startswith("-") and cur is not None: cur.append(n)
        else:
            cur = [n]; words.append(cur)
        if not s.rstrip(".,;:?!\"')").endswith("-"): cur = None
    for w in words:
        txt = re.sub(r"[^a-z']", "", "".join(x["syl"] for x in w).lower().replace("-", "")).strip("'")
        content = txt not in FUNC and txt != ""
        stresses = [None] * len(w)
        if len(w) == 1: stresses = [content]
        else:
            pr = CMU.get(txt) or CMU.get(txt.replace("'", ""))
            if pr:
                ds = [ch[-1] for ch in pr[0] if ch[-1].isdigit()]
                if len(ds) == len(w): stresses = [d == "1" for d in ds]
        for i, x in enumerate(w):
            x["word"] = txt; x["content"] = content; x["stress"] = stresses[i]; x["wpos"] = i; x["wlen"] = len(w)
            x["lineend"] = i == len(w) - 1 and (x["rhyme"] or bool(re.search(r"[.,;:?!]\W*$", x["syl"])))
    return words


def features(S):
    bars, notes = S["bars"], S["notes"]; nb = len(bars)
    for i, n in enumerate(notes):
        n["gap"] = n["on"] - (notes[i - 1]["on"] + notes[i - 1]["dur"]) if i else math.inf
        n["rest_before"] = i > 0 and n["gap"] >= bars[n["bar"]]["beat"] - 1e-9
        n["gap_after"] = notes[i + 1]["on"] - (n["on"] + n["dur"]) if i + 1 < len(notes) else math.inf
        n["rest_after"] = n["gap_after"] >= bars[n["bar"]]["beat"] - 1e-9
    for n in notes: n.setdefault("stress", None); n.setdefault("content", False); n.setdefault("lineend", False); n.setdefault("word", "")
    line = 0; S["lines"] = []
    for n in notes:
        if n["rest_before"] or not S["lines"]:
            if S["lines"]: line += 1
            S["lines"].append([])
        n["line"] = line; S["lines"][-1].append(n)
    bn = collections.defaultdict(list)
    for n in notes: bn[n["bar"]].append(n)
    S["bn"] = bn
    S["bmax"] = [max((n["midi"] for n in bn[b]), default=None) for b in range(nb)]
    S["bons"] = [len(bn[b]) for b in range(nb)]
    insts = collections.OrderedDict()
    for b in range(nb):
        iid = bars[b]["inst"]
        if iid is None or iid < 0: continue
        insts.setdefault(iid, []).append(b)
    S["insts"] = insts
    info = {}
    for iid, bs in insts.items():
        ns = [n for b in bs for n in bn[b]]
        ch = [c for c in S["chords"] if c["bar"] in set(bs)]
        rm = [bars[b]["rms"] for b in bs if bars[b]["rms"] is not None]
        info[iid] = dict(bars=bs, sung=bool(ns), med=float(np.median([n["midi"] for n in ns])) if ns else None, mx=max((n["midi"] for n in ns), default=None),
                         opb=len(ns) / len(bs), minor=(sum(c["minor"] for c in ch) / len(ch)) if ch else None,
                         first_sung=min((n["bar"] for n in ns), default=None), rms_first2=np.mean([bars[b]["rms"] for b in bs[:2] if bars[b]["rms"] is not None]) if any(bars[b]["rms"] is not None for b in bs[:2]) else None,
                         rms_last2=np.mean([bars[b]["rms"] for b in bs[-2:] if bars[b]["rms"] is not None]) if any(bars[b]["rms"] is not None for b in bs[-2:]) else None,
                         rms_mean=float(np.mean(rm)) if rm else None,
                         T=next((n["bar"] for n in ns if n["midi"] == max(x["midi"] for x in ns)), None) if ns else None)
    S["info"] = info
    rmsv = [b["rms"] for b in bars if b["rms"] is not None]; S["rms_sd"] = float(np.std(rmsv)) if len(rmsv) > 2 else None
    # covariates FH and SAL
    seen_ch, seen_pc, seen_pat = set(), set(), set(); mx = None; first_sung = min(bn) if bn else None
    FH = [0] * nb
    for b in range(nb):
        f = 0
        for c in S["chords"]:
            if c["bar"] == b and c["sym"] not in seen_ch: seen_ch.add(c["sym"]); f = max(f, 1)
        fh = int(f)
        pcs = {n["midi"] % 12 for n in bn[b]}
        if pcs - seen_pc: fh += 1
        seen_pc |= pcs
        if bn[b]:
            bm = max(n["midi"] for n in bn[b])
            if mx is not None and bm > mx and b != first_sung: fh += 1
            mx = bm if mx is None else max(mx, bm)
            pat = tuple(round((n["on"] - bars[b]["start"]) * 12) for n in bn[b])
            if pat not in seen_pat: fh += 1; seen_pat.add(pat)
        FH[b] = fh
    def med(bs):
        xs = [n["midi"] for b in bs if 0 <= b < nb for n in bn[b]]; return float(np.median(xs)) if xs else None
    dm = []; do = []
    for b in range(nb):
        a, z = med([b, b + 1]), med([b - 2, b - 1]); dm.append(abs(a - z) if a is not None and z is not None else 0.0)
        do.append(abs(sum(S["bons"][x] for x in (b, b + 1) if x < nb) - sum(S["bons"][x] for x in (b - 2, b - 1) if x >= 0)))
    ok = [b for b in range(nb) if bars[b]["ok"]]
    def zs(v):
        a = np.array([v[b] for b in ok], float); m, s = a.mean() if len(a) else 0, a.std() if len(a) else 1
        return [(x - m) / s if s > 0 else 0.0 for x in v]
    zm, zo = zs(dm), zs(do)
    S["FH"] = FH; S["SAL"] = [zm[b] + zo[b] for b in range(nb)]


def responses(S):
    bars = S["bars"]; ok = [i for i, b in enumerate(bars) if b["ok"]]
    out = {}
    for key, fld in (("A", "A"), ("V", "V")):
        for r in ("mean", 0, 1, 2, 3):
            y = np.array([np.mean(bars[i][fld]) if r == "mean" else bars[i][fld][r] for i in ok], float)
            s = y.std(); z = (y - y.mean()) / s if s > 0 else y * 0
            zb = dict(zip(ok, z))
            out[(key, r)] = {b: float(np.mean([zb[x] for x in (b, b + 1, b + 2) if x in zb])) for b in ok}
    return out


def events(S):
    bars, notes, info, bn = S["bars"], S["notes"], S["info"], S["bn"]; nb = len(bars); E = {e: [] for e in EVENTS}; X = dict(lines1=[], state=[], step=[])
    ok = lambda b: 0 <= b < nb and bars[b]["ok"]
    # 1 SILENCE_BEFORE_WORD
    ev, ct = set(), set()
    for n in notes:
        if n["stress"] and n["content"]:
            (ev if n["rest_before"] else ct).add(n["bar"])
    for b in ev:
        if ok(b): E["SILENCE_BEFORE_WORD"].append((b, 1))
    for b in ct - ev:
        if ok(b): E["SILENCE_BEFORE_WORD"].append((b, 0))
    # reading: line starts, stressed content vs not; silence state
    ls_e, ls_c = set(), set()
    for i, n in enumerate(notes):
        if n["rest_before"] and n["stress"] is not None:
            (ls_e if (n["stress"] and n["content"]) else ls_c).add(n["bar"])
            if n["stress"] and n["content"]:
                prev = notes[i - 1]; chs = [c for c in S["chords"] if c["t"] <= prev["on"] + prev["dur"] - 1e-9]
                closed = bool(chs) and chs[-1]["deg"] == 1 and not chs[-1]["acc"]
                if ok(n["bar"]): X["state"].append((n["bar"], 0 if closed else 1))
    X["lines1"] = [(b, 1) for b in ls_e if ok(b)] + [(b, 0) for b in ls_c - ls_e if ok(b)]
    # 2 SILENCE_AFTER_WORD
    ev, ct = set(), set()
    for n in notes:
        if not n["lineend"]: continue
        if n["rest_after"] and n["gap_after"] < math.inf and n["stress"] and n["dur"] >= bars[n["bar"]]["beat"] - 1e-9: ev.add(n["bar"] + 1)
        elif not n["rest_after"]: ct.add(n["bar"] + 1)
    E["SILENCE_AFTER_WORD"] = [(b, 1) for b in ev if ok(b)] + [(b, 0) for b in ct - ev if ok(b)]
    # sung instances in order
    sung = [i for i in info if info[i]["sung"]]
    lift, notlift, tp_e, tp_c, axes = [], [], [], [], []
    for a, z in zip(sung, sung[1:]):
        A, Z = info[a], info[z]; b = Z["first_sung"]
        if not ok(b): continue
        up = Z["med"] - A["med"] >= 2
        (lift if up else notlift).append(b)
        if up:
            em = S["bons"][b - 1] + S["bons"][b - 2] if b >= 2 else None
            if em is not None: (tp_e if em < 2 * A["opb"] else tp_c).append(b)
        cnt = int(abs(Z["med"] - A["med"]) >= 2)
        cnt += int(A["minor"] is not None and Z["minor"] is not None and abs(Z["minor"] - A["minor"]) >= 0.25)
        cnt += int(A["opb"] > 0 and abs(Z["opb"] / A["opb"] - 1) >= 0.30)
        cnt += int(S["rms_sd"] and A["rms_mean"] is not None and Z["rms_mean"] is not None and abs(Z["rms_mean"] - A["rms_mean"]) >= S["rms_sd"])
        axes.append((b, cnt))
    E["LIFT_START"] = [(b, 1) for b in lift] + [(b, 0) for b in notlift]
    E["TURN_PREPARED"] = [(b, 1) for b in tp_e] + [(b, 0) for b in tp_c]
    E["AXES_COUNT"] = axes
    # 6 LOUD_STEP
    ids = list(info)
    for a, z in zip(ids, ids[1:]):
        b = info[z]["bars"][0]
        if not ok(b) or not S["rms_sd"] or info[a]["rms_last2"] is None or info[z]["rms_first2"] is None: continue
        d = info[z]["rms_first2"] - info[a]["rms_last2"]; big = abs(d) >= S["rms_sd"]
        E["LOUD_STEP"].append((b, int(big)))
        X["step"].append((b, 1 if big and d > 0 else (-1 if big else 0)))
    # T bars and L bars
    T = sorted({info[i]["T"] for i in sung if info[i]["T"] is not None})
    tw = [w for w in re.findall(r"[a-z']+", S["title"].lower()) if w not in FUNC]
    tword = tw[-1] if tw else None
    L = {n["bar"] for n in notes if tword and n.get("word") == tword}
    bm = S["bmax"]
    def rise(b, lim=None):
        if b < 2 or None in (bm[b - 2], bm[b - 1], bm[b]): return False
        r = bm[b - 2] < bm[b - 1] < bm[b]
        if lim is not None: r = r and bm[b - 1] - bm[b - 2] <= lim and bm[b] - bm[b - 1] <= lim
        return r
    E["PEAK_TITLE_PREPARED"] = [(b, int(rise(b))) for b in T if b in L and ok(b)]
    # 8 RETURN_AFTER_CONTRAST
    lines = S["lines"]; first = next((ln for ln in lines if len(ln) >= 4), None)
    if first:
        cell = tuple(first[i + 1]["midi"] - first[i]["midi"] for i in range(3)); inst0 = first[0]["inst"]
        starts = [ln[0]["bar"] for ln in lines if len(ln) >= 4 and tuple(ln[i + 1]["midi"] - ln[i]["midi"] for i in range(3)) == cell]
        for ln in lines:
            if len(ln) < 4 or ln is first or ln[0]["inst"] == inst0: continue
            if tuple(ln[i + 1]["midi"] - ln[i]["midi"] for i in range(3)) != cell: continue
            b = ln[0]["bar"]
            if not ok(b): continue
            E["RETURN_AFTER_CONTRAST"].append((b, int(not any(b - 8 <= s < b for s in starts))))
    # P rules on T bars
    inst_of = {}
    for i in sung:
        for b in info[i]["bars"]: inst_of[b] = i
    def line_cell(b):
        n = next((x for x in bn[b] if x["midi"] == bm[b]), None)
        if n is None: return None
        ln = lines[n["line"]]
        return tuple(ln[i + 1]["midi"] - ln[i]["midi"] for i in range(3)) if len(ln) >= 4 else None
    for b in T:
        if not ok(b): continue
        iid = inst_of.get(b); prev = [i for i in sung if i < iid] if iid is not None else []
        rest_m1 = any(n["rest_before"] and (n["on"] - n["gap"] < bars[b - 1]["end"] and n["on"] > bars[b - 1]["start"]) for n in notes if b >= 1)
        E["P1_BREATH"].append((b, int(rest_m1)))
        E["P2_CLIMB"].append((b, int(rise(b, 4))))
        if prev and info[prev[-1]]["mx"] is not None:
            E["P3_HELD_DOWN"].append((b, int(info[prev[-1]]["mx"] <= info[iid]["mx"] - 3)))
        cm1 = [c for c in S["chords"] if c["bar"] == b - 1]; c0 = [c for c in S["chords"] if c["bar"] == b]
        if not cm1:
            cm1 = [c for c in S["chords"] if c["bar"] < b][-1:]
        if cm1 and (c0 or [c for c in S["chords"] if c["bar"] < b]):
            first_m = c0[0] if c0 else [c for c in S["chords"] if c["bar"] < b][-1]
            isV = lambda c: c["deg"] == 5 and not c["acc"]
            E["P4_OPEN_CHORD"].append((b, int(isV(cm1[-1]) and not isV(first_m))))
        lc = line_cell(b)
        if lc is not None:
            earlier = any(len(ln) >= 4 and ln[0]["inst"] != iid and ln[0]["on"] < bars[info[iid]["bars"][0]]["start"] and tuple(ln[i + 1]["midi"] - ln[i]["midi"] for i in range(3)) == lc for ln in lines)
            E["P5_PLANT"].append((b, int(earlier)))
        if b >= 2 and iid is not None:
            E["P6_EMPTYING"].append((b, int(S["bons"][b - 1] + S["bons"][b - 2] < 2 * info[iid]["opb"])))
    # 15 LAST_LINE_RESOLVES (one bar a song)
    if notes:
        n = notes[-1]; b = n["bar"]; chs = [c for c in S["chords"] if c["t"] <= n["on"] + 1e-9]
        res = n["tonic"] is not None and n["midi"] % 12 == n["tonic"] and bool(chs) and chs[-1]["deg"] == 1 and not chs[-1]["acc"]
        lo, hi = bars[max(0, b - 2)]["start"], bars[b]["start"]                  # a rest overlapping bars b-2 and b-1
        restb = any(x["rest_before"] and x["on"] - x["gap"] < hi and x["on"] > lo for x in notes)
        if ok(b): E["LAST_LINE_RESOLVES"].append((b, int(res and restb)))
    # 16 CALL_FALLS
    words2 = []; cur = []
    for n in notes:
        if n.get("wlen") == 2 and n.get("wpos") == 0: cur = [n]
        elif n.get("wlen") == 2 and n.get("wpos") == 1 and cur: words2.append((cur[0], n)); cur = []
    ev, ct = set(), set()
    for a, z in words2:
        if a["stress"] is True and z["stress"] is False:
            if a["midi"] - z["midi"] >= 3: ev.add(a["bar"])
            elif a["midi"] == z["midi"]: ct.add(a["bar"])
    E["CALL_FALLS"] = [(b, 1) for b in ev if ok(b)] + [(b, 0) for b in ct - ev if ok(b)]
    return E, X


def fit(rows, covs, binary=True):
    """rows: (song, y, x, fh, sal). Demean within song; OLS; CR1 cluster SE by song; returns beta, se, t, df, G, n_e, n_c, songs_both"""
    by = collections.defaultdict(list)
    for r in rows: by[r[0]].append(r)
    Y, Xm, G = [], [], []
    for s, rs in by.items():
        a = np.array([[r[1], r[2]] + [r[3 + i] for i in covs] for r in rs], float); a = a - a.mean(axis=0)
        for row in a: Y.append(row[0]); Xm.append(row[1:]); G.append(s)
    Y = np.array(Y); Xm = np.array(Xm); G = np.array(G)
    if len(Y) < 5 or np.allclose(Xm[:, 0], 0): return None
    XtX = Xm.T @ Xm
    try: inv = np.linalg.inv(XtX)
    except np.linalg.LinAlgError: return None
    beta = inv @ Xm.T @ Y; u = Y - Xm @ beta
    meat = np.zeros_like(XtX); gs = sorted(set(G))
    for g in gs:
        m = G == g; sg = Xm[m].T @ u[m]; meat += np.outer(sg, sg)
    n, k = Xm.shape; nG = len(gs)
    V = inv @ meat @ inv * (nG / (nG - 1)) * ((n - 1) / (n - k)) if nG > 1 and n > k else inv * np.nan
    se = float(math.sqrt(V[0, 0])) if V[0, 0] > 0 else float("nan")
    return dict(beta=float(beta[0]), se=se, t=float(beta[0] / se) if se > 0 else float("nan"), df=nG - 1, G=nG, n=int(n))


def pre_power(rows, kind):
    by = collections.defaultdict(list)
    for r in rows: by[r[0]].append(r[2])
    z = stats.norm.ppf(1 - ALPHA)
    if kind == "binary":
        both = {s: v for s, v in by.items() if 0 < sum(v) < len(v)}
        ne = sum(sum(v) for v in both.values()); nc = sum(len(v) - sum(v) for v in both.values())
        if not ne or not nc: return 0.0, dict(songs_both=len(both), n_event=ne, n_control=nc)
        se = math.sqrt(DEFF * (1 / ne + 1 / nc)); return float(stats.norm.cdf(EFFECT / se - z)), dict(songs_both=len(both), n_event=ne, n_control=nc)
    if kind == "slope":
        xs = np.concatenate([np.array(v, float) - np.mean(v) for v in by.values()]); n = len(xs); vx = float(xs.var()) if n else 0
        if not n or vx <= 0: return 0.0, dict(n=n)
        se = math.sqrt(DEFF / (n * vx)); return float(stats.norm.cdf(EFFECT_AXES / se - z)), dict(n=n, var_x=round(vx, 3), songs=len(by))
    n1 = sum(1 for v in by.values() if v[0] == 1); n0 = sum(1 for v in by.values() if v[0] == 0)
    if not n1 or not n0: return 0.0, dict(n1=n1, n0=n0)
    se = math.sqrt(1 / n1 + 1 / n0); return float(stats.norm.cdf(EFFECT / se - z)), dict(n1=n1, n0=n0)


def main():
    rng = random.Random(20261210)
    files = sorted(glob.glob(os.path.join(DATA, "*.varms.hum")))
    songs = []; skipped = {}
    for f in files:
        try:
            S = parse(f, rng); words_and_stress(S); features(S); S["R"] = responses(S); S["E"], S["X"] = events(S); songs.append(S)
        except Exception as e:
            skipped[os.path.basename(f)] = str(e)[:120]
    res = dict(rule="PREDICTION.md", dry=DRY, K=K, alpha=ALPHA, songs=len(songs), skipped=skipped,
               stress_known=round(float(np.mean([n["stress"] is not None for S in songs for n in S["notes"] if n["syl"]])), 3), events={}, readings={})
    COV = {e: [0, 1] for e in EVENTS}; COV["AXES_COUNT"] = [0]
    for e in EVENTS:
        kind = "slope" if e == "AXES_COUNT" else ("songs" if e == "LAST_LINE_RESOLVES" else "binary")
        resp = "V" if e == "LAST_LINE_RESOLVES" else "A"
        base = [(S["name"], b, x) for S in songs for b, x in S["E"][e]]
        pw, cnt = pre_power([(s, None, x) for s, b, x in base], kind)
        counted = pw >= 0.2
        out = dict(kind=kind, response="valence" if resp == "V" else "arousal", power=round(pw, 3), counted=counted, **cnt)
        S_by = {S["name"]: S for S in songs}
        def rows_for(r, covs=True):
            return [(s, S_by[s]["R"][(resp, r)][b], x, S_by[s]["FH"][b], S_by[s]["SAL"][b]) for s, b, x in base if b in S_by[s]["R"][(resp, r)]]
        if kind == "songs":
            y1 = [S_by[s]["R"][(resp, "mean")][b] for s, b, x in base if x == 1]; y0 = [S_by[s]["R"][(resp, "mean")][b] for s, b, x in base if x == 0]
            if len(y1) >= 2 and len(y0) >= 2:
                t = stats.ttest_ind(y1, y0, equal_var=False, alternative="greater")
                out.update(beta=float(np.mean(y1) - np.mean(y0)), t=float(t.statistic), p=float(t.pvalue), n1=len(y1), n0=len(y0))
                signs = []
                for r in (0, 1, 2, 3):
                    a1 = [S_by[s]["R"][(resp, r)][b] for s, b, x in base if x == 1]; a0 = [S_by[s]["R"][(resp, r)][b] for s, b, x in base if x == 0]
                    signs.append(float(np.mean(a1) - np.mean(a0)))
                out["raters"] = signs
        else:
            f = fit(rows_for("mean"), COV[e]); f0 = fit(rows_for("mean"), [])
            if f:
                p = float(stats.t.sf(f["t"], f["df"])) if math.isfinite(f["t"]) else None
                out.update(beta=f["beta"], se=f["se"], t=f["t"], df=f["df"], G=f["G"], n=f["n"], p=p, beta_no_cov=f0["beta"] if f0 else None)
                out["raters"] = [(fit(rows_for(r), COV[e]) or {}).get("beta") for r in (0, 1, 2, 3)]
        b, p = out.get("beta"), out.get("p")
        nr = sum(1 for x in out.get("raters", []) if x is not None and x > 0)
        out["raters_same_sign"] = nr
        if b is None: v = "no estimate"
        elif not counted: v = "reading only (power below 0.2)"
        elif b <= 0: v = "killed"
        elif p is not None and p < ALPHA and nr >= 3: v = "holds (a lead)"
        else: v = "unsettled"
        out["verdict"] = v; res["events"][e] = out
        print(e, {k: (round(x, 4) if isinstance(x, float) else x) for k, x in out.items() if k not in ("raters",)}, flush=True)
    # readings
    def rd(name, base, covs):
        S_by = {S["name"]: S for S in songs}
        rows = [(s, S_by[s]["R"][("A", "mean")][b], x, S_by[s]["FH"][b], S_by[s]["SAL"][b]) for s, b, x in base if b in S_by[s]["R"][("A", "mean")]]
        f = fit(rows, covs) or {}; res["readings"][name] = dict(bars=len(rows), events=sum(1 for r in rows if r[2] == 1), **{k: v for k, v in f.items() if k != "n"})
    rd("line starts: stressed content word vs not", [(S["name"], b, x) for S in songs for b, x in S["X"]["lines1"]], [0, 1])
    rd("silence before a word: open (1) vs closed (0)", [(S["name"], b, x) for S in songs for b, x in S["X"]["state"]], [0, 1])
    rd("loud step up (1) vs none", [(S["name"], b, 1 if x == 1 else 0) for S in songs for b, x in S["X"]["step"] if x in (0, 1)], [0, 1])
    rd("loud step down (1) vs none", [(S["name"], b, 1 if x == -1 else 0) for S in songs for b, x in S["X"]["step"] if x in (0, -1)], [0, 1])
    json.dump(res, open(os.path.join(HERE, "result_dry.json" if DRY else "result.json"), "w"), indent=1, default=float)
    L = ["| # | event | response | power | counted | event / control (songs with both) | beta (sd) | se | p (one-sided) | beta without covariates | raters same sign | verdict |", "|" + "---|" * 12]
    for i, e in enumerate(EVENTS, 1):
        o = res["events"][e]; f = lambda x: "-" if x is None else (("%.3f" % x) if isinstance(x, float) else str(x))
        cnt = (f"{o.get('n_event')} / {o.get('n_control')} ({o.get('songs_both')})" if o["kind"] == "binary" else
               (f"n {o.get('n')} bars, {o.get('songs')} songs" if o["kind"] == "slope" else f"{o.get('n1')} / {o.get('n0')} songs"))
        L.append(f"| {i} | {e} | {o['response']} | {o['power']} | {o['counted']} | {cnt} | {f(o.get('beta'))} | {f(o.get('se'))} | {f(o.get('p'))} | {f(o.get('beta_no_cov'))} | {o['raters_same_sign']} of 4 | {o['verdict']} |")
    L += ["", "Readings (not verdicts): " + "; ".join(f"{k}: beta {v.get('beta', float('nan')):.3f}, se {v.get('se', float('nan')):.3f}, {v['events']} of {v['bars']} bars" for k, v in res["readings"].items() if "beta" in v)]
    L += ["", f"Songs read: {len(songs)}; skipped: {len(skipped)}; share of sung syllables with known stress: {res['stress_known']}"]
    open(os.path.join(HERE, "table_dry.md" if DRY else "table.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
