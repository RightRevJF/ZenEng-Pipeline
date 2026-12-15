"""FRAMEWORK predictions P-a (final lengthening grows with the boundary's level) and P-b (a refrain widens its range rather than
raising its level) on CoCoPops, with every choice the rule files leave open (FRAMEWORK_V5_CHECK.md, findings S, T, U, V) as a named option.

Rules: origin/research-vectors reports/research_vectors/rules/Pa_RULE.md and Pb_RULE.md (15 Dec). Parser: J6_moments/run.py's parse()
(loaded read-only by importlib, as bench/i4_b3/run.py does), with two additions read from the same .hum text by our own code:
  - which notes are sung: the **leadinstrument spine as a running state, a note sung when the lead names a voice or the note carries a
    syllable (cocopops_to_record.py's rule); aligned to parse()'s notes by pitch sequence, falling back to "has a syllable" if alignment fails;
  - which label marks are sub-labels (*>Label>>Fadeout, written with a double '>' inside a section).
J6's rating columns are never used here; J6.DRY is set True so parse() replaces them with noise.
Hooktheory is not used: the bench's Hooktheory records carry no words and no section names (every clip "Clip n"; J4-oh), so neither
rule can run there as written.

Usage:
  python3 pab.py --dry                 counts only (qualifying songs; lines and notes per song); no D, W, Lo, Hi or range is computed.
  python3 pab.py --run --rule PATH --pa '{json opts}' --pb '{json opts}' [--corpus bench|all]
                                       the reading; refuses unless pab.py and PATH are committed, unmodified and pushed to
                                       origin/judging-research. Not run by the builder.
CoCoPops (CC BY-NC 4.0) is read from /home/claude/corp/CoCoPops/Billboard/Data, outside the repository; nothing from it is written here
beyond counts and the file names of songs.
"""
import os, sys, re, glob, json, math, random, argparse, collections, importlib.util, bisect
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); FW = os.path.dirname(HERE); JR = os.path.dirname(FW)
DATA = "/home/claude/corp/CoCoPops/Billboard/Data"
EPS = 1e-9

# ----------------------------------------------------------------------------------------------------------------------------------
# options
# ----------------------------------------------------------------------------------------------------------------------------------
PA_OPTS = dict(
    sung="lead_or_syl",          # lead_or_syl (cocopops_to_record) | syl (a note with a syllable, '_' included)
    graces="keep",               # keep: kern 'Q' grace notes are timed notes, as parse() and cocopops_to_record both read them (only
                                 #   lower-case 'q' is skipped) | drop: left out (their 1/16 or so of clock stays as a small gap)
    line_def="lyric",            # lyric: LINE_END_HOLD's lines on CoCoPops (cocopops_to_record: a word ending in a rhyme letter or punctuation
                                 #   ends the line; the next syllable starts one) | rest: J6 features' lines (a rest of a beat or more)
    boundary="instance",         # instance: every *>Label> mark starts a section (Verse, Verse = two) | name: only a change of label text
    sublabels="section",         # section: a *>Label>> sub-label starts a section (as parse() and the converter read it) | ignore
    pickup="own",                # a line cut by a section boundary whose old part lies wholly in the bar before the new section (a pickup):
                                 #   own: the old part is a line of its own in the old section (as the converter numbers lines)
                                 #   merge: the old part is joined to the line that follows, in the new section
                                 #   own_new: the old part is a line of its own, placed in the new section
    rest_clause=True,            # True: r's numerator = last note + following rest (capped) | False: the note alone
    cap_on="rest",               # rest: min(rest, one bar) is added | sum: (note + rest) capped at one bar (never below the note)
    rest_to="next_sung",         # next_sung: rest up to the next sung note | downbeat: if that note is a pickup, up to the new section's downbeat
    final_by="label_or_silence", # label_or_silence: section-final = last line before a label change or before >= one bar with no sung note | label
                                 # label_next (Pa_RULE mended 15:35): a kept line is section-final iff the NEXT KEPT line lies in a section whose
                                 #   label text differs (an unsung or dropped section between is passed over; never by a rest)
    silence_def="gap",           # gap: next sung onset - line end >= one bar | empty_bar: a whole bar with no sung note lies between
    drop_short="after",          # after: the section's last sung line is chosen first, then left out if under min_notes (literal reading)
                                 # before: lines under min_notes are dropped first, then the last remaining line is section-final
    min_notes=3,
    median_incl_last=True,       # True: the line's median duration includes its last note (LINE_END_HOLD) | False
    min_final=2, min_internal=4,
)
PB_OPTS = dict(
    sung="lead_or_syl", graces="keep", line_def="lyric", boundary="instance", sublabels="section",
    refrain="chorus",            # chorus: labels starting "chorus" (the converter's kind chorus) | family: + refrain, hook, postchorus
    arrival="first_label",       # first_label: the first refrain-labelled section | first_sung: the first one with a sung note
                                 # first_min (Pb_RULE mended): the first one with >= min_notes sung notes (as the converter assigns notes)
    f_extent="instance",         # instance: that one section | run: with refrain-labelled sections that follow it directly
    e_scope="all_before",        # all_before: every sung note before the arrival (as written) | previous_section: the last sung section before it
                                 # previous_nonrefrain (Pb_RULE mended): the last sung section before it, dropped ("E is a refrain") if its
                                 #   label is a refrain label
    pickup_to="E",               # E: a pickup into the arrival stays in E (as the converter assigns it) | F
    pickup_def="bar",            # bar: a line's old part lying wholly in the bar before the new section | line (Pb_RULE mended: "the notes
                                 #   after E's last line ends"): every note of a line that begins in E and continues into the arrival
                                 # line_lastbar (of record, RULE_MAP.md): those notes of such a line that lie in the bar just before the
                                 #   arrival's first bar (a lyric line that runs on from E because its end carries no mark is not a pickup)
    min_notes=12,
    pct_method="linear",         # numpy.percentile method (numpy's default, 'linear' = type 7)
    weight="note",               # note: one value per note (as written) | duration: percentiles weighted by note duration
    ties="drop",                 # W == 0 in the sign test: drop (conventional sign test) | against (counted as not > 0)
)
FAMILY = ("chorus", "refrain", "hook", "postchorus", "post-chorus", "post chorus")

