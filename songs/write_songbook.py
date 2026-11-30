"""write_songbook.py: the general songbook writer. A song record plus its approved arrangement plan in, the complete
songbook out (markdown and Word, the producer one-sheet on its own page), to the standard in
songs/STANDARD_finished_song.md. Every bar number, pitch, chord and word is read from the record; every player's
entry and way of playing from the plan. Nothing is written per song: the words that only the writer can give (what
the song is about, the emotional target, the references) come in an extras file from the song's intake.

Usage:
  python3 songs/write_songbook.py <record.song.json> <lyric_locked.md> <plan.json> <outdir>
                                  [--extras extras.json] [--printed <engrave_song outdir>] [--edition "label"]
                                  [--voice "Alto"] [--parts parts.json]
plan.json:   arrange.plan()'s dictionary (title, genre, sections[{section, kind, bars, energy, players[[inst, way]]}], stop).
extras.json: optional {"style", "feel", "about", "target", "references": [{"who", "title", "detail", "take"}],
             "checked": [lines for the production brief], "voice": "Alto"}. Anything missing is left out, said so.
--printed:   the engraver's outdir, to list the printed files and their page counts.
"""
import json, os, os, re, sys, collections, subprocess, argparse, glob
ap = argparse.ArgumentParser()
ap.add_argument("record"); ap.add_argument("lyric"); ap.add_argument("plan"); ap.add_argument("outdir")
ap.add_argument("--extras"); ap.add_argument("--printed"); ap.add_argument("--edition", default=""); ap.add_argument("--voice")
ap.add_argument("--parts")
ap.add_argument("--editions", default="", help='voice editions printed by engrave_song.py --transpose, e.g. "lower voice:-3"')
ap.add_argument("--marks", help="marks.json if the record has no 'marks' yet (the same file given to engrave_song.py)")
ap.add_argument("--transpose", type=int, default=0, help="a voice edition: the whole record moved by N semitones (as engrave_song.py --transpose)")
ap.add_argument("--title", default="", help="the title to print in place of the record's (e.g. a version: \"... V3\")")
ap.add_argument("--design", help="the song's design.json (as engrave_song.py --design)")
ap.add_argument("--no-departures", action="store_true", help="leave the design's departures out of the songbook")
ap.add_argument("--style", default="", help="the style line, as given to engrave_song.py --style")
A = ap.parse_args()
R = json.load(open(A.record)); P = json.load(open(A.plan)); X = json.load(open(A.extras)) if A.extras else {}
if A.marks: R["marks"] = json.load(open(A.marks))
def _needs_norm(R):
    return ("key" not in R or "bpm" not in R or "parts" not in R or any(len(f) == 2 for f in R["form"])
            or isinstance(R.get("tempo"), list) or isinstance(R.get("dynamics"), list))
if A.design or _needs_norm(R):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from marks_from_design import normalise
    R = normalise(R, json.load(open(A.design)) if A.design else None)
if A.transpose:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from record_tools import transpose_record
    R = transpose_record(R, A.transpose)
MARKS = R.get("marks") or {}
OUT = A.outdir; os.makedirs(OUT, exist_ok=True)
TITLE = A.title or R["title"]; FULL = TITLE + (f" ({A.edition})" if A.edition else "")
METRE, BPM, BAR = R["metre"], R["bpm"], R["bar"]; Q = 12
VOICE = A.voice or X.get("voice") or "Voice"

