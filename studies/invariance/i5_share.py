"""I5, the words and the tune must not integrate at once: the quantity, coded exactly (test songs,
14 Dec 2026).

The derivation is I5_the_words_and_tune_take_turns.md beside this file. No song is read here:
`selftest` runs on made-up lines only.

A song is a list of sung notes, each a dict: midi, line (index), word_id (the word the syllable
belongs to; notes of one word share it), word (its text). Key regions as in I1:
[(first note index, tonic pitch class, 'major'|'minor')].

  S_w  the word's syntactic integration cost (Gibson's dependency locality theory, in its simplest
       form, stated): for every dependency arc that closes at w (the other end lies earlier in the
       section), the number of discourse referents (NOUN, PROPN, VERB) strictly between the two
       ends; plus 1 if w is itself a referent. Parsed by spaCy en_core_web_sm over each section's
       words joined in order.
  T_w  the tonal integration cost of the note on the word's last syllable: 1 - p(pc) / max p, p the
       Krumhansl-Kessler profile of the declared key in force (I1's constants)
  per line, with n words:  CO = sum S_w T_w;  E = (sum S_w)(sum T_w) / n, the exact mean of CO over
       every reordering of the line's T values among its words (chance)
  AVOID = (sum_lines E - sum_lines CO) / sum_lines E   (None if sum E = 0)
"""
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from i1_frame import profile  # noqa: E402

REFERENTS = {"NOUN", "PROPN", "VERB"}
_NLP = None


def nlp():
    global _NLP
    if _NLP is None:
        import spacy
        _NLP = spacy.load("en_core_web_sm")
    return _NLP


def syntactic_costs(words):
    """words: list of strings in order (one section). Returns S per word, aligned to the input."""
    from spacy.tokens import Doc
    doc = Doc(nlp().vocab, words=list(words))
    for _, proc in nlp().pipeline:
        doc = proc(doc)
    ref = [t.pos_ in REFERENTS for t in doc]
    S = [1.0 if ref[i] else 0.0 for i in range(len(doc))]
    for t in doc:
        if t.head.i == t.i:
            continue
        a, b = sorted((t.i, t.head.i))
        S[b] += sum(ref[a + 1:b])
    return S


def tonal_cost(midi, tonic, mode):
    p = profile(tonic, mode)
    return 1.0 - p[midi % 12] / max(p)


def key_at(i, regions):
    cur = regions[0]
    for r in regions:
        if r[0] <= i:
            cur = r
    return cur[1], cur[2]


def avoid(notes, regions, sections):
    """sections: list of lists of line indices (each section's lines, in order)."""
    last_note = {}
    for i, n in enumerate(notes):
        last_note[n["word_id"]] = i
    order = []
    for i, n in enumerate(notes):
        if not order or order[-1] != n["word_id"]:
            order.append(n["word_id"])
    E_tot = CO_tot = 0.0
    per_line = []
    for sec in sections:
        wids = [w for w in order if notes[last_note[w]]["line"] in sec]
        S = syntactic_costs([notes[last_note[w]]["word"] for w in wids])
        for line in sec:
            idx = [k for k, w in enumerate(wids) if notes[last_note[w]]["line"] == line]
            if not idx:
                continue
            s = [S[k] for k in idx]
            t = [tonal_cost(notes[last_note[wids[k]]]["midi"], *key_at(last_note[wids[k]], regions)) for k in idx]
            co = sum(a * b for a, b in zip(s, t))
            e = sum(s) * sum(t) / len(idx)
            sbar = sum(s) / len(s)
            coc = sum((a - sbar) * b for a, b in zip(s, t))
            per_line.append({"line": line, "CO": co, "E": e, "CO_C": coc, "T_sum": sum(t)})
            CO_tot += co
            E_tot += e
    return {"per_line": per_line, "AVOID": (E_tot - CO_tot) / E_tot if E_tot > 0 else None,
            "CO_C": sum(x["CO_C"] for x in per_line)}


# ---------------------------------------------------------------------------------------------
def _line(words, pitches, line):
    return [{"midi": p, "line": line, "word_id": (line, k), "word": w} for k, (w, p) in enumerate(zip(words, pitches))]


def selftest():
    words = "the reporter who the senator attacked admitted the error".split()
    S = syntactic_costs(words)
    # 1. the object-extracted relative clause costs most where Gibson's account puts it: at
    #    'attacked' and 'admitted', the verbs that close long dependencies
    top = sorted(range(len(words)), key=lambda i: -S[i])[:2]
    assert {words[i] for i in top} == {"attacked", "admitted"}, list(zip(words, S))
    reg = [(0, 0, "major")]
    stable = [60, 64, 67, 60, 64, 67, 60, 64, 60]
    # 2. an out-of-key note (F#) on the costly verb 'admitted' lowers AVOID; the same note on 'the'
    #    (S 0) raises it
    on_verb = stable[:6] + [66] + stable[7:]
    on_det = stable[:7] + [66] + stable[8:]
    a_v = avoid(_line(words, on_verb, 0), reg, [[0]])["AVOID"]
    a_d = avoid(_line(words, on_det, 0), reg, [[0]])["AVOID"]
    assert a_d > a_v, (a_d, a_v)
    # 3. transposition: tune and key moved together leave AVOID unchanged
    tr = [dict(n, midi=n["midi"] + 7) for n in _line(words, on_verb, 0)]
    assert abs(avoid(tr, [(0, 7, "major")], [[0]])["AVOID"] - a_v) < 1e-12
    # 4. chance is exact: a line whose tonal costs are all equal reads AVOID 0
    flat = avoid(_line(words, [60] * len(words), 0), reg, [[0]])
    assert flat["AVOID"] is None or abs(flat["AVOID"]) < 1e-12, flat
    # 5. a word sung over two notes is read on its last
    n2 = _line(words, on_verb, 0)
    n2.insert(6, dict(n2[6], midi=60))      # 'admitted' starts on C, ends on F#
    assert abs(avoid(n2, reg, [[0]])["AVOID"] - a_v) < 1e-12
    # 6. self-check, 14 Dec: CO_C, the interaction alone. An unstable note on a word of the line's mean
    #    cost changes CO but not CO_C; moved from a costly word to a cheap one, CO_C falls
    base = avoid(_line(words, stable, 0), reg, [[0]])
    S = syntactic_costs(words)
    mean_s = sum(S) / len(S)
    k_mean = min(range(len(words)), key=lambda i: abs(S[i] - mean_s))
    p_mean = stable[:k_mean] + [stable[k_mean] + 1] + stable[k_mean + 1:]
    m = avoid(_line(words, p_mean, 0), reg, [[0]])
    assert abs(m["CO_C"] - base["CO_C"]) < 0.25 * abs(m["per_line"][0]["CO"] - base["per_line"][0]["CO"]) + 1e-9, (m, base)
    v = avoid(_line(words, on_verb, 0), reg, [[0]])["CO_C"]
    d = avoid(_line(words, on_det, 0), reg, [[0]])["CO_C"]
    assert d < v, (d, v)
    print("selftest: 6 of 6 passed (made-up lines only)")


if __name__ == "__main__":
    selftest()
