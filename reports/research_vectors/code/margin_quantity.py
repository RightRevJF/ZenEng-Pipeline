"""MARGIN: FRAMEWORK v21's movable terms as one quantity computable from a record (research vectors, 16 Dec 2026).

With every cue sound, FRAMEWORK's HELD is CARRY, read at every scale (M2, M3). So the one quantity is
    MARGIN = CARRY_SCALES = mean over slot lengths of 2, 4 and 8 bars of CARRY at that length,
each CARRY read at every bar phase of its grid (the larger reading), sung slots only, at R = 7 days after one hearing,
at both of Pavlik and Anderson's fitted sets (reported apart; a pair is read only where both agree in sign).

What it carries of v21's movable terms:
  - each unit's count toward n*, at every scale ......... in CARRY_SCALES (M2, M3)
  - the order of sections (span; gaps) .................. in CARRY_SCALES (onset times in seconds)
  - varied returns (exact before n*, variation past it) .. CARRY reads exact types; CARRY_NEAR (one changed note merged)
                                                            is printed beside, since the partial-matching constant is not fixed
  - the title's setup kept (F5, anticipation) ........... NOT in MARGIN: no common unit with HELD is derived. I4's LEAD share
                                                            is printed beside when the title and i4_lead.py are supplied

Inputs: notes as (onset_beats, duration_beats, midi) of the sung line; beats a bar; quarter-note bpm (if the record has none,
bpm = 100, stated, and the reading repeated at 70 and 130). Constants and sources: m1_spacing_optimum.py (Pavlik and Anderson
2005: a 0.167, c 0.232, s 0.252, tau -0.669, h 0.031; Glenberg refit a 0.104, c 0.374, s 0.4); scales 2, 4, 8 bars and
R = 7 days fixed in M2 and M3 before any reading.

What a record cannot yet supply (said, not filled): the partial-matching penalty; a common unit for anticipation and HELD;
P(decoded)'s five loss constants (they matter only for songs that fail a cue, and MARGIN is printed only once the floors pass).
"""
import importlib.util, os, sys
_here = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("m2r", os.path.join(_here, "m2_carry_from_notes.py"))
m2r = importlib.util.module_from_spec(_s); _s.loader.exec_module(m2r)
SCALES = (2, 4, 8)


def margin(notes, beats_per_bar, bpm=None, R_days=7):
    stated = bpm is None
    bpm = 100.0 if stated else bpm
    out = {"bpm": bpm, "bpm_stated": stated}
    for name, P in m2r.m1.SETS.items():
        per = {b: m2r.carry(notes, beats_per_bar, bpm, P, R_days, bars_per_slot=b)[0] for b in SCALES}
        out[name] = {"MARGIN": sum(per.values()) / len(per), "per_scale": per,
                     "CARRY_NEAR_2bar": m2r.carry(notes, beats_per_bar, bpm, P, R_days, near=True)[0]}
        if stated:
            out[name]["MARGIN_at_70_130"] = tuple(
                sum(m2r.carry(notes, beats_per_bar, t, P, R_days, bars_per_slot=b)[0] for b in SCALES) / len(SCALES)
                for t in (70.0, 130.0))
    return out


def notes_from_record(rec):
    """The sung line of an engine record, for MARGIN (added 16 Dec 09:5x, before any P12 reading; shapes only were looked at).
    Two record shapes are on the bench. Times are in twelfths of a quarter note in both.
      A (songs 52, 54, 55): rec["lead"] notes; beats a bar = bars[0]["len"] / 12; rec["qbpm"] is a QUARTER-note tempo
        (checked: end / 12 * 60 / qbpm = rec["seconds"]).
      B (song 76, both Gardeners): rec["melody"]["notes"]; beats a bar = rec["bar"] / 12. Tempo: the first "quarter" in
        rec["tempo"] if given; else rec["bpm"], which in a compound metre (6/8, 9/8, 12/8) is a DOTTED-quarter tempo
        (song 76: bpm 60 read as quarters gives 330 s, its own kept length is 220 s, so quarter = 1.5 x bpm).
    Tempo changes inside a song (the Gardeners' broadening) are not followed: the first tempo is used, and said.
    Returns (notes, beats_per_bar, quarter_bpm, said)."""
    said = []
    if "lead" in rec:
        notes = [(n["on"] / 12, n["dur"] / 12, n["midi"]) for n in rec["lead"]]
        lens = {b["len"] for b in rec["bars"]}
        if len(lens) > 1:
            said.append("bar lengths vary %s; the first is used" % sorted(lens))
        bpb = rec["bars"][0]["len"] / 12; bpm = float(rec["qbpm"])
        if "seconds" in rec and abs(rec["end"] / 12 * 60 / bpm - rec["seconds"]) > 1:
            said.append("qbpm does not give the record's seconds")
    else:
        notes = [(n["on"] / 12, n["dur"] / 12, n["midi"]) for n in rec["melody"]["notes"]]
        bpb = rec["bar"] / 12
        q = [t["quarter"] for t in rec.get("tempo", []) if "quarter" in t]
        if q:
            bpm = float(q[0])
            if len(set(q)) > 1:
                said.append("tempo changes %s not followed; the first is used" % q)
        else:
            top, bot = (int(x) for x in rec.get("metre", "4/4").split("/"))
            compound = bot == 8 and top % 3 == 0
            bpm = float(rec["bpm"]) * (1.5 if compound else 1.0)
            if compound:
                said.append("bpm read as a dotted-quarter tempo (metre %s)" % rec["metre"])
    notes.sort()
    return notes, bpb, bpm, said


