"""pr09p.py: PR09's GROUP_SPAN read at the songs' own tempos (pr09_places/PREDICTION.md, committed before this file).

The voice, boundaries, groups and costs are pr09.py's, unchanged. Only the clock differs: each record's quarter tempo comes from
studies/ears_to_notes/P1/TEMPOS.json, by section where TEMPOS gives one (a ramp "a to b" takes (a+b)/2 for its bars; a range
"and coda" runs to the record's last bar); seconds are summed bar by bar."""
import os, re, json
import pr09

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPOS = json.load(open(os.path.join(HERE, "..", "ears_to_notes", "P1", "TEMPOS.json")))["records"]
CHANNELS = ("GROUP_SPAN", "GROUP_SPAN_P2"); OF_RECORD = "GROUP_SPAN"


def _val(v):
    if isinstance(v, (int, float)): return float(v)
    a, b = re.findall(r"\d+(?:\.\d+)?", str(v))[:2]
    return (float(a) + float(b)) / 2.0                                 # a ramp: the mean of its ends (stated, not read)


def bar_tempos(fname, R):
    """1-based bar -> quarter tempo, for every bar of the record"""
    t = TEMPOS[os.path.basename(fname)]; nb = len(R.bars); out = {b: float(t["quarter"]) for b in range(1, nb + 1)}
    for name, v in (t.get("by_section") or {}).items():
        m = re.search(r"\((?:bars )?(\d+) to (\d+)\)", name)
        lo, hi = int(m.group(1)), int(m.group(2))
        if "and coda" in name: hi = nb
        for b in range(lo, hi + 1):
            if b in out: out[b] = _val(v)
    return out


def clock(fname, R):
    """tick -> seconds from tick 0"""
    bt = bar_tempos(fname, R); st = list(R.bstarts); cum = [0.0]
    for i in range(len(st) - 1):
        cum.append(cum[-1] + (st[i + 1] - st[i]) * 60.0 / (12.0 * bt[i + 1]))
    def sec(t):
        b = R.bar_of(t)
        return cum[b] + (t - st[b]) * 60.0 / (12.0 * bt[b + 1])
    return sec


def analyse(fname, R):
    v = pr09.voice_notes(R); bd = pr09.boundaries(v); sec = clock(fname, R)
    groups = []; cur = []
    for i, n in enumerate(v):
        cur.append(i)
        if i == len(v) - 1 or bd[i]:
            groups.append(cur); cur = []
    G = []
    for idx in groups:
        a = v[idx[0]]["on"]; z = v[idx[-1]]["on"] + v[idx[-1]]["dur"]
        G.append(dict(first=a, end=z, n=len(idx), span=sec(z) - sec(a), bars={R.bar_of(v[i]["on"]) for i in idx},
                      words=" ".join(str(v[i].get("text") or "") for i in idx)))
    return dict(groups=G, lines=[], bpm=TEMPOS[os.path.basename(fname)]["quarter"], n_voice=len(v))


def place_cost(A, bars0, ch):
    return pr09._cost(A, ch, lambda x: bool(x["bars"] & bars0))


def song_cost(A, ch):
    return pr09._cost(A, ch, lambda x: True)
