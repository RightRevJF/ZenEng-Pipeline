"""I8, the tune rhymes where the words rhyme: the quantity, coded exactly (test songs, 14 Dec 2026).

The derivation is I8_the_tune_rhymes_where_the_words_rhyme.md beside this file. No song is read
here: `selftest` runs on made-up lines only.

A song is a list of sung notes in order, each a dict: midi, line, section, and word (the text of the
word the syllable belongs to). Key regions as in I1.

  a line's last word   the word of its last note
  rhyme                two lines' last words differ in spelling and share CMUdict's rhyming part
                       (the last stressed vowel and all that follows: `pronouncing`), under any of
                       their pronunciations; pairs whose last words are the same word are left out
  a line's cadence     (the last note's scale degree in the key in force, the last interval in
                       semitones)
  per section, every pair of its lines: R = rhyming pairs, N = the other pairs with a reading
  MATCH_R, MATCH_N     the share of R, of N, whose two lines end on the same cadence
  RHYME_FIT            MATCH_R - MATCH_N, pooled over the song's sections (pairs counted, not
                       sections); None if R or N is empty
"""
import itertools
import re

import pronouncing


def _w(x):
    return re.sub(r"[^a-z']", "", (x or "").lower())


def rhymes(a, b):
    a, b = _w(a), _w(b)
    if not a or not b or a == b:
        return None                      # no reading: unknown or the same word
    pa, pb = pronouncing.phones_for_word(a), pronouncing.phones_for_word(b)
    if not pa or not pb:
        return None
    ra = {pronouncing.rhyming_part(p) for p in pa}
    rb = {pronouncing.rhyming_part(p) for p in pb}
    return bool(ra & rb)


def _key_at(i, regions):
    t = regions[0][1]
    for r in regions:
        if r[0] <= i:
            t = r[1]
    return t


def cadences(notes, regions):
    out = {}
    for i, n in enumerate(notes):
        nxt = notes[i + 1]["line"] if i + 1 < len(notes) else None
        if nxt != n["line"]:
            prev = notes[i - 1]["midi"] if i > 0 and notes[i - 1]["line"] == n["line"] else n["midi"]
            out[n["line"]] = {"cad": ((n["midi"] - _key_at(i, regions)) % 12, n["midi"] - prev),
                              "word": n.get("word"), "section": n.get("section", 0)}
    return out


def _group_closers(lines, cad):
    """the closing line of each rhyme group: scanning in order, a group closes at the line where every rhyme
    class opened in it has been answered (a line with no rhyme partner in the section opens nothing)"""
    cls = {}
    for i, a in enumerate(lines):
        for b in lines[:i]:
            if rhymes(cad[a]["word"], cad[b]["word"]):
                cls[a] = cls.get(b, b)
                break
        else:
            if any(rhymes(cad[a]["word"], cad[c]["word"]) for c in lines if c != a):
                cls[a] = a
    closers, count = set(), {}
    for li in lines:
        if li not in cls:
            continue
        c = cls[li]; count[c] = count.get(c, 0) + 1
        if count and all(v >= 2 for v in count.values()):
            closers.add(li); count = {}
    return closers


def rhyme_fit(notes, regions):
    cad = cadences(notes, regions)
    R = [0, 0]
    N = [0, 0]
    by_sec = {}
    for li, c in cad.items():
        by_sec.setdefault(c["section"], []).append(li)
    for lines in by_sec.values():
        inner = [li for li in sorted(lines)[:-1] if li not in _group_closers(sorted(lines), cad)]
        # mended 15 Dec (I8_CHECK A): a section's closing line is left out; and (10:27 second check) the
        # closing line of every rhyme group too
        r_sec, n_sec = [0, 0], [0, 0]
        for a, b in itertools.combinations(inner, 2):
            r = rhymes(cad[a]["word"], cad[b]["word"])
            if r is None:
                continue
            same = cad[a]["cad"] == cad[b]["cad"]
            box = r_sec if r else n_sec
            box[0] += same
            box[1] += 1
        if r_sec[1] and n_sec[1]:           # mended 15 Dec (I8_CHECK B): pool only sections with both kinds
            R[0] += r_sec[0]; R[1] += r_sec[1]
            N[0] += n_sec[0]; N[1] += n_sec[1]
    if not R[1] or not N[1]:
        return {"RHYME_FIT": None, "R": R[1], "N": N[1]}
    return {"RHYME_FIT": R[0] / R[1] - N[0] / N[1], "MATCH_R": R[0] / R[1], "MATCH_N": N[0] / N[1],
            "R": R[1], "N": N[1]}