PA_AS_WRITTEN = dict(PA_OPTS)
PA_MENDED = dict(PA_OPTS, final_by="label", rest_clause=False)
PB_AS_WRITTEN = dict(PB_OPTS)
PB_MENDED = dict(PB_OPTS, refrain="family", arrival="first_sung")
# the rule files as mended by research vectors at 15:35 (origin/research-vectors 6d74d99c), every clause mapped in RULE_MAP.md
PA_RULE2 = dict(PA_OPTS, final_by="label_next", drop_short="before", boundary="instance", rest_clause=True, cap_on="rest",
                rest_to="next_sung", median_incl_last=True)
PB_RULE2 = dict(PB_OPTS, refrain="chorus", arrival="first_min", e_scope="previous_nonrefrain", pickup_to="F", pickup_def="line_lastbar",
                f_extent="instance", weight="duration", ties="drop")

PA_CHOICES = dict(sung=["lead_or_syl", "syl"], graces=["keep", "drop"], line_def=["lyric", "rest"], boundary=["instance", "name"], sublabels=["section", "ignore"],
                  pickup=["own", "merge", "own_new"], rest_clause=[True, False], cap_on=["rest", "sum"], rest_to=["next_sung", "downbeat"],
                  final_by=["label_or_silence", "label", "label_next"], silence_def=["gap", "empty_bar"], drop_short=["after", "before"],
                  median_incl_last=[True, False])
PB_CHOICES = dict(sung=["lead_or_syl", "syl"], graces=["keep", "drop"], line_def=["lyric", "rest"], boundary=["instance", "name"], sublabels=["section", "ignore"],
                  refrain=["chorus", "family"], arrival=["first_label", "first_sung", "first_min"], f_extent=["instance", "run"],
                  e_scope=["all_before", "previous_section", "previous_nonrefrain"], pickup_to=["E", "F"], pickup_def=["bar", "line", "line_lastbar"], weight=["note", "duration"], ties=["drop", "against"])
# options that change only values, never which songs or lines qualify
PA_VALUE_ONLY = {"rest_clause", "cap_on", "rest_to", "median_incl_last"}
PB_VALUE_ONLY = {"pct_method", "weight", "ties"}


def _opts(base, o):
    o = dict(base, **(o or {}))
    bad = [k for k in o if k not in base]
    if bad: raise ValueError(f"unknown option(s) {bad}")
    return o


# ----------------------------------------------------------------------------------------------------------------------------------
# loading (J6's parser + the lead spine and sub-label marks)
# ----------------------------------------------------------------------------------------------------------------------------------
_J6 = None


def j6():
    global _J6
    if _J6 is None:
        try: import cmudict  # noqa: F401  (J6 imports it for stress; pab never reads stress)
        except ImportError:
            import types; stub = types.ModuleType("cmudict"); stub.dict = lambda: {}; sys.modules["cmudict"] = stub
        spec = importlib.util.spec_from_file_location("j6run", os.path.join(FW, "J6_moments", "run.py"))
        _J6 = importlib.util.module_from_spec(spec); spec.loader.exec_module(_J6)
        _J6.DRY = True                      # ratings are replaced by noise in parse(); this file never reads them
    return _J6


def _scan(text, J):
    """our own pass over the rows parse() reads: lead state per new kern note token; label marks (name, sub-label?)"""
    types = None; lead = ""; toks = []; labs = []; KN = LI = None
    for l in text.splitlines():
        if not l or l.startswith("!"): continue
        c = l.split("\t")
        if l.startswith("**"):
            types = c; KN = types.index("**kern"); LI = types.index("**leadinstrument") if "**leadinstrument" in types else None; continue
        if types is None or len(c) != len(types): continue
        if l.startswith("*"):
            m = re.match(r"^\*(>+)Label(>+)(.+)$", c[0])
            if m: labs.append((m.group(3).lower(), len(m.group(2)) > 1))
            continue
        if l.startswith("="): continue
        if LI is not None and c[LI] not in (".", "", "_"): lead = c[LI].lower()
        k = c[KN]
        if k in (".", ""): continue
        tok = k.split()[0]; d = J.recip(tok)
        if d and d > 0 and "r" not in tok:
            p = J.kpitch(tok)
            if p is not None: toks.append(dict(midi=p, tie=("]" in tok or "_" in tok), lead=lead, Q="Q" in tok))
    return toks, labs


def bench_ok(text):
    """cocopops_to_record.convert's refusals, read from the kern spine: a metre change; a metre not 4/4, 3/4, 6/8, 2/4; no key token.
    Songs passing are the bench's CoCoPops set (77 of 100, COCOPOPS_COUNT.md)."""
    rows = [l.split("\t") for l in text.splitlines() if l and not l.startswith("!")]
    head = next(r for r in rows if r[0].startswith("**")); K = head.index("**kern")
    ms, key = set(), False
    for r in rows[rows.index(head) + 1:]:
        if len(r) <= K: continue
        k = r[K]
        if re.match(r"\*M\d+/\d+", k): ms.add(k[2:])
        if re.match(r"\*([A-Ga-g])([#-]*):", k): key = True
    if len(ms) > 1: return False, "metre changes"
    m = ms.pop() if ms else "4/4"
    if m not in ("4/4", "3/4", "6/8", "2/4"): return False, f"metre {m}"
    if not key: return False, "no key token"
    return True, ""


