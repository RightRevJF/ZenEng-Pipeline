"""Statement B's exam: one Hooktheory song (all its annotated clips) written as a record for the exam's module
(reports/formulas/code/equations_join_nobar.py on branch formulas at be156c004fc83343a284dfac14141b006fc676a5), in the form
reports/formulas/MODULE_FOR_THE_EXAM.md (formulas at 63c9573c) gives. Written 19 Dec 2026 before any song was converted.

Every gap-filling choice is a rule of COUNT_RULE.md, section 2, and is listed there; nothing here is tuned on any song.
The record carries no title, artist or id (blinding): the caller keeps those apart.

    rec, why = record(clips)   # clips: Hooktheory clip dicts of ONE song; why: [] if examinable, else the reasons (rule 3)
"""
import json
import statistics

MAJOR = [0, 2, 4, 5, 7, 9, 11]
MINOR = [0, 2, 3, 5, 7, 8, 10]
EPS = 1e-9


def _j(x):
    return json.loads(x) if isinstance(x, str) else x


def mode_of(intervals):
    """rule 2.2: the mode by its third: a scale whose third degree lies 4 semitones above the tonic is read as major,
    3 as minor. Returns (mode, plain) where plain is False for any scale that is not exactly major or natural minor."""
    iv = list(intervals)
    third = sum(iv[:2])
    mode = "major" if third == 4 else "minor"
    plain = iv in ([2, 2, 1, 2, 2, 2], [2, 1, 2, 2, 1, 2])
    return mode, plain


def degree(root_pc, tonic, mode):
    """rule 2.6: a chord root as a degree of the section's scale (major or natural minor, the scale the module reads);
    a root off that scale takes the degree at or below it, as the module itself reads notes off the scale."""
    semis = (root_pc - tonic) % 12
    sc = MAJOR if mode == "major" else MINOR
    return max(i for i, s in enumerate(sc) if s <= semis)


def start_time(c):
    al = c.get("alignment") or {}
    for k in ("refined", "user"):
        a = al.get(k)
        if a and a.get("times"):
            return float(a["times"][0])
    return None


def bpm_of(c):
    """rule 2.8: beats a minute from the clip's alignment to its recording (refined if present, else the user's)."""
    al = c.get("alignment") or {}
    a = al.get("refined")
    if a and len(a.get("beats", [])) >= 2:
        sp = [(t1 - t0) / (b1 - b0) for b0, b1, t0, t1 in zip(a["beats"], a["beats"][1:], a["times"], a["times"][1:]) if b1 > b0 and t1 > t0]
        if sp:
            return 60.0 / statistics.median(sp)
    a = al.get("user")
    if a and len(a.get("beats", [])) >= 2:
        b0, b1, t0, t1 = a["beats"][0], a["beats"][-1], a["times"][0], a["times"][-1]
        if b1 > b0 and t1 > t0:
            return 60.0 * (b1 - b0) / (t1 - t0)
    return None


def _tile(spans, a, b):
    """(length, value) pieces tiling [a, b) from spans [(s, e, value)], gaps as None."""
    out, t = [], a
    for s, e, v in sorted(spans):
        s, e = max(s, a), min(e, b)
        if e <= s + EPS or e <= t + EPS:
            continue
        if s > t + EPS:
            out.append((s - t, None)); t = s
        out.append((e - max(s, t), v)); t = e
    if b > t + EPS:
        out.append((b - t, None))
    return out


