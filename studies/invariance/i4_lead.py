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
  a note q0 in the approach (a <= q0 < p) KNOWS the arrival at p if, for some context length
                       k >= K, the k events ending at q0 (the context may start before the approach,
                       mended 14 Dec) occurred earlier in the song, ending at some r with
                       r + (p - q0) < p, and EVERY such earlier r was followed (p - q0) notes later
                       by a title onset
  lead(p)              p - q0 for the earliest knowing q0 in the approach; 0 if none. THE COUNT is
                       the law's quantity (mended 14 Dec: step 5 counts notes heard knowing)
  LEAD(p)              lead(p) / (p - a), a print only
  arrivals             a title onset counts as an arrival only if it is the first title onset of its
                       section (mended 14 Dec: the title sung twice in one chorus is one arrival);
                       notes need a 'section' field (falls back to 'line' if absent)
  song LEAD_N          the mean of lead(p) over the arrivals after the first, a print only; at P1 the
                       reading is lead(p) at the arrival or arrivals whose approach holds the place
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
        for k in range(K, q0 + 1):
            ctx = e[q0 - k + 1:q0 + 1]
            past = [r for r in range(k, p - d) if e[r - k + 1:r + 1] == ctx]
            if past and all(r + d in onset_set for r in past):
                return d, a
    return 0, a


def _onsets(notes):
    """onsets in the durations' unit (beats), from the first note; rests are not in the notes, so a
    record's own onsets should be used where it has them (key 'onset')."""
    if all("onset" in n for n in notes):
        return [n["onset"] for n in notes]
    out, t = [], 0.0
    for n in notes:
        out.append(t)
        t += n["dur"]
    return out


def arrivals(notes, onsets):
    seen, out = set(), []
    for p in onsets:
        sec = notes[p].get("section", notes[p]["line"])
        if sec not in seen:
            seen.add(sec)
            out.append(p)
    return out


def song_lead(notes, title):
    on = title_onsets(notes, title)
    arr = arrivals(notes, on)
    e = events(notes)
    per = []
    for p in arr[1:]:
        d, a = lead(notes, p, on, e)
        on_b = _onsets(notes)
        lb = on_b[p] - on_b[p - d] if d else 0.0
        per.append({"onset": p, "lead": d, "lead_beats": lb, "approach": p - a,
                    "approach_beats": on_b[p] - on_b[a], "LEAD": d / (p - a) if p > a else 0.0})
    return {"onsets": on, "arrivals": arr, "per": per,
            "LEAD_N": (sum(x["lead"] for x in per) / len(per)) if per else None,
            "LEAD_B": (sum(x["lead_beats"] for x in per) / len(per)) if per else None,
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
    assert full["lead"] == full["approach"] and r["LEAD"] == 1.0, full   # verbatim: known from the approach's first note
    # 2. the setup line changed before the return: the title is told later, or not at all
    V2b = ([60, 59, 57, 55, 57, 59, 62, 64], [2, 1, 1, 1, 1, 1, 1, 2], None)
    varied = song_lead(_song([V1, V2, Hk, V1, V2b, Hk], title), title)
    assert varied["LEAD_N"] < r["LEAD_N"], (varied["LEAD_N"], r["LEAD_N"])
    # 3. transposition and tempo: every lead unchanged
    tr = [dict(n, midi=n["midi"] + 5, dur=n["dur"] * 1.7) for n in song]
    t3 = song_lead(tr, title)["per"]
    assert [x["lead"] for x in t3] == [x["lead"] for x in r["per"]], "invariance"
    #    beats scale with the written values, so their ratio to the approach is unchanged
    assert all(abs(x["lead_beats"] / x["approach_beats"] - y["lead_beats"] / y["approach_beats"]) < 1e-9
               for x, y in zip(t3, r["per"])), "invariance (beats)"
    # 4. a context that also came before something else is not knowledge: the same setup line
    #    once led to the title and once to a different line
    O = ([64, 62, 60, 59, 60, 62, 60, 55], [1, 1, 1, 1, 1, 1, 2, 2], None)
    amb = song_lead(_song([V1, V2, Hk, V1, V2, O, V1, V2, Hk], title), title)
    assert amb["LEAD_N"] < r["LEAD_N"], (amb["LEAD_N"], r["LEAD_N"])
    # 5. no return, no reading
    assert song_lead(_song([V1, V2, Hk], title), title)["LEAD"] is None
    # 6. the title onsets are found by words, case and punctuation ignored
    s6 = _song([V1, ([60, 62, 64, 65], [1, 1, 1, 1], ["Hold", "on,", "to", "Me!"])], title)
    assert title_onsets(s6, title) == [8], title_onsets(s6, title)
    # 7. judging research's C: a longer setup returned verbatim is known for more notes (the count)
    Vlong = ([60, 62, 64, 62, 60, 64, 67, 65, 64, 62, 60, 64, 67, 69], [1] * 14, None)
    lng = song_lead(_song([V1, Vlong, Hk, V1, Vlong, Hk], title), title)
    assert lng["per"][0]["lead"] > full["lead"], (lng["per"][0], full)
    # 8. judging research's E: the title sung twice in one section is one arrival
    Hk2 = (Hk[0] + Hk[0], Hk[1] + Hk[1], Hk[2] + Hk[2])
    twice = _song([V1, V2, Hk2, V1, V2, Hk2], title)
    for n in twice:
        n["section"] = n["line"] // 3
    tw = song_lead(twice, title)
    assert len(tw["onsets"]) == 4 and len(tw["arrivals"]) == 2 and tw["per"][0]["lead"] == tw["per"][0]["approach"], tw
    # 9. self-check, 14 Dec: the same setup line sung with every note split in two (twice the
    #    syllables, the same time) is known for twice the notes but the same beats: the law reads beats
    V2s = ([p for p in V2[0] for _ in (0, 1)], [d / 2 for d in V2[1] for _ in (0, 1)], None)
    a = song_lead(_song([V1, V2, Hk, V1, V2, Hk], title), title)["per"][0]
    b = song_lead(_song([V1, V2s, Hk, V1, V2s, Hk], title), title)["per"][0]
    assert b["lead"] > a["lead"] and abs(b["lead_beats"] - a["lead_beats"]) < 1e-9, (a, b)
    print("selftest: 9 of 9 passed (made-up songs only)")


if __name__ == "__main__":
    selftest()