def load_song(path):
    J = j6(); text = open(path, errors="ignore").read()
    S = J.parse(path, random.Random(0))
    toks, labs = _scan(text, J)
    notes = S["notes"]; j = 0; ok = True; got = []
    for t in toks:
        if t["tie"] and j > 0 and notes[j - 1]["midi"] == t["midi"]:
            nj = notes[j] if j < len(notes) else None                                  # parse() joins a tie only when contiguous
            if not (nj is not None and nj["midi"] == t["midi"] and nj["syl"] in (None, "_")
                    and abs(nj["on"] - notes[j - 1]["on"] - notes[j - 1]["dur"]) > 1e-6): continue
        if j >= len(notes) or notes[j]["midi"] != t["midi"]: ok = False; break
        got.append(t); j += 1
    ok = ok and j == len(notes)
    for i, n in enumerate(notes):
        n["lead"] = got[i]["lead"] if ok else None
        n["graceQ"] = got[i]["Q"] if ok else None
    S["lead_aligned"] = ok
    S["sub"] = [s for _, s in labs] if [x for x, _ in labs] == S["labels"] else [False] * len(S["labels"])
    S["sub_aligned"] = [x for x, _ in labs] == S["labels"]
    S["bench"], S["bench_why"] = bench_ok(text)
    S["path"] = path
    return S


# ----------------------------------------------------------------------------------------------------------------------------------
# shared structure: sung notes, sections, lines
# ----------------------------------------------------------------------------------------------------------------------------------
def bar_len(S, b):
    m = S["bars"][b]["meter"]; return 4.0 * m[0] / m[1]


def beat(S, b):
    return 1.5 if S["bars"][b]["meter"][1] == 8 else 1.0


def is_sung(n, o):
    if o.get("graces", "keep") == "drop" and n.get("graceQ"): return False
    if o["sung"] == "syl" or n.get("lead") is None: return n.get("syl") is not None
    return "voice" in n["lead"] or "vocal" in n["lead"] or n.get("syl") is not None


def sections(S, o):
    """inst (parse()'s label instance; -1 before the first label) -> section index; names; first bar and downbeat of each section"""
    labels = S["labels"]; sub = S.get("sub") or [False] * len(labels)
    sec = {-1: 0}; names = ["(start)"]; cur = 0
    for i, lab in enumerate(labels):
        if o["sublabels"] == "ignore" and sub[i]: sec[i] = cur; continue
        if o["boundary"] == "name" and names[cur] == lab: sec[i] = cur; continue
        cur += 1; names.append(lab); sec[i] = cur
    first_bar = {}
    last = -1
    for b, bar in enumerate(S["bars"]):
        if bar.get("inst") is not None: last = bar["inst"]
        s = sec[last]
        first_bar.setdefault(s, b)
    down = {s: S["bars"][b]["start"] for s, b in first_bar.items()}
    return sec, names, first_bar, down


def _text(n):
    s = n.get("syl"); return "" if s in (None, "_", ".", "") else s


def build_lines(S, o):
    """sung notes cut into lines (o['line_def']), then cut at section changes, pickups handled by o.get('pickup', 'own').
    Returns (lines, sung, info); a line is dict(notes, sec, pickup: bool, target: section a pickup leads into or None)."""
    sec, names, first_bar, down = sections(S, o)
    sung = sorted((n for n in S["notes"] if is_sung(n, o)), key=lambda n: n["on"])
    for n in sung: n["_sec"] = sec[n["inst"]]
    raw = []
    if o["line_def"] == "lyric":
        lineend = {}; cur = []
        words = []
        for n in sung:
            t = _text(n)
            if not t: continue
            if not t.startswith("-") or not cur:
                if cur: words.append(cur)
                cur = []
            cur.append(n)
            if not t.rstrip(".,?!;:'\"").endswith("-"): words.append(cur); cur = []
        if cur: words.append(cur)
        for w in words:
            last = w[-1]; lineend[id(last)] = bool(last.get("rhyme")) or bool(re.search(r"[.,;:?!]\W*$", _text(last)))
        ended = False
        for n in sung:
            t = _text(n)
            if not raw or (ended and t): raw.append([])
            if t: ended = False
            raw[-1].append(n)
            if lineend.get(id(n)): ended = True
    elif o["line_def"] == "rest":
        prev = None
        for n in sung:
            if prev is None or n["on"] - (prev["on"] + prev["dur"]) >= beat(S, n["bar"]) - EPS: raw.append([])
            raw[-1].append(n); prev = n
    else: raise ValueError(o["line_def"])
    lines = []; npick = 0
    mode = o.get("pickup", "own")
    for ln in raw:
        pieces = []
        for n in ln:
            if not pieces or pieces[-1][0] != n["_sec"]: pieces.append((n["_sec"], []))
            pieces[-1][1].append(n)
        out = []
        for k, (s, ns) in enumerate(pieces):
            nxt = pieces[k + 1][0] if k + 1 < len(pieces) else None
            pick = nxt is not None and all(x["bar"] == first_bar[nxt] - 1 for x in ns)
            out.append(dict(notes=ns, sec=s, pickup=pick, target=nxt if pick else None, cont=nxt))
        k = 0; done = []
        while k < len(out):
            L = out[k]
            if L["pickup"]:
                npick += 1
                if mode == "merge": out[k + 1] = dict(out[k + 1], notes=L["notes"] + out[k + 1]["notes"], merged_pickup=L["notes"]); k += 1; continue
                if mode == "own_new": L = dict(L, sec=L["target"])
                elif mode != "own": raise ValueError(mode)
            done.append(L); k += 1
        lines += done
    pick_notes = {}
    for L in lines:
        for n in (L["notes"] if L["pickup"] else L.get("merged_pickup", [])): pick_notes[id(n)] = L["target"] if L["pickup"] else L["sec"]
    return lines, sung, dict(sec=sec, names=names, first_bar=first_bar, down=down, n_pickups=npick, pick_notes=pick_notes)


