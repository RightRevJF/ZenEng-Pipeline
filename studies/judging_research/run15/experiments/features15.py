"""Run 15 feature grammar = run 14's (features14.all_features: run 13's base features for any metre + beat circle, RQA, form periods,
contour repetition) + two new operator families. No outcome is read here.

NEW FAMILY 1, information (from card_1: McBride et al. 2025, arXiv 2408.12635 v4, constructed here, not borrowed as one number).
All on the same 8-bar window, key-free (entropy of pitch classes does not depend on the key):
  inf_Hpc     entropy of pitch classes, counted by notes (bits per note; the paper's "chroma entropy")
  inf_Hdur    entropy of durations (12ths of a beat), by notes
  inf_Hjoint  entropy of the joint token (pitch class, duration)
  inf_ratio   interval entropy / inf_Hpc (the paper: about 1.1)
  inf_mi      pitch-rhythm mutual information, Miller-Madow bias-corrected (bits)
  inf_nr_p, inf_nr_r, inf_nr_j   repetition fraction 1 - L_NR/L of the pitch-class, duration and joint sequences, where L_NR is the
              length left after stripping repeated runs of 2+ tokens (greedy left-to-right parse: at each place the longest run of 2+
              tokens that already occurred, without overlap, is struck out; otherwise one token is kept)
  inf_nr_rmp  inf_nr_r - inf_nr_p (the paper: rhythm repeats about 20 points more than pitch)
  inf_T       total information = inf_Hjoint * L_NR (joint), in bits
  inf_bpb     information rate per beat = inf_Hjoint * notes per beat
NEW FAMILY 2, building-block typicality (from run 14's cell and form tables; the tables are built from real Hooktheory clips only,
by build_tables15.py, notes only):
  blk_cell    mean over the window's bars of log share of that bar's onset cell in the real table of its metre (Laplace +1)
  blk_form    log share of the window's 8-bar form string (ABCD... by first appearance) in the real table
  blk_plain   share of the window's bars that are one of the metre's five commonest real cells
Credit: Hooktheory via Sheet Sage (CC BY-NC-SA 3.0); Lakh MIDI / LPD (CC BY 4.0)."""
import os, sys, math, json, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "run14", "experiments")))
import features14 as F14
F13 = F14.F13
INF = ["inf_Hpc", "inf_Hdur", "inf_Hjoint", "inf_ratio", "inf_mi", "inf_nr_p", "inf_nr_r", "inf_nr_j", "inf_nr_rmp", "inf_T", "inf_bpb"]
BLK = ["blk_cell", "blk_form", "blk_plain"]
NEW = INF + BLK
TABLES = os.environ.get("TABLES15", "/home/claude/dl/run15/tables15.json")
_T = None

def _H(c): return F13._H(list(c.values()) if isinstance(c, dict) else c)

def strip_len(seq):
    """L_NR: tokens left after striking out repeated runs of 2+ tokens (greedy, longest earlier non-overlapping match)."""
    s = list(seq); n = len(s); i = 0; kept = 0
    while i < n:
        best = 0
        for j in range(i):
            L = 0
            while i + L < n and j + L < i and s[j + L] == s[i + L]: L += 1
            if L > best: best = L
        if best >= 2: i += best
        else: kept += 1; i += 1
    return kept

def cells_and_form(w, bpb):
    bars = collections.defaultdict(list)
    for o, d, p in w: bars[int(o // bpb)].append(int(round((o % bpb) * 4)))
    pats = [tuple(sorted(set(bars.get(b, [])))) for b in range(8)]
    lab = {}; form = ""
    for pt in pats:
        if not pt: form += "-"; continue
        if pt not in lab: lab[pt] = "ABCDEFGH"[len(lab)]
        form += lab[pt]
    return [pt for pt in pats if pt], form

def tables():
    global _T
    if _T is None and os.path.exists(TABLES): _T = json.load(open(TABLES))
    return _T

def new_features(notes, bpb=4):
    w = F14._with_bpb(bpb, F13.window, notes)
    if len(w) < 12: return None
    on = np.array([x[0] for x in w]); du = np.array([x[1] for x in w]); p = np.array([x[2] for x in w], int)
    pc = (p % 12).tolist(); dq = np.round(du * 12).astype(int).tolist(); iv = np.clip(np.diff(p), -12, 12).tolist(); N = len(w); f = {}
    cp, cd, cj = collections.Counter(pc), collections.Counter(dq), collections.Counter(zip(pc, dq))
    f["inf_Hpc"] = _H(cp); f["inf_Hdur"] = _H(cd); f["inf_Hjoint"] = _H(cj)
    f["inf_ratio"] = _H(collections.Counter(iv)) / f["inf_Hpc"] if f["inf_Hpc"] > 0 else np.nan
    mi = f["inf_Hpc"] + f["inf_Hdur"] - f["inf_Hjoint"]; f["inf_mi"] = mi - (len(cp) - 1) * (len(cd) - 1) / (2 * N * math.log(2))
    Lp, Lr, Lj = strip_len(pc), strip_len(dq), strip_len(list(zip(pc, dq)))
    f["inf_nr_p"] = 1 - Lp / N; f["inf_nr_r"] = 1 - Lr / N; f["inf_nr_j"] = 1 - Lj / N; f["inf_nr_rmp"] = f["inf_nr_r"] - f["inf_nr_p"]
    f["inf_T"] = f["inf_Hjoint"] * Lj; f["inf_bpb"] = f["inf_Hjoint"] * N / (bpb * F13.BARS)
    T = tables(); key = str(bpb)
    if T and key in T:
        cells, form = cells_and_form(w, bpb); tc = T[key]["cells"]; Nc = T[key]["n_cells"]; V = len(tc) + 1
        f["blk_cell"] = float(np.mean([math.log((tc.get(F14_show(c, bpb), 0) + 1) / (Nc + V)) for c in cells])) if cells else np.nan
        tf = T[key]["forms"]; Nf = T[key]["n_forms"]; f["blk_form"] = math.log((tf.get(form, 0) + 1) / (Nf + len(tf) + 1))
        top5 = set(T[key]["top5"]); f["blk_plain"] = float(np.mean([F14_show(c, bpb) in top5 for c in cells])) if cells else np.nan
    else:
        for k in BLK: f[k] = np.nan
    return {k: (float(v) if v is not None and np.isfinite(v) else np.nan) for k, v in f.items()}

def F14_show(pt, bpb):
    s = ["."] * (bpb * 4)
    for i in pt:
        if i < len(s): s[i] = "x"
    return "".join(s)

def all_features(notes, tonic_pc, bpb=4):
    b = F14.all_features(notes, tonic_pc, bpb=bpb)
    if b is None: return None
    e = new_features(notes, bpb); b.update(e or {k: np.nan for k in NEW}); return b

from_hooktheory = F14.from_hooktheory