def section_lines(mel, harm, s0, s1, tonic, mode):
    """rule 2.5: lines cut at rests of a beat or more; a line runs from its first note (the section's first line from the
    section's start) to the next line's first note (the last line to the section's end), so its closing rest is its own.
    Each line's chords are laid along it from its start (rule 2.6)."""
    notes = sorted([(n["onset"], n["offset"], 60 + 12 * n["octave"] + n["pitch_class"]) for n in mel if s0 - EPS <= n["onset"] < s1 - EPS])
    clean = []
    for i, (on, off, m) in enumerate(notes):                     # a monophonic line: an overlap is cut at the next onset
        nxt = notes[i + 1][0] if i + 1 < len(notes) else s1
        off = min(off, nxt, s1)
        if off > on + EPS:
            clean.append((on, off, m))
    if not clean:
        return [], []
    starts = [s0]
    for (on0, off0, _), (on1, _, _) in zip(clean, clean[1:]):
        if on1 - off0 >= 1.0 - EPS:
            starts.append(on1)
    ends = starts[1:] + [s1]
    cspans = [(h["onset"], h["offset"], degree(h["root_pitch_class"], tonic, mode)) for h in harm]
    lines, chords = [], []
    for a, b in zip(starts, ends):
        ln = _tile([(on, off, m) for on, off, m in clean], a, b)
        lines.append([(round(d, 6), m) for d, m in ln])
        chords.append([(round(d, 6), r) for d, r in _tile(cspans, a, b)])
    return lines, chords


def record(clips):
    """rules 2.1 to 2.8 and the unexaminable rules 3.1 to 3.6 (the last, chord cover, is checked by told() outside)."""
    why = []
    if len(clips) < 2:
        why.append("3.1 one annotated part only")
    if any("MELODY" not in c.get("tags", []) for c in clips):
        why.append("3.5 a part with no tune")
    order = sorted(range(len(clips)), key=lambda i: (start_time(clips[i]) is None, start_time(clips[i]) or 0.0, i))   # rule 2.1
    secs, bars, modes, bpms = [], set(), set(), []
    song_key = song_mode = None
    for i in order:
        c = clips[i]; a = c["annotations"]
        nb = float(a["num_beats"])
        for m in _j(a["meters"]):
            bars.add(int(m["beats_per_bar"]))
        keys = sorted(_j(a["keys"]), key=lambda k: k["beat"])
        mel, harm = _j(a.get("melody") or []), _j(a.get("harmony") or [])
        b = bpm_of(c)
        if b:
            bpms.append(b)
        cuts = [k for k in keys if k["beat"] < nb - EPS]           # rule 2.3: a part is cut into sections at each change of key
        for j, k in enumerate(cuts):
            s0 = 0.0 if j == 0 else float(k["beat"]); s1 = float(cuts[j + 1]["beat"]) if j + 1 < len(cuts) else nb
            if s1 <= s0 + EPS:
                continue
            mode, plain = mode_of(k["scale_degree_intervals"]); ton = int(k["tonic_pitch_class"])
            if song_key is None:
                song_key, song_mode = ton, mode                    # rule 2.2: the song's key and mode are its first section's
            modes.add(mode)
            lines, chords = section_lines(mel, harm, s0, s1, ton, mode)
            if not lines:
                continue
            sec = {"kind": "part", "lines": lines, "chords": chords}
            if ton != song_key:
                sec["key"] = ton                                   # rule 2.4
            secs.append(sec)
    if len(bars) != 1:
        why.append("3.3 more than one bar length")
    if len(modes) > 1:
        why.append("3.4 the mode changes between sections")
    if not bpms:
        why.append("3.6 no tempo")
    rec = {"key": song_key, "mode": song_mode, "beats": min(bars) if bars else None,
           "bpm": round(statistics.median(bpms), 3) if bpms else None, "sections": secs}
    if rec["bpm"] is None:
        del rec["bpm"]
    return rec, why


def stats(rec):
    """for the leak checks (rule file): sounding length in beats, total length in beats and seconds, tempo, sections, lines."""
    tot = sum(d for s in rec["sections"] for ln in s["lines"] for d, _ in ln)
    snd = sum(d for s in rec["sections"] for ln in s["lines"] for d, m in ln if m is not None)
    bpm = rec.get("bpm")
    return dict(beats=round(tot, 3), sounding=round(snd, 3), seconds=round(tot * 60.0 / bpm, 3) if bpm else None, bpm=bpm,
                sections=len(rec["sections"]), lines=sum(len(s["lines"]) for s in rec["sections"]))