# ----------------------------------------------------------------------------------------------------------------------------------
# P-a
# ----------------------------------------------------------------------------------------------------------------------------------
def pa_classify(S, o=None):
    """which lines are section-final, section-internal or left out. Counts only; no duration ratio is computed here."""
    o = _opts(PA_OPTS, o)
    lines, sung, info = build_lines(S, o)
    onsets = [n["on"] for n in sung]; bstarts = [b["start"] for b in S["bars"]]
    for L in lines:
        last = L["notes"][-1]; end = last["on"] + last["dur"]
        i = bisect.bisect_right(onsets, last["on"] + EPS); nxt = sung[i] if i < len(sung) else None
        L["end"] = end; L["next"] = nxt
        if nxt is None: L["silent_after"] = True
        elif o["silence_def"] == "gap": L["silent_after"] = nxt["on"] - end >= bar_len(S, last["bar"]) - EPS
        elif o["silence_def"] == "empty_bar":
            j = bisect.bisect_left(bstarts, end - EPS)
            L["silent_after"] = any(S["bars"][k]["end"] <= nxt["on"] + EPS and S["bars"][k]["end"] - S["bars"][k]["start"] > EPS
                                    for k in range(j, min(j + 2, len(S["bars"]))))
        else: raise ValueError(o["silence_def"])
        L["kept"] = len(L["notes"]) >= o["min_notes"]
    blocks = []
    for i, L in enumerate(lines):
        new = not blocks or L["sec"] != lines[i - 1]["sec"] or (o["final_by"] == "label_or_silence" and lines[i - 1]["silent_after"])
        if o["final_by"] not in ("label", "label_or_silence", "label_next"): raise ValueError(o["final_by"])
        if new: blocks.append([])
        blocks[-1].append(L)
    final, internal = [], []
    if o["final_by"] == "label_next":
        names = info["names"]; kept = [L for L in lines if L["kept"]] if o["drop_short"] == "before" else None
        if kept is None: raise ValueError("label_next needs drop_short=before (the rule drops short lines first)")
        for i, L in enumerate(kept[:-1]):
            (final if names[kept[i + 1]["sec"]] != names[L["sec"]] else internal).append(L)
        blocks = []                                  # the song's last kept line is never classed (left out below as well)
    for B in blocks:
        kept = [L for L in B if L["kept"]]
        if o["drop_short"] == "before": f = kept[-1] if kept else None
        elif o["drop_short"] == "after": f = B[-1] if B[-1]["kept"] else None
        else: raise ValueError(o["drop_short"])
        for L in kept: (final if L is f else internal).append(L)
    if lines:
        song_last = ([L for L in lines if L["kept"]] or [None])[-1] if o["drop_short"] == "before" else lines[-1]
        final = [L for L in final if L is not song_last]; internal = [L for L in internal if L is not song_last]
    q = len(final) >= o["min_final"] and len(internal) >= o["min_internal"]
    return dict(final=final, internal=internal, lines=lines, info=info, qualifies=q,
                counts=dict(lines=len(lines), kept=sum(L["kept"] for L in lines), final=len(final), internal=len(internal),
                            pickups=info["n_pickups"], sung_notes=len(sung)))


def pa_r(S, L, o):
    """the line's ratio r (VALUES: never called by --dry)"""
    ns = L["notes"]; last = ns[-1]; d = last["dur"]
    durs = [n["dur"] for n in (ns if o["median_incl_last"] else ns[:-1])]
    med = float(np.median(durs))
    if not o["rest_clause"]: return d / med
    nxt = L["next"]
    if nxt is None: rest = 0.0
    else:
        to = nxt["on"]
        if o["rest_to"] == "downbeat":
            pk = L["_pick_notes"].get(id(nxt))
            if pk is not None: to = max(to, L["_down"][pk])
        elif o["rest_to"] != "next_sung": raise ValueError(o["rest_to"])
        rest = max(0.0, to - L["end"])
    bl = bar_len(S, last["bar"])
    if o["cap_on"] == "rest": num = d + min(rest, bl)
    elif o["cap_on"] == "sum": num = max(d, min(d + rest, bl))
    else: raise ValueError(o["cap_on"])
    return num / med


def pa_D(S, o=None):
    """D for one song, or None if it does not qualify (VALUES)"""
    o = _opts(PA_OPTS, o); c = pa_classify(S, o)
    if not c["qualifies"]: return None
    for L in c["final"] + c["internal"]: L["_pick_notes"] = c["info"]["pick_notes"]; L["_down"] = c["info"]["down"]
    lf = [math.log(pa_r(S, L, o)) for L in c["final"]]; li = [math.log(pa_r(S, L, o)) for L in c["internal"]]
    return float(np.mean(lf) - np.mean(li))


def sign_test(xs, ties="drop"):
    """one-sided sign test for median > 0. ties: drop (zeros left out) | against (zeros count as not > 0)"""
    from scipy import stats
    pos = sum(1 for x in xs if x > 0); neg = sum(1 for x in xs if x < 0); zero = len(xs) - pos - neg
    n = pos + neg if ties == "drop" else len(xs)
    if ties not in ("drop", "against"): raise ValueError(ties)
    p = float(stats.binomtest(pos, n, 0.5, alternative="greater").pvalue) if n else None
    return dict(n=len(xs), pos=pos, neg=neg, zero=zero, p=p)


