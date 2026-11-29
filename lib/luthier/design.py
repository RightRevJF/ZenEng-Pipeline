"""design.py (749.288): one shared function for the design file's positions (songs/DESIGN_FORM.md).

    from design import where, bars_of, DesignError
    w = where({"section": "Refrain 3", "line": 3, "word": "earth"}, rec)   # -> dict(tick, end, bar, section, line, syllable, note)

The melody side and the parts side both resolve positions here, so they cannot disagree. A record gives:
  form          [[name, kind, bars], ...]
  bar           ticks in a bar
  melody.notes  [{on, dur, midi, sec, line (from 0), text, stress, melisma?}, ...]
  line_starts   {section: [tick of each line]}   or   spec.slots {section: [bars per line]}
Lines and bars of a line count from 1 in a design. A position that resolves to nothing raises DesignError naming it: never dropped.
Nothing in the engine calls this module until the maintainer wires it in."""
import re
class DesignError(Exception): pass
def _norm(w): return re.sub(r"[^a-z']", "", str(w).lower().replace("’", "'"))
def section_starts(rec):
    out, t = {}, 0
    for name, _kind, nb in rec["form"]:
        out[name] = (t, t + nb * rec["bar"]); t += nb * rec["bar"]
    return out
def line_starts(rec, sec):
    if rec.get("line_starts") and sec in rec["line_starts"]: return list(rec["line_starts"][sec])
    slots = (rec.get("spec") or {}).get("slots", {}).get(sec)
    if slots is None: raise DesignError(f"no lines known for section {sec!r}")
    t0 = section_starts(rec)[sec][0]; out = []
    for nb in slots: out.append(t0); t0 += nb * rec["bar"]
    return out
def _line_notes(rec, sec, line1):
    ns = [n for n in rec["melody"]["notes"] if n["sec"] == sec and n["line"] == line1 - 1]
    return sorted(ns, key=lambda n: n["on"])
def _words(ns):
    """groups of notes, one per sung word: a new word where the text changes on a note that is not a melisma's continuation"""
    out = []
    for n in ns:
        if out and (n.get("melisma") == "second" or (_norm(n["text"]) == _norm(out[-1][0]) and not n.get("word_start"))):
            out[-1][1].append(n)
        else: out.append([n["text"], [n]])
    return out
def where(e, rec):
    if e == "start": return dict(tick=0, end=None, bar=0, section=rec["form"][0][0], line=None, syllable=None, note=None)
    if not isinstance(e, dict) or "section" not in e: raise DesignError(f"position not understood: {e!r}")
    S = section_starts(rec); sec = e["section"]
    if sec not in S: raise DesignError(f"no section {sec!r} in the form")
    B = rec["bar"]
    if "line" not in e:
        return dict(tick=S[sec][0], end=S[sec][1], bar=S[sec][0] // B, section=sec, line=None, syllable=None, note=None)
    li = int(e["line"]); ls = line_starts(rec, sec)
    if not 1 <= li <= len(ls): raise DesignError(f"{sec} has no line {li}")
    t_line = ls[li - 1]; t_next = ls[li] if li < len(ls) else S[sec][1]
    if "bar_of_line" in e:
        t = t_line + (int(e["bar_of_line"]) - 1) * B
        if not t_line <= t < t_next: raise DesignError(f"{sec} line {li} has no bar {e['bar_of_line']}")
        return dict(tick=t, end=t + B, bar=t // B, section=sec, line=li, syllable=None, note=None)
    if "after_word" in e and "before_word" in e:                     # a place between two words (a silence inside a line)
        a = where({k: v for k, v in e.items() if k != "before_word"}, rec)
        b = where({"section": sec, "line": li, "word": e["before_word"], "nth": e.get("before_nth", 1)}, rec)
        if b["tick"] < a["tick"]: raise DesignError(f"{sec} line {li}: {e['before_word']!r} does not follow {e['after_word']!r}")
        return dict(a, end=b["tick"])
    if "word" in e or "after_word" in e:
        word = e.get("word", e.get("after_word")); nth = int(e.get("nth", 1)); ns = _line_notes(rec, sec, li)
        hits = [g for g in _words(ns) if _norm(g[0]) == _norm(word)]
        if len(hits) < nth: raise DesignError(f"{sec} line {li}: no word {word!r} (occurrence {nth})")
        g = hits[nth - 1][1]
        if "after_word" in e:
            t = max(n["on"] + n["dur"] for n in g)
            return dict(tick=t, end=None, bar=t // B, section=sec, line=li, syllable=None, note=None)
        n = next((x for x in g if x.get("stress") and x.get("melisma") != "second"), g[0])
        return dict(tick=n["on"], end=n["on"] + n["dur"], bar=n["on"] // B, section=sec, line=li, syllable=ns.index(n), note=n)
    return dict(tick=t_line, end=t_next, bar=t_line // B, section=sec, line=li, syllable=None, note=None)
def bars_of(job, rec):
    """the bars (from 0) a job's place covers: sections (optionally narrowed by lines or bars of the section, from 1), or at (+ until/bars)"""
    S = section_starts(rec); B = rec["bar"]; out = []
    if "at" in job:
        w = where(job["at"], rec); b0 = w["bar"]
        if job.get("until") == "section end": b1 = S[w["section"]][1] // B
        else: b1 = b0 + int(job.get("bars", 1))
        return list(range(b0, b1))
    for sec in job.get("sections", []):
        if sec not in S: raise DesignError(f"job names no section {sec!r}")
        a, z = S[sec][0] // B, S[sec][1] // B
        if "lines" in job:
            ls = line_starts(rec, sec) + [S[sec][1]]
            for li in job["lines"]: out += list(range(ls[li - 1] // B, ls[li] // B))
        elif "bars" in job: out += [a + k - 1 for k in job["bars"] if a + k - 1 < z]
        else: out += list(range(a, z))
    return sorted(set(out))
