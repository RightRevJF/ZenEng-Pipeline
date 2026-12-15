"""Test songs' check of FELT_LIFT (PR06 as fl.py codes it, luthier-v8-stage1 studies/information/PR06/fl.py), 15 Dec 2026.
Made-up sections only; no song read. felt() below is fl.felt's arithmetic, line for line, on plain note lists:
  h(S)  = median MIDI of S's stressed notes (all of S's notes if none are stressed)
  AL(S) = sum over every earlier note of w*midi / sum of w, w = 2**(-(age in s)/tau) * dur, age from the note's midpoint
  FL(S) = h(S) - AL(S)
A note is (midi, on, dur, stress) with on and dur in seconds."""
import statistics


def felt(sections, tau=20.0):
    out, past = [], []
    for name, notes in sections:
        st = [n for n in notes if n[3]] or notes
        h = statistics.median(n[0] for n in st); t0 = min(n[1] for n in notes)
        num = den = 0.0
        for m, on, d, s in past:
            w = 2 ** (-(t0 - (on + d / 2)) / tau) * d; num += w * m; den += w
        al = num / den if den else None
        out.append((name, h, al, None if al is None else round(h - al, 3)))
        past += notes
    return out


def line(pitches, stresses, t0, d=0.5):
    return [(p, t0 + i * d, d, s) for i, (p, s) in enumerate(zip(pitches, stresses))]


def song(blocks):
    secs, t = [], 0.0
    for name, ps, ss in blocks:
        n = line(ps, ss, t); secs.append((name, n)); t = n[-1][1] + n[-1][2]
    return secs


if __name__ == "__main__":
    P = [60, 64, 62, 67, 60, 64, 62, 67] * 2                      # a figure whose stressed notes are its high ones
    S_hi = [False, False, False, True] * 4                          # stress on 67
    S_lo = [True, False, False, False] * 4                          # stress on 60
    print("A. the refrain is the verse again, note for note, stress on its high notes:")
    for row in felt(song([("verse", P, S_hi), ("refrain", P, S_hi)])): print("  ", row)
    print("   the same with stress on its low notes:")
    for row in felt(song([("verse", P, S_lo), ("refrain", P, S_lo)])): print("  ", row)
    print("B. the refrain the same pitches as the verse, only the stresses moved up:")
    for row in felt(song([("verse", P, S_lo), ("refrain", P, S_hi)])): print("  ", row)
    print("C. a refrain a whole tone above the verse, stress on its low notes:")
    for row in felt(song([("verse", P, S_lo), ("refrain", [p + 2 for p in P], S_lo)])): print("  ", row)
