"""𝒥 (EQUATIONS §2g), research vectors, as a module for test songs' path yardstick: P(song) -> float.
Written and frozen 17 Dec 2026 ~21:20 ET, BEFORE any reading on the yardstick or the probes. Its author does not read it
(rule of 13 Dec, a fourth form); test songs read it first. Made-up songs only. Song: path_test's form (key, beats,
sections with lines of (dur, midi or None) and chords of (beats, root degree 0..6 or None)).

ONE listener, one joint model factored once:  Q(S) = Q1(unit labels) * prod_k Q0(notes of u_k | label u_k, past)
  closes (F1's cues): the last sounding note of each line (the words' line ends); or a note that is lengthened
      (>= 1.5 x the song's median note length, or followed by a rest) AND a home-triad degree (0, 4, 7 semitones above
      home) AND on beat 1 or the half-bar
  unit  = the notes from after one close to the next close, inclusive; label = the tuple of (pitch above home mod 12,
          length, chord root) of its notes (matter: tune, rhythm and harmony together)
  Q1    = Chinese-restaurant base (a heard label by its faded count, a new one by 1) blended up through contexts of the
          previous 1 and 2 labels (escape kappa = 0.5); counts fade by exp(-1/16) a unit
  Q0    = within a unit whose label is held (faded count c > 0.05): (c * [the label's note] + 0.5 * style) / (c + 0.5);
          otherwise style alone. style(y | prev) proportional to Krumhansl-Kessler major at y (home known) times
          exp(-|interval| / 2 semitones)
  J1    = sum over units of log2 Q1(next label | through u_k) / Q1(next label | before u_k)     (W1 = one unit)
  J0|1  = sum over notes of log2 Q0(the next <= 2 notes of its own unit | through x) / Q0(same | before x)
  P     = (J1 + J0|1) / D, D = the sounding length in beats
Constants as EQUATIONS part 8 names them; nothing fitted; none chosen after any reading.

Expected BEFORE any reading (so it can be wrong):
  T1 sections shuffled, T2 lines shuffled: met (the order of labels is what J1 reads).
  T3 backwards: met, but smaller than T1: line ends still close both ways; only closes inside lines and J0|1 turn.
  T4 harmony re-chosen, T5 harmony all home: met through the labels (chords are matter); T5 may RAISE P (more returns).
  T6 rhythm re-dealt: met (lengths are in the labels, and in the closes).
  T7, T8: exact (pitch above home; rests make no units and D counts sounding beats).
  T9 not a count of returns: AT RISK, the likeliest failure. J1 rises with returns that foretell. Expected met only
      if the twins' new pitches change which labels return.
  T10 gross damage lowers it: met on most songs, not every one (damage breaks returns; a song with few returns has
      little to lose).
  T11 clone test: AT RISK on form and section order. Pushed, P asks for units that return and foretell their
      followers, so A B A B-like runs may take over. Expected 3 or 4 marks of 5.
  Probes (counterexamples.py): vamp and two_chord LOW once learned (a loop foretells nothing new);
      noise lowest; nursery above its retro; through-composed low (no unit returns); ends_away below nursery;
      tempo pair equal (per beat)."""
import math
import numpy as np

KK = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88]); KK = KK / KK.sum()
PROX = np.exp(-np.array([min(d, 12 - d) for d in range(12)]) / 2.0)
STY = np.array([KK * np.roll(PROX, p) for p in range(12)]); STY = STY / STY.sum(1, keepdims=True)
FADE1, KAPPA1, KAPPA0 = math.exp(-1 / 16), 0.5, 0.5
TRIAD = {0, 4, 7}


def _tokens(song):
    key, beats = song["key"], song["beats"]
    notes, t = [], 0.0
    for sec in song["sections"]:
        for ln, chs in zip(sec["lines"], sec.get("chords", [[]] * len(sec["lines"]))):
            bounds, a = [], 0.0
            for d, r in chs: bounds.append((a, a + d, r)); a += d
            u, line = 0.0, []
            for d, m in ln:
                if m is None:
                    if line: line[-1]["rest_after"] = True
                else:
                    r = next((rr for (a0, a1, rr) in bounds if a0 - 1e-9 <= u < a1 - 1e-9), None)
                    line.append({"pc": (m - 60 - key) % 12, "d": d, "r": -1 if r is None else r,
                                 "on": (t + u) % beats, "rest_after": False})
                u += d
            t += u
            if line: line[-1]["line_end"] = True
            notes += line
    return notes, beats


