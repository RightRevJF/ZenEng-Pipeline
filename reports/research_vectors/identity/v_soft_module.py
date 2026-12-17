"""V_soft: section 13's V with each listener's pass read as a chance, so a single move can raise it (test songs ruled at
20:28 that a flat measure is void on the clone test; V's 0/1 form stood still). Research vectors, 16 Dec 2026, 20:4x ET.
Committed BEFORE any run, to be run after 07:00 on 17 Dec. No new constant:
  V_soft(x) = mean over the 30 listeners j of  NAMED_j(x) x F_j(HELD_j(x)),
  NAMED_j as in v_listeners_module (already a chance); F_j = the share of j's own 300-song world that x holds better than
  (the empirical distribution of HELD_j over j's world): "as easy to keep as what share of what j knows".
Listeners, worlds, memories, voices, V3 (of record) and V1 (control): exactly as v_listeners_module, same seeds.
Expected BEFORE any run (the contrast is the claim, as before):
  - not flat: the median climb takes 10 accepted steps or more (else void, by the yardstick's 20:28 rule);
  - V3's part spreads above V1's on intervals, durations and form; if not, "diversity ranks" is not shown;
  - the risk named before: V3's ends meet in one blend region (some steps, some leaps, some long notes); the families'
    profiles (stepwise intervals 1.91, leaping 5.42, long-note durations 1.77 against 0.98) are printed beside."""
import os, bisect, importlib.util
here = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("v", os.path.join(here, "v_listeners_module.py"))
v = importlib.util.module_from_spec(_s); _s.loader.exec_module(v)
ct = v.ct; MOVES = v.MOVES; G = v.G; STEPS = v.STEPS; CANDIDATES = v.CANDIDATES
def I(song):
    tot = 0.0
    for L in v.LISTENERS:
        tot += L.named(song) * bisect.bisect_left(L.world_held, L.held(song)) / len(L.world_held)
    return tot / len(v.LISTENERS)
