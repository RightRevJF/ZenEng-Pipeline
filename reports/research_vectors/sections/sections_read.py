"""Section ends read from the notes (research vectors, DRAFT 19 Dec 01:10 ET; composed, not adopted, and not read
against any score by its author). A song's given sections are discarded; its lines are regrouped by what returns.
Lines are matched by the listener's own rule (held.py: same note count, 3/4 or more agreement on (pitch above home,
chord root)); no constant is added.
  ret[i] = the earliest earlier line that line i returns, or none.
  A section begins at line i when a run of returns begins or breaks there: ret[i] exists and line i-1 did not return
  the line just before ret[i]; or ret[i] is none and line i-1 had returned something (a run of returns has ended).
  The line a run begins by returning also begins a section (its first hearing).
So the section is the largest span that comes back whole. Named limits: a verse and chorus always heard together are
read as one section (nothing in the notes parts them); a song with no return is one section; a refrain line inside a
verse is its own section."""
import sys, os, copy
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "join")); sys.path.insert(0, os.path.join(HERE, "..", "equations"))
from JJ_module import _tokens
from held import _agree

def _lines(song):
    """the song's lines in order, each with its notes and chords, and its (pc, d, root) signature"""
    out = []
    for sec in song["sections"]:
        chs = sec.get("chords", [[]] * len(sec["lines"]))
        for ln, ch in zip(sec["lines"], chs): out.append((ln, ch))
    one = {"key": song["key"], "beats": song["beats"], "sections": [{"lines": [l for l, c in out], "chords": [c for l, c in out]}]}
    notes, _ = _tokens(one); sigs, cur = [], []
    for n in notes:
        cur.append((n["pc"], n["d"], n["r"]))
        if n.get("line_end"): sigs.append(cur); cur = []
    # lines with no sounding note keep an empty signature
    full, k = [], 0
    for ln, ch in out:
        if any(m is not None for d, m in ln): full.append(sigs[k]); k += 1
        else: full.append([])
    return out, full

def starts(song):
    lines, sig = _lines(song); n = len(sig)
    ret = [None] * n
    same = lambda i, j: bool(sig[i]) and len(sig[j]) == len(sig[i]) and _agree(sig[i], sig[j]) >= 0.75
    for i in range(n):
        ret[i] = next((j for j in range(i) if same(i, j)), None)
    st = {0}
    for i in range(1, n):
        if ret[i] is not None and not (ret[i - 1] is not None and ret[i - 1] == ret[i] - 1):
            st.add(i); st.add(ret[i])
        elif ret[i] is None and ret[i - 1] is not None:
            st.add(i)
    return sorted(st), lines

def regroup(song):
    st, lines = starts(song); out = copy.deepcopy(song); secs = []
    for a, b in zip(st, st[1:] + [len(lines)]):
        secs.append({"lines": [copy.deepcopy(lines[k][0]) for k in range(a, b)], "chords": [copy.deepcopy(lines[k][1]) for k in range(a, b)]})
    out["sections"] = secs
    return out
