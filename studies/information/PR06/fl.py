"""fl.py: PR06's felt lift, as its page writes it (PREDICTION.md). A study tool."""
import sys, os, json, gzip, statistics
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..", "..")
sys.path.insert(0, os.path.join(ROOT, "studies", "framework", "order_harmony")); import oh_measures as O


def load(p): return json.load(gzip.open(p)) if p.endswith(".gz") else json.load(open(p))


def felt(rec, key=None, turns=None, tau=20.0, same=False):
    """-> [(section, is_refrain, h, AL, FL)] in song order"""
    R = O.Rec(rec, key, turns); kinds = getattr(R, "kinds", {}) or {}      # reader mended before any reading: the printed records carry no "form" and name their tempo "qbpm"; the Gardener carries a tempo list
    t0_ = next((t for t in (rec.get("tempo") or []) if isinstance(t, dict) and t.get("from") == "start"), {}) if isinstance(rec.get("tempo"), list) else {}
    if rec.get("bpm"): sec_per_tick = 60.0 / rec["bpm"] / (18.0 if str(rec.get("metre", "")).startswith(("6/8", "9/8", "12/8")) else 12.0)
    else: sec_per_tick = 60.0 / (rec.get("qbpm") or t0_.get("quarter") or 90) / 12.0
    order = []; by = {}
    for n in R.notes:
        if n["sec"] not in by: by[n["sec"]] = []; order.append(n["sec"])
        by[n["sec"]].append(n)
    out = []
    for s in order:
        ns = by[s]; st = [n for n in ns if n.get("stress")] or ns; h = statistics.median(n["midi"] for n in st); t0 = min(n["on"] for n in ns)
        if same: h = sum(n["midi"] * n["dur"] for n in ns) / sum(n["dur"] for n in ns)      # 15 Dec 2026 (test songs' check A, FELT_LIFT_CHECK.md): h as first written is the median of the STRESSED notes and AL the mean of ALL earlier notes, so FL read a song's stress pattern as lift. same=True takes h as AL is taken: the duration-weighted mean of all the section's sung notes. The first form is kept so earlier readings can be reproduced.
        num = den = 0.0
        for n in R.notes:
            if n["on"] >= t0: break
            w = 2 ** (-((t0 - (n["on"] + n["dur"] / 2)) * sec_per_tick) / tau) * n["dur"]; num += w * n["midi"]; den += w
        al = num / den if den else None
        kd_ = (kinds.get(s) or "").lower(); ref = kd_ in ("refrain", "chorus") or s.lower().startswith(("refrain", "chorus", "last chorus", "final chorus", "last refrain", "final refrain"))      # mended after the first run: "Pre-chorus" had matched anywhere in the name (song 70); the rule says the sections the form calls refrain or chorus: by its kind, or by a name that begins so (the printed records carry names only)
        out.append((s, ref, h, al, None if al is None else h - al))
    return out


def cost(F, delta=1.0):
    c = 0.0; prev = None
    for s, ref, h, al, fl in F:
        if not ref or fl is None: continue
        c += max(0.0, delta - fl)
        if prev is not None: c += max(0.0, (prev - delta) - fl)
        prev = fl
    return c
