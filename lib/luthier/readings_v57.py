"""v57 DRAFT (items 2.1, 2.2, 2.3 and the notice of 3.1; fix 993). NOTICES read off a finished song's record.

    python3 lib/luthier/readings_v57.py path/to/x.song.json

NEVER A GATE, NEVER ADDED. Nothing in the engine imports this file; it reads a record the engine has already
written and changes nothing in it. A notice is a thing to look at and not a fault. Silence is no praise. The
notices are never counted up, and two songs are never set side by side by how many go off
(reports/first_principles/THE_WALLS_AS_READINGS.md; the maintainer's rule of 1 Jan 11:12).

What each compares, exactly:
  near copies (2.1)   two lines with as many notes, compared place by place in the order sung: the PITCH at each
                      place. Whether the note lengths also differ is said beside it. This is a count of places and
                      not a measure of what a hearer would call the same line (outside audit, 1 Jan).
                        the plan calls them one line (melody.lines_of, followed back to its first source):
                            said at how many places it came back changed, whatever the number;
                        the plan calls them two lines: noticed at exactly one place; and said where the
                            notes are the same at every place. Lines are printed counted from 1.
                      Rules 839 and 962 lift notes only in a section whose words come back whole; a line that
                      returns with one word changed is not seen by them as a return (codes, 1 Jan 15:52).
  far before near     inside one section, from the plan alone. carried = the sum over lines and waits of
  (2.2)               g(j) x s(j): g(j) the lines sung between a line's j-th singing and its next, s(j) what it
                      weighs after its j-th singing, which never grows (L2). Noticed where the section carries
                      more this way round than backwards: for some s where up to six lines are sung, for every s past six
                      (lines SUNG, not different lines: first principles' mend, 1 Jan 18:19).
                      A reading from a model of holding a line in mind; not a law of memory, not a verse form.
  the room's range    only where the writer gave intake.room_range and said a section is for all or both: the
  (2.3)               notes of those sections that fall outside it, with the section moved by whole octaves to
                      where fewest fall outside. Outside does not mean it cannot be sung.
  the highest note    only where the writer gave intake.turns_at (his reading; none, one or several; lines
  and the turn (3.1)  counted from 1): where the song's highest note is first sung, and whether that is before,
                      on or after each turn he named. Said either way; it is a place and not a verdict.
"""
import json, sys, itertools


def _lines(rec):
    out = {}
    for n in rec["melody"]["notes"]:
        out.setdefault((n["sec"], n["line"]), []).append(n)
    return {k: sorted(v, key=lambda n: n["on"]) for k, v in out.items()}


def _pitch_sources(rec):
    """melody.lines_of, less the lines that borrowed a rhythm only (fix 990 as mended): those are other lines that share a rhythm."""
    return {k: v for k, v in (rec["melody"].get("lines_of") or {}).items() if len(v) == 2}


def _root(key, of):
    seen = set()
    while key in of and key not in seen:
        seen.add(key); s, i = of[key]; key = f"{s}:{i}"
    return key


def near_copies(rec):
    L = _lines(rec); of = _pitch_sources(rec)
    if rec["melody"].get("lines_of") is None: return dict(said="the record does not say where each line came from (made before fix 990): not read", one_line=[], two_lines=[])
    keys = sorted(L, key=lambda k: L[k][0]["on"]); name = lambda k: f"{k[0]}:{k[1]}"                    # the record's own names, lines from 0: used to follow sources
    show = lambda k: (lambda s_, i_: f"{s_}:{int(i_) + 1}")(*(k if isinstance(k, tuple) else k.rsplit(":", 1)))      # what is printed: lines from 1, as the writer counts and as turns_at does
    one, two, exact, same = [], [], 0, []
    def last_before(b):                                                      # the singing of the same line a room last heard before this one
        r = _root(name(b), of); prior = [k for k in keys[:keys.index(b)] if _root(name(k), of) == r]
        return prior[-1] if prior else None
    def against(a, b):
        A, B = L[a], L[b]
        if len(A) != len(B): return None
        return sum(A[i]["midi"] != B[i]["midi"] for i in range(len(A)))
    for a, b in itertools.combinations(keys, 2):
        A, B = L[a], L[b]
        same_plan = _root(name(a), of) == _root(name(b), of)
        if len(A) != len(B):
            if same_plan and name(b) in of and _root(name(b), of) == name(a): one.append(dict(first=show(a), again=show(b), said=f"came back with {len(B)} notes against {len(A)}: not compared place by place"))
            continue
        d = [i for i in range(len(A)) if A[i]["midi"] != B[i]["midi"]]
        lengths = any(A[i]["dur"] != B[i]["dur"] for i in range(len(A)))
        if same_plan:
            if name(a) != _root(name(b), of): continue                      # each return against its first source only
            if not d and not lengths: exact += 1; continue
            by = [B[i]["midi"] - A[i]["midi"] for i in d]; lb = last_before(b)
            one.append(dict(first=show(a), again=show(b), places=len(d), of=len(A), where=[i + 1 for i in d], by=by,
                            moved_as_a_whole=(len(d) == len(A) and len(set(by)) == 1),                       # by L1 the same tune, higher or lower (codes, 1 Jan 19:08)
                            last_note=(len(A) - 1) in d, words_first=[A[i].get("text") for i in d], words_again=[B[i].get("text") for i in d],
                            word_changed_there=[A[i].get("text") != B[i].get("text") for i in d],
                            last_sung_as=(show(lb) if lb else None), places_from_last_singing=(against(lb, b) if lb else None),   # what a room has in its ears (first principles, codes)
                            note_lengths_differ=lengths))
        elif not d: same.append(dict(line=show(a), other=show(b), of=len(A), note_lengths_differ=lengths))      # the plan calls them two lines and the notes are one: said, so that silence does not hide it
        elif len(d) == 1:
            i = d[0]; two.append(dict(line=show(a), other=show(b), of=len(A), where=i + 1, by=B[i]["midi"] - A[i]["midi"], last_note=i == len(A) - 1, note_lengths_differ=lengths))
    return dict(lines_are_counted_from=1, returns_note_for_note=exact, one_line=one, two_lines=two, two_lines_with_the_same_notes=same,
                said="one_line: the plan calls them one line and it came back changed (how many places, whatever the number). two_lines: the plan calls them two lines and they differ at one place; a room may take them for one")


