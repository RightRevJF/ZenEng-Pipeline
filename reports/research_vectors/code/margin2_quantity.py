"""MARGIN2: the mended MARGIN reader (research vectors, 16 Dec 2026, 11:2x). Rule: rules/MARGIN2_RULE.md, committed with
this file before any copy is read with it. MARGIN (margin_quantity.py) and P12's reading of 10:28 stand as they were.

Why mended (math_checks/MARGIN_V3_CONTROL.md): MARGIN cut slots by the bar grid, so a slot could straddle a section seam and
carry the step into a section from the one before; and each scale took the best of its bar phases, so one broken match
dropped a whole scale. A transposed refrain moved it 14.8%.

The mend, two changes and nothing else:
  1. Slots are anchored to sections. Each run of sung notes with one section label (as the record labels them; a pickup
     goes with its section) is cut into slots of b bars from its own first sung note. A section's last slot ends at
     b bars or at the next section's first sung note, whichever is sooner. A slot's type is (its length, its notes'
     onsets and durations from the slot's start, its intervals); so no type holds a step across a seam.
  2. No phases. The grid is fixed by the sections, so there is one reading at each scale; nothing is maximised.
Everything else is MARGIN's: scales 2, 4 and 8 bars, their mean; sung slots weighted by length; ACT-R recall R = 7 days
after one hearing (m1_spacing_optimum.py); both fitted sets apart; CARRY_NEAR (one changed note merged) printed beside.
Times are taken from the first sung note, so silence before it changes nothing.

Inputs: notes as (onset_beats, duration_beats, midi, section_label), quarter-note beats; beats a bar; quarter bpm.
"""
import importlib.util, os, sys
_here = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("m2r", os.path.join(_here, "m2_carry_from_notes.py"))
m2r = importlib.util.module_from_spec(_s); _s.loader.exec_module(m2r)
m1 = m2r.m1
SCALES = (2, 4, 8)


def section_slots(notes, beats_per_bar, bars_per_slot):
    notes = sorted(notes)
    o0 = notes[0][0]
    rel = [(round(o - o0, 6), round(d, 6), p, s) for o, d, p, s in notes]
    runs = []
    for n in rel:
        if runs and runs[-1][0] == n[3]:
            runs[-1][1].append(n)
        else:
            runs.append((n[3], [n]))
    L = beats_per_bar * bars_per_slot
    out = []
    for k, (_, ns) in enumerate(runs):
        start = ns[0][0]
        sec_end = runs[k + 1][1][0][0] if k + 1 < len(runs) else max(o + d for o, d, _, _ in ns)
        while start < sec_end - 1e-9:
            stop = min(round(start + L, 6), sec_end)
            inside = [x for x in ns if start - 1e-9 <= x[0] < stop - 1e-9]
            if inside:
                content = (round(stop - start, 6), tuple((round(o - start, 6), d) for o, d, _, _ in inside),
                           tuple(b[2] - a[2] for a, b in zip(inside, inside[1:])))
                out.append((start, stop - start, content))
            start = stop
    return out


def _near2(a, b):
    return a[0] == b[0] and m2r._near((a[1], a[2]), (b[1], b[2]))


def carry2(notes, beats_per_bar, bpm, P, R_days=7, near=False, bars_per_slot=2):
    sec = 60.0 / bpm
    sl = section_slots(notes, beats_per_bar, bars_per_slot)
    types, label = [], []
    for _, _, c in sl:
        for j, t in enumerate(types):
            if c == t or (near and _near2(c, t)):
                label.append(j); break
        else:
            types.append(c); label.append(len(types) - 1)
    D = max(s + L for s, L, _ in sl) * sec
    on = {}
    for (s, _, _), j in zip(sl, label):
        on.setdefault(j, []).append(s * sec)
    p = {j: m1.recall(m1.activation_after(ts, D, R_days, P), P) for j, ts in on.items()}
    return sum(L * p[j] for (_, L, _), j in zip(sl, label)) / sum(L for _, L, _ in sl), label


def margin2(notes, beats_per_bar, bpm=None, R_days=7):
    stated = bpm is None
    bpm = 100.0 if stated else bpm
    out = {"bpm": bpm, "bpm_stated": stated}
    for name, P in m1.SETS.items():
        per = {b: carry2(notes, beats_per_bar, bpm, P, R_days, bars_per_slot=b)[0] for b in SCALES}
        out[name] = {"MARGIN2": sum(per.values()) / len(per), "per_scale": per,
                     "CARRY2_NEAR_2bar": carry2(notes, beats_per_bar, bpm, P, R_days, near=True)[0]}
    return out


def notes_from_record(rec):
    """As margin_quantity.notes_from_record (both record shapes; 6/8 bpm in the second shape is dotted-quarter), with
    each note's section label kept."""
    _s2 = importlib.util.spec_from_file_location("mq", os.path.join(_here, "margin_quantity.py"))
    mq = importlib.util.module_from_spec(_s2); _s2.loader.exec_module(mq)
    _, bpb, bpm, said = mq.notes_from_record(rec)
    src = rec["lead"] if "lead" in rec else rec["melody"]["notes"]
    return sorted((n["on"] / 12, n["dur"] / 12, n["midi"], n["sec"]) for n in src), bpb, bpm, said


