"""NOT the module, and it does not touch it. A plain look at one song record before the exam's module reads it, so that
nothing the module would fill in silently goes unseen (formulas window, 19 Dec 2026, for judging research's rule file).

    from exam_check import told
    told(song)  ->  a list of plain sentences; an empty list means the record tells the module all eight things.

THE MODULE'S SILENT DEFAULTS (equations_join_nobar.py at be156c00; read from its code, not changed):
  - no "bpm": 120 beats a minute is assumed;
  - no "mode": major is assumed;
  - no "key" on a section: the song's key is used (right unless the section changes key);
  - no chord under a note (no "chords" for the section, a line with none, a gap, or a root of None): the note is read
    AS IF IT STOOD ON THE HOME CHORD. The harmony stream and the between stream are then flat at home there. This
    raises no error. A song with no chords at all is read on its tune alone and looks like any other reading;
  - one section only: the section scale drops out, and the listener loses the cuts that section ends give it. This is
    the "no sections" reading that test songs found false (damage 0.68);
  - a line is whatever the record says is a line; the bar is "beats" and nothing checks it against the notes.
"""


def told(song):
    out = []
    if "bpm" not in song:
        out.append("no tempo: 120 beats a minute will be assumed")
    if "mode" not in song:
        out.append("no mode: major will be assumed")
    if "key" not in song:
        out.append("no key: the module cannot read this record at all")
    if "beats" not in song:
        out.append("no bar length: the module cannot read this record at all")
    secs = song.get("sections") or []
    if len(secs) < 2:
        out.append(f"{len(secs)} section given: the section scale drops out and the listener loses its section cuts (the no-sections reading)")
    lines = sum(len(s.get("lines", [])) for s in secs)
    if secs and lines <= len(secs):
        out.append("one line a section: the line and the section are the same unit")
    sounding = bare = 0.0
    for s in secs:
        chords = s.get("chords") or [[] for _ in s.get("lines", [])]
        for ln, chs in zip(s.get("lines", []), list(chords) + [[]] * (len(s.get("lines", [])) - len(chords))):
            spans, a = [], 0.0
            for d, r in chs:
                spans.append((a, a + d, r)); a += d
            u = 0.0
            for d, m in ln:
                if m is not None:
                    sounding += d
                    r = next((rr for (a0, a1, rr) in spans if a0 - 1e-9 <= u < a1 - 1e-9), None)
                    if r is None:
                        bare += d
                u += d
    if sounding > 0 and bare > 0:
        out.append(f"no chord under {bare / sounding:.2f} of the sounding time: those notes will be read as if on the home chord")
    return out


if __name__ == "__main__":
    import copy
    import equations as E
    s = E.write("ABAB", 3)
    s["bpm"] = 120; s["mode"] = None
    print("a full record:", told(s))
    t = copy.deepcopy(s); del t["bpm"]; del t["mode"]
    for sec in t["sections"]:
        sec.pop("chords", None)
    t["sections"] = [{"lines": [ln for sec in t["sections"] for ln in sec["lines"]]}]
    for line in told(t):
        print("a stripped record:", line)
