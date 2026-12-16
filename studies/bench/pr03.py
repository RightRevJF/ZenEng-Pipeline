"""pr03.py: PR03, the tune is heightened speech, as the bench reads it (pr03/PREDICTION.md, committed before this file).

analyse(rec, R) -> read lines with PROSODY_FIT and FORBIDS; place_cost / song_cost per channel (FIT, FORBIDS);
b3_values(S) -> {bar: NUCLEUS_PEAK} on a CoCoPops song parsed by J6 (after J6.words_and_stress and J6.features)."""
import math, re, collections
import numpy as np
from scipy import stats

CHANNELS = ("FIT", "FORBIDS"); OF_RECORD = "FIT"
B2 = [dict(channel="FIT", breaks=[("t1", "k5_even_rhythm", 1), ("t1", "k5_even_rhythm", 2)], control=("probe", "P03_ctrl", 1), tol=1e-9)]
B3_SIGN = +1
# J6's function-word list, unchanged
FUNC = set("""a an the and but or nor so if then than of to in on at by for with from up down out off over into onto upon as like is am are was were be been being
i i'm i'll i've i'd you you're you'll you've you'd he he's she she's it it's we we're they they're me him her us them my your his its our their mine yours
this that these those there here what who whom whose which when where why how do does did don't doesn't didn't have has had will would can can't could
shall should may might must won't wouldn't couldn't shouldn't ain't isn't aren't wasn't weren't not no yes just all some any each every one ones
oh ooh ah aah yeah ya yeh la na da whoa woah hey uh mm hmm ha o wo wah doo dum ba ay""".split())


def weight(pos, L, compound):
    """metric weight in ticks (12 a quarter): 3 downbeat; 2 at L/2 when a beat; 1 other beats; 0 off the beat"""
    beat = 18 if compound else 12
    if pos == 0: return 3
    if pos * 2 == L and pos % beat == 0: return 2
    if pos % beat == 0: return 1
    return 0


def _compound(metre):
    m = re.match(r"(\d+)/(\d+)", str(metre or "4/4"))
    return bool(m) and m.group(2) == "8" and int(m.group(1)) % 3 == 0


def _clean(t):
    return re.sub(r"[^a-z']", "", (t or "").lower()).strip("'")


def syllables(rec, R):
    prod = "lead" in rec
    ns = sorted([n for n in (rec["lead"] if prod else rec["melody"]["notes"]) if n["dur"] > 0], key=lambda n: (n["on"], n["midi"]))
    sy = []
    for n in ns:
        txt = n.get("text", "") or ""
        cont = (txt.strip() == "" or (n.get("melisma") not in (None, "first"))) and sy and sy[-1]["key"] == (n["sec"], n.get("line", 0))
        if cont: sy[-1]["dur"] += n["dur"]; continue
        sy.append(dict(on=n["on"], dur=n["dur"], midi=n["midi"], key=(n["sec"], n.get("line", 0)), text=txt, stress=bool(n.get("stress")),
                       hyph=n.get("hyph"), ws=n.get("word_start", "absent")))
    # words
    w = -1; prev = None; has_ws = any("word_start" in n for n in ns)
    for s in sy:
        if prod: new = prev is None or not prev["hyph"] or prev["key"] != s["key"]
        elif has_ws: new = (s["ws"] is True) or prev is None or prev["key"] != s["key"]
        else: new = prev is None or s["text"] != prev["text"] or prev["key"] != s["key"]
        if new: w += 1
        s["word"] = w; prev = s
    wt = collections.defaultdict(str)
    for s in sy: wt[s["word"]] = (wt[s["word"]] + _clean(s["text"])) if prod else _clean(s["text"])
    for s in sy:
        s["wtext"] = wt[s["word"]]; s["content"] = s["wtext"] not in FUNC and s["wtext"] != ""
        b = R.bar_of(s["on"]); st, en, met = R.bars[b][0], R.bars[b][1], R.bars[b][2]
        s["bar"] = b; s["w"] = weight(s["on"] - st, en - st, _compound(met))
    return sy


def z(v):
    v = np.asarray(v, float); sd = v.std()
    return (v - v.mean()) / sd if sd > 0 else v * 0.0


