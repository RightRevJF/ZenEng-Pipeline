"""I6 on P1: the tune marks its own lines (judging research, 15 Dec 2026). Rule: PREDICTION.md beside this file.
Read through p1h.py only. Uses test songs' i6_align.py unchanged, loaded from the read-only worktree /home/claude/mainro
after its git blob is checked; any other blob refuses.

Per side (cost): ALIGN over the whole song (the page: TP from the song's whole length, every line start against every
inside transition), as NEG_ALIGN (of record; higher is worse), with prints N_BOUNDARIES, MEAN_BOUNDARY, MEAN_INSIDE.
Per pair (pair_filter): the seam filter, read at the place's lines, symmetric in its two sides."""
import os
import re
import subprocess
import sys

sys.dont_write_bytecode = True   # nothing written into the read-only worktree

INV = "/home/claude/mainro/studies/invariance"
BLOBS = {"i6_align.py": "1dee4b16fd640bbb42bbc3ca3464dd1c0227d11d"}   # main 2ae0409f (= 3ad09708, the second check's)
for _f, _b in BLOBS.items():
    _h = subprocess.run(["git", "hash-object", os.path.join(INV, _f)], capture_output=True, text=True).stdout.strip()
    if _h != _b:
        raise SystemExit(f"REFUSED: {INV}/{_f} is blob {_h[:12]}, not the pinned {_b[:12]}")
sys.path.insert(0, INV)
import i6_align as I6  # noqa: E402

CHANNELS = ("NEG_ALIGN", "N_BOUNDARIES", "MEAN_BOUNDARY", "MEAN_INSIDE")
TIE = 0.005   # the page: a difference in ALIGN under 0.005 is a tie


# ---- keys: the declared tonic by record and section (I6 reads degrees, so only the tonic matters) ----------------------
def tonic_of(fname, sec, turned):
    f = os.path.basename(fname)
    if f.startswith("song25"):                               # songbook p25: A minor; C major for choruses, tag, outro
        return 0 if sec.startswith(("Chorus", "Tag", "Outro")) else 9
    if f.startswith("song29"):                               # record key: Db, turns {'Verse 4': 'Eb'} (to the end)
        return 3 if turned else 1
    if f.startswith(("song43", "song51")):
        return 9                                             # A (songbooks p45 A minor, p61 A major)
    if f.startswith(("song45", "song49")):
        return 7                                             # G (record tonic 55; songbooks p49, p59)
    if f.startswith("lyric60.nochant"):
        return 11                                            # record key B (tonic 47)
    if f.startswith("lyric60"):
        return 9                                             # record key A (tonic 45)
    if f.startswith("selftest"):
        return 0
    raise SystemExit(f"REFUSED: no declared key for {f}")


def regions(fname, notes):
    out, turned = [], False
    for i, n in enumerate(notes):
        turned = turned or n["sec"] == "Verse 4"
        t = tonic_of(fname, n["sec"], turned)
        if not out or out[-1][1] != t:
            out.append((i, t, "major"))                      # mode unused by i6_align (degrees only)
    return out


def _clean(t):
    return re.sub(r"[^a-z']", "", (t or "").lower().replace("’", "'")).strip("'")


def song_notes(R):
    """every sung note in order (Rec keeps dur > 0); line = the record's (section, line), numbered in order of appearance.
    syl: the note opens a syllable (pr03's rule for plain records: any note with text)."""
    notes, keys = [], {}
    for n in R.notes:
        k = (n["sec"], n["line"])
        notes.append(dict(midi=n["midi"], line=keys.setdefault(k, len(keys)), sec=n["sec"], bar=R.bar_of(n["on"]),
                          syl=_clean(n["text"]) != "", on=n["on"]))
    return notes, list(keys)


def place_lines(notes, nlines, bars0):
    """the place's lines: record lines with more than half their notes in the place's bars"""
    tot, inn = [0] * nlines, [0] * nlines
    for n in notes:
        tot[n["line"]] += 1; inn[n["line"]] += n["bar"] in bars0
    return [i for i in range(nlines) if tot[i] and 2 * inn[i] > tot[i]]