# ---------------------------------------------------------------------------------------------
def _song(lines, section=0):
    """lines: [(pitches, last word)]; every note but the last carries 'la'."""
    out = []
    for li, (ps, w) in enumerate(lines):
        for j, p in enumerate(ps):
            out.append({"midi": p, "line": li, "section": section, "word": w if j == len(ps) - 1 else "la"})
    return out


def selftest():
    reg = [(0, 0, "major")]
    CL = ([60, 62, 60], "home")            # a closing line, left out of every pair
    a_end = [60, 62, 64, 62]          # ends on degree 2, by a step down
    b_end = [64, 65, 67, 60]          # ends on the tonic, by a leap down
    # 1. rhyme reading
    assert rhymes("night", "light") and not rhymes("night", "door") and rhymes("night", "night") is None
    # 2. ABAB rhymes on ABAB cadences: every rhyming pair matches, no other pair does: fit 1
    fit = rhyme_fit(_song([(a_end, "night"), (b_end, "door"), (a_end, "light"), (b_end, "more"), CL]), reg)
    assert fit["RHYME_FIT"] == 1.0, fit
    # 3. the same words on AABB cadences: the music pairs the lines the words do not
    cross = rhyme_fit(_song([(a_end, "night"), (a_end, "door"), (b_end, "light"), (b_end, "more"), CL]), reg)
    assert cross["RHYME_FIT"] == -0.5, cross        # rhymes match 0 of 2; other pairs 2 of 4
    # 4. transposition with its key: unchanged
    tr = [dict(n, midi=n["midi"] + 7) for n in _song([(a_end, "night"), (b_end, "door"), (a_end, "light"), (b_end, "more"), CL])]
    assert rhyme_fit(tr, [(0, 7, "major")])["RHYME_FIT"] == 1.0
    # 5. no rhyme in a section: no reading
    assert rhyme_fit(_song([(a_end, "night"), (b_end, "door")]), reg)["RHYME_FIT"] is None
    # 6. judging research's period (I8_CHECK A): XAXA with line 4 coming home is no longer read
    #    against the period, since the closing line is left out (no rhyming pair remains: no reading)
    per = rhyme_fit(_song([(a_end, "day"), (b_end, "night"), (a_end, "rain"), ([64, 62, 60], "light")]), reg)
    assert per["RHYME_FIT"] is None, per
    # 7. a section of rhymes only is not pooled (I8_CHECK B)
    v = _song([(a_end, "night"), (b_end, "door"), (a_end, "light"), (b_end, "more"), CL])
    ch = [dict(n, line=n["line"] + 5, section=1) for n in
          _song([(a_end, "day"), (b_end, "away"), ([62, 64, 67, 65], "stay"), ([65, 64, 62, 59], "play"), CL])]
    assert rhyme_fit(v + ch, reg)["RHYME_FIT"] == 1.0
    # 8. judging research's eight-line section (10:27): two periods, XAXA XBXB, lines 4 and 8 home or never home.
    #    Each rhyme group's closing line is left out, so neither reading stands against the period: no reading.
    H, O = [64, 62, 60], [64, 62, 62]
    xs = ["day", "night", "rain", "light", "road", "door", "sea", "more"]
    def eight(home):
        e = H if home else O
        return _song([(a_end, xs[0]), (b_end, xs[1]), (a_end, xs[2]), (e, xs[3]),
                      (a_end, xs[4]), (b_end, xs[5]), (a_end, xs[6]), (e, xs[7])])
    assert rhyme_fit(eight(True), reg)["RHYME_FIT"] is None and rhyme_fit(eight(False), reg)["RHYME_FIT"] is None
    print("selftest: 8 of 8 passed (made-up lines only)")


if __name__ == "__main__":
    selftest()