def pa_test(Ds, min_songs=30):
    Ds = [d for d in Ds if d is not None]
    t = sign_test(Ds, "drop")
    return dict(songs=len(Ds), median=float(np.median(Ds)) if Ds else None, under_power=len(Ds) < min_songs, **t)


# ----------------------------------------------------------------------------------------------------------------------------------
# P-b
# ----------------------------------------------------------------------------------------------------------------------------------
def _is_refrain(name, o):
    if o["refrain"] == "chorus": return name.startswith("chorus")
    if o["refrain"] == "family": return any(name.startswith(f) for f in FAMILY)
    raise ValueError(o["refrain"])


def pb_select(S, o=None):
    """E and F (note lists) and the song's status. Counts only; no pitch is read here."""
    o = _opts(PB_OPTS, o)
    lines, sung, info = build_lines(S, dict(o, pickup="own"))
    names = info["names"]; nsec = len(names)
    by = collections.defaultdict(list)
    for n in sung: by[n["_sec"]].append(n)
    cand = [s for s in range(nsec) if _is_refrain(names[s], o)]
    if o["arrival"] == "first_sung": cand = [s for s in cand if by[s]]
    elif o["arrival"] == "first_min": cand = [s for s in cand if len(by[s]) >= o["min_notes"]]
    elif o["arrival"] != "first_label": raise ValueError(o["arrival"])
    if not cand: return dict(status="no refrain", E=[], F=[], arrival=None)
    a = cand[0]; fs = [a]
    if o["f_extent"] == "run":
        while fs[-1] + 1 < nsec and _is_refrain(names[fs[-1] + 1], o): fs.append(fs[-1] + 1)
    elif o["f_extent"] != "instance": raise ValueError(o["f_extent"])
    F = [n for s in fs for n in by[s]]
    if o["e_scope"] == "all_before": E = [n for s in range(a) for n in by[s]]
    elif o["e_scope"] in ("previous_section", "previous_nonrefrain"):
        prev = [s for s in range(a) if by[s]]; E = list(by[prev[-1]]) if prev else []
        if o["e_scope"] == "previous_nonrefrain" and prev and _is_refrain(names[prev[-1]], o):
            return dict(status="E is a refrain", E=[], F=[], arrival=names[a])
    else: raise ValueError(o["e_scope"])
    if o["pickup_def"] == "bar": pick = [n for L in lines if L["pickup"] and L["target"] == a for n in L["notes"]]
    elif o["pickup_def"] == "line":
        eids = {id(n) for n in E}
        pick = [n for L in lines if L.get("cont") == a for n in L["notes"] if id(n) in eids]
    elif o["pickup_def"] == "line_lastbar":
        eids = {id(n) for n in E}; fb = info["first_bar"][a]
        pick = [n for L in lines if L.get("cont") == a for n in L["notes"] if id(n) in eids and n["bar"] == fb - 1]
    else: raise ValueError(o["pickup_def"])
    if o["pickup_to"] == "F":
        ids = {id(n) for n in pick}; E = [n for n in E if id(n) not in ids]; F = sorted(pick + F, key=lambda n: n["on"])
    elif o["pickup_to"] != "E": raise ValueError(o["pickup_to"])
    if not [n for s in range(a) for n in by[s]]: st = "refrain first (E empty)"
    elif len(F) == 0: st = "first arrival unsung"
    elif len(E) < o["min_notes"]: st = f"E under {o['min_notes']}"
    elif len(F) < o["min_notes"]: st = f"F under {o['min_notes']}"
    else: st = "ok"
    return dict(status=st, E=E, F=F, arrival=names[a], arrival_index=a, pickup_notes=len(pick))


def wquant(x, w, q, method):
    x = np.asarray(x, float)
    if w is None: return float(np.percentile(x, 100 * q, method=method))
    w = np.asarray(w, float); i = np.argsort(x, kind="stable"); x, w = x[i], w[i]
    cw = (np.cumsum(w) - 0.5 * w) / w.sum()
    return float(np.interp(q, cw, x))


def pb_values(sel, o=None):
    """W, Lo, Hi for one selected song (VALUES: never called by --dry)"""
    o = _opts(PB_OPTS, o)
    if sel["status"] != "ok": return None
    def qs(ns):
        x = [n["midi"] for n in ns]; w = [n["dur"] for n in ns] if o["weight"] == "duration" else None
        if o["weight"] not in ("note", "duration"): raise ValueError(o["weight"])
        return wquant(x, w, 0.10, o["pct_method"]), wquant(x, w, 0.90, o["pct_method"]), wquant(x, w, 0.50, o["pct_method"])
    e10, e90, e50 = qs(sel["E"]); f10, f90, f50 = qs(sel["F"])
    return dict(W=(f90 - f10) - (e90 - e10), Lo=f10 - e10, Hi=f90 - e90, Mid=f50 - e50)


def pb_test(rows, o=None, min_songs=30):
    """rows: pb_values outputs. Prediction 1: sign test on W. Prediction 2: among W > 0, how many have Lo < 0 (one-sided binomial > half)."""
    from scipy import stats
    o = _opts(PB_OPTS, o); rows = [r for r in rows if r is not None]
    W = [r["W"] for r in rows]; t1 = sign_test(W, o["ties"])
    wide = [r for r in rows if r["W"] > 0]; lo = sum(1 for r in wide if r["Lo"] < 0)
    p2 = float(stats.binomtest(lo, len(wide), 0.5, alternative="greater").pvalue) if wide else None
    return dict(songs=len(rows), under_power=len(rows) < min_songs, median_W=float(np.median(W)) if W else None, sign_W=t1,
                widened=len(wide), widened_lower_too=lo, p2=p2, median_Hi=float(np.median([r["Hi"] for r in rows])) if rows else None)