# ---------------------------------------------------------------------------------------------- self-test (made-up only)
def _song(form, chorus_pat, pickup=False, shift=None, pad_beats=0, vary=None):
    """form letters V, C, B; 4/4; each section 4 lines of 2-bar figures; a 2-bar rest after each section.
    pickup: each chorus begins with one eighth-note pickup in the bar before it (labelled with the chorus).
    shift: {chorus hearing index: semitones} transposes that hearing whole, pickup included.
    vary: {chorus hearing index: steps} moves each line's last note of that hearing."""
    figs = _figs()
    notes, t, ch = [], float(pad_beats), -1
    for si, sec in enumerate(form):
        label = f"{sec}{si}"
        if sec == "C":
            ch += 1; pat = [figs[j] for j in chorus_pat]
        elif sec == "V":
            pat = [figs[4 + j] for j in range(4)]
        else:
            pat = [figs[8 + j] for j in range(4)]
        tr = (shift or {}).get(ch, 0) if sec == "C" else 0
        if sec == "C" and pickup:
            notes.append((t - 0.5, 0.5, 58 + tr, label))
        for li, cell in enumerate(pat):
            p = 60 + tr; tt = t
            line = []
            for d, step in cell:
                p += step; line.append([tt, d, p, label]); tt += d
            if sec == "C" and vary and ch in vary:
                line[-1][2] += vary[ch]
            notes += [tuple(x) for x in line]
            t += 8
        t += 8
    return notes


def _figs():
    base = [[(1, 0), (1, 2), (1, 2), (1, -1), (2, -1), (2, 0)], [(1, 0), (1, -2), (2, 0), (1, 3), (1, 1), (2, -2)],
            [(2, 0), (1, 5), (1, -1), (1, -2), (1, -1), (2, 0)], [(1, 0), (2, 4), (1, -2), (2, -1), (2, 1)]]
    return base + [[(1, 0), (1, k % 5 - 2), (2, (k * 3) % 7 - 3), (2, 1), (2, -1)] for k in range(3, 40)]


def selftest():
    ok = 0; n = 0
    def ck(name, cond, detail=""):
        nonlocal ok, n
        n += 1; ok += bool(cond); print(f"{n} {name}: {bool(cond)} {detail}")
    F = "VCVCVCBCC"
    base = _song(F, (0, 1, 2, 3), pickup=True)
    m0 = margin2(base, 4, 120)
    pad = margin2(_song(F, (0, 1, 2, 3), pickup=True, pad_beats=4), 4, 120)
    ck("a bar of silence first reads exactly the same", all(m0[s]["MARGIN2"] == pad[s]["MARGIN2"] for s in m1.SETS))
    tr = margin2(_song(F, (0, 1, 2, 3), pickup=True, shift={1: 2}), 4, 120)
    ck("a chorus hearing transposed whole, pickup with it, reads exactly the same",
       all(m0[s]["MARGIN2"] == tr[s]["MARGIN2"] for s in m1.SETS))
    import margin_quantity as mq
    strip = lambda ns: [(o, d, p) for o, d, p, _ in ns]
    a_old = mq.margin(strip(_song(F, (0, 1, 2, 3), pickup=True)), 4, 120)
    b_old = mq.margin(strip(_song(F, (0, 1, 2, 3), pickup=True, shift={1: 2})), 4, 120)
    print("   old reader on the same transposition:", {s: round(b_old[s]["MARGIN"] / a_old[s]["MARGIN"] - 1, 4) for s in m1.SETS})
    split = margin2(_song(F, (0, 1, 2, 3), pickup=True, vary={1: 1, 2: -1, 3: 2, 4: -2}), 4, 120)
    ck("each chorus hearing varied differently lowers it, both sets",
       all(split[s]["MARGIN2"] < m0[s]["MARGIN2"] for s in m1.SETS),
       {s: round(split[s]["MARGIN2"] / m0[s]["MARGIN2"] - 1, 4) for s in m1.SETS})
    a = margin2(_song(F, (0, 1, 2, 3)), 4, 120); b = margin2(_song(F, (0, 0, 1, 0)), 4, 120)
    ck("A B C D above A A B A at 5 choruses, both sets", all(a[s]["MARGIN2"] > b[s]["MARGIN2"] for s in m1.SETS),
       {s: round(b[s]["MARGIN2"] / a[s]["MARGIN2"] - 1, 4) for s in m1.SETS})
    print(f"selftest {ok} of {n}")
    return ok == n


if __name__ == "__main__":
    sys.path.insert(0, _here)
    if len(sys.argv) > 1 and sys.argv[1] == "--shape":
        import gzip, json
        for f in sys.argv[2:]:
            r = json.load(gzip.open(f) if f.endswith(".gz") else open(f))
            ns, bpb, bpm, said = notes_from_record(r)
            print(os.path.basename(f), len(ns), "notes;", len({x[3] for x in ns}), "section labels;", bpb, bpm, "; ".join(said) or "-")
        sys.exit(0)
    sys.exit(0 if selftest() else 1)
