"""Law 3, leaps land on long notes (Listener, run 18; fixed as the Skeptic asked). Notes only; never run on real data by the Listener.

law3(songs) -> (R, landing_ratio, D)
  songs: list of (notes, beat_sec). notes is either one clip [(on_beats, dur_beats, midi_pitch), ...]
         or a list of clips [[(on, dur, pitch), ...], ...]; moves never cross a clip.
  Fixes:
   * leaps after rests: a move counts only inside a phrase: the gap before the landing note AND the gap after it
     (next onset minus the landing note's end) are both < 0.5 beat. Overlapping or zero IOIs are dropped.
   * beat_sec halving/doubling: D and the landing ratio are computed in beats, so they do not depend on beat_sec
     (tempo-free); only R uses seconds. Songs with beat_sec outside [0.25, 1.5] s are dropped from R.
     law3_R_band(songs) gives R with beat_sec halved and doubled, as a reading.
  Definitions: leap |i| >= 5 semitones, step |i| in {1, 2}; landing time tau = next onset - landing onset.
   R = P(tau_s < 0.25 | leap) / P(tau_s < 0.25 | step), pooled over songs.
   landing_ratio = median over songs (>= 3 leaps, >= 5 steps) of exp(D)   [tempo-free]
   D(song) = mean ln tau (leaps) - mean ln tau (steps), same songs.
Frozen prediction (written before any real-data run): median D 0.4, kill outside [0.2, 0.6]; landing ratio 1.5 [1.25, 2.0];
R <= 0.5 (reading; kill-as-reading if > 0.75 at both beat_sec halved and doubled).
"""
import math
import numpy as np

GAP, LEAP, STEPS, THR = 0.5, 5, (1, 2), 0.25

def _clips(notes):
    if not notes: return []
    return notes if isinstance(notes[0][0], (list, tuple)) else [notes]

def _moves(notes):
    """Yield (abs_interval, tau_beats) for within-phrase landings in each clip."""
    for clip in _clips(notes):
        c = sorted((float(o), float(d), int(p)) for o, d, p in clip)
        for j in range(1, len(c) - 1):
            (o0, d0, p0), (o1, d1, p1), (o2, _, _) = c[j - 1], c[j], c[j + 1]
            if o1 - (o0 + d0) >= GAP or o2 - (o1 + d1) >= GAP: continue      # after a rest / before a rest
            tau = o2 - o1
            if tau <= 0 or o1 - o0 <= 0: continue
            yield abs(p1 - p0), tau

def _R(songs, scale=1.0):
    nl = sl = nsm = ssm = 0
    for notes, bs in songs:
        if bs is None or not (0.25 <= bs <= 1.5): continue
        for a, tau in _moves(notes):
            short = tau * bs * scale < THR
            if a >= LEAP: nl += 1; sl += short
            elif a in STEPS: nsm += 1; ssm += short
    if nl == 0 or nsm == 0 or ssm == 0: return float("nan")
    return (sl / nl) / (ssm / nsm)

def law3(songs, min_leaps=3, min_steps=5):
    D = []
    for notes, bs in songs:
        L = [math.log(t) for a, t in _moves(notes) if a >= LEAP]
        S = [math.log(t) for a, t in _moves(notes) if a in STEPS]
        if len(L) >= min_leaps and len(S) >= min_steps: D.append(float(np.mean(L) - np.mean(S)))
    ratio = float(np.median(np.exp(D))) if D else float("nan")
    return _R(songs), ratio, D

def law3_R_band(songs):
    return _R(songs, 0.5), _R(songs, 2.0)

if __name__ == "__main__":   # toy melody only
    # eighth-note steps (0.5 beat) and leaps (|i| = 7) that land on a quarter (1 beat); a leap after a rest is ignored
    toy = [(0, .5, 60), (.5, .5, 62), (1, .5, 64), (1.5, 1, 71), (2.5, .5, 69), (3, .5, 67), (3.5, 1, 60), (4.5, .5, 62),
           (5, .5, 64), (5.5, .5, 65), (6, 1, 72), (7, .5, 71), (7.5, .5, 69), (8, .5, 67), (10, .5, 79), (10.5, .5, 77), (11, .5, 76)]
    songs = [(toy, 0.6), ([toy[:9], toy[9:]], 0.6)]
    R, ratio, D = law3(songs)
    print("R", R, "ratio", ratio, "D", D, "band", law3_R_band(songs))
    assert abs(ratio - 2.0) < 1e-9 and all(abs(d - math.log(2)) < 1e-9 for d in D)
    print("toy ok")
