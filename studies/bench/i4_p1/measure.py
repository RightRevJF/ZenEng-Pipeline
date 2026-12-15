"""I4 on P1: lead in beats at the title's arrivals whose approach holds the place (judging research, 15 Dec 2026, 02:17 pass).
Rule: PREDICTION.md beside this file. Read through p1h.py only. Uses test songs' i4_lead.py unchanged (main at dc96f0be),
loaded from the read-only worktree /home/claude/mainro (the guard in count.py checks that worktree's commit)."""
import os
import re
import sys

sys.path.insert(0, "/home/claude/mainro/studies/invariance")
import i4_lead as L  # noqa: E402
import pr09 as V9    # noqa: E402  (the bench's voice reader, unchanged)

CHANNELS = ("lead", "approach_notes")

TITLES = {  # each song's title, from its songbook (stated in PREDICTION.md before any reading)
    "song25": "Through Its Breaking",
    "song29": "The Breath That Made the World",
    "song29seed": "The Breath That Made the World",
    "song43": "Blue Movie",
    "song45": "Before It's Done",
    "song49": "The World Is Asking",
    "song49v4": "The World Is Asking",
    "song51": "A Wire Pulled Tight",
    "lyric60": "Everything That Moves",
}


def song_key(fname):
    if fname.startswith("lyric60"):
        return "lyric60"
    return fname.split("_")[0]


def title_words(fname):
    return re.findall(r"[a-z0-9']+", TITLES[song_key(fname)].lower())


def notes_for_i4(R):
    """voice notes as i4_lead wants them: midi, dur (ticks), onset (quarters, from the record), line, section (the form
    entry holding the note's bar), word (the note's text) and start (a word starts where the text or the line changes)."""
    form = R.r["form"]
    sec_of_bar, b = [], 0
    for si, f in enumerate(form):
        sec_of_bar += [si] * f[2]
    v = V9.voice_notes(R)
    out, prev = [], None
    # run 2 (RUNS.md): the records number lines within each section (0, 1, 2, 3, 0, 1, ...), and i4_lead finds the line
    # before the title's line by its number, so each (section, line) gets its own running index, as the rule's approach needs
    line_ix, last_key = -1, None
    for n in v:
        # run 3 (RUNS.md): a new line where the record's own line number changes; keying on (section, line) split a line
        # whose pickup sits in the previous section's last bar
        key = n["line"]
        if key != last_key:
            line_ix += 1; last_key = key
        n = dict(n, line=line_ix)
        w = re.sub(r"[^a-z0-9']", "", (n.get("text") or "").lower().replace("\u2019", "'")) or None
        start = w is not None and (prev is None or w != prev[0] or n["line"] != prev[1])
        bi = R.bar_of(n["on"])
        out.append(dict(midi=n["midi"], dur=n["dur"], onset=n["on"] / 12.0, line=n["line"],
                        section=sec_of_bar[bi] if bi < len(sec_of_bar) else -1, word=w, start=start, bar=bi))
        prev = (w, n["line"])
    return out


def reading(R, bars0, fname):
    notes = notes_for_i4(R)
    r = L.song_lead(notes, title_words(fname))
    held = []
    for x in r["per"]:
        p = x["onset"]
        a = p - x["approach"]
        if any(notes[i]["bar"] in bars0 for i in range(a, p)):
            held.append(x)
    return notes, r, held


def cost(R, bars0, sec, fname):
    _, r, held = reading(R, bars0, fname)
    if not held:
        return {"lead": None, "approach_notes": None}
    return {"lead": -sum(x["lead_beats"] for x in held) / len(held),
            "approach_notes": float(sum(x["approach"] for x in held))}
