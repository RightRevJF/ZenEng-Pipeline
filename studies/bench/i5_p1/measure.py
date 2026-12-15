"""I5 on P1: the words and the tune take turns (judging research, 15 Dec 2026). Rule: PREDICTION.md beside this file.
Read through p1h.py only. Uses test songs' i5_share.py (and the i1_frame.py it imports) unchanged, loaded from the
read-only worktree /home/claude/mainro after their git blobs are checked; any other blob refuses.

Per side (cost): the place's lines, each section parsed whole by i5_share.avoid; summed over the place's lines:
  CO (of record, lower is better), NEG_AVOID (-AVOID over the place's lines; the same-notes kind), CO_SQ, CO_MIN, E, T_SUM.
Per pair (pair_filter): symmetric in its two sides; the class decides which pairs count (PREDICTION.md)."""
import os
import re
import subprocess
import sys

sys.dont_write_bytecode = True   # nothing written into the read-only worktree

INV = "/home/claude/mainro/studies/invariance"
BLOBS = {"i5_share.py": "61e76991a632c87482b54be5835f49f9431cb697",   # main 5839383e (= 3ad09708, the second check's)
         "i1_frame.py": "a35d703d3c30f81ec1827a6fcf03147de4674c74"}
for _f, _b in BLOBS.items():
    _h = subprocess.run(["git", "hash-object", os.path.join(INV, _f)], capture_output=True, text=True).stdout.strip()
    if _h != _b:
        raise SystemExit(f"REFUSED: {INV}/{_f} is blob {_h[:12]}, not the pinned {_b[:12]}")
sys.path.insert(0, INV)
import i5_share as I5  # noqa: E402

CHANNELS = ("CO", "NEG_AVOID", "CO_SQ", "CO_MIN", "E", "T_SUM")
TOL = 1e-9


# ---- keys: the declared key regions, by record and section (stated in PREDICTION.md before any reading) ----------------
def key_of(fname, sec):
    """(tonic pc, mode) in force for a section. Songbooks where the record gives no mode; the record's own turns."""
    f = os.path.basename(fname)
    if f.startswith("song25"):                               # songbook p25: A minor; C major for choruses, tag, outro
        return (0, "major") if sec.startswith(("Chorus", "Tag", "Outro")) else (9, "minor")
    if f.startswith("song29"):                               # record key: Db major, turns {'Verse 4': 'Eb'} (to the end)
        return None                                          # handled in regions() (a turn holds from its section on)
    if f.startswith("song43"):
        return (9, "minor")                                  # songbook p45 (Blue Movie): A minor
    if f.startswith(("song45", "song49")):
        return (7, "major")                                  # record tonic 55; songbooks p49, p59: G major
    if f.startswith("song51"):
        return (9, "major")                                  # record tonic 57; songbook p61: A major
    if f.startswith("lyric60.nochant"):
        return (11, "major")                                 # record key B (tonic 47); sung notes are B major's
    if f.startswith("lyric60"):
        return (9, "major")                                  # record key A (tonic 45); songbook p70: A major
    if f.startswith("selftest"):
        return (0, "major")
    raise SystemExit(f"REFUSED: no declared key for {f}")


def regions(fname, notes):
    out, turned = [], False
    for i, n in enumerate(notes):
        if os.path.basename(fname).startswith("song29"):
            turned = turned or n["sec"] == "Verse 4"
            k = (3, "major") if turned else (1, "major")
        else:
            k = key_of(fname, n["sec"])
        if not out or out[-1][1:] != k:
            out.append((i,) + k)
    return out


# ---- the record as i5_share wants it (pr03.syllables' word rule for plain records) -----------------------------------
def _clean(t):
    return re.sub(r"[^a-z']", "", (t or "").lower().replace("’", "'")).strip("'")


def song_notes(R):
    """every sung note (Rec keeps dur > 0), in order. A new word where the text changes or the line changes (pr03, plain
    records); a note with no text continues the word before it in its line. Returns notes, line keys (in order)."""
    notes, keys, wid, prev = [], {}, -1, None
    for n in R.notes:
        k = (n["sec"], n["line"]); w = _clean(n["text"])
        li = keys.setdefault(k, len(keys))
        if w == "":
            if prev is None or prev[1] != k:
                continue                                    # a wordless note opening a line: no word to read (counted in dry)
            w = prev[0]
        elif prev is None or w != prev[0] or k != prev[1]:
            wid += 1
        notes.append(dict(midi=n["midi"], line=li, word_id=wid, word=w, sec=n["sec"], bar=R.bar_of(n["on"])))
        prev = (w, k)
    return notes, list(keys)


def place_lines(notes, nlines, bars0):
    """the place's lines: record lines with more than half their notes in the place's bars"""
    tot, inn = [0] * nlines, [0] * nlines
    for n in notes:
        tot[n["line"]] += 1; inn[n["line"]] += n["bar"] in bars0
    return [i for i in range(nlines) if tot[i] and 2 * inn[i] > tot[i]]


