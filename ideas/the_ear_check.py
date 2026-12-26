"""Research vectors, Job B, 24 Dec: the ear joined (the system's one lack). Three joins, nothing fitted:
 1. the rest r of each song, found by formulas' IDEA_where_it_rests, read off MY open load: rho(y) = the mean, weighted
    by length, of the groups still open just after each note of pitch y; r = least rho; kappa = mean - rho(r).
 2. each pitch's cost against r by test songs' K0: h = log2(p*q) of the simplest ratio within 20 cents.
 3. the shortest account re-priced by the ear: a first-heard note costs h(note, r) bits (not a flat 3); a transposed
    return costs the pointer (2) plus h of its transposition.
TOLD: scale steps map to the major scale's semitones (0 2 4 5 7 9 11), and octaves are folded (octave equivalence)."""
import math, importlib.util
spec = importlib.util.spec_from_file_location("phc", "/tmp/phc.py"); phc = importlib.util.module_from_spec(spec); spec.loader.exec_module(phc)
from one_page_check import song1, song2, steps
from open_load import load, lines_of
MAJ = [0, 2, 4, 5, 7, 9, 11]
semi = lambda k: 12 * ((k - 1) // 7) + MAJ[(k - 1) % 7]
def h(a, b):
    d = abs(semi(a) - semi(b)) % 12
    return phc.H[d]
def ear(song, name):
    L, T = lines_of(song); o, stz, *_ = load(song)
    groups = [(s, c) for s, e, c, cue, cl in o] + stz
    notes = [n for ln, r in L for n in ln]
    rho, wt = {}, {}
    for on, d, p in notes:
        t = on + d - 1e-9                                       # just after the note has sounded
        op = sum(1 for s, c in groups if s <= t < c)
        rho[p] = rho.get(p, 0) + op * d; wt[p] = wt.get(p, 0) + d
    rho = {p: rho[p] / wt[p] for p in rho}
    mean = sum(rho[p] * wt[p] for p in rho) / sum(wt.values())
    r = min(rho, key=lambda p: (rho[p], p)); kap = mean - rho[r]; last = notes[-1][2]
    print(f"######## {name}")
    print("  rho by pitch: " + ", ".join(f"{p}: {rho[p]:.2f}" for p in sorted(rho)))
    print(f"  rest r = {r} (kappa {kap:.2f}); last note {last}: {'on its rest' if last == r else f'{abs(semi(last) - semi(r))} semitones off'}")
    rb, wb = {}, {}                                              # the same, taught before the last note (formulas' rule:
    for on, d, p in notes[:-1]:                                  # a one-way listener judges the stop by what came before)
        op = sum(1 for s, c in groups if s <= on + d - 1e-9 < c); rb[p] = rb.get(p, 0) + op * d; wb[p] = wb.get(p, 0) + d
    rb = {p: rb[p] / wb[p] for p in rb}; r2 = min(rb, key=lambda p: (rb[p], p))
    k2 = sum(rb[p] * wb[p] for p in rb) / sum(wb.values()) - rb[r2]
    print(f"  rest taught before the last note = {r2} (kappa {k2:.2f}); the last note {last}: {'on it' if last == r2 else 'off it'}")
    seen, acc, flat = [], 0.0, 0
    for ln, rr in L:
        sh = steps(ln) + tuple(x[1] for x in ln)
        if sh in [q for q, _ in seen]:
            p0 = [q0 for q, q0 in seen if q == sh][0]
            acc += 2 + h(ln[0][2], p0)
        else:
            acc += sum(h(p, r) for _, _, p in ln)
        seen.append((sh, ln[0][2])); flat += 3 * len(ln)
    print(f"  ear-priced account: {acc:.1f} bits; literal by the ear {sum(h(p, r) for _, _, p in notes):.1f}; mean h a note {sum(h(p, r) for _, _, p in notes)/len(notes):.2f}")
if __name__ == "__main__":
    ear(song1, "song 1"); ear(song2, "song 2")