# ----------------------------------------------------------------------------------------------------------------------------------
# dry and run
# ----------------------------------------------------------------------------------------------------------------------------------
def load_corpus():
    songs, skipped = [], {}
    for f in sorted(glob.glob(os.path.join(DATA, "*.varms.hum"))):
        try: songs.append(load_song(f))
        except Exception as e: skipped[os.path.basename(f)] = f"{type(e).__name__}: {str(e)[:100]}"
    return songs, skipped


def _flip_settings(base, choices, value_only):
    out = []
    for k, vals in choices.items():
        if k in value_only: continue
        for v in vals:
            if v != base[k]: out.append((f"{k}={v}", dict(base, **{k: v})))
    return out


def _refuse(*a, **k):
    raise RuntimeError("--dry: a value function was called; nothing is computed on real songs")


def dry(out_path):
    g = globals()
    for f in ("pa_r", "pa_D", "pb_values", "wquant", "pa_test", "pb_test", "sign_test"): g[f] = _refuse   # the dry path cannot reach a value
    songs, skipped = load_corpus()
    P = []; pr = lambda *a: P.append(" ".join(str(x) for x in a))
    pr("pab.py --dry: COUNTS ONLY. No D, W, Lo, Hi, range, ratio or pitch percentile is computed on any song.")
    pr("Hooktheory: not used. The bench's Hooktheory records have no words and no section names (every clip 'Clip n'; J4-oh), so neither rule runs there as written.")
    pr("As written: PA_AS_WRITTEN / PB_AS_WRITTEN in pab.py. Mended: P-a final_by=label, rest_clause=False; P-b refrain=family, arrival=first_sung (other options as written).")
    pr(f"CoCoPops files *.varms.hum: {len(songs) + len(skipped)}; parsed: {len(songs)}; parse failures: {len(skipped)} {skipped if skipped else ''}")
    bench = [S for S in songs if S["bench"]]
    why = collections.Counter(S["bench_why"] for S in songs if not S["bench"])
    pr(f"bench set (cocopops_to_record accepts): {len(bench)}; refused: {dict(why)}")
    pr(f"lead spine aligned to parse()'s notes: {sum(S['lead_aligned'] for S in songs)} of {len(songs)} "
       f"(fallback 'has a syllable' on: {[os.path.basename(S['path']) for S in songs if not S['lead_aligned']]})")
    pr(f"sub-label marks aligned: {sum(S['sub_aligned'] for S in songs)} of {len(songs)}")
    gq = [(os.path.basename(S["path"]).replace(".varms.hum", ""), sum(1 for n in S["notes"] if n.get("graceQ"))) for S in songs]
    pr(f"kern 'Q' grace notes read as timed notes by parse() (and by cocopops_to_record): {sum(g for _, g in gq)} in {sum(1 for _, g in gq if g)} songs "
       f"(aligned songs only) {[x for x in gq if x[1]]}")
    lab = collections.Counter(); sub = collections.Counter(); per = collections.Counter()
    for S in songs:
        for l, s in zip(S["labels"], S.get("sub") or [False] * len(S["labels"])): (sub if s else lab)[l] += 1
        for l in set(S["labels"]): per[l] += 1
    pr("section labels as parse() reads them (lower case), marks over all 100 files [songs having it]:")
    pr("  " + ", ".join(f"{k} {v} [{per[k]}]" for k, v in lab.most_common()))
    pr("  sub-labels (*>Label>>x): " + ", ".join(f"{k} {v}" for k, v in sub.most_common()))
    pr("  labels in the refrain family other than 'chorus': " + (", ".join(k for k in lab if _is_refrain(k, dict(refrain="family")) and not k.startswith("chorus")) or "none"))
    no_sung = [os.path.basename(S["path"]) for S in songs if not any(is_sung(n, PA_OPTS) for n in S["notes"])]
    pr(f"songs with no sung note: {len(no_sung)} {no_sung}")

    for corpus_name, corpus in (("bench (77)", bench), ("all (100)", songs)):
        pr(""); pr(f"===== corpus: {corpus_name}: {len(corpus)} songs =====")
        pr("P-a: qualifying songs (>= 2 section-final and >= 4 section-internal lines of >= 3 notes; song's last line left out)")
        settings = [("AS WRITTEN", PA_AS_WRITTEN), ("MENDED (label change only, note alone)", PA_MENDED)]
        settings += [("as written, " + k, v) for k, v in _flip_settings(PA_AS_WRITTEN, PA_CHOICES, PA_VALUE_ONLY)]
        settings += [("mended, " + k, v) for k, v in _flip_settings(PA_MENDED, PA_CHOICES, PA_VALUE_ONLY)]
        for name, o in settings:
            cs = [pa_classify(S, o) for S in corpus]
            pr(f"  {name:55s} qualifying {sum(c['qualifies'] for c in cs):3d}; lines kept {sum(c['counts']['kept'] for c in cs)}, "
               f"final {sum(c['counts']['final'] for c in cs)}, internal {sum(c['counts']['internal'] for c in cs)}, pickups {sum(c['counts']['pickups'] for c in cs)}")
        pr(f"  (options changing values only, not counts: {sorted(PA_VALUE_ONLY)})")
        pr("P-b: qualifying songs (>= 12 notes in E and in F; refrain-first songs drop out)")
        settings = [("AS WRITTEN", PB_AS_WRITTEN), ("MENDED (Chorus family, first sung chorus)", PB_MENDED)]
        settings += [("as written, " + k, v) for k, v in _flip_settings(PB_AS_WRITTEN, PB_CHOICES, PB_VALUE_ONLY)]
        settings += [("mended, " + k, v) for k, v in _flip_settings(PB_MENDED, PB_CHOICES, PB_VALUE_ONLY)]
        for name, o in settings:
            ss = [pb_select(S, o) for S in corpus]; st = collections.Counter(s["status"] for s in ss)
            pr(f"  {name:55s} qualifying {st.get('ok', 0):3d}; {dict(sorted(st.items()))}")
        pr(f"  (options changing values only, not counts: {sorted(PB_VALUE_ONLY)})")

    pr(""); pr("===== per song, bench set: P-a lines (kept / final / internal / pickup fragments) and P-b notes (E / F, status) =====")
    pr(f"{'song':48s} | Pa as written       | Pa mended           | Pb as written                | Pb mended")
    for S in bench:
        a1, a2 = pa_classify(S, PA_AS_WRITTEN), pa_classify(S, PA_MENDED)
        b1, b2 = pb_select(S, PB_AS_WRITTEN), pb_select(S, PB_MENDED)
        fa = lambda c: f"{c['counts']['kept']:3d}/{c['counts']['final']:2d}/{c['counts']['internal']:3d}/{c['counts']['pickups']:2d} {'Q' if c['qualifies'] else '-'}"
        fb = lambda s: f"E {len(s['E']):3d} F {len(s['F']):3d} {'Q' if s['status'] == 'ok' else s['status']}"
        pr(f"{os.path.basename(S['path']).replace('.varms.hum', '')[:48]:48s} | {fa(a1):19s} | {fa(a2):19s} | {fb(b1):28s} | {fb(b2)}")
    txt = "\n".join(P) + "\n"
    open(out_path, "w").write(txt); print(txt)