def _carried_by_k(plan):
    pos = {}
    for i, x in enumerate(plan): pos.setdefault(x, []).append(i)
    waits = [[p[j + 1] - p[j] - 1 for j in range(len(p) - 1)] for p in pos.values()]
    K = max([len(w) for w in waits] + [0])
    return [sum(sum(w[:k]) for w in waits) for k in range(1, K + 1)]


def far_before_near(rec):
    of = _pitch_sources(rec); L = _lines(rec); out = []
    if rec["melody"].get("lines_of") is None: return dict(said="the record does not say where each line came from: not read", sections=[])
    secs = {}
    for (s, i) in L: secs.setdefault(s, []).append(i)
    for s, idx in secs.items():
        plan = []
        for i in sorted(idx):
            r = f"{s}:{i}"
            while r in of and of[r][0] == s: r = f"{of[r][0]}:{of[r][1]}"     # followed back inside this section only
            plan.append(r)
        f, b = _carried_by_k(plan), _carried_by_k(plan[::-1])
        if not f: continue
        n = len(plan); some = any(x > y for x, y in zip(f, b)); every = all(x >= y for x, y in zip(f, b)) and some
        if (some if n <= 6 else every):
            letters = {}; shape = " ".join(letters.setdefault(x, chr(65 + len(letters))) for x in plan)
            out.append(dict(section=s, plan=shape, lines_sung=n, form=("some way of learning (the same as every way up to six lines)" if n <= 6 else "every way of learning"), carried=f, backwards=b))
    return dict(sections=out, said="inside the section, a line he knows is away longer early than late: it carries more this way round than backwards. A reading from a model; it cannot tell one tune from another on the same plan")


def room_range(rec):
    it = rec.get("intake") or {}; rr = it.get("room_range"); who = it.get("sung_by") or {}
    if not rr or not any(v in ("all", "both") for v in who.values()): return dict(said="no range given by the writer, or no section said to be for all: not read", sections=[])
    lo, hi = rr["range"]; out = []
    for s, v in who.items():
        if v not in ("all", "both"): continue
        ns = [n for n in rec["melody"]["notes"] if n["sec"] == s]
        if not ns: continue
        best = min(range(-3, 4), key=lambda k: (sum(not lo <= n["midi"] + 12 * k <= hi for n in ns), abs(k)))
        outside = [n for n in ns if not lo <= n["midi"] + 12 * best <= hi]
        if outside: out.append(dict(section=s, sung_by=v, notes=len(ns), outside=len(outside), octaves_moved=best, above=sum(n["midi"] + 12 * best > hi for n in outside), below=sum(n["midi"] + 12 * best < lo for n in outside),
                                    on_words=sorted({n.get("text") for n in outside if n.get("text")})))
    return dict(range=[lo, hi], sections=out, said="notes of a section for all that fall outside the range the writer gave. Outside does not mean it cannot be sung")


def highest_and_turn(rec):
    turns = (rec.get("intake") or {}).get("turns_at")
    if not turns: return dict(said="the writer named no turn: not read", turns=[])
    ns = sorted(rec["melody"]["notes"], key=lambda n: n["on"]); top = max(n["midi"] for n in ns); first = next(n for n in ns if n["midi"] == top); L = _lines(rec); out = []
    for t in turns:
        try: s, i = t.rsplit(":", 1); key = (s.strip(), int(i) - 1); ln = L[key]
        except Exception: out.append(dict(turn=t, said="not found in the song as Section:line (lines counted from 1)")); continue
        where = "before" if first["on"] < ln[0]["on"] else ("after" if first["on"] > ln[-1]["on"] else "on")
        before = [n["midi"] for n in ns if n["on"] < ln[0]["on"]]; after = [n["midi"] for n in ns if n["on"] >= ln[0]["on"]]
        out.append(dict(turn=t, highest_note_is=where + (" the line of the turn" if where == "on" else " the turn"),
                        highest_from_the_turn_on_is=(None if not before or not after else "above" if max(after) > max(before) else "level with" if max(after) == max(before) else "below") , against="the highest before the turn"))
    return dict(highest_note=dict(section=first["sec"], line=first["line"] + 1, word=first.get("text"), times_sung=sum(n["midi"] == top for n in ns)), turns=out,
                said="where the song's highest note is first sung, against the turn the writer named. A place and not a verdict")


def notices(rec):
    return dict(rule="never a gate, never added: things to look at, not faults; silence is no praise; never counted up",
                near_copies=near_copies(rec), far_before_near=far_before_near(rec), room_range=room_range(rec), highest_and_turn=highest_and_turn(rec))


if __name__ == "__main__":
    print(json.dumps(notices(json.load(open(sys.argv[1]))), indent=1, ensure_ascii=False))