def side_info(R, bars0, fname):
    notes, keys = song_notes(R)
    place = place_lines(notes, len(keys), bars0)
    by = {}
    for n in notes:
        by.setdefault(keys[n["line"]], []).append(n)
    lines = [dict(key=keys[li], midis=[n["midi"] for n in by[keys[li]]], syl=sum(n["syl"] for n in by[keys[li]]))
             for li in place]
    rest = {k: ([n["midi"] for n in v], sum(n["syl"] for n in v)) for k, v in by.items() if keys.index(k) not in place}
    return dict(notes=notes, regions=regions(fname, notes), lines=lines, rest=rest)


def cost(R, bars0, sec, fname):
    info = side_info(R, bars0, fname)
    r = I6.align(info["notes"], info["regions"])
    if r["ALIGN"] is None:
        return {c: None for c in CHANNELS}
    return {"NEG_ALIGN": -r["ALIGN"], "N_BOUNDARIES": float(r["boundaries"]),
            "MEAN_BOUNDARY": r["mean_boundary"], "MEAN_INSIDE": r["mean_inside"]}


# ---- the pair's class: the seam filter, symmetric in its two sides (never told which is kept) --------------------------
def _seam_class(la, lb):
    """la, lb: lists of line dicts in order. -> (code, reason); code: lines, syllables, notes, seam, inside, none"""
    if [l["key"] for l in la] != [l["key"] for l in lb]:
        return "lines", "lines differ (line breaks or sections)"
    if any(x["syl"] != y["syl"] for x, y in zip(la, lb)):
        return "syllables", "syllable count differs on a line (the page's C)"
    if any(len(x["midis"]) != len(y["midis"]) for x, y in zip(la, lb)):
        return "notes", "note count differs on a line, syllables the same (a melisma note added or removed)"
    seam = inside = False
    for x, y in zip(la, lb):
        for j, (p, q) in enumerate(zip(x["midis"], y["midis"])):
            if p != q:
                if j == 0 or j == len(x["midis"]) - 1:
                    seam = True
                else:
                    inside = True
    if seam:
        return "seam", "a line's first or last note changed" + (" (and notes inside)" if inside else "")
    if inside:
        return "inside", "inside-only: changed notes all inside lines"
    return "none", "no pitch changed (rhythm, rests or held notes only: the page's E)"


def pair_filter(a, b, song_wide=True):
    """-> (class, reason, outside). class: 'counted', 'apart', 'left out', 'unreadable'.
    The seam test is read at the place's lines. Because ALIGN is song-wide, song_wide=True (the rule's choice) also sets a
    pair apart when the sides differ outside the place in their lines, syllable counts or note counts (the page's C);
    song_wide=False reads the place only. outside: how the sides differ away from the place, a print."""
    if a is None or b is None or not a["lines"] or not b["lines"]:
        return "unreadable", "no place lines on a side", ""
    c, why = _seam_class(a["lines"], b["lines"])
    ka, kb = sorted(a["rest"]), sorted(b["rest"])
    if ka != kb:
        oc, ow = "lines", "lines differ outside the place"
    else:
        oc, ow = _seam_class([dict(key=k, midis=a["rest"][k][0], syl=a["rest"][k][1]) for k in ka],
                             [dict(key=k, midis=b["rest"][k][0], syl=b["rest"][k][1]) for k in kb])
    out = "outside the place: " + ("same pitches" if oc == "none" else ow)
    if c in ("lines", "syllables", "notes"):
        return "apart", "at the place: " + why, out
    if c == "inside":
        return "apart", "at the place: " + why, out
    if c == "none":
        return "left out", "at the place: " + why, out
    if song_wide and oc in ("lines", "syllables", "notes"):
        return "apart", "seam pair at the place, but outside it: " + ow + " (ALIGN is song-wide)", out
    return "counted", "seam pair: at the place, " + why, out