def _units(notes, beats):
    if not notes: return []
    med = float(np.median([n["d"] for n in notes]))
    us, cur = [], []
    for n in notes:
        cur.append(n)
        strong = min(n["on"] % beats, beats - n["on"] % beats) < 1e-6 or abs(n["on"] % beats - beats / 2) < 1e-6
        if n.get("line_end") or ((n["d"] >= 1.5 * med or n["rest_after"]) and n["pc"] in TRIAD and strong):
            us.append(cur); cur = []
    return us


def _label(u): return tuple((n["pc"], n["d"], n["r"]) for n in u)


class _Q1:
    def __init__(self): self.base, self.ctx = {}, {}
    def dist(self, hist):
        N = sum(self.base.values())
        p = {a: c / (N + 1) for a, c in self.base.items()}; p["NEW"] = 1 / (N + 1)
        for n in (1, 2):
            if len(hist) >= n:
                c = self.ctx.get(tuple(hist[-n:]))
                if c:
                    M = sum(c.values()); p = {a: (c.get(a, 0) + KAPPA1 * p[a]) / (M + KAPPA1) for a in p}
        return p
    def prob(self, hist, nxt):
        p = self.dist(hist); return p[nxt] if nxt in p else p["NEW"]
    def learn(self, hist, lab):
        for d in [self.base] + list(self.ctx.values()):
            for a in d: d[a] *= FADE1
        self.base[lab] = self.base.get(lab, 0) + 1
        for n in (1, 2):
            if len(hist) >= n: self.ctx.setdefault(tuple(hist[-n:]), {}); c = self.ctx[tuple(hist[-n:])]; c[lab] = c.get(lab, 0) + 1


def _q0(prev, pos, held, c):
    s = STY[prev]
    if held is None or c <= 0.05 or pos >= len(held): return s
    one = np.zeros(12); one[held[pos][0]] = 1.0
    return (c * one + KAPPA0 * s) / (c + KAPPA0)


def P(song):
    notes, beats = _tokens(song)
    us = _units(notes, beats)
    D = sum(n["d"] for n in notes)
    if not us or D <= 0: return 0.0
    labs = [_label(u) for u in us]
    q1 = _Q1(); hist = []; J1 = 0.0; J0 = 0.0; prev_pc = 0
    for k, u in enumerate(us):
        lab = labs[k]
        # J1: what u_k foretells about the next label
        if k + 1 < len(us):
            nxt = labs[k + 1]
            # the 'new' token is the same token whether or not this unit is new (so a new unit is not paid as a return)
            p_after = q1.prob(hist + [lab if lab in q1.base else "NEW"], nxt if nxt in q1.base or nxt == lab else "NEW")
            dist = q1.dist(hist); p_before = 0.0
            for a, pa in dist.items():
                p_before += pa * q1.prob(hist + [a], nxt if nxt in q1.base or nxt == lab else "NEW")
            J1 += math.log2(max(p_after, 1e-300) / max(p_before, 1e-300))
        # J0|1: notes within the unit, given its label
        c = q1.base.get(lab, 0.0); held = lab if c > 0.05 else None
        pcs = [n["pc"] for n in u]
        prv = prev_pc
        for j in range(len(pcs) - 1):
            fut = pcs[j + 1:j + 3]
            def pfut(x):
                pr, pp = 1.0, x
                for i, y in enumerate(fut):
                    pr *= _q0(pp, j + 1 + i, held, c)[y]; pp = y
                return pr
            qx = _q0(prv, j, held, c)
            p_after = pfut(pcs[j]); p_before = float(sum(qx[x] * pfut(x) for x in range(12)))
            J0 += math.log2(max(p_after, 1e-300) / max(p_before, 1e-300))
            prv = pcs[j]
        prev_pc = pcs[-1]
        q1.learn(hist, lab); hist.append(lab)
    return (J1 + J0) / D
