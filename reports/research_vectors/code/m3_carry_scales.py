"""M3's quantity: CARRY read at every scale of the song's hierarchy (2-, 4- and 8-bar slots), and their mean.
Built on M2's reader (m2_carry_from_notes.py) with all bar phases of each slot grid. Selftest on made-up songs only.
"""
import importlib.util, os, sys
_here = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("m2r", os.path.join(_here, "m2_carry_from_notes.py"))
m2r = importlib.util.module_from_spec(_s); _s.loader.exec_module(m2r)
SCALES = (2, 4, 8)   # bars a slot: line, half-section, section; stated before any reading


def carry_scales(notes, beats_per_bar, bpm, P, R_days=7):
    per = {b: m2r.carry(notes, beats_per_bar, bpm, P, R_days, bars_per_slot=b)[0] for b in SCALES}
    return sum(per.values()) / len(per), per


def _figs():
    base = [[(1, 0), (1, 2), (1, 2), (1, -1), (2, -1), (2, 0)], [(1, 0), (1, -2), (2, 0), (1, 3), (1, 1), (2, -2)],
            [(2, 0), (1, 5), (1, -1), (1, -2), (1, -1), (2, 0)], [(1, 0), (2, 4), (1, -2), (2, -1), (2, 1)]]
    more = [[(1, 0), (1, k % 5 - 2), (2, (k * 3) % 7 - 3), (2, 1), (2, -1)] for k in range(3, 60)]
    return base + more


def _song(sections, line_pattern):
    """sections: section-type label per section; each section is 4 two-bar lines; line_pattern: 4 labels."""
    figs = _figs(); cells = []
    for s in sections:
        for j in line_pattern:
            cells.append((figs[4 * s + j], 0))
    return m2r._line(cells)


def selftest():
    P = m2r.m1.SETS["PA2005"]; G = m2r.m1.SETS["Glenberg"]
    alt = [i % 2 for i in range(12)]
    a = _song(alt, [0, 1, 2, 3]); b = _song(alt, [0, 0, 1, 0]); c = _song([0] * 12, [0, 0, 0, 0]); d = _song(list(range(12)), [0, 1, 2, 3])
    ok = 0
    for name, S in (("PA2005", P), ("Glenberg", G)):
        ra, rb, rc, rd = (carry_scales(x, 4, 120, S)[0] for x in (a, b, c, d))
        t = ra > rb and ra > rc and ra > rd
        ok += t
        print(f"{name}: two section types with distinct lines {ra:.3f} > the same with AABA lines {rb:.3f}, "
              f"> one line throughout {rc:.3f}, > twelve distinct sections {rd:.3f}: {t}")
    print(f"selftest {ok} of 2")
    return ok == 2


if __name__ == "__main__":
    sys.exit(0 if selftest() else 1)