def read_line(L, question=False):
    """L: syllables of one line with s assigned; returns the line's readings or None"""
    if len(L) < 3: return None
    s = np.array([x["s"] for x in L], float)
    m = z([x["w"] for x in L]) + z([math.log(x["dur"]) for x in L]) + z([x["midi"] - np.median([y["midi"] for y in L]) for x in L])
    if s.std() == 0 or m.std() == 0: return None
    fit = float(stats.spearmanr(s, m)[0])
    m2 = z([x["w"] for x in L]) + z([math.log(x["dur"]) for x in L])      # 15 Dec 2026 (test songs' check A, PROSODY_FIT_CHECK.md; the maintainer, beside the first form): m's pitch term pays a syllable for sitting high in its line, where the principle asks declination, so FIT preferred what forbid 4 marks. FIT2 leaves pitch to forbid 4 and reads metre and length only.
    fit2 = float(stats.spearmanr(s, m2)[0]) if m2.std() > 0 else None
    pp_ = np.array([x["midi"] for x in L], float); ix_ = np.arange(len(L), dtype=float)      # 15 Dec 2026 (research vectors, PR03's author, 09:23): the faithful pitch cue is an excursion above the falling line, so the third form takes each syllable's pitch as its residual from the least-squares line through the line's pitches. A climbing and a falling copy of one contour differ by a linear trend and read the same; forbid 4 still reads the trend.
    r3_ = pp_ - np.polyval(np.polyfit(ix_, pp_, 1), ix_); m3 = m2 + (z(r3_) if r3_.std() > 1e-9 else 0.0)      # 16 Dec 2026 (judging research, 14:52): on a line of one pitch, or of pitches in a straight line, the residual is float noise and z() blew it up to a full-sized cue; such a line has no pitch excursion, so the third form reads there as the second
    fit3 = float(stats.spearmanr(s, m3)[0]) if m3.std() > 0 else None
    nuc = next((i for i, x in enumerate(L) if x["s"] == 3), None)
    st = [i for i, x in enumerate(L) if x["stress"]]
    f = 0
    if nuc is not None and L[nuc]["w"] == 0 and L[nuc]["dur"] == min(x["dur"] for x in L): f += 1
    if len(st) >= 2 and L[st[-1]]["dur"] < np.median([L[i]["dur"] for i in st]): f += 1
    if s[int(np.argmax(m))] <= 1: f += 1
    if len(st) >= 2 and not question:
        if np.polyfit(np.arange(len(st)), [L[i]["midi"] for i in st], 1)[0] > 0: f += 1
    peak = int(nuc is not None and m[nuc] >= m.max() - 1e-12)
    fl = None
    if len(st) >= 2:
        med = np.median([L[i]["dur"] for i in st[:-1]]); fl = L[st[-1]]["dur"] / med if med > 0 else None
    return dict(fit=fit, fit2=fit2, fit3=fit3, forbids=f, peak=peak, final_length=fl, bars={x["bar"] for x in L})


def assign_s(L):
    lastc = max((x["word"] for x in L if x["content"]), default=None)
    for x in L: x["s"] = 0 if not x["stress"] else (2 if x["content"] else 1)
    if lastc is not None:
        ws = [x for x in L if x["word"] == lastc]
        nuc = next((x for x in ws if x["stress"]), ws[0]); nuc["s"] = 3


def analyse(rec, R):
    sy = syllables(rec, R); lines = collections.OrderedDict()
    for s in sy: lines.setdefault(s["key"], []).append(s)
    out = []
    for k, L in lines.items():
        assign_s(L); r = read_line(L, question=any("?" in (x["text"] or "") for x in L))
        if r: out.append(r)
    return dict(lines=out, n_lines=len(lines))


def _cost(ls, ch):
    if not ls: return None
    if ch == "FIT": return -float(np.mean([l["fit"] for l in ls]))
    if ch in ("FIT2", "FIT3"):
        v = [l[ch.lower()] for l in ls if l.get(ch.lower()) is not None]
        return -float(np.mean(v)) if v else None
    return float(np.mean([l["forbids"] for l in ls]))


def place_cost(A, bars0, ch):
    return _cost([l for l in A["lines"] if l["bars"] & bars0], ch)


def song_cost(A, ch):
    return _cost(A["lines"], ch)


def final_length(A):
    v = [l["final_length"] for l in A["lines"] if l["final_length"] is not None]
    return float(np.median(v)) if v else None


# ---- B3 on CoCoPops (J6's parse, words_and_stress and features already applied) ----
def b3_values(S):
    bars = S["bars"]; vals = collections.defaultdict(list)
    for line in S["lines"]:
        L = []
        for n in line:
            if n.get("syl") == "_":
                if L: L[-1]["dur"] += n["dur"] * 12
                continue
            if not n.get("syl") or n.get("stress") is None: continue
            b = bars[n["bar"]]; num, den = b["meter"]
            pos = int(round((n["on"] - b["start"]) * 12)); Lb = int(round((b["end"] - b["start"]) * 12))
            L.append(dict(on=n["on"], dur=n["dur"] * 12, midi=n["midi"], stress=bool(n["stress"]), content=bool(n["content"]),
                          word=None, wtext=n["word"], bar=n["bar"], text=n["syl"],
                          w=weight(pos, Lb, den == 8 and num % 3 == 0)))
        if not L: continue
        # words: consecutive syllables of one word share wpos order; rebuild word ids from wpos
        wid = -1
        for x, n in zip(L, [n for n in line if n.get("syl") and n.get("syl") != "_" and n.get("stress") is not None]):
            if n.get("wpos", 0) == 0: wid += 1
            x["word"] = wid
        lastc = max((x["word"] for x in L if x["content"] and x["stress"]), default=None)
        if lastc is None: continue
        for x in L: x["s"] = 0 if not x["stress"] else (2 if x["content"] else 1)
        nuc = next(x for x in L if x["word"] == lastc and x["stress"]); nuc["s"] = 3
        r = read_line(L, question=any("?" in x["text"] for x in L))
        if r is None: continue
        vals[nuc["bar"]].append(r["peak"])
    return {b: float(np.mean(v)) for b, v in vals.items()}