# ------------------------------------------------------------------ names
KEY = R["key"]["key"]; MINOR = KEY.endswith("m")
FLATKEY = KEY.rstrip("m") in {"F", "Bb", "Eb", "Ab", "Db", "Gb"} or (MINOR and KEY.rstrip("m") in {"D", "G", "C", "F"})
PN = ["C", "D♭", "D", "E♭", "E", "F", "G♭", "G", "A♭", "A", "B♭", "B"] if FLATKEY else ["C", "C♯", "D", "E♭", "E", "F", "F♯", "G", "G♯", "A", "B♭", "B"]
def root_pc0(c):
    return ({"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}[c[0]] + {"b": -1, "#": 1}.get(c[1:2], 0)) % 12
if MINOR and PN[(root_pc0(KEY) + 11) % 12].endswith("♭"):   # the leading tone in a minor key is a sharp (C♯ in D minor)
    _lt = (root_pc0(KEY) + 11) % 12; PN = list(PN); PN[_lt] = ["B♯", "C♯", "C𝄪", "D♯", "D𝄪", "E♯", "F♯", "F𝄪", "G♯", "G𝄪", "A♯", "A𝄪"][_lt]
_MK = sorted((int(m["bar"]), m["key"]) for m in (R.get("marks") or {}).get("key", []))
def nm(p, on=None):
    """a pitch's name, spelled by the key in force at tick 'on' (the starting key when no tick is given)"""
    if on is not None and _MK:
        k = KEY
        for b, kk in _MK:
            if on // R["bar"] + 1 >= b: k = kk
        if k != KEY:
            fl = k.rstrip("m") in {"F", "Bb", "Eb", "Ab", "Db", "Gb"} or (k.endswith("m") and k.rstrip("m") in {"D", "G", "C", "F"})
            pn = ["C", "D♭", "D", "E♭", "E", "F", "G♭", "G", "A♭", "A", "B♭", "B"] if fl else ["C", "C♯", "D", "D♯", "E", "F", "F♯", "G", "G♯", "A", "A♯", "B"]
            return f"{pn[p % 12]}{p // 12 - 1}"
    return f"{PN[p % 12]}{p // 12 - 1}"
def cn(c): return c.replace("#", "♯").replace("b", "♭") if re.match(r"^[A-G]", c) else ("N.C." if c.upper().replace(".", "") == "NC" else c)
def keyname(k): return cn(k.rstrip("m")) + (" minor" if k.endswith("m") else " major")
def sil_text(x):
    if x.get("text"): return x["text"]
    who = x.get("who", "band"); return ("the " if who in ("band", "strings") else "") + who + " silent"
KEYTXT = "; ".join([keyname(KEY)] + [f"{keyname(m['key'])} from bar {m['bar']}" for m in sorted(MARKS.get("key", []), key=lambda m: m["bar"])])
_PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
def root_pc(c):
    m = re.match(r"^([A-G])([b#]?)", c)
    if not m: return None                               # N.C.: no chord
    return (_PC[m.group(1)] + {"b": -1, "#": 1, "": 0}[m.group(2)]) % 12
TONIC = root_pc(KEY)
DEG = {0: "1", 1: "♭2", 2: "2", 3: "♭3", 4: "3", 5: "4", 6: "♯4", 7: "5", 8: "♭6", 9: "6", 10: "♭7", 11: "7"}

# ------------------------------------------------------------------ form, bars, beats
FORM = R["form"]; S0, t = {}, 0
for n, k, b in FORM: S0[n] = t; t += b
NB = t
BEATS = R["beats"]; NBEAT = len(BEATS)
def bar_of(tick): return tick // BAR + 1
ORD = ["first", "second", "third", "fourth"]
def at_beat(tick):
    """'at the downbeat of bar 11', 'on the second beat of bar 11', 'just after the second beat of bar 27'."""
    pos = tick % BAR; b = bar_of(tick)
    if pos in BEATS:
        i = BEATS.index(pos); return f"at the downbeat of bar {b}" if i == 0 else f"on the {ORD[i]} beat of bar {b}"
    prev = max(x for x in BEATS if x <= pos); i = BEATS.index(prev)
    nxt = [x for x in BEATS if x > pos]
    if nxt and nxt[0] - pos <= pos - prev: return f"just before the {ORD[i + 1]} beat of bar {b}"
    return f"just after the {'downbeat' if i == 0 else ORD[i] + ' beat'} of bar {b}"
def bars_txt(a, z): return f"{a}–{z}" if z > a else f"{a}"
if METRE == "6/8": beat_sec = 60.0 / BPM; seconds = NB * 2 * beat_sec; tempo_txt = f"♩. = {BPM} in 6/8 (♩ = {BPM * 3 // 2})"; felt = "felt in two (two dotted-quarter beats a bar)"
elif METRE == "3/4": seconds = NB * 3 * 60.0 / BPM; tempo_txt = f"♩ = {BPM} in 3/4"; felt = "felt " + ("one to a bar" if BPM >= 140 else "in three")
else: seconds = NB * 4 * 60.0 / BPM; tempo_txt = f"♩ = {BPM} in 4/4"; felt = "felt in four" if BPM < 120 else "felt in two"
_TCH = sorted(MARKS.get("tempo", []), key=lambda t: t["bar"])
if _TCH:                                              # the length bar by bar, at each bar's tempo
    _per = seconds / NB; seconds, cur = 0.0, BPM
    for b in range(1, NB + 1):
        for t in _TCH:
            if t["bar"] == b and t.get("bpm"): cur = t["bpm"]
        seconds += _per * BPM / cur
    _beat = "♩." if METRE == "6/8" else "♩"
    tempo_txt += "; " + "; ".join((f"{t.get('text') or 'slowing'}, easing" + (f" to {_beat} = {t['bpm']}" if t.get("bpm") else "") + f" from bar {t['bar']} to the last note")
                                  if t.get("shape") == "rit" else
                                  (f"{t.get('text') or 'a new tempo'}" + (f" ({_beat} = {t['bpm']})" if t.get("bpm") else "") + f" from bar {t['bar']}") for t in _TCH)
mins = f"{int(seconds // 60)}:{int(round(seconds % 60)):02d}"

# ------------------------------------------------------------------ chords per bar
CH = {}
for n, k, b in FORM:
    for i, c in enumerate(R["chords"][n]): CH[S0[n] + i + 1] = c          # bar number (1-based) -> "C" or "F C"
for _x in (R.get("marks") or {}).get("silence", []):          # a band silence marked N.C. in the design
    if _x.get("nc"):
        for _k in range(int(_x.get("bars", 1))):
            _b = int(_x["bar"]) + _k
            if _b in CH and "(" not in CH[_b]: CH[_b] = f"N.C.({CH[_b]})"
def chord_at(tick):
    cs = CH[bar_of(tick)].split()
    if len(cs) == 1: return cs[0]
    pos = tick % BAR; per = BAR // len(cs); return cs[min(len(cs) - 1, pos // per)]
def chords_of_bars(a, z):
    out = []
    for b in range(a, z + 1):
        for c in CH[b].split():
            if not out or out[-1] != c: out.append(c)
    return " · ".join(cn(c) for c in out)

# ------------------------------------------------------------------ the words and the tune
mel = sorted(R["melody"]["notes"], key=lambda n: n["on"])
locked, cur = collections.OrderedDict(), None
SECNAMES = {n for n, _, _ in FORM}
for raw in open(A.lyric):
    l = raw.strip()
    if l.startswith("## ") or l in SECNAMES: cur = l[3:] if l.startswith("## ") else l; locked[cur] = []
    elif l and cur and not l.startswith("#") and not l.startswith("Words and"): locked[cur].append(l)
lines = collections.OrderedDict()
for n in mel: lines.setdefault((n["sec"], n["line"]), []).append(n)
def line_text(sec, i):
    try: return locked[sec][i]
    except (KeyError, IndexError): return " ".join(dict.fromkeys(x["text"] for x in lines[(sec, i)] if x["text"]))
def syl_word(n): return n["text"] if n["text"] else None
def line_span(sec, i):
    ns = lines[(sec, i)]; a = bar_of(ns[0]["on"]); z = bar_of(ns[-1]["on"] + ns[-1]["dur"] - 1)
    land = a if ns[0]["on"] % BAR < BAR // 2 else a + 1
    return a, z, land
sung = [n for n, _, _ in FORM if any(s == n for s, _ in lines)]
lo, hi = min(n["midi"] for n in mel), max(n["midi"] for n in mel)
tops = [n for n in mel if n["midi"] == hi]
_LOW = next(n for n in mel if n["midi"] == lo)
DISP = {}
for (s_, i_), ns_ in lines.items():
    txt = line_text(s_, i_)
    for w_ in re.findall(r"[A-Za-z’']+(?:-[A-Za-z’']+)*", txt):
        for part in w_.split("-"): DISP.setdefault((s_, i_, part.lower().replace("’", "'")), part)
def wordq(n):
    w = n["text"] or "(held)"
    return "“" + DISP.get((n["sec"], n["line"], w.lower()), w) + "”"
def where(n): return f"bar {bar_of(n['on'])}"

# ------------------------------------------------------------------ the plan
if not P.get("sections") and A.design:
    # no arrangement plan: each section's players and their jobs come from the design (players[].jobs[]), in the
    # design's own words; the level from the marks
    _D = json.load(open(A.design)); _E = {"pp": 0.45, "p": 0.55, "mp": 0.65, "mf": 0.75, "f": 0.85, "ff": 0.95}
    _secs = []
    for n_, k_, b_ in FORM:
        pl = []
        for pp_ in _D.get("players", []):
            ways_ = [(j.get("note") or j.get("job", "").replace("_", " ")).split(";")[0].strip()
                     for j in pp_.get("jobs", []) if n_ in j.get("sections", []) and j.get("job") != "silent"]
            ways_ = [w for w in ways_ if w]
            if ways_: pl.append([pp_["name"], "; ".join(dict.fromkeys(ways_))])
        _secs.append({"section": n_, "kind": k_, "bars": [S0[n_] + 1, S0[n_] + b_], "energy": _E.get(next((m["mark"] for m in MARKS.get("dynamics", []) if m.get("mark") and int(m["bar"]) == S0[n_] + 1
                                                                              and m.get("part", "all") in ("all", "voice")), "mp"), 0.65), "players": pl})
    P = dict(P, sections=_secs)
PS = {s["section"]: s for s in P["sections"]}
STOP = P.get("stop")
def players(sec): return [a for a, _ in PS.get(sec, {}).get("players", [])]
def ways(sec): return dict((a, w) for a, w in PS.get(sec, {}).get("players", []))
def level(e): return "pp" if e < 0.5 else "p" if e < 0.6 else "mp" if e < 0.7 else "mf" if e < 0.8 else "f" if e < 0.92 else "ff"
def join_and(xs):
    xs = list(xs); return "" if not xs else xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]
order = [n for n, _, _ in FORM]                        # every section, planned or not
_LV = ["pp", "p", "mp", "mf", "f", "ff"]
def sec_level(n):
    """the section's level: the marks' loud and soft at its first bar (all parts or the voice), else the plan's energy"""
    b0 = S0[n] + 1
    ms = [m["mark"] for m in MARKS.get("dynamics", []) if m.get("mark") and int(m["bar"]) == b0 and m.get("part", "all") in ("all", "voice")]
    if ms: return ms[-1]
    return level(PS[n]["energy"]) if n in PS else "mp"
def sec_bars(n): return (S0[n] + 1, S0[n] + dict((a, c) for a, _, c in FORM)[n])
def changes(sec):
    i = order.index(sec); now = players(sec); prev = players(order[i - 1]) if i else []
    return [a for a in now if a not in prev], [a for a in prev if a not in now]
LEAD_INST = P["sections"][0]["players"][0][0] if P["sections"] and P["sections"][0]["players"] else R.get("band_instrument", "piano")
def what_happens(sec):
    now = players(sec); new, gone = changes(sec); bits = []
    if order.index(sec) == 0: bits.append(f"{join_and(now).capitalize()}" + (" alone" if len(now) == 1 else ""))
    else:
        _pl = len(new) > 1 or new[0].endswith("s") if new else False     # strings, drums, brushes: plural
        if new: bits.append(f"{join_and(new).capitalize()} come{'' if _pl else 's'} in")
        if gone: bits.append(f"{join_and(gone)} out" if bits else f"{join_and(gone).capitalize()} out")
        if not new and not gone: bits.append("As before" if len(now) > 1 else f"{now[0].capitalize()} alone" if now else "")
    if STOP and STOP["before"] == sec: bits.append(f"after the band's silent bar ({STOP['bar']})")
    top_here = [n for n in tops[:1] if n["sec"] == sec]
    if top_here: bits.append(f"the song's top note, {nm(hi, tops[0]['on'])}, on {wordq(top_here[0])}")
    return "; ".join(b for b in bits if b)
def label(sec):
    k = dict((n, kd) for n, kd, _ in FORM)[sec]
    if k in ("intro", "outro", "solo", "turn"):
        return "Interlude" if re.match(r"^(Turn|Break)", sec) else sec
    return sec

# ------------------------------------------------------------------ writing
o = []; W = o.append
W(f'---\ntitle: "{FULL}"\nsubtitle: "Songbook and production notes"\nauthor: "Words and music: Jason Bryant"\n---\n')
style = X.get("style") or (A.style[:1].upper() + A.style[1:] + f", for {VOICE.lower()} and {join_and(dict.fromkeys(a for s in P['sections'] for a, _ in s['players']))}" if A.style else None) or f"{P.get('genre', '').capitalize()} song in {METRE}, for {VOICE.lower()} and {join_and(dict.fromkeys(a for s in P['sections'] for a, _ in s['players']))}"
feel = X.get("feel") or f"{felt.capitalize()}."
W("## At a glance\n")
W("| | |\n|---|---|")
W(f"| Style | {style} |")
W(f"| Voice | {VOICE}, {nm(lo, _LOW['on'])}–{nm(hi, tops[0]['on'])}; the top note, {nm(hi, tops[0]['on'])}, " + (f"once, on {wordq(tops[0])} ({where(tops[0])})" if len(tops) == 1 else f"{len(tops)} times, first on {wordq(tops[0])} ({where(tops[0])})") + " |")
W(f"| Tempo | {tempo_txt} |")
W(f"| Length | {NB} bars, about {mins} |")
W(f"| Key | {KEYTXT} |")
W(f"| Feel | {feel} |\n")
W("### The form\n")
W("| Bars | Section | What happens |\n|---|---|---|")
for n, k, b in FORM: W(f"| {bars_txt(S0[n] + 1, S0[n] + b)} | {label(n)} | {what_happens(n)} |")
W("")
W("## What the song is about\n")
_wim = (json.load(open(A.design)).get("what_it_means") if A.design else None)
if not X.get("about") and isinstance(_wim, dict) and _wim:       # the design's own words, approved with the design
    _cl = lambda v: re.sub(r"\s*\((?:intake|from the intake)[^)]*\)", "", v).strip()     # provenance notes stay in the design
    X["about"] = " ".join((_cl(v)[:1].upper() + _cl(v)[1:]).rstrip(".") + "." for v in _wim.values() if isinstance(v, str))
W(X["about"] + "\n" if X.get("about") else "*(From the writer's intake: not given to this songbook.)*\n")
_DP = [] if A.no_departures else (MARKS.get("departures") or []); _DB = {} if A.no_departures else (MARKS.get("departure_budget") or {})
if _DP or _DB:
    if _DB.get("before") and _DB.get("after"):          # a transfer hybrid (19.9 s5): the budget resets at the turn
        b_, a_, sp_ = _DB["before"], _DB["after"], _DB.get("spent_by_part") or {}
        def _half(h, name):
            got = sp_.get(name) or {}
            return (f"{h.get('total')} units, at most {h.get('per_moment')} at one moment" +
                    (f" ({got['total']} spent)" if isinstance(got, dict) and got.get("total") is not None else ""))
        where_t = (f" at bar {_DB['transition_bar']}" + (f" (“{_DB['transition_word']}”)" if _DB.get("transition_word") else "")) if _DB.get("transition_bar") else ""
        W(f"**Where it departs.** A {str(b_.get('type', _DB.get('type') or '')).lower()} that turns into {str(a_.get('type', _DB.get('secondary') or '')).lower()}{where_t}; "
          f"the departure budget starts again there. Before the turn: {_half(b_, 'before')}. After it: {_half(a_, 'after')}." +
          (f" The turn itself carries {sp_['transition']}, the song's highest spend." if isinstance(sp_.get("transition"), (int, float)) else "") +
          " Everything else stays familiar.\n")
    else:
        W("**Where it departs.** " + (f"A {_DB['type'].lower()} song: " if _DB.get("type") else "") +
          (f"{_DB['total']} departure units to spend, at most {_DB['per_moment']} at one moment" if _DB.get("total") else "") +
          (f"; {_DB['spent']} spent, {_DB['left']} left" if _DB.get("spent") is not None else "") + ". Everything else stays familiar.\n")
    for d in sorted(_DP, key=lambda d: d.get("bar", 0)):
        where_ = (f"Bar {d['bar']}" + (f", “{d['word']}”" if d.get("word") else "")) if d.get("bar") else "Throughout"
        W(f"* **{where_}:** {d['what']}" + (f" ({d['dimension']}, {d['price']} unit{'s' if d['price'] != 1 else ''})" if d.get("price") is not None else "") +
          (f". {d['why'][:1].upper() + d['why'][1:]}" if d.get("why") else "") + ".")
    for pf in _DB.get("profile", []):
        W(f"* **Across the song:** the {pf['feature']} sits {pf['end']}er than most songs'" + (f". {pf['why'][:1].upper() + pf['why'][1:]}" if pf.get("why") else "") + ".")
    W("")
W("**Playing it:**\n")
first_sec = sung[0]
SOFT = {"pp": "very soft", "p": "soft", "mp": "moderately soft", "mf": "moderately full", "f": "full", "ff": "very full"}
_l0 = sec_level(first_sec)
pi = [f"**Start {SOFT[_l0]} ({_l0}).** {first_sec} with {join_and(players(first_sec)) or 'the voice alone'}."]
if STOP: pi.append(f"**Bar {STOP['bar']}: the band is silent,** the bar before {STOP['before']}; the voice carries it alone.")
_pk = max(order, key=lambda n: (_LV.index(sec_level(n)), -S0[n]))
peak = {"section": _pk, "bars": list(sec_bars(_pk))}
pi.append(f"**{peak['section']} (bars {peak['bars'][0]}–{peak['bars'][1]}) is the fullest ({sec_level(_pk)})**" + (f": {join_and(players(_pk))}." if players(_pk) else "."))
pi.append(f"**{wordq(tops[0])} ({where(tops[0])}) is the top of the song,** {nm(hi, tops[0]['on'])} over {cn(chord_at(tops[0]['on']))}.")
last = mel[-1]; lc = chord_at(last["on"]); settled = (last["midi"] % 12 == TONIC and root_pc(lc) == TONIC)
pi.append(f"**The last note:** {wordq([n for n in mel if n['text']][-1])} on {nm(last['midi'])} over {cn(lc)} ({where(last)}), " + ("settled on the home note." if settled else "left open."))
for x in pi: W(f"* {x}")
W("")

W("## The song, section by section\n")
W(f"Each sung line is shown with the chords under it. {METRE} at {tempo_txt.split(' in ')[0]}, {felt}. Pitches are where the voice sounds; bars count from the first bar of the intro.\n")
seen_tunes = {}
for n, k, b in FORM:
    a, z = S0[n] + 1, S0[n] + b
    W(f"### {label(n)} · bars {a}–{z}\n")
    secl = [i for (s, i) in lines if s == n]
    pw = ways(n)
    if not secl:
        W(f"*{chords_of_bars(a, z)}.* " + ("; ".join(f"{x.capitalize()} {w}" for x, w in pw.items()) or "The band.") + ".\n")
        if STOP and a <= STOP["bar"] <= z: W(f"Bar {STOP['bar']}: the band is silent.\n")
        continue
    W("| Chords | Line |\n|---|---|")
    for i in secl:
        la, lz, land = line_span(n, i); W(f"| {chords_of_bars(land, lz)} | {line_text(n, i)} |")
    W("")
    ns = [x for i in secl for x in lines[(n, i)]]
    slo, shi = min(x["midi"] for x in ns), max(x["midi"] for x in ns)
    top = next(x for x in ns if x["midi"] == shi); bot = next(x for x in ns if x["midi"] == slo)
    tune = (tuple(x["midi"] for x in ns), tuple((x["on"] - ns[0]["on"], x["dur"]) for x in ns))
    kind_prev = [s for s in seen_tunes if dict((m, kd) for m, kd, _ in FORM)[s] == k]
    same_as = next((s for s in kind_prev if seen_tunes[s] == tune), None)
    same_pitch = next((s for s in kind_prev if seen_tunes[s][0] == tune[0]), None)
    first = lines[(n, secl[0])][0]
    mbits = [f"{nm(slo, bot['on'])}–{nm(shi, top['on'])}, from {nm(first['midi'], first['on'])} on {wordq(first)}"]
    le = lines[(n, secl[-1])][-1]; lc_ = chord_at(le["on"])
    close = ("ends home" if root_pc(lc_) == TONIC and le["midi"] % 12 == TONIC
             else f"ends over the home chord on {nm(le['midi'])}, short of home" if root_pc(lc_) == TONIC
             else f"ends open, over {cn(lc_)}")
    if same_as:
        mbits.append(f"{same_as}'s tune again, note for note"); mbits.append(close)
    else:
        if same_pitch: mbits.append(f"{same_pitch}'s notes in a rhythm of its own")
        elif kind_prev: mbits.append(f"its own tune over {kind_prev[0]}'s chords" if R["chords"][n] == R["chords"][kind_prev[0]] else "its own tune")
        mbits.append(f"peaks on {wordq(top)} ({nm(shi, top['on'])}, bar {bar_of(top['on'])})")
        lands = []
        for i in secl:
            m_ = nm(lines[(n, i)][-1]["midi"], lines[(n, i)][-1]["on"])
            if m_ not in lands: lands.append(m_)
        mbits.append("lines land on " + join_and(lands)); mbits.append(close)
    W(f"* **Melody:** " + "; ".join(mbits) + ".")
    new, gone = changes(n)
    acc = "; ".join(f"{x} {w}" for x, w in pw.items()) or "the voice alone"
    if new and order.index(n): acc += ". In: " + join_and(new)
    if gone: acc += ". Out: " + join_and(gone)
    if STOP and STOP["before"] == n: acc += f". The bar before (bar {STOP['bar']}) the band is silent"
    for x in MARKS.get("silence", []):
        if a <= int(x["bar"]) <= z and not (STOP and int(x["bar"]) == STOP["bar"]): acc += f". Bar {x['bar']}: {sil_text(x)}"
    W(f"* **Accompaniment** ({sec_level(n)}): {acc}.\n")
    seen_tunes[n] = tune

W("## For the players\n")
insts = list(dict.fromkeys(a for s in P["sections"] for a, _ in s["players"]))
PARTS = dict(R.get("parts", {}))
if A.parts: PARTS.update(json.load(open(A.parts)).get("parts", {}))
def part_for(inst):
    il = inst.lower()
    if "harmony" in il: return PARTS.get("harmony")
    if "bass" in il: return PARTS.get("bass")
    if "drum" in il or "brush" in il: return PARTS.get("drums")
    if il.split()[-1] in (R.get("band_instrument", ""),): return PARTS.get("chords")
    return PARTS.get(il.replace(" ", "_")) or PARTS.get(il)
_noparts = [i for i in insts if not part_for(i)]
if _noparts: print("WARNING: the plan's players with no written part in the score yet: " + ", ".join(_noparts), file=sys.stderr)
if A.printed and os.path.exists(os.path.join(A.printed, "check.json")):
    for k, v in json.load(open(os.path.join(A.printed, "check.json"))).get("plan against the parts (warnings)", {}).items():
        print(f"WARNING: the score's {k} " + ("has no player in the plan" if "not in the plan" in v else
              "plays where the plan has it out: " + "; ".join(v["plays where the plan has it out"])) +
              ". The notes below describe the plan, not those bars.", file=sys.stderr)
for inst in insts:
    secs = [s for s in order if inst in players(s)]
    runs = []
    for s in order:
        w = ways(s).get(inst)
        if runs and runs[-1][1] == w: runs[-1][2] = s
        else: runs.append([s, w, s])
    while runs and runs[0][1] is None: runs.pop(0)
    txt = []
    for s0, w, s1 in runs:
        span = s0 if s0 == s1 else f"{s0} to {s1}"
        txt.append(f"{span}: {w}" if w else f"{span}: out")
    pe = part_for(inst); rg = ""
    if pe and inst.lower() not in ("drums", "brushes"):
        ps = [p for e in pe for p in e["p"]]; rg = f" ({nm(min(ps))}–{nm(max(ps))})" if ps else ""
    stop_txt = f" Silent in bar {STOP['bar']}." if STOP else ""
    W(f"* **{inst.capitalize()}**{rg}: " + "; ".join(txt) + "." + stop_txt)
W("")

W("## For the singer\n")
W(f"**{VOICE}, {nm(lo, _LOW['on'])}–{nm(hi, tops[0]['on'])}.**\n")
secr = []
for n in sung:
    ns = [x for (s, i), v in lines.items() if s == n for x in v]
    _lo_n = min(ns, key=lambda x: x["midi"]); _hi_n = max(ns, key=lambda x: x["midi"])
    secr.append(f"{n} {nm(_lo_n['midi'], _lo_n['on'])}–{nm(_hi_n['midi'], _hi_n['on'])}")
W("* **Where it sits:** " + "; ".join(secr) + ".")
if A.editions:
    _MAJ = ["C", "D♭", "D", "E♭", "E", "F", "F♯", "G", "A♭", "A", "B♭", "B"]; _MIN = ["C", "C♯", "D", "E♭", "E", "F", "F♯", "G", "G♯", "A", "B♭", "B"]
    _IV = {1: "a half step", 2: "a whole step", 3: "a minor third", 4: "a major third", 5: "a fourth", 6: "a tritone", 7: "a fifth"}
    _kr = R["key"]["key"].rstrip("m"); _kpc = (["C","C#","D","Eb","E","F","F#","G","Ab","A","Bb","B"].index(_kr) if _kr in ["C","C#","D","Eb","E","F","F#","G","Ab","A","Bb","B"]
           else ["C","Db","D","D#","E","F","Gb","G","G#","A","A#","B"].index(_kr))
    eds = [f"as written, in {keyname(KEY)} ({nm(lo, _LOW['on'])}–{nm(hi, tops[0]['on'])})"]
    for ed in A.editions.split(","):
        lab, n_ = ed.rsplit(":", 1); n_ = int(n_)
        nk = (_MIN if MINOR else _MAJ)[(_kpc + n_) % 12]
        flat = "♭" in nk or nk == "F" or (MINOR and nk in {"D", "G", "C"})
        pn = ["C", "D♭", "D", "E♭", "E", "F", "G♭", "G", "A♭", "A", "B♭", "B"] if flat else ["C", "C♯", "D", "E♭", "E", "F", "F♯", "G", "G♯", "A", "B♭", "B"]
        en = lambda p: f"{pn[p % 12]}{p // 12 - 1}"
        eds.append(f"the {lab} edition in {nk}{' minor' if MINOR else ' major'} ({en(lo + n_)}–{en(hi + n_)}), {_IV.get(abs(n_), f'{abs(n_)} half steps')} {'down' if n_ < 0 else 'up'}")
    W("* **Editions:** " + "; ".join(eds) + ". The band's parts move with the voice.")
longest = max(lines.items(), key=lambda kv: kv[1][-1]["on"] + kv[1][-1]["dur"] - kv[1][0]["on"])
dur_s = (longest[1][-1]["on"] + longest[1][-1]["dur"] - longest[1][0]["on"]) / Q * (60.0 / (BPM * (1.5 if METRE == "6/8" else 1)))
W(f"* **The longest line** is “{line_text(*longest[0])}” ({longest[0][0]}), about {dur_s:.1f} seconds: breathe before it.")
W(f"* **The top note,** {nm(hi, tops[0]['on'])} on {wordq(tops[0])} ({where(tops[0])}): " + ("it comes once; save it." if len(tops) == 1 else f"it comes {len(tops)} times."))
if STOP: W(f"* **Bar {STOP['bar']}:** the band drops out; keep the time yourself into {STOP['before']}.")
for x in MARKS.get("silence", []):
    if STOP and int(x["bar"]) == STOP["bar"]: continue
    who = x.get("who", "band")
    if who == "band": W(f"* **Bar {x['bar']}:** the band drops out; you sing alone, keep the time yourself.")
    elif "voice" in who: W(f"* **Bar {x['bar']}:** you rest" + (f" while {x['text']}" if x.get("text") else "") + "; count it.")
W(f"* **The end:** {wordq([n for n in mel if n['text']][-1])} on {nm(last['midi'])}, " + ("home." if settled else "left open."))
W("")

W("## Lyric sheet\n")
W(f"{tempo_txt}; {KEYTXT}. The bar numbers show where each line lands; “pickup” means it starts in the bar before.\n")
for n, k, b in FORM:
    a, z = S0[n] + 1, S0[n] + b
    secl = [i for (s, i) in lines if s == n]
    if not secl:
        W(f"**{label(n)}** (bars {a}–{z}): {join_and(players(n)) or 'the band'}\n"); continue
    W(f"**{label(n)}** (bars {a}–{z})\n")
    for i in secl:
        la, lz, land = line_span(n, i)
        pk = f" (pickup in {la})" if land > la else ""
        W(f"* {land}{pk}: {line_text(n, i)}")
    W("")
PB = '\n```{=openxml}\n<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n```\n'
W(PB)
W("## Producer one-sheet\n")
W(f"**Emotional target.** {X['target']}\n" if X.get("target") else "**Emotional target.** *(From the writer's intake: not given to this songbook.)*\n")
W("**References**\n")
if X.get("references"):
    for r_ in X["references"]: W(f"* **{r_.get('who', '')}, “{r_.get('title', '')}”** {r_.get('detail', '')}: {r_.get('take', '')}")
else: W("* *(Three references, checked by search, from the song's intake: not given to this songbook.)*")
W("\n**Dynamic arc**\n")
W("| Section (bars) | Level | What changes |\n|---|---|---|")
for n_ in order:
    a_, z_ = sec_bars(n_)
    W(f"| {label(n_)} ({a_}–{z_}) | {sec_level(n_)} | {what_happens(n_) if n_ in PS else '—'} |")
W("\n**Non-negotiables**\n")
nn = []
if STOP: nn.append(f"In bar {STOP['bar']}, nothing sounds but the voice.")
nn.append(f"{nm(hi, tops[0]['on'])} is the top note" + (f", once, on {wordq(tops[0])} ({where(tops[0])})." if len(tops) == 1 else f", on {wordq(tops[0])} first ({where(tops[0])})."))
nn.append(f"The {LEAD_INST} carries the song from the first bar to the last.")
quiet = [s for s in P["sections"] if s["kind"] in ("verse", "chorus", "bridge", "pre") and s["energy"] <= 0.55]
if quiet: nn.append(f"{join_and(s['section'] for s in quiet)} stay{'s' if len(quiet) == 1 else ''} small: {join_and(players(quiet[0]['section']))}.")
nn.append(f"The last note on {nm(last['midi'])} over {cn(lc)}, " + ("settled." if settled else "left open."))
nn.append(f"Nothing louder than {sec_level(peak['section'])}, and that only in {peak['section']}.")
for x in sorted(MARKS.get("silence", []), key=lambda x: -int(x["bar"])):
    if STOP and int(x["bar"]) == STOP["bar"]: continue
    nn.insert(0, f"Bar {x['bar']}: " + ("nothing sounds but the voice." if x.get("who", "band") == "band" else sil_text(x) + "."))
if _DP: nn.insert(0, "The departures are the song's: " + "; ".join(f"bar {d['bar']}, {d['what']}" for d in sorted(_DP, key=lambda d: d.get("bar", 0)) if d.get("bar")) + ". Play them as written and nothing else like them.")
for i, x in enumerate(nn, 1): W(f"{i}. {x}")
W("\n**Mix priorities**\n")
mp = ["**The words.** The voice is always in front.", f"**The {LEAD_INST}** is the pulse; clear, never loud."]
others = [x for x in insts if x != LEAD_INST]
if others: mp.append(f"**{join_and(x.capitalize() if i == 0 else x for i, x in enumerate(others))}** sit behind the voice and the {LEAD_INST}.")
mp.append(f"**Never cover:** {wordq(tops[0])}" + (f", bar {STOP['bar']}" if STOP else "") + f" and the last line.")
for i, x in enumerate(mp, 1): W(f"{i}. {x}")
W(PB)
W("## Production brief\n")
W((f"**The song.** {X['about'].split('. ')[0].rstrip('.')}. " if X.get("about") else "**The song.** ") + f"{style}; {tempo_txt}, {KEYTXT}, {NB} bars, about {mins}.\n")
W("**References**\n")
if X.get("checked"):
    for x in X["checked"]: W(f"* {x}")
else: W("* *(Checked by search when the references are chosen.)*")
W("\n**Non-negotiables.** As on the one-sheet.\n")
W("## Session notes\n")
W(f"**Tempo and click.** {NB} bars, about {mins}. {tempo_txt}, {felt}; click on the beats.\n")
W(f"**Key.** {KEYTXT}.\n")
W("**Chords (per bar)**\n")
W("| Bars | Section | Chords |\n|---|---|---|")
groups = collections.OrderedDict()
for n, k, b in FORM: groups.setdefault(tuple(R["chords"][n]), []).append(n)
for seq, secs in groups.items():
    pairs = [" ".join(cn(c) for c in seq[j:j + 2]) for j in range(0, len(seq), 2)]
    W(f"| {', '.join(bars_txt(S0[s] + 1, S0[s] + dict((m, bb) for m, _, bb in FORM)[s]) for s in secs)} | {join_and(label(s) for s in secs)} | {' · '.join(pairs)} |")
W("\n**Range**\n")
W(f"* **Voice:** {nm(lo, _LOW['on'])}–{nm(hi, tops[0]['on'])}. " + "; ".join(secr) + ".")
W("\n**Tracking**\n")
track = [LEAD_INST] + [x for x in insts if x not in (LEAD_INST,) and "harmony" not in x]
for i, x in enumerate(track, 1): W(f"{i}. **{x.capitalize()}**" + (" first, to the click, with a guide vocal." if i == 1 else "."))
W(f"{len(track) + 1}. **Voice**, then any harmony voice with the finished lead in the headphones.")
W("\n**Blend and panning**\n")
W(f"* **Voice** centre, always in front. **{LEAD_INST.capitalize()}** centre-left." + (" **Bass** centre." if any("bass" in x for x in insts) else "") + " Everything else wide and behind.")
if STOP: W(f"* **The silence:** cut any reverb tail that would cover bar {STOP['bar']}.")
W("")
W("## Score and parts\n")
if A.printed and os.path.isdir(A.printed):
    def pages(f):
        try: return int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", f], capture_output=True, text=True).stdout).group(1))
        except Exception: return None
    for f in sorted(glob.glob(os.path.join(A.printed, "*.pdf"))):
        pn = pages(f); base = os.path.basename(f)
        what = "parts: one per player, with section marks and chord names" if base.endswith("_parts.pdf") else ("Nashville chart" if "nashville" in base.lower() else "lyric sheet, lead sheet (voice, words and chord names) and full score (every part)")
        W(f"* **{base}** ({pn} pages): {what}.")
    ck = os.path.join(A.printed, "check.json")
    if os.path.exists(ck) and all(json.load(open(ck)).get("full score", {}).values()):
        W("* Every note agrees across the lead sheet, the full score and the parts.")
else:
    W("* Lead sheet, full score, parts and Nashville chart (PDF).")
W("\n## Credits\n")
W("Words and music: Jason Bryant.")
md = "\n".join(o) + "\n"
for bad in ("engine", "record", "Luthier", "749.", "judge", "survivor", "pool"):
    if bad in md.replace("song's record", "").replace("the record", "") and bad not in TITLE:
        print(f"note: the word '{bad}' appears in the songbook text")
slug = re.sub(r"[^A-Za-z0-9]+", "_", FULL).strip("_")
open(os.path.join(OUT, slug + "_songbook.md"), "w").write(md)
ref = "/home/claude/carol/songbook/ref.docx"
cmd = ["pandoc", os.path.join(OUT, slug + "_songbook.md"), "-o", os.path.join(OUT, f"{FULL} - Songbook and production notes.docx")]
if os.path.exists(ref): cmd.insert(2, f"--reference-doc={ref}")
subprocess.run(cmd, check=True)
print("written", os.path.join(OUT, slug + "_songbook.md"), "and the Word copy")