def side_info(R, bars0, fname):
    notes, keys = song_notes(R)
    reg = regions(fname, notes)
    place = place_lines(notes, len(keys), bars0)
    if not place:
        return None
    secs = []
    for li in place:
        s = keys[li][0]
        if s not in [x[0] for x in secs]:
            secs.append((s, [i for i, k in enumerate(keys) if k[0] == s]))
    res = I5.avoid(notes, reg, [ls for _, ls in secs])          # each section parsed whole, as the page states
    per = {x["line"]: x for x in res["per_line"]}
    # per word S and T, rebuilt with i5_share's own functions, for the filter only; checked against avoid's CO
    last = {}
    for i, n in enumerate(notes):
        last[n["word_id"]] = i
    order = []
    for n in notes:
        if not order or order[-1] != n["word_id"]:
            order.append(n["word_id"])
    lines = []
    for _, ls in secs:
        wids = [w for w in order if notes[last[w]]["line"] in ls]
        S = I5.syntactic_costs([notes[last[w]]["word"] for w in wids])
        for li in ls:
            if li not in place:
                continue
            ix = [k for k, w in enumerate(wids) if notes[last[w]]["line"] == li]
            T = [I5.tonal_cost(notes[last[wids[k]]]["midi"], *I5.key_at(last[wids[k]], reg)) for k in ix]
            s = [S[k] for k in ix]
            if ix:
                assert abs(sum(a * b for a, b in zip(s, T)) - per[li]["CO"]) < 1e-9
            lines.append(dict(key=keys[li], words=[notes[last[wids[k]]]["word"] for k in ix], S=s, T=T,
                              midis=[n["midi"] for n in notes if n["line"] == li], per=per.get(li)))
    return dict(lines=lines)


def quantities(info):
    pl = [l["per"] for l in info["lines"] if l["per"]]
    if not pl:
        return {c: None for c in CHANNELS}
    q = {c: sum(x[c] for x in pl) for c in ("CO", "CO_SQ", "CO_MIN", "E")}
    q["T_SUM"] = sum(x["T_sum"] for x in pl)
    q["NEG_AVOID"] = -(q["E"] - q["CO"]) / q["E"] if q["E"] > 0 else None
    return q


def cost(R, bars0, sec, fname):
    info = side_info(R, bars0, fname)
    return {c: None for c in CHANNELS} if info is None else quantities(info)


# ---- the pair's class: symmetric in its two sides (never told which is kept) --------------------------------------------
def line_breaks_equal(a, b):
    return [l["words"] for l in a["lines"]] == [l["words"] for l in b["lines"]]


def pair_filter(a, b):
    """-> (class, reason). class: 'counted CO', 'counted AVOID', 'apart', 'left out', 'unreadable'."""
    if a is None or b is None or not any(l["words"] for l in a["lines"]) or not any(l["words"] for l in b["lines"]):
        return "unreadable", "no place lines or no words on a side"
    wa = [w for l in a["lines"] for w in l["words"]]; wb = [w for l in b["lines"] for w in l["words"]]
    if wa != wb:
        ma = [m for l in a["lines"] for m in l["midis"]]; mb = [m for l in b["lines"] for m in l["midis"]]
        if ma == mb:
            return "counted AVOID", "same notes, different words (judged by AVOID, higher kept)"
        return "left out", "words and notes both differ"
    if not line_breaks_equal(a, b):
        return "apart", "same words, line breaks differ (S-bar moves)"
    Sa = [s for l in a["lines"] for s in l["S"]]; Sb = [s for l in b["lines"] for s in l["S"]]
    if any(abs(x - y) > TOL for x, y in zip(Sa, Sb)):
        return "apart", "same words at the place, but the section's parse differs (words outside the place differ)"
    if any(la["per"]["T_multiset"] != lb["per"]["T_multiset"] for la, lb in zip(a["lines"], b["lines"]) if la["per"] and lb["per"]):
        tot = all(abs(la["per"]["T_sum"] - lb["per"]["T_sum"]) <= 0.01 for la, lb in zip(a["lines"], b["lines"]) if la["per"] and lb["per"])
        return "apart", ("tonal costs traded (same totals, different multiset)" if tot else
                         "tonal total differs (colour added or removed: the main effect)")
    Ta = [t for l in a["lines"] for t in l["T"]]; Tb = [t for l in b["lines"] for t in l["T"]]
    if [l["midis"] for l in a["lines"]] == [l["midis"] for l in b["lines"]]:
        return "left out", "same words and the same notes at the place (no difference for I5 to read)"
    if not any(s > 0 and abs(x - y) > TOL for s, x, y in zip(Sa, Ta, Tb)):
        return "left out", "same words and multisets; no costly word's tonal cost differs (nothing for CO to read)"
    return "counted CO", "same words, same line breaks, same tonal multiset per line; colour moved across a costly word"
