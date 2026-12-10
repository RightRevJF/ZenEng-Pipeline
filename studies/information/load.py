"""load.py: the load L(t), in bits a beat, by stream (coord/THEORY_information_in_time.md; the form is fixed in PREDICTION_V1.md).

    python3 load.py record.song.json [--key Dm]        prints the load by section and the share of sung windows outside the band
A study tool. Nothing in lib/luthier imports it."""
import sys, os, json, math, pickle, collections, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "lib", "carol")); sys.path.insert(0, os.path.join(ROOT, "studies", "framework", "order_harmony"))
import measures as M, oh_measures as O
from wordfreq import word_frequency
LT = pickle.load(open(os.path.join(ROOT, "lib", "pop", "pop_ppm.pkl"), "rb"))
FUNCTION = set("a an the and but or nor for so yet of to in on at by with from up as is are was were be been am do does did has have had will shall would should may might can could must not no i me my mine we us our ours you your yours he him his she her hers it its they them their theirs this that these those who whom whose which what o oh if than then there where when while all each i'm it's that's there's don't i'll you're we're they're".split())


class Short:
    """What this song has taught so far: a PPM of the given order that learns one event at a time."""
    def __init__(self, order): self.m = M.PPM(order); self.seq = []
    def prob(self, sym):
        k = self.m.order; return self.m.prob(self.seq[max(0, len(self.seq) - k):], sym) if self.m.alphabet else None
    def learn(self, sym):
        self.seq.append(sym); s = self.seq; i = len(s) - 1; self.m.alphabet.add(sym)
        for k in range(self.m.order + 1):
            if i - k < 0: break
            self.m.counts[k][tuple(s[i - k:i])][sym] += 1


def events(rec, key=None, turns=None):
    """Every event with its time (ticks, 12 a quarter), stream and bits."""
    R = O.Rec(rec, key, turns); ev = []; ns = R.notes
    sp = Short(3); sr = Short(2); sh = Short(1); sw = Short(1); ctx = []
    for i, n in enumerate(ns):
        tpc = R.barkey[R.bar_of(n["on"])][0]; iv = 0 if i == 0 else max(-12, min(12, n["midi"] - ns[i - 1]["midi"])); sym = ((n["midi"] - tpc) % 12, iv)
        plt = LT.prob(ctx[max(0, len(ctx) - LT.order):], sym); pst = sp.prob(sym); p = 0.5 * plt + 0.5 * (pst if pst is not None else plt)
        ev.append((n["on"], "pitch", -math.log2(p))); ctx.append(sym); sp.learn(sym)
        rs = (min(48, n["on"] - ns[i - 1]["on"]) if i else 0, n["on"] % R.beat(n["on"])); pst = sr.prob(rs); p = 0.5 * (pst if pst is not None else 1 / 32) + 0.5 / 32
        ev.append((n["on"], "rhythm", -math.log2(p))); sr.learn(rs)
    for s, e, symb in R.chords:
        try: root = O.pc_of(symb)
        except Exception: continue
        tpc = R.barkey[R.bar_of(s)][0]; minor = bool(re.match(r"^[A-G][#b]?m(?!aj)", symb)); hs = ((root - tpc) % 12, minor)
        pst = sh.prob(hs); p = 0.5 * (pst if pst is not None else 1 / 24) + 0.5 / 24
        ev.append((s, "harmony", -math.log2(p))); sh.learn(hs)
    for (sec, li), L in R.lines():
        i = 0
        while i < len(L):
            j = i
            while j + 1 < len(L) and L[j + 1]["text"] == L[i]["text"] and L[i]["text"]: j += 1
            w = re.sub(r"[^a-z']", "", (L[i]["text"] or "").lower())
            if w:
                at = next((n for n in L[i:j + 1] if n.get("stress")), L[i])
                plt = max(word_frequency(w, "en"), 1e-7) if w not in FUNCTION else max(word_frequency(w, "en"), 1e-3)
                pst = sw.prob(w); p = 0.5 * plt + 0.5 * (pst if pst is not None else plt)
                ev.append((at["on"], "words", -math.log2(p), dict(sec=sec, line=li, dur=at["dur"], word=w))); sw.learn(w)
            i = j + 1
    return R, sorted(ev, key=lambda e: e[0])


def windows(R, ev):
    """One bar long, stepping a beat; only windows in which the voice sings. -> [(start tick, bar index, {stream: bits a beat}, total)]"""
    out = []; sung = sorted(n["on"] for n in R.notes); 
    if not sung: return out
    for bi, (s, e, met, _) in enumerate(R.bars):
        beat = 18 if met in ("6/8", "9/8", "12/8") else 12; blen = e - s
        for t in range(s, e, beat):
            if not any(t <= x < t + blen for x in sung): continue
            d = collections.Counter()
            for x in ev:
                if t <= x[0] < t + blen: d[x[1]] += x[2]
            nb = blen / beat; d = {k: v / nb for k, v in d.items()}; out.append((t, bi, d, sum(d.values())))
    return out


def band():
    P = os.path.join(ROOT, "studies", "production", "rated_records"); L = []
    for f in ("song52_the_room_next_door.record.json", "song54_the_man_mama_prayed_id_be.record.json", "song55_your_yard_man.record.json"):
        R, ev = events(json.load(open(os.path.join(P, f)))); L += [w[3] for w in windows(R, ev)]
    L.sort(); return L[int(0.05 * len(L))], L[int(0.95 * len(L))], len(L)


if __name__ == "__main__":
    a = sys.argv[1:]; key = a[a.index("--key") + 1] if "--key" in a else None
    lo, hi, n = band(); R, ev = events(json.load(open(a[0])), key); W = windows(R, ev)
    print(f"band (the three nines, {n} sung windows): {lo:.2f} to {hi:.2f} bits a beat")
    by = collections.OrderedDict()
    for t, bi, d, tot in W:
        sec = next((nn["sec"] for nn in R.notes if nn["on"] >= t), "?"); by.setdefault(sec, []).append((d, tot))
    for sec, v in by.items():
        m = lambda k: sum(x[0].get(k, 0) for x in v) / len(v)
        print(f"{sec:14s} load {sum(x[1] for x in v) / len(v):5.2f}  pitch {m('pitch'):4.2f} rhythm {m('rhythm'):4.2f} harmony {m('harmony'):4.2f} words {m('words'):4.2f}  below {sum(x[1] < lo for x in v) / len(v):.2f} above {sum(x[1] > hi for x in v) / len(v):.2f}")
