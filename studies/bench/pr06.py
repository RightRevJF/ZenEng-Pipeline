"""pr06.py: PR06, sections against the adaptation level, as the bench reads it (pr06/PREDICTION.md, committed before this file).

Our records: the maintainer's own reader, `studies/information/PR06/fl.py` on luthier-v8-stage1 (blob e82231c8, checked below), read
unchanged from the read-only worktree at the pin: felt(rec, key, turns, tau) and cost(F, delta).
CoCoPops (B3): the same formula on J6's parse (b3_values), written here because fl.py reads our records only; see the rule file.
TAU is 20 s of record (pr06_t60.py sets 60); DELTA is 1 semitone."""
import os, sys, re, math, statistics, subprocess, importlib.util
import numpy as np

REF = os.environ.get("ZENENG_REF", "/home/claude/lv8")
FL_PATH = os.path.join(REF, "studies", "information", "PR06", "fl.py"); FL_BLOB = "e82231c82384b7eaf4f0c8b71322fc8a0ae826c9"
_b = subprocess.run(["git", "hash-object", FL_PATH], capture_output=True, text=True).stdout.strip()
if _b != FL_BLOB: raise SystemExit(f"REFUSED: {FL_PATH} blob {_b} is not {FL_BLOB}")
_spec = importlib.util.spec_from_file_location("pr06_fl", FL_PATH); F = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(F)

TAU = 20.0; DELTA = 1.0
CHANNELS = ("FL",); OF_RECORD = "FL"
B2 = [dict(channel="FL", breaks=[("probe", "P06_refrain_low", 1)], control=("probe", "P02_ctrl_transpose", 1), tol=0.01)]
B3_SIGN = +1


def _kt(rec):
    """the key only names degrees, which FL never reads; the Gardener (no key in its record) is read as the maintainer read it"""
    return ("Dm", {55: "D"}) if ("lead" not in rec and "key" not in rec) else (None, None)


def refrain_costs(Fl, delta):
    """per refrain, in song order: (section, its law-1 shortfall + its law-2 shortfall); the sum is fl.cost(Fl, delta)"""
    out = []; prev = None
    for s, ref, h, al, fl in Fl:
        if not ref or fl is None: continue
        c = max(0.0, delta - fl)
        if prev is not None: c += max(0.0, (prev - delta) - fl)
        prev = fl; out.append((s, c))
    return out


def analyse(rec, R):
    k, t = _kt(rec); Fl = F.felt(rec, k, t, TAU)
    bars = {}
    for n in R.notes: bars.setdefault(n["sec"], set()).add(R.bar_of(n["on"]))
    rc = refrain_costs(Fl, DELTA)
    assert abs(sum(c for _, c in rc) - F.cost(Fl, DELTA)) < 1e-9
    return dict(F=Fl, rc=rc, bars=bars)


def song_cost(A, ch):
    return float(sum(c for _, c in A["rc"]))          # a song with no refrain costs 0 (the law reads nothing there)


def place_cost(A, bars0, ch):
    hit = [c for s, c in A["rc"] if A["bars"].get(s, set()) & set(bars0)]
    return float(sum(hit)) if hit else None           # no refrain at the place: None (counts against)


# ---------------------------------------------------------------- CoCoPops (J6's parse), B3
def _sec_per_quarter(S):
    """one tempo for the song, as fl.py reads one: the median, over consecutive time-stamped bars, of seconds per quarter"""
    b = S["bars"]; v = []
    for i in range(len(b) - 1):
        if b[i]["ts"] is not None and b[i + 1]["ts"] is not None and b[i + 1]["start"] > b[i]["start"]:
            x = (b[i + 1]["ts"] - b[i]["ts"]) / (b[i + 1]["start"] - b[i]["start"])
            if x > 0: v.append(x)
    return float(np.median(v)) if v else 60.0 / 90                                      # none: 90 a minute, as fl.py


def felt_cc(S, tau=None):
    """-> [(instance id, label, is_refrain, h, AL, FL)] in song order, the formula of fl.felt on J6's parse"""
    tau = TAU if tau is None else tau; spq = _sec_per_quarter(S); notes = S["notes"]
    order = []; by = {}
    for n in notes:
        if n["inst"] is None or n["inst"] < 0: continue
        if n["inst"] not in by: by[n["inst"]] = []; order.append(n["inst"])
        by[n["inst"]].append(n)
    out = []
    for i in order:
        ns = by[i]; st = [n for n in ns if n.get("stress")] or ns; h = statistics.median(n["midi"] for n in st); t0 = min(n["on"] for n in ns)
        num = den = 0.0
        for n in notes:
            if n["on"] >= t0: break
            w = 2 ** (-((t0 - (n["on"] + n["dur"] / 2)) * spq) / tau) * n["dur"]; num += w * n["midi"]; den += w
        al = num / den if den else None
        lab = S["labels"][i] if i < len(S["labels"]) else ""
        ref = lab.startswith(("chorus", "refrain"))
        out.append((i, lab, ref, h, al, None if al is None else h - al))
    return out


def b3_values(S):
    """{bar: FL} at each refrain's first two bars (the page: arousal at a refrain's first two bars rises with FL)"""
    x = {}
    for i, lab, ref, h, al, fl in felt_cc(S):
        if not ref or fl is None: continue
        for b in S["insts"].get(i, [])[:2]: x[b] = fl
    return x
