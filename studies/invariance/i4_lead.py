"""I4, the title is told before it arrives: the quantity, coded exactly (test songs, 14 Dec 2026).

The derivation is I4_the_title_is_told_before_it_arrives.md beside this file. No song is read
here: `selftest` runs on made-up songs only.

A song is a list of notes, each a dict: midi, dur (any unit; only ratios matter), line (index of
the sung line), and word (the word the syllable belongs to, or None), with start True on a word's
first syllable. The title is a list of words.

  event e_j (j >= 1)   (midi_j - midi_{j-1}, dur_j / dur_{j-1}): unchanged by transposition and by
                       any change of tempo (I1's axioms 1 and 2)
  title onsets         notes whose word starts the title's word sequence (case and punctuation
                       ignored), the title's words following on the next word-starts
  approach of onset p  the notes from the first note of the line before p's line (p's own line if
                       it is the first) up to p - 1
  a note q0 < p KNOWS the arrival at p if, for some context length k with K <= k <= q0 - a,
                       the k events ending at q0 (all inside the approach) occurred earlier in the
                       song, ending at some r with r + (p - q0) < p, and EVERY such earlier r was
                       followed (p - q0) notes later by a title onset
  lead(p)              p - q0 for the earliest knowing q0 in the approach; 0 if none
  LEAD(p)              lead(p) / (p - a), the share of the approach in which the title is known
  LEAD (song)          the mean of LEAD(p) over the title's onsets after its first. The first
                       arrival is not counted: nothing earlier in the song can tell it.
"""
import re
import sys
from fractions import Fraction

K = 3   # stated, not read: a known passage is taken to need 3 events (4 notes) of context to be
        # matched, the scale of Dalla Bella, Peretz and Aronoff 2003's familiarity point (4.0 notes,
        # a mean, not a floor); see the page


def events(notes):
    e = [None]
    for j in range(1, len(notes)):
        a, b = notes[j - 1], notes[j]
        e.append((b["midi"] - a["midi"], Fraction(b["dur"]).limit_denominator(1000)
                  / Fraction(a["dur"]).limit_denominator(1000)))
    return e


def _norm(w):
    return re.sub(r"[^a-z0-9']", "", (w or "").lower())


def title_onsets(notes, title):
    tw = [_norm(w) for w in title if _norm(w)]
    starts = [i for i, n in enumerate(notes) if n.get("start") and n.get("word")]
    out = []
    for s in range(len(starts)):
        if all(s + t < len(starts) and _norm(notes[starts[s + t]]["word"]) == tw[t] for t in range(len(tw))):
            out.append(starts[s])
    return out


def approach_start(notes, p):
    line = notes[p]["line"]
    lines = sorted({n["line"] for n in notes[:p + 1]})
    prev = lines[lines.index(line) - 1] if lines.index(line) > 0 else line
    return next(i for i, n in enumerate(notes) if n["line"] == prev)


def lead(notes, p, onsets, e=None):
    e = e or events(notes)
    a = approach_start(notes, p)
    onset_set = set(onsets)
    for q0 in range(a, p):
        d = p - q0
        for k in range(K, q0 - a + 1):
            ctx = e[q0 - k + 1:q0 + 1]
            past = [r for r in range(k, p - d) if e[r - k + 1:r + 1] == ctx]
            if past and all(r + d in onset_set for r in past):
                return d, a
    return 0, a


def song_lead(notes, title):
    on = title_onsets(notes, title)
    e = events(notes)
    per = []
    for p in on[1:]:
        d, a = lead(notes, p, on, e)
        per.append({"onset": p, "lead": d, "approach": p - a, "LEAD": d / (p - a) if p > a else 0.0})
    return {"onsets": on, "per": per,
            "LEAD": (sum(x["LEAD"] for x in per) / len(per)) if per else None}


# ---------------------------------------------------------------------------------------------
def _song(lines, title_line_words):
    """lines: [(pitches, durs, words or None)]; words: one per note (None = melisma or no word)."""
    notes = []
    for li, (ps, ds, ws) in enumerate(lines):
        for j, (p, d) in enumerate(zip(ps, ds)):
            w = ws[j] if ws else "la"
            notes.append({"midi": p, "dur": d, "line": li, "word": w, "start": w is not None})
    return notes


def selftest():
    V1 = ([60, 62, 64, 65, 67, 65, 64, 62], [1, 1, 1, 1, 2, 1, 1, 2], None)
    V2 = ([60, 64, 67, 69, 67, 65, 64, 67], [1, 1, 2, 1, 1, 1, 1, 2], None)     # the setup line
    HW = ["la", "la", "hold", "on", "to", "me"]
    Hk = ([69, 71, 72, 71, 69, 67], [1, 1, 2, 1, 1, 2], HW)                    # the title line
    title = ["hold", "on", "to", "me"]
    song = _song([V1, V2, Hk, V1, V2, Hk], title)
    r = song_lead(song, title)
    # 1. one returning arrival, told before it arrives, and the first arrival not counted
    assert len(r["onsets"]) == 2 and len(r["per"]) == 1, r
    full = r["per"][0]
    assert full["lead"] > 0 and r["LEAD"] > 0.5, full
    # 2. the setup line changed before the return: the title is told later, or not at all
    V2b = ([60, 59, 57, 55, 57, 59, 62, 64], [2, 1, 1, 1, 1, 1, 1, 2], None)
    varied = song_lead(_song([V1, V2, Hk, V1, V2b, Hk], title), title)
    assert varied["LEAD"] < r["LEAD"], (varied["LEAD"], r["LEAD"])
    # 3. transposition and tempo: every lead unchanged
    tr = [dict(n, midi=n["midi"] + 5, dur=n["dur"] * 1.7) for n in song]
    assert song_lead(tr, title)["per"] == r["per"], "invariance"
    # 4. a context that also came before something else is not knowledge: the same setup line
    #    once led to the title and once to a different line
    O = ([64, 62, 60, 59, 60, 62, 60, 55], [1, 1, 1, 1, 1, 1, 2, 2], None)
    amb = song_lead(_song([V1, V2, Hk, V1, V2, O, V1, V2, Hk], title), title)
    assert amb["LEAD"] < r["LEAD"], (amb["LEAD"], r["LEAD"])
    # 5. no return, no reading
    assert song_lead(_song([V1, V2, Hk], title), title)["LEAD"] is None
    # 6. the title onsets are found by words, case and punctuation ignored
    s6 = _song([V1, ([60, 62, 64, 65], [1, 1, 1, 1], ["Hold", "on,", "to", "Me!"])], title)
    assert title_onsets(s6, title) == [8], title_onsets(s6, title)
    print("selftest: 6 of 6 passed (made-up songs only)")


if __name__ == "__main__":
    selftest()
