"""Run 14 feature grammar = run 13's base features (features13.base, any beats-per-bar) + four new operator families.
No outcome is read here. New families (each computed on the same 8-bar window):
  beat circle (Fourier on the bar's 16th-note circle): bc1..bc4 = |DFT_k| of the onset histogram over the bar's positions, / onsets
  recurrence (RQA on the joint token interval:IOI): rqa_rr = share of token pairs that are equal; rqa_det = share of those
      recurrent pairs whose next tokens are also equal (determinism: recurrences that run on as lines)
  form (bar rhythms): form_p1, form_p2, form_p4 = share of bars whose onset pattern equals the bar 1, 2, 4 earlier
  contour: contour_rep3 = share of 3-grams of up/down/same seen earlier
Credit: Hooktheory via Sheet Sage (CC BY-NC-SA 3.0); Lakh MIDI / LPD (CC BY 4.0)."""
import os, sys, math, collections
import numpy as np
sys.path.insert(0, os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "run13", "experiments")))
import features13 as F13

NEW = ["bc1", "bc2", "bc3", "bc4", "rqa_rr", "rqa_det", "form_p1", "form_p2", "form_p4", "contour_rep3"]

def _with_bpb(bpb, fn, *a):
    old = F13.BPB; F13.BPB = bpb
    try: return fn(*a)
    finally: F13.BPB = old

def extra(notes, bpb=4):
    w = _with_bpb(bpb, F13.window, notes)
    if len(w) < 12: return None
    on = np.array([x[0] for x in w]); p = np.array([x[2] for x in w]); iv = np.diff(p); ioi = np.diff(on); f = {}
    S = bpb * F13.GRID; pos = np.round((on % bpb) * F13.GRID).astype(int) % S
    h = np.bincount(pos, minlength=S).astype(float); D = np.fft.fft(h) / h.sum()
    for k in range(1, 5): f[f"bc{k}"] = float(abs(D[k]))
    tok = list(zip(iv.tolist(), np.round(ioi * 12).astype(int).tolist())); n = len(tok)
    rec = det = 0
    for i in range(n):
        for j in range(i + 1, n):
            if tok[i] == tok[j]:
                rec += 1
                if i + 1 < n and j + 1 < n and tok[i + 1] == tok[j + 1]: det += 1
    f["rqa_rr"] = rec / (n * (n - 1) / 2) if n > 1 else np.nan; f["rqa_det"] = det / rec if rec else np.nan
    bars = collections.defaultdict(list)
    for o_ in on: bars[int(o_ // bpb)].append(round(float(o_ % bpb) * 12))
    keys = sorted(bars); pat = [tuple(bars[k]) for k in range(keys[0], keys[-1] + 1)]
    for L in (1, 2, 4): f[f"form_p{L}"] = float(np.mean([pat[i] == pat[i - L] for i in range(L, len(pat))])) if len(pat) > L else np.nan
    sg = np.sign(iv).astype(int).tolist(); f["contour_rep3"] = F13._rep_share(sg, 3)
    return {k: (float(v) if v is not None and np.isfinite(v) else np.nan) for k, v in f.items()}

def all_features(notes, tonic_pc, bpb=4):
    b = _with_bpb(bpb, F13.base, notes, tonic_pc)
    if b is None: return None
    e = extra(notes, bpb); b.update(e or {k: np.nan for k in NEW}); return b

def from_hooktheory(a, want_bpb):
    ms = a.get("meters") or [{"beats_per_bar": 4}]
    if (ms[0].get("beats_per_bar") or 4) != want_bpb: return None
    ks = a.get("keys") or []
    if not ks or ks[0].get("tonic_pitch_class") is None: return None
    ns = [(float(n["onset"]), float(n["offset"] - n["onset"]), 12 * (n.get("octave", 0) + 5) + n["pitch_class"]) for n in (a.get("melody") or [])
          if n.get("pitch_class") is not None and n["offset"] > n["onset"]]
    return ns, int(ks[0]["tonic_pitch_class"]) % 12
