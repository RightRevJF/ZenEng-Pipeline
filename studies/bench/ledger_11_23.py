"""ledger_11_23.py: the bench's first reading. Module 11.23's melody channel and rhythmic DU, rebuilt from the paper's text
(rule file: ledger_11_23/PREDICTION.md; the paragraphs it is written from, with their lines: ledger_11_23/PAPER_11_23.md).
11.23's own code (attention.py) and calibrations (search/calibrations.json) are not held; the chord channel is absent.

A 'struct' is the neutral form every source is turned into by bench.py:
    dict(notes=[dict(bar, pos, beat, midi, tonic), ...] in onset order)   pos and beat in quarter notes; tonic: the key's pitch class.
Read-only on the luthier-v8-stage1 worktree (REF) for the model."""
import os, sys, math, pickle
import numpy as np

REF = os.environ.get("ZENENG_REF", "/home/claude/lv8")
sys.path.insert(0, os.path.join(REF, "lib", "carol"))
import measures as M                                                     # noqa: F401  (measures.PPM, to unpickle the model)
LT = pickle.load(open(os.path.join(REF, "lib", "pop", "pop_ppm.pkl"), "rb"))   # Window 46's melody model as held (L3737; joint viewpoint)
ALPH = sorted(LT.alphabet)

NAME = "ledger_11_23"
# The paper's printed numbers (L16628: precision anchors and note-surprise thresholds; L16634: the wasted and ceiling thresholds).
PRINTED = dict(te_p10=1.549, te_p90=2.067, ic_p75=7.248, ic_p90=9.005, wasted=0.543, ceiling=6.913)
B2_KINDS = {"k1_lines", "k2_sections", "k5_even_rhythm", "k6_random_pitch", "k7_title_returns", "k10_keyword_passing",
            "k12_line_flat", "k13_return_removed"}
B3_SIGN = +1                                                             # RS: higher arousal (Table AX, L16634)

_HC = {}


def _entropy(ctx):
    """Shannon entropy of the model's probabilities over its alphabet in this context, normalised to sum to 1."""
    k = tuple(ctx)
    if k not in _HC:
        p = np.array([LT.prob(k, s) for s in ALPH], float); p = p / p.sum()
        _HC[k] = float(-(p * np.log2(p)).sum())
    return _HC[k]


def note_bits(struct):
    """[(IC, H)] per note, in form order, the context crossing sections (L16628)."""
    out, ctx, prev = [], [], None
    for n in struct["notes"]:
        iv = 0 if prev is None else max(-12, min(12, n["midi"] - prev))
        sym = ((n["midi"] - n["tonic"]) % 12, iv)
        c = tuple(ctx[max(0, len(ctx) - LT.order):])
        out.append((-math.log2(LT.prob(c, sym)), _entropy(c)))
        ctx.append(sym); prev = n["midi"]
    return out


def _off(n):
    q = n["pos"] / n["beat"]
    return abs(q - round(q)) > 1e-6


def bar_inputs(struct):
    """{bar: dict(ic, te, off)} for every bar holding an onset with at least one note before its first onset."""
    ns = struct["notes"]; nb = note_bits(struct); by = {}
    for i, n in enumerate(ns): by.setdefault(n["bar"], []).append(i)
    out = {}
    for b, idx in by.items():
        f = min(idx)
        if f == 0: continue
        prev = range(max(0, f - 8), f)
        out[b] = dict(ic=max(nb[j][0] for j in idx), te=float(np.mean([nb[j][1] for j in prev])),
                      off=float(np.mean([_off(ns[j]) for j in idx])))
    return out


def precision(te, c):
    """1.0 at the corpus p10 of trailing entropy, 0.4 at p90, linear between (L16628, L22074)."""
    x = 1.0 - 0.6 * (te - c["te_p10"]) / (c["te_p90"] - c["te_p10"])
    return min(1.0, max(0.4, x))


def calibrate(rows):
    """The corpus percentiles, recomputed with our model (PREDICTION.md: LEDGER). rows: bar_inputs values pooled over the corpus."""
    te = [r["te"] for r in rows]; ic = [r["ic"] for r in rows]
    c = dict(te_p10=float(np.percentile(te, 10)), te_p90=float(np.percentile(te, 90)),
             ic_p75=float(np.percentile(ic, 75)), ic_p90=float(np.percentile(ic, 90)))
    pr = [precision(r["te"], c) for r in rows]; rs = [r["ic"] * p for r, p in zip(rows, pr)]
    c["wasted"] = float(np.percentile(pr, 25)); c["ceiling"] = float(np.percentile(rs, 90))
    return c


def ledger(bi, c):
    """{bar: the ledger's row} with the calibration c (L16628, L16634)."""
    out = {}
    for b, r in bi.items():
        p = precision(r["te"], c); rs = r["ic"] * p
        dm = 2 if r["ic"] >= c["ic_p90"] else (1 if r["ic"] >= c["ic_p75"] else 0)
        dr = 1 if r["off"] >= 0.5 else 0
        du = dm + dr; wasted = du > 0 and p <= c["wasted"]; ceiling = rs > c["ceiling"]
        out[b] = dict(ic=r["ic"], te=r["te"], precision=p, rs=rs, du=du, reg_du=dm * p + dr, wasted=wasted, ceiling=ceiling,
                      flag=int(wasted or ceiling))
    return out


# The bench's interface: costs (higher = worse) and the B3 bar value.
def place_cost(L, bars0):
    v = [L[b]["flag"] for b in bars0 if b in L]
    return float(np.mean(v)) if v else None


def song_cost(L):
    return float(np.mean([r["flag"] for r in L.values()])) if L else None


def bar_value(L):
    return {b: r["rs"] for b, r in L.items()}


def bar_raw(L):
    return {b: r["ic"] for b, r in L.items()}