def run(args):
    sys.path[:0] = [os.path.join(JR, "run12", "experiments")]
    import common12 as C12
    for p in (os.path.abspath(__file__), os.path.abspath(args.rule)):
        if not C12._pushed_clean(p): raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed to origin/judging-research")
    pa_o = _opts(PA_OPTS, json.loads(args.pa)); pb_o = _opts(PB_OPTS, json.loads(args.pb))
    songs, skipped = load_corpus()
    if args.corpus == "bench": songs = [S for S in songs if S["bench"]]
    pa_note = dict(pa_o, rest_clause=False)
    res = dict(pa_opts=pa_o, pb_opts=pb_o, corpus=args.corpus, songs=len(songs), skipped=skipped,
               Pa=pa_test([pa_D(S, pa_o) for S in songs]), Pa_note_alone_beside=pa_test([pa_D(S, pa_note) for S in songs]),
               Pb=pb_test([pb_values(pb_select(S, pb_o), pb_o) for S in songs], pb_o))
    print(json.dumps(res, indent=1, default=float))


# ----------------------------------------------------------------------------------------------------------------------------------
# the mended rule files (15:35), run of record: dry2 (counts only) and run2 (the reading, behind the guard)
# ----------------------------------------------------------------------------------------------------------------------------------
def pa_l5_step(S, o):
    """FORMULAS L5's step, printed beside (VALUES): mean log r and mean log2 size in notes, lines (internal) and sections (final)."""
    c = pa_classify(S, o)
    if not c["qualifies"]: return None
    for L in c["final"] + c["internal"]: L["_pick_notes"] = c["info"]["pick_notes"]; L["_down"] = c["info"]["down"]
    sec_size = collections.Counter(L["sec"] for L in c["lines"] for _ in L["notes"])
    return dict(r_int=float(np.mean([math.log(pa_r(S, L, o)) for L in c["internal"]])),
                r_fin=float(np.mean([math.log(pa_r(S, L, o)) for L in c["final"]])),
                n_line=float(np.mean([math.log2(len(L["notes"])) for L in c["internal"]])),
                n_sec=float(np.mean([math.log2(sec_size[L["sec"]]) for L in c["final"]])))


def dry2(out_path):
    g = globals()
    for f in ("pa_r", "pa_D", "pb_values", "wquant", "pa_test", "pb_test", "sign_test", "pa_l5_step"): g[f] = _refuse
    songs, skipped = load_corpus(); bench = [S for S in songs if S["bench"]]
    P = []; pr = lambda *a: P.append(" ".join(str(x) for x in a))
    pr("pab.py --dry2: COUNTS ONLY under the mended rule files (PA_RULE2, PB_RULE2). No ratio, D, W, Lo, Hi or percentile is computed.")
    pr(f"bench set: {len(bench)} of {len(songs)} parsed; skipped {skipped}")
    cs = [pa_classify(S, PA_RULE2) for S in bench]
    pr(f"P-a: qualifying {sum(c['qualifies'] for c in cs)}; lines {sum(c['counts']['lines'] for c in cs)}, kept (>= 3 notes) {sum(c['counts']['kept'] for c in cs)}, "
       f"final {sum(len(c['final']) for c in cs)} (qualifying songs {sum(len(c['final']) for c in cs if c['qualifies'])}), "
       f"internal {sum(len(c['internal']) for c in cs)} (qualifying songs {sum(len(c['internal']) for c in cs if c['qualifies'])})")
    ss = [pb_select(S, PB_RULE2) for S in bench]; st = collections.Counter(x["status"] for x in ss)
    pr(f"P-b: qualifying {st.get('ok', 0)}; {dict(sorted(st.items()))}; pickup notes moved to F on qualifying songs: "
       f"{sum(x.get('pickup_notes', 0) for x in ss if x['status'] == 'ok')} in {sum(1 for x in ss if x['status'] == 'ok' and x.get('pickup_notes'))} songs")
    pr(""); pr(f"{'song':48s} | P-a kept/final/internal Q | P-b E / F status")
    for S, c, x in zip(bench, cs, ss):
        pr(f"{os.path.basename(S['path']).replace('.varms.hum', '')[:48]:48s} | {c['counts']['kept']:3d}/{len(c['final']):2d}/{len(c['internal']):3d} "
           f"{'Q' if c['qualifies'] else '-'}       | E {len(x['E']):3d} F {len(x['F']):3d} {x['status']}")
    txt = "\n".join(P) + "\n"; open(out_path, "w").write(txt); print(txt)


