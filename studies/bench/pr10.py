"""pr10.py: PR10, sung words within the listener's rate, as the bench reads it (pr10/PREDICTION.md, committed before this file).

analyse(rec, R) -> each line's words (V1's word stream: 0.5 English frequency + 0.5 an order-1 PPM of the song so far), bits,
sung duration in seconds and WORD_RATE; place_cost / song_cost per channel (OVER_RATE of record over R = 39; MEAN_RATE; MAX_RATE)."""
import os, sys, re, math
from wordfreq import word_frequency
from pr09 import quarter_bpm
REF = os.environ.get("ZENENG_REF", "/home/claude/lv8")
sys.path.insert(0, os.path.join(REF, "lib", "carol")); import measures as M

RATE = 39.0                                                         # CONSTANTS.md: Coupé et al. 2019
CHANNELS = ("OVER_RATE", "MEAN_RATE", "MAX_RATE"); OF_RECORD = "OVER_RATE"
B2 = [dict(channel="OVER_RATE", breaks=[("probe", "P10_double", 1)], control=("probe", "P10_slow_ctrl", 1), tol=1e-9)]
B3_SIGN = None                                                      # the page makes no claim on arousal
# V1's FUNCTION list, studies/information/load.py at the pin, verbatim
FUNCTION = set("a an the and but or nor for so yet of to in on at by with from up as is are was were be been am do does did has have had will shall would should may might can could must not no i me my mine we us our ours you your yours he him his she her hers it its they them their theirs this that these those who whom whose which what o oh if than then there where when while all each i'm it's that's there's don't i'll you're we're they're".split())


class Short:
    """V1's Short (load.py): a PPM of the given order that learns one event at a time."""
    def __init__(self, order): self.m = M.PPM(order); self.seq = []
    def prob(self, sym):
        k = self.m.order; return self.m.prob(self.seq[max(0, len(self.seq) - k):], sym) if self.m.alphabet else None
    def learn(self, sym):
        self.seq.append(sym); s = self.seq; i = len(s) - 1; self.m.alphabet.add(sym)
        for k in range(self.m.order + 1):
            if i - k < 0: break
            self.m.counts[k][tuple(s[i - k:i])][sym] += 1


def clean(t):
    return re.sub(r"[^a-z']", "", (t or "").lower())


def line_words(rec, key, ns):
    """-> [(word, index of its first note in ns)] for one line (ns in time order), by the record's format (rule file)."""
    out = []
    if "lead" in rec:
        tl = (rec.get("text") or {}).get(key[0]); syl = tl[key[1]] if tl is not None and key[1] < len(tl) else []
        j = 0; taken = []                                            # taken[i] = syllable index of note i, or None
        for n in ns:
            t = n["text"]
            if j < len(syl) and t and t == syl[j][0]: taken.append(j); j += 1
            elif j > 0 and t and t == syl[j - 1][0]: taken.append(None)          # melisma of the syllable just taken
            else: taken.append(None)
        first = {s: i for i, s in reversed(list(enumerate(taken))) if s is not None}
        w = ""; at = None
        for s, (txt, cont) in enumerate(syl):
            if s not in first:                                       # a syllable no note took: its word still counts from its other syllables
                if not cont and w: out.append((clean(w), at)); w = ""; at = None
                continue
            if at is None: at = first[s]
            w += txt.rstrip("-")
            if not cont: out.append((clean(w), at)); w = ""; at = None
        if w: out.append((clean(w), at))
    else:
        i = 0
        while i < len(ns):
            t = ns[i]["text"]; j = i
            while j + 1 < len(ns) and t and ns[j + 1]["text"] == t: j += 1
            if t: out.append((clean(t), i))
            i = j + 1
    return [(w, i) for w, i in out if w and i is not None]


def analyse(rec, R):
    qb = quarter_bpm(rec); spt = None if qb is None else 60.0 / (12.0 * qb)
    sw = Short(1); L = []
    for key, ns in R.lines():
        ns = sorted(ns, key=lambda n: (n["on"], n["midi"]))
        ws = []
        for w, i in line_words(rec, key, ns):
            plt = max(word_frequency(w, "en"), 1e-7) if w not in FUNCTION else max(word_frequency(w, "en"), 1e-3)
            pst = sw.prob(w); p = 0.5 * plt + 0.5 * (pst if pst is not None else plt)
            ws.append((w, -math.log2(p))); sw.learn(w)
        a = min(n["on"] for n in ns); z = max(n["on"] + n["dur"] for n in ns); bits = sum(b for _, b in ws)
        dur = None if spt is None else (z - a) * spt
        L.append(dict(sec=key[0], line=key[1], words=ws, bits=bits, ticks=z - a, dur=dur,
                      rate=None if (dur is None or not ws) else bits / dur, bars={R.bar_of(n["on"]) for n in ns}))
    return dict(lines=L, bpm=qb)


def _cost(A, ch, keep):
    if A["bpm"] is None: return None                                 # no tempo in the record: seconds not read
    rs = [l["rate"] for l in A["lines"] if l["words"] and keep(l)]
    if not rs: return None
    if ch == "OVER_RATE": return sum(1.0 for r in rs if r > RATE) / len(rs)
    if ch == "MEAN_RATE": return sum(rs) / len(rs)
    return max(rs)


def place_cost(A, bars0, ch):
    return _cost(A, ch, lambda l: bool(l["bars"] & bars0))


def song_cost(A, ch):
    return _cost(A, ch, lambda l: True)