def lead_share(i4_dir, records_notes, title):
    """Optional print: I4's LEAD share, from test songs' i4_lead.py (luthier-v8-stage1: studies/invariance)."""
    sys.path.insert(0, i4_dir)
    import i4_lead
    return i4_lead.song_lead(records_notes, title)["LEAD"]


# ---------------------------------------------------------------------------------------------- self-test (made-up only)
def _figs():
    base = [[(1, 0), (1, 2), (1, 2), (1, -1), (2, -1), (2, 0)], [(1, 0), (1, -2), (2, 0), (1, 3), (1, 1), (2, -2)],
            [(2, 0), (1, 5), (1, -1), (1, -2), (1, -1), (2, 0)], [(1, 0), (2, 4), (1, -2), (2, -1), (2, 1)]]
    return base + [[(1, 0), (1, k % 5 - 2), (2, (k * 3) % 7 - 3), (2, 1), (2, -1)] for k in range(3, 40)]


def _song(form, chorus_pat):
    figs = _figs(); cells = []
    for sec in form:
        if sec == "C":
            cells += [(figs[j], 0) for j in chorus_pat]
        elif sec == "V":
            cells += [(figs[4 + j], 0) for j in range(4)]
        else:
            cells += [(figs[8 + j], 0) for j in range(4)]
    return m2r._line(cells)


def selftest():
    ok = 0
    # 1. the margin pair: a chorus sung 5 times, lines A B C D read above A A B A, at both fitted sets
    a = margin(_song("VCVCVCBCC", (0, 1, 2, 3)), 4, 120)
    b = margin(_song("VCVCVCBCC", (0, 0, 1, 0)), 4, 120)
    t1 = all(a[n]["MARGIN"] > b[n]["MARGIN"] for n in m2r.m1.SETS)
    ok += t1; print("1 ABCD > AABA at 5 choruses, both sets:", t1, {n: (round(a[n]["MARGIN"], 4), round(b[n]["MARGIN"], 4)) for n in a if n in m2r.m1.SETS})
    # 2. a sung-twice chorus: inner repetition no longer costs at the first set (the crossing)
    a2 = margin(_song("VCVC", (0, 1, 2, 3)), 4, 120); b2 = margin(_song("VCVC", (0, 0, 1, 0)), 4, 120)
    t2 = b2["PA2005"]["MARGIN"] >= a2["PA2005"]["MARGIN"] * 0.99
    ok += t2; print("2 at 2 choruses AABA not below ABCD by more than 1% (first set):", t2, round(a2["PA2005"]["MARGIN"], 4), round(b2["PA2005"]["MARGIN"], 4))
    # 3. no tempo given: the stated default and its band are printed
    c = margin(_song("VCVCBCC", (0, 1, 2, 3)), 4)
    t3 = c["bpm_stated"] and "MARGIN_at_70_130" in c["PA2005"]
    ok += t3; print("3 default tempo stated with its band:", t3)
    print(f"selftest {ok} of 3")
    return ok == 3


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--shape":   # shapes only: notes, beats a bar, tempo; never MARGIN
        import gzip, json
        for f in sys.argv[2:]:
            r = json.load(gzip.open(f) if f.endswith(".gz") else open(f))
            nts, bpb, bpm, said = notes_from_record(r)
            print(os.path.basename(f), len(nts), "notes;", bpb, "beats a bar; quarter =", bpm, ";", "; ".join(said) or "-")
        sys.exit(0)
    sys.exit(0 if selftest() else 1)
