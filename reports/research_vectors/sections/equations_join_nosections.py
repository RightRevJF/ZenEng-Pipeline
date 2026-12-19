"""Q with no given sections (research vectors, DRAFT; see RULE_nosections.md). A wrapper over the join; nothing changed."""
import sys, os, copy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/home/claude/fwt/reports/formulas/code"); sys.path.insert(0, os.path.join(HERE, "..", "join"))
import equations as E, held_head as _head

def one_section(song):
    s = E._one_key(song)
    lines, chords = [], []
    for sec in s["sections"]:
        lines += copy.deepcopy(sec["lines"]); chords += copy.deepcopy(sec.get("chords", [[]] * len(sec["lines"])))
    out = {k: v for k, v in s.items() if k != "sections"}; out["sections"] = [{"lines": lines, "chords": chords}]
    return out

def Q(song, detail=False):
    E.CLOCK = 1; E.KNOWN = 1; E.NO_BAR = 1; E.PAIRS = 1; E.TREND = 0; E.LISTENER = _head.phi
    return E.Q(one_section(song), detail)
P = Q