def _pb_beside(bench, o):
    rows = [r for r in (pb_values(pb_select(S, o), o) for S in bench) if r]
    W = [r["W"] for r in rows]; Lo = [r["Lo"] for r in rows]
    return dict(songs=len(rows), median_W=float(np.median(W)) if W else None, W=sign_test(W), median_Lo=float(np.median(Lo)) if Lo else None, Lo=sign_test(Lo))


def run2(args):
    sys.path[:0] = [os.path.join(JR, "run12", "experiments")]
    import common12 as C12
    for p in (os.path.abspath(__file__), os.path.abspath(args.rule)):
        if not C12._pushed_clean(p): raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed to origin/judging-research")
    from scipy import stats
    songs, skipped = load_corpus(); bench = [S for S in songs if S["bench"]]
    names = [os.path.basename(S["path"]).replace(".varms.hum", "") for S in bench]
    # P-a
    D = [pa_D(S, PA_RULE2) for S in bench]
    Dn = [pa_D(S, dict(PA_RULE2, rest_clause=False)) for S in bench]
    Ds = [pa_D(S, dict(PA_RULE2, cap_on="sum")) for S in bench]
    ta = pa_test(D)
    va = ("UNDER POWER (no pass)" if ta["under_power"] and ta["median"] is not None and ta["median"] > 0 and ta["p"] < 0.05 else
          "KILL (median D <= 0)" if ta["median"] is None or ta["median"] <= 0 else
          "PASS" if ta["p"] < 0.05 and not ta["under_power"] else "UNSETTLED")
    l5 = [x for x in (pa_l5_step(S, PA_RULE2) for S in bench) if x]
    l5s = dict(songs=len(l5), **{k: float(np.mean([x[k] for x in l5])) for k in ("r_int", "r_fin", "n_line", "n_sec")}) if l5 else None
    if l5s: l5s["step_per_doubling"] = (l5s["r_fin"] - l5s["r_int"]) / (l5s["n_sec"] - l5s["n_line"])
    # P-b
    sel = [pb_select(S, PB_RULE2) for S in bench]
    rows = [pb_values(x, PB_RULE2) for x in sel]
    ok = [(n, r) for n, r in zip(names, rows) if r]
    W = [r["W"] for _, r in ok]; Lo = [r["Lo"] for _, r in ok]
    t1 = sign_test(W, "drop"); t2 = sign_test(Lo, "drop")
    mW = float(np.median(W)) if W else None; mLo = float(np.median(Lo)) if Lo else None
    under = len(ok) < 30
    v1 = ("KILL 1 (median W <= 0)" if mW is None or mW <= 0 else
          ("UNDER POWER (no pass)" if under else "PASS") if t1["p"] < 0.05 else "UNSETTLED")
    v2 = ("UNDER POWER (no kill read)" if under else
          "KILL 2 (median Lo > 0, p < .05): the 'rather than raising' clause fails" if (mLo is not None and mLo > 0 and t2["p"] < 0.05)
          else "no kill 2")
    K = 3; ak = 0.05 / K
    res = dict(rule=args.rule, corpus="bench", songs=len(bench), skipped=skipped,
               Pa=dict(opts=PA_RULE2, **ta, verdict=va, at_window_alpha=dict(alpha=ak, p_below=ta["p"] is not None and ta["p"] < ak),
                       beside_note_alone=pa_test(Dn), beside_cap_on_sum=pa_test(Ds), beside_L5=l5s,
                       per_song={n: d for n, d in zip(names, D) if d is not None}),
               Pb=dict(opts=PB_RULE2, songs=len(ok), status=dict(collections.Counter(x["status"] for x in sel)),
                       W=dict(median=mW, **t1), verdict_1=v1, Lo=dict(median=mLo, **t2), verdict_2=v2,
                       at_window_alpha=dict(alpha=ak, W_p_below=t1["p"] is not None and t1["p"] < ak, Lo_p_below=t2["p"] is not None and t2["p"] < ak),
                       beside_pickup_bar=_pb_beside(bench, dict(PB_RULE2, pickup_def="bar")),
                       beside_pickup_line=_pb_beside(bench, dict(PB_RULE2, pickup_def="line")),
                       beside_median_Hi=float(np.median([r["Hi"] for _, r in ok])) if ok else None,
                       beside_median_Mid=float(np.median([r["Mid"] for _, r in ok])) if ok else None,
                       beside_Hi_pos=sum(1 for _, r in ok if r["Hi"] > 0), beside_Lo_neg=sum(1 for _, r in ok if r["Lo"] < 0),
                       per_song={n: r for n, r in ok}))
    txt = json.dumps(res, indent=1, default=float)
    open(args.out, "w").write(txt); print(txt)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry", action="store_true"); ap.add_argument("--run", action="store_true")
    ap.add_argument("--rule"); ap.add_argument("--pa", default="{}"); ap.add_argument("--pb", default="{}")
    ap.add_argument("--corpus", default="bench", choices=["bench", "all"])
    ap.add_argument("--dry2", action="store_true"); ap.add_argument("--run2", action="store_true"); ap.add_argument("--out")
    a = ap.parse_args()
    if a.dry2: dry2(os.path.join(HERE, "dry2_output.txt"))
    elif a.run2:
        if not (a.rule and a.out): raise SystemExit("--run2 needs --rule PATH and --out PATH")
        run2(a)
    elif a.dry: dry(os.path.join(HERE, "dry_output.txt"))
    elif a.run:
        if not a.rule: raise SystemExit("--run needs --rule PATH (the mended rule file, pushed)")
        run(a)
    else: ap.print_help()
