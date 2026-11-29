"""engrave_song.py: the general engraver. A song record plus any number of written parts in, the printed song out:
full score (every part), parts book (one part per player), lead sheet (melody, chords, words) and lyric sheet, with
every part read back from LilyPond's MIDI against the record, note for note. Any key, 3/4, 6/8 and 4/4. Nothing is
written by hand and nothing is changed: every note, chord, word, dynamic and the tempo come from the record.

Usage:
  python3 songs/engrave_song.py <record.song.json> <lyric_locked.md> <outdir> [--parts parts.json]
                                [--edition "label"] [--voice "Alto"] [--no-compile]

Inputs:
  record.song.json  the engine's song record (title, metre, bpm, key, form, chords, melody.notes, parts, ...).
  lyric_locked.md   the locked lyric (## section headers); supplies only the display form of the words (capitals,
                    commas). Every word is matched to the record's words first; the script stops on any mismatch.
  parts.json        optional: {"parts": {name: [{on, dur, p:[midi...], vel}]}, "part_info": {name: {...}},
                    "order": [names]}. Parts here are added to (or replace) the record's own parts.
                    part_info keys (all optional): "name" (printed), "short", "staff" ("treble", "treble_8", "bass",
                    "bass_8", "grand", "drums"), "chords" (true: print chord names over its part), "note" (a line
                    printed at the top of its part in the parts book), "section_notes" ({section: words}, printed
                    at the section's mark in its part).
Outputs in outdir: <Title>[ (edition)].ly and .pdf (lyric sheet, lead sheet, full score), "<Title> - parts.pdf",
  check_*.ly/.midi, check.json (every part against the record; the full score's own MIDI track by track).
Exit 2 if the words or chords do not match the record; exit 1 if any printed note differs from the record.
"""
import json, os, re, sys, collections, subprocess, argparse
from fractions import Fraction
import pyphen, mido

ap = argparse.ArgumentParser()
ap.add_argument("record"); ap.add_argument("lyric"); ap.add_argument("outdir")
ap.add_argument("--parts"); ap.add_argument("--edition", default=""); ap.add_argument("--voice", default="Voice")
ap.add_argument("--no-compile", action="store_true")
ap.add_argument("--plan", help="the approved arrangement plan (arrange.plan()'s dictionary): section labels, the stop")
ap.add_argument("--style", default="", help="the style line printed top left, e.g. 'folk ballad, 6/8'")
ap.add_argument("--transpose", type=int, default=0,
                help="a voice edition: move the whole song by N semitones (e.g. -3 for a lower edition a minor third down); "
                     "every note is still checked against the record, moved by N")
ap.add_argument("--marks", help="marks.json: the song's marks if the record has none yet (key changes, tempo changes, "
                "loud and soft); the same shape as the record's 'marks'")
ap.add_argument("--title", default="", help="the title to print in place of the record's (e.g. a version: \"... V3\")")
ap.add_argument("--design", help="the song's design.json: its key turn, tempo, loud and soft and silences are placed by "
                "lib/luthier/design.py's where() and printed (marks_from_design.py)")
A = ap.parse_args()
R = json.load(open(A.record))
if A.marks: R["marks"] = json.load(open(A.marks))
def _needs_norm(R):
    return ("key" not in R or "bpm" not in R or "parts" not in R or any(len(f) == 2 for f in R["form"])
            or isinstance(R.get("tempo"), list) or isinstance(R.get("dynamics"), list))
if A.design or _needs_norm(R):
    from marks_from_design import normalise
    R = normalise(R, json.load(open(A.design)) if A.design else None)
_SH = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
def _pc(r): return (_SH[r[0]] + {"b": -1, "#": 1, "": 0}[r[1:]]) % 12
_KEYS_MAJ = ["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"]
_KEYS_MIN = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "G#", "A", "Bb", "B"]
def transpose_record(R, n, extra_parts=None):
    """Move a whole record by n semitones in memory: the tune, every pitched part, the key and the chord names."""
    if not n: return R
    R = json.loads(json.dumps(R))
    kn = R["key"]["key"]; mi = kn.endswith("m") and len(kn) > 1; kr = kn[:-1] if mi else kn
    nk = (_KEYS_MIN if mi else _KEYS_MAJ)[(_pc(kr) + n) % 12]
    R["key"]["key"] = nk + ("m" if mi else "")
    flats = nk in {"F", "Bb", "Eb", "Ab", "Db", "Gb"} or (mi and nk in {"D", "G", "C", "F", "Bb", "Eb"})
    names = ["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"] if flats else \
            ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "G#", "A", "Bb", "B"]
    def mv(tok):
        if tok.upper().replace(".", "") in ("NC", "N/C"): return tok
        def root(r): return names[(_pc(r) + n) % 12]
        m = re.match(r"^([A-G][b#]?)(.*?)(?:/([A-G][b#]?))?$", tok)
        return root(m.group(1)) + m.group(2) + ("/" + root(m.group(3)) if m.group(3) else "")
    R["chords"] = {k: [" ".join(mv(t) for t in c.split()) for c in v] for k, v in R["chords"].items()}
    for nt in R["melody"]["notes"]: nt["midi"] += n
    for km in R.get("marks", {}).get("key", []):
        mi2 = km["key"].endswith("m") and len(km["key"]) > 1; r2 = km["key"][:-1] if mi2 else km["key"]
        km["key"] = (_KEYS_MIN if mi2 else _KEYS_MAJ)[(_pc(r2) + n) % 12] + ("m" if mi2 else "")
    for k, evs in list(R["parts"].items()) + list((extra_parts or {}).items()):
        if k == "drums": continue
        for e in evs: e["p"] = [p + n for p in e["p"]]
    return R
R = transpose_record(R, A.transpose)
OUT = A.outdir; os.makedirs(OUT, exist_ok=True)
METRE, BPM, BAR = R["metre"], R["bpm"], R["bar"]
Q = 12                                               # record ticks per quarter
NUM, DEN = map(int, METRE.split("/"))
assert BAR == NUM * (Q * 4 // DEN), (METRE, BAR)
HALF = BAR // 2 if METRE in ("6/8", "4/4") else None  # notes are split at the middle of a 6/8 or 4/4 bar
TITLE = A.title or R["title"]
FULLTITLE = TITLE + (f" ({A.edition})" if A.edition else "")
SLUG = re.sub(r"[^A-Za-z0-9]+", "_", FULLTITLE).strip("_")

# ------------------------------------------------------------------ form and key
FORM = R["form"]; SEC_START, t = {}, 0
for name, kind, bars in FORM: SEC_START[name] = t; t += bars
NBARS = t; END = NBARS * BAR
KEYNAME = R["key"]["key"]
MINOR = KEYNAME.endswith("m")
KROOT = KEYNAME[:-1] if KEYNAME.endswith("m") and len(KEYNAME) > 1 else KEYNAME
FLATS = {"F", "Bb", "Eb", "Ab", "Db", "Gb", "Cb"} | ({"D", "G", "C", "F", "Bb", "Eb"} if MINOR else set())
NAMES = (["c", "des", "d", "ees", "e", "f", "ges", "g", "aes", "a", "bes", "b"] if KROOT in FLATS
         else ["c", "cis", "d", "ees", "e", "f", "fis", "g", "gis", "a", "bes", "b"])
_SHARP = ["bis", "cis", "cisis", "dis", "disis", "eis", "fis", "fisis", "gis", "gisis", "ais", "aisis"]
def _lead_tone(names, key):
    """in a minor key the leading tone is spelled as a sharp of the letter below the tonic (C-sharp in D minor, not D-flat)"""
    if not (key.endswith("m") and len(key) > 1): return names
    r = key[:-1]; pc = ({"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}[r[0]] + {"b": -1, "#": 1, "": 0}[r[1:]]) % 12
    lt = (pc + 11) % 12; out = list(names)
    if out[lt].endswith("es"): out[lt] = _SHARP[lt]
    return out
NAMES = _lead_tone(NAMES, KEYNAME)
def lyroot(r):
    base = r[0].lower(); acc = r[1:]
    if acc == "b": return base + ("s" if base in "ea" else "es")
    if acc == "#": return base + "is"
    return base
MARKS = R.get("marks") or {}
def _names_for(key): return _lead_tone(_names_for0(key), key)
def _names_for0(key):
    mi = key.endswith("m") and len(key) > 1; kr = key[:-1] if mi else key
    fl = kr in {"F", "Bb", "Eb", "Ab", "Db", "Gb", "Cb"} or (mi and kr in {"D", "G", "C", "F", "Bb", "Eb"})
    return (["c", "des", "d", "ees", "e", "f", "ges", "g", "aes", "a", "bes", "b"] if fl
            else ["c", "cis", "d", "dis" if kr in {"E", "B", "F#", "C#"} or (mi and kr in {"C#", "G#", "D#"}) else "ees",
                  "e", "f", "fis", "g", "gis", "a", "ais" if kr in {"B", "F#", "C#"} or (mi and kr in {"G#", "D#"}) else "bes", "b"])
KEY_AT = [(0, KEYNAME)] + sorted((int(k["bar"]) - 1, k["key"]) for k in MARKS.get("key", []))
def key_at(on):
    k = KEY_AT[0][1]
    for b, kk in KEY_AT:
        if on // BAR >= b: k = kk
    return k
def pitch(m, on=0):
    o = m // 12 - 4
    nm_ = (_names_for(key_at(on)) if len(KEY_AT) > 1 else NAMES)
    return nm_[m % 12] + ("'" * o if o > 0 else "," * (-o))

# ------------------------------------------------------------------ durations
STD = {48: "1", 36: "2.", 24: "2", 18: "4.", 12: "4", 9: "8.", 6: "8", 3: "16"}
def align(v):
    if METRE == "6/8": return {48: 999, 36: 36, 24: 999, 18: 18, 12: 6, 9: 3, 6: 3, 3: 3}[v]
    if METRE == "4/4": return {48: 48, 36: 12, 24: 12, 18: 6, 12: 6, 9: 3, 6: 3, 3: 3}[v]
    return {48: 999, 36: 36, 24: 12, 18: 6, 12: 6, 9: 3, 6: 3, 3: 3}[v]
def grid_tokens(pos, length, split_half=True):
    out = []
    while length > 0:
        inbar = pos % BAR; lim = BAR - inbar
        if split_half and HALF and inbar < HALF and not (inbar == 0 and length >= BAR): lim = min(lim, HALF - inbar)
        for v in (48, 36, 24, 18, 12, 9, 6, 3):
            if v <= length and v <= lim and inbar % align(v) == 0:
                out.append((pos, v, STD[v])); pos += v; length -= v; break
        else:
            raise SystemExit(f"cannot write a length of {length} ticks at tick {pos}")
    return out
def frac_token(length):
    for base in (6, 12, 18, 24, 36, 48):
        if base >= length:
            f = Fraction(length, base); return f"{STD[base]}*{f.numerator}/{f.denominator}"
    raise SystemExit(f"no written value for a length of {length}")
def spacer(length):
    f = Fraction(length, 3); return f"s16*{f.numerator}/{f.denominator}"

DRUM = {35: "bda", 36: "bd", 37: "ss", 38: "sn", 39: "hc", 40: "sne", 41: "tomfl", 42: "hh", 43: "tomfh", 44: "hhp",
        45: "toml", 46: "hho", 47: "tomml", 48: "tommh", 49: "cymc", 50: "tomh", 51: "cymr", 52: "cymch", 53: "rb",
        54: "tamb", 55: "cyms", 56: "cb", 57: "cymcb", 59: "cymrb", 69: "cab", 70: "mar", 75: "cl"}

def pack_voices(groups):
    """groups: [(on, dur, [pitches])]; returns a list of voices, each a non-overlapping list of groups."""
    voices = []
    for g in sorted(groups):
        for v in voices:
            if v[-1][0] + v[-1][1] <= g[0]: v.append(g); break
        else: voices.append([g])
    return voices

def mm_runs(b0, nb):
    """Full-bar rests from bar b0 for nb bars, broken at every section's first bar (so each run sits under its mark)."""
    cuts = sorted({SEC_START[n] for n, _, _ in FORM if b0 < SEC_START[n] < b0 + nb})
    out, a = [], b0
    for c in cuts + [b0 + nb]: out.append(c - a); a = c
    return [x for x in out if x > 0]

def write_voice(groups, kind, rest="r", dyn=None):
    """One voice (no overlaps): LilyPond text with bar checks. kind 'pitched' or 'drum'. dyn: {onset: '\\mf'}."""
    toks, pos = [], 0
    dyn = dyn or {}
    def nt(ps, on=0):
        names = [DRUM[p] if kind == "drum" else pitch(p, on) for p in ps]
        return names[0] if len(names) == 1 else "<" + " ".join(names) + ">"
    def bar(p_): return " |" if p_ % BAR == 0 else ""
    def gap(frm, to):
        g = to - frm; r = g % 3
        if r: toks.append(spacer(r)); frm += r; g -= r
        if g > 0 and frm % BAR == 0 and g >= BAR:
            for nb in mm_runs(frm // BAR, g // BAR):
                toks.append(("R" if rest == "r" else "s") + STD[BAR] + (f"*{nb}" if nb > 1 else "") + " |"); frm += nb * BAR; g -= nb * BAR
        if g > 0 and frm % BAR and g >= BAR - frm % BAR:
            head = BAR - frm % BAR
            for p_, v, s in grid_tokens(frm, head): toks.append(rest + s + bar(p_ + v))
            frm += head; g -= head
            if g >= BAR:
                for nb in mm_runs(frm // BAR, g // BAR):
                    toks.append(("R" if rest == "r" else "s") + STD[BAR] + (f"*{nb}" if nb > 1 else "") + " |"); frm += nb * BAR; g -= nb * BAR
        for p_, v, s in grid_tokens(frm, g): toks.append(rest + s + bar(p_ + v))
    for on, dur, ps in groups:
        if on > pos: gap(pos, on)
        d = dyn.get(on, "")
        if dur % 3 or (on % 3):
            assert (on % BAR) + dur <= BAR, f"an off-grid note across a bar line at {on}"
            toks.append(nt(ps, on) + frac_token(dur) + d + bar(on + dur))
        else:
            parts = grid_tokens(on, dur)
            for i, (p_, v, s) in enumerate(parts):
                toks.append(nt(ps, on) + s + ("~" if i < len(parts) - 1 else "") + (d if i == 0 else "") + bar(p_ + v))
        pos = on + dur
    if pos < END: gap(pos, END)
    return " ".join(toks)

def groups_of(events):
    by = collections.OrderedDict()
    for e in sorted(events, key=lambda e: (e["on"], e["dur"])):
        by.setdefault((e["on"], e["dur"]), set()).update(e["p"])
    return [(on, dur, sorted(ps)) for (on, dur), ps in by.items()]

VEL_MARK = [(40, "\\pp"), (55, "\\p"), (70, "\\mp"), (85, "\\mf"), (100, "\\f"), (999, "\\ff")]
def marked_dynamics(events, part):
    """The marks' loud and soft for this part ('all' applies to every part): a mark on the first note at or after its bar
    (and beat, 'at' in ticks within the bar); a swell ('cresc' or 'dim') from its bar to 'to_bar', ending on 'to' or \\!."""
    ms = [m for m in MARKS.get("dynamics", []) if m.get("part", "all") in ("all", part)]
    if not ms or not events: return None
    ons = sorted({e["on"] for e in events}); out = collections.defaultdict(str); level = {}
    def first_at(t):
        return next((o for o in ons if o >= t), None)
    for m in sorted(ms, key=lambda m: (int(m["bar"]), int(m.get("at", 0)))):
        t = (int(m["bar"]) - 1) * BAR + int(m.get("at", 0)); o = first_at(t)
        if o is None: continue
        if m.get("mark"): level[o] = "\\" + m["mark"]         # a later mark on the same first note wins
        if m.get("hairpin"):
            out[o] += "\\<" if m["hairpin"] == "cresc" else "\\>"
            o2 = first_at((int(m["to_bar"]) - 1) * BAR)
            if o2 is not None and o2 > o:
                if m.get("to"): level[o2] = "\\" + m["to"]
                else: out[o2] += "\\!"
    for o, v in level.items(): out[o] = v + out[o]
    return dict(out)
def dynamics(events, part=None):
    """A dynamic at a section's first note when the part's median velocity there changes (or the marks', when given)."""
    md = marked_dynamics(events, part)
    if md is not None: return md
    out, last = {}, None
    for name, kind, bars in FORM:
        a, z = SEC_START[name] * BAR, (SEC_START[name] + bars) * BAR
        vs = sorted(e.get("vel", 80) for e in events if a <= e["on"] < z)
        if not vs: continue
        med = vs[len(vs) // 2]; mark = next(m for th, m in VEL_MARK if med < th)
        first = min(e["on"] for e in events if a <= e["on"] < z)
        if mark != last: out[first] = mark; last = mark
    return out

def staff_music(events, kind="pitched", part=None):
    """Every voice of a part as LilyPond: one voice, or several with \\voiceOne.. (the extra voices in spacers)."""
    gs = groups_of(events)
    vs = pack_voices(gs)
    if not vs: return write_voice([], kind)
    dyn = dynamics(events, part)
    if len(vs) == 1: return write_voice(vs[0], kind, dyn=dyn)
    cmds = ["\\voiceOne", "\\voiceTwo", "\\voiceThree", "\\voiceFour"]
    body = []
    for i, v in enumerate(vs):
        ctx = "DrumVoice" if kind == "drum" else "Voice"
        body.append(f"\\new {ctx} {{ {cmds[min(i, 3)]} \\global {write_voice(v, kind, rest='r' if i == 0 else 's', dyn=dyn if i == 0 else None)} }}")
    return "<< " + " ".join(body) + " >>"

# ------------------------------------------------------------------ the words
mel = sorted(R["melody"]["notes"], key=lambda n: n["on"])
locked, cur = collections.OrderedDict(), None
SECNAMES = {n for n, _, _ in FORM}
for raw in open(A.lyric):
    l = raw.strip()
    if l.startswith("## ") or l in SECNAMES: cur = l[3:] if l.startswith("## ") else l; locked[cur] = []
    elif l and cur and not l.startswith("#") and not l.startswith("Words and"): locked[cur].append(l)
def norm(w): return re.sub(r"[^a-z']", "", w.lower())
dic = pyphen.Pyphen(lang="en_US")
def pieces(word, n):
    m = re.match(r"^(.*?)([,;:.!?]*)$", word); w, tail = m.group(1), m.group(2)
    if n == 1: return [w + tail]
    hy = dic.inserted(w).split("-")
    while len(hy) > n: hy[-2:] = [hy[-2] + hy[-1]]
    if len(hy) < n:
        vg = re.findall(r"[^aeiouy]*[aeiouy]+(?:[^aeiouy]*$)?", w, re.I)
        if len(vg) == n and "".join(vg) == w: hy = vg
        else:
            k = max(1, len(w) // n); hy = [w[i*k:(i+1)*k] for i in range(n-1)] + [w[(n-1)*k:]]
    hy[-1] += tail
    return hy
syl, problems = {}, []
for sec in [s for s, _, _ in FORM if s in locked]:
    sn = [i for i, n in enumerate(mel) if n["sec"] == sec]
    lines = collections.OrderedDict()
    for i in sn: lines.setdefault(mel[i]["line"], []).append(i)
    if len(lines) != len(locked[sec]): problems.append(f"{sec}: {len(lines)} lines sung, {len(locked[sec])} locked")
    for (ln, idx), text in zip(lines.items(), locked[sec]):
        words = [w for tok in text.split() for w in re.split(r"(?<=[A-Za-z])-(?=[A-Za-z])", tok)]
        joined = set()      # word indexes that are the first part of a hyphenated word: their last syllable takes a printed hyphen
        _i = 0
        for tok in text.split():
            n_ = len(re.split(r"(?<=[A-Za-z])-(?=[A-Za-z])", tok))
            joined.update(range(_i, _i + n_ - 1)); _i += n_
        sylnotes = [i for i in idx if mel[i].get("melisma") != "second"]; k = 0
        for wi, w in enumerate(words):
            nw = norm(w); cnt = 0
            while k + cnt < len(sylnotes) and norm(mel[sylnotes[k+cnt]]["text"]) == nw:
                cnt += 1
                if wi + 1 < len(words) and norm(words[wi+1]) == nw: break
            if cnt == 0: problems.append(f"{sec} line {ln}: '{w}' not found in the record at syllable {k}"); break
            ps = pieces(w, cnt)
            for j in range(cnt): syl[sylnotes[k+j]] = ps[j] + (" --" if j < cnt - 1 or wi in joined else "")
            k += cnt
        if k != len(sylnotes): problems.append(f"{sec} line {ln}: {len(sylnotes)-k} record syllables left over")
sung = {n["sec"] for n in mel}
missing = sorted(s for s in sung if s not in locked)
if missing: problems.append("sections sung but not in the locked lyric: " + ", ".join(missing))
if problems:
    print("STOP: the words do not match the record:\n  " + "\n  ".join(problems)); sys.exit(2)
toks = []
for i, n in enumerate(mel):
    if n.get("melisma") == "second":
        if toks and not toks[-1].endswith("__"): toks[-1] += " __"
        toks.append("_")
    else: toks.append(syl[i])
LYRICS = " ".join(x if x in ("--", "__", "_") else '"' + x.replace('"', '\\"') + '"' for t_ in toks for x in t_.split())

# ------------------------------------------------------------------ chords (any key, common qualities, slash bass)
_PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
QUAL = {"": ("", (0, 4, 7)), "m": (":m", (0, 3, 7)), "7": (":7", (0, 4, 7, 10)), "maj7": (":maj7", (0, 4, 7, 11)),
        "m7": (":m7", (0, 3, 7, 10)), "9": (":9", (0, 4, 7, 10, 2)), "m9": (":m9", (0, 3, 7, 10, 2)),
        "maj9": (":maj9", (0, 4, 7, 11, 2)), "6": (":6", (0, 4, 7, 9)), "m6": (":m6", (0, 3, 7, 9)),
        "sus4": (":sus4", (0, 5, 7)), "sus2": (":sus2", (0, 2, 7)), "7sus4": (":sus4.7", (0, 5, 7, 10)),
        "add9": (":5.9", (0, 4, 7, 2)), "madd9": (":m5.9", (0, 3, 7, 2)), "dim": (":dim", (0, 3, 6)),
        "dim7": (":dim7", (0, 3, 6, 9)), "aug": (":aug", (0, 4, 8)), "m7b5": (":m7.5-", (0, 3, 6, 10)), "5": (":1.5", (0, 7))}
CRE = re.compile(r"^([A-G][b#]?)(" + "|".join(sorted((re.escape(q) for q in QUAL if q), key=len, reverse=True)) + r")?(?:/([A-G][b#]?))?$")
def is_nc(nm): return nm.upper().replace(".", "") in ("NC", "N/C")
def chord_info(nm):
    if is_nc(nm): return dict(root=None, pcs=set(), ly="r", q="", bass="", bass_pc=None)   # no chord: printed N.C.
    m = CRE.match(nm)
    if not m: print(f"STOP: chord name '{nm}' not understood"); sys.exit(2)
    root, q, bass = m.group(1), m.group(2) or "", m.group(3)
    r = (_PC[root[0]] + {"b": -1, "#": 1, "": 0}[root[1:]]) % 12
    ly, iv = QUAL[q]
    pcs = {(r + i) % 12 for i in iv}
    b = None
    if bass: b = (_PC[bass[0]] + {"b": -1, "#": 1, "": 0}[bass[1:]]) % 12; pcs.add(b)
    return dict(root=r, pcs=pcs, ly=lyroot(root), q=ly, bass=("/" + lyroot(bass)) if bass else "", bass_pc=b)
chord_ev = R["parts"].get("chords", []); bass_ev = R["parts"].get("bass", [])
spans = []
for name, kind, bars in FORM:
    for bi, c in enumerate(R["chords"][name]):
        b0 = (SEC_START[name] + bi) * BAR; nms = c.split()
        if len(nms) == 1: spans.append((b0, BAR, nms[0])); continue
        evs = sorted([("c", e) for e in chord_ev if b0 <= e["on"] < b0 + BAR] + [("b", e) for e in bass_ev if b0 <= e["on"] < b0 + BAR], key=lambda x: x[1]["on"])
        cuts, ci = [b0], 0
        for src, e in evs:
            if ci + 1 >= len(nms) or e["on"] == cuts[-1]: continue
            pc = {p % 12 for p in e["p"]}; nx, nw_ = chord_info(nms[ci+1]), chord_info(nms[ci])
            nroot = nx["bass_pc"] if nx["bass_pc"] is not None else nx["root"]
            oroot = nw_["bass_pc"] if nw_["bass_pc"] is not None else nw_["root"]
            if (src == "c" and pc <= nx["pcs"] and not pc <= nw_["pcs"]) or (src == "b" and pc == {nroot} and pc != {oroot}):
                ci += 1; cuts.append(e["on"])
        if len(cuts) != len(nms):            # no change heard in the parts: split the bar evenly on the beats
            beat = BAR // len(R["beats"]); per = max(1, len(R["beats"]) // len(nms))
            cuts = [b0 + i * per * beat for i in range(len(nms))]
        cuts.append(b0 + BAR)
        for nm, a, z in zip(nms, cuts, cuts[1:]): spans.append((a, z - a, nm))
_bars = collections.defaultdict(list)
for a, ln, nm in spans: _bars[a // BAR].append(nm)
assert [" ".join(_bars[b]) for b in range(NBARS)] == [c for n, _, _ in FORM for c in R["chords"][n]], "chord names differ from the record"
# a band silence the design marks N.C.: printed N.C. over the record's implied chord (the record is not changed)
NC_BARS = {int(x["bar"]) - 1 + k for x in (R.get("marks") or {}).get("silence", []) if x.get("nc") for k in range(int(x.get("bars", 1)))}
if NC_BARS:
    _sp = []
    for a, ln, nm in spans:
        if a // BAR in NC_BARS:
            if _sp and _sp[-1][2] == "N.C." and _sp[-1][0] + _sp[-1][1] == a: _sp[-1] = (_sp[-1][0], _sp[-1][1] + ln, "N.C.")
            else: _sp.append((a, ln, "N.C."))
        else: _sp.append((a, ln, nm))
    spans = _sp
def ch_tokens(a, ln):
    return [STD[ln]] if ln in STD and a % BAR + ln <= BAR else [s for _, _, s in grid_tokens(a, ln, split_half=False)]
def chtok(nm, s):
    ci = chord_info(nm); return ci["ly"] + s + ci["q"] + ci["bass"]
CHORDS = " ".join(" ".join(chtok(nm, s) for s in ch_tokens(a, ln)) for a, ln, nm in spans)

# ------------------------------------------------------------------ parts
parts = collections.OrderedDict((k, v) for k, v in R["parts"].items() if v)
info = {}
order = None
if A.parts:
    X = json.load(open(A.parts))
    if A.transpose: transpose_record({"key": {"key": "C"}, "chords": {}, "melody": {"notes": []}, "parts": {}}, A.transpose,
                     {k: v for k, v in X.get("parts", {}).items() if X.get("part_info", {}).get(k, {}).get("staff") != "drums"})
    for k, v in X.get("parts", {}).items(): parts[k] = v
    info = X.get("part_info", {}); order = X.get("order")
INSTR = R.get("band_instrument", "piano")
def default_info(k, evs):
    ps = [p for e in evs for p in e["p"]]; lo, hi = (min(ps), max(ps)) if ps else (60, 60)
    d = {"name": k.replace("_", " ").capitalize(), "chords": False}
    if k == "drums": d.update(name="Drums", staff="drums")
    elif k == "bass": d.update(name="Bass", staff="bass_8", chords=True)
    elif k == "chords": d.update(name=f"{INSTR.capitalize()} (chords)", chords=True, staff=("grand" if INSTR == "piano" and hi - lo > 24 else ("treble_8" if INSTR == "guitar" else ("treble" if lo >= 53 else "bass"))))
    elif k == "harmony": d.update(name="Harmony voice", staff="treble" if lo >= 55 else "treble_8")
    elif k == "break": d.update(name=f"Lead line ({R.get('lead', INSTR)})", staff="treble" if lo >= 55 else "treble_8")
    else: d.update(staff=("grand" if lo < 55 and hi > 67 and hi - lo > 24 else ("treble" if lo >= 55 else ("bass" if hi <= 62 else "treble_8"))))
    d["short"] = d["name"][:3] + "."
    return d
PINFO = collections.OrderedDict()
names = order or [k for k in ("harmony", "break") if k in parts] + [k for k in parts if k not in ("harmony", "break", "chords", "bass", "drums")] + [k for k in ("chords", "bass", "drums") if k in parts]
for k in names:
    if k not in parts: continue
    d = default_info(k, parts[k]); d.update(info.get(k, {})); PINFO[k] = d

# A note shorter than a sixteenth (3 ticks) is not a written value: most often a part written in another unit
# (eighths taken as ticks). Stop and name it rather than print it.
_short = collections.Counter((k, e.get("job", "")) for k in PINFO for e in parts[k] if e["dur"] < 3 and PINFO[k]["staff"] != "drums")
_short_v = sum(1 for n in R["melody"]["notes"] if n["dur"] < 3)
if _short or _short_v:
    print("STOP: notes shorter than a sixteenth (3 ticks), which no score can show as written: " +
          "; ".join([f"{k}{' (' + j + ')' if j else ''}: {c}" for (k, j), c in _short.items()] + ([f"voice: {_short_v}"] if _short_v else [])) +
          f". The record's bar is {BAR} ticks; a part written in eighths needs its offsets and lengths times {BAR // (NUM if DEN == 8 else NUM * 2)}.")
    sys.exit(2)
# Drums are printed as hits: each hit lasts until the next one, never past the beat, so a 16th and a 16th rest read as one 8th.
# The check compares drums on onset and sound only (a drum has no length).
DRUM_REC = {}
_BEAT = 18 if METRE == "6/8" else 12
for k, d in PINFO.items():
    if d["staff"] != "drums": continue
    DRUM_REC[k] = parts[k]
    ons = sorted({e["on"] for e in parts[k]})
    nxt = {a: b for a, b in zip(ons, ons[1:] + [END])}
    parts[k] = [dict(e, dur=min(nxt[e["on"]], (e["on"] // _BEAT + 1) * _BEAT) - e["on"]) for e in parts[k]]

def part_staves(k, with_marks=False, for_check=False, book=False):
    """LilyPond for one part's staff (or grand staff), and the number of MIDI tracks it makes."""
    d = PINFO[k]; evs = parts[k]
    nm = "" if book else d["name"].replace('"', "'")
    sh = "" if book else d["short"]
    W = (lambda m: "\\compressMMRests { " + m + " }") if book else (lambda m: m)
    if d["staff"] == "drums":
        return f'\\new DrumStaff \\with {{ instrumentName = "{nm}" shortInstrumentName = "{sh}" }} \\drummode {{ {W("<< \\changes { \\global " + staff_music(evs, "drum", k) + " } >>")} }}', 1
    if d["staff"] == "grand":
        up = [dict(e, p=[p for p in e["p"] if p >= 60]) for e in evs]; dn = [dict(e, p=[p for p in e["p"] if p < 60]) for e in evs]
        up = [e for e in up if e["p"]]; dn = [e for e in dn if e["p"]]
        s = (f'\\new PianoStaff \\with {{ instrumentName = "{nm}" shortInstrumentName = "{sh}" }} << '
             f'\\new Staff {{ \\clef "treble" {W("<< \\changes { \\global " + staff_music(up, part=k) + " } >>")} }} '
             f'\\new Staff {{ \\clef "bass" {W("<< \\changes { \\global " + staff_music(dn, part=k) + " } >>")} }} >>')
        return s, 2
    return f'\\new Staff \\with {{ instrumentName = "{nm}" shortInstrumentName = "{sh}" }} {{ \\clef "{d["staff"]}" {W("<< \\changes { \\global " + staff_music(evs, part=k) + " } >>")} }}', 1

MEL_EVS = [{"on": n["on"], "dur": n["dur"], "p": [n["midi"]], "vel": n.get("vel", 80)} for n in mel]
VOICE = staff_music(MEL_EVS, part="voice")
PLAN = json.load(open(A.plan)) if A.plan else None

def plan_against_parts():
    """Where a written part plays and the plan leaves its player out (or in the plan's silent bar). A warning, not a stop:
    the engraver prints what the record holds."""
    if not PLAN: return {}
    syn = {"drums": {"drums", "brushes", "kit", "percussion", "sticks"}, "brushes": {"drums", "brushes", "kit"}}
    def words(x): return set(re.findall(r"[a-z]+", x.lower()))
    out = {}
    for k, d in PINFO.items():
        mine = words(d["name"]) | words(k); mine |= set().union(*[syn.get(w, set()) for w in mine])
        def has(inst): return bool((words(inst) | syn.get(inst, set())) & mine - {"voice", "line", "lead"}) or inst == d["name"].lower()
        if not any(has(inst) for sec in PLAN["sections"] for inst, _ in sec["players"]):
            out[k] = {"not in the plan": True}; continue
        evs = DRUM_REC.get(k, parts[k]); bars = collections.Counter(int(e["on"] // BAR) + 1 for e in evs)
        wrong = []
        for sec in PLAN["sections"]:
            if any(has(inst) for inst, _ in sec["players"]): continue
            a, z = sec["bars"]; n = sum(v for b, v in bars.items() if a <= b <= z)
            if n: wrong.append(f"{sec['section']} (bars {a}-{z}): {n} notes")
        st = PLAN.get("stop")
        if st and bars.get(st["bar"]): wrong.append(f"the silent bar {st['bar']}: {bars[st['bar']]} notes")
        if wrong: out[k] = {"plays where the plan has it out": wrong}
    for k, v in out.items():
        print(f"PLAN WARNING {k}: " + ("no player of this name in the plan" if "not in the plan" in v else "; ".join(v["plays where the plan has it out"])))
    return out
def _and(xs):
    xs = list(xs); return "" if not xs else xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]
def sec_desc(i, name):
    if not PLAN: return ""
    ps = {s["section"]: [a for a, _ in s["players"]] for s in PLAN["sections"]}
    now = ps.get(name, []); prev = ps.get(FORM[i - 1][0], []) if i else []
    new = [a for a in now if a not in prev]; gone = [a for a in prev if a not in now]
    if i == 0 or len(now) == 1: return _and(now) + (" alone" if len(now) == 1 and i else "")
    bits = []
    if new: bits.append(_and(new) + " in")
    if gone: bits.append(_and(gone) + " out")
    return "; ".join(bits)
marks = []
for i, (n, _, _) in enumerate(FORM):
    d = sec_desc(i, n); lab = re.sub(r"^Turn \d+$", "Turn", n)
    marks.append((SEC_START[n], lab + (f" · {d}" if d else "")))
STOP = PLAN.get("stop") if PLAN else None
def silence_text(x):
    """A silence's direction: its own words, or who is silent ('the band silent'; 'voice silent')."""
    if x.get("text"): return x["text"]
    who = x.get("who", "band"); return ("the " if who in ("band", "strings") else "") + who + " silent" + (f", {x['bars']} bars" if int(x.get("bars", 1)) > 1 else "")
def marks_line():
    tk, pos = [], 0
    events = [(b, "mark", label) for b, label in marks] + ([(STOP["bar"] - 1, "stop", "the band silent")] if STOP else [])
    events += [(int(x["bar"]) - 1, "stop", silence_text(x)) for x in MARKS.get("silence", [])
               if not (STOP and int(x["bar"]) == STOP["bar"])]
    events += [(int(x["bar"]) - 1, "text", x["text"]) for x in MARKS.get("text", [])]
    events += [(int(d["bar"]) - 1, "text", d["what"]) for d in MARKS.get("departures", []) if d.get("kind") == "grid" and d.get("bar")]   # grid breaks marked
    for r in RITS:
        events += [(r["t0"] // BAR, "ritstart", (r.get("text") or "rit.") + (f" (to ♩{'.' if METRE == '6/8' else ''} = {r['bpm']})" if r.get("bpm") else "")),
                   (max(r["t1"] // BAR, r["t0"] // BAR + 1), "ritend", "")]
    secstarts = {b for b, _ in marks}
    events += [(b, "turn", "") for b, _ in KEY_AT[1:] if b not in secstarts]     # a key turn inside a section: a double bar
    for b, kind, label in sorted(events, key=lambda e: (e[0], {"turn": 0, "mark": 1}.get(e[1], 2))):
        if b > pos: tk.append(f"s{STD[BAR]}*{b-pos}")
        if kind == "mark":
            if b > 0: tk.append('\\bar "||"')
            tk.append(f'\\mark \\markup \\box \\small "{label}"')
        elif kind == "turn": tk.append('\\bar "||"')
        elif kind == "ritstart": tk.append(f'\\override TextSpanner.bound-details.left.text = \\markup \\italic "{label}" <>\\startTextSpan')
        elif kind == "ritend": tk.append('<>\\stopTextSpan')
        elif len(label) <= 32: tk.append(f'<>^\\markup \\italic "{label}"')
        else: tk.append(f'<>^\\markup \\small \\italic \\override #\'(line-width . 30) \\override #\'(box-padding . 0.6) '
                        f'\\whiteout \\pad-around #0.6 \\wordwrap-string #"{label}"')   # a long direction wraps, in a block of its own
        pos = b
    tk.append(f"s{STD[BAR]}*{NBARS-pos}"); return " ".join(tk)
# footer notes: the song's key moments, read from the record and the plan
_hi = max(n["midi"] for n in mel); _top = next(n for n in mel if n["midi"] == _hi)
_PN = ["C", "C♯", "D", "E♭", "E", "F", "F♯", "G", "A♭", "A", "B♭", "B"]
_tw = _top["text"] or "(held)"
def _kn(k):
    mi = k.endswith("m") and len(k) > 1; return (k[:-1] if mi else k).replace("b", "♭").replace("#", "♯") + (" minor" if mi else " major")
FOOT = " · ".join(x for x in [f"Bar {STOP['bar']}: the band silent" if STOP else "",
                              "; ".join(f"bar {x['bar']}: {silence_text(x)}" for x in MARKS.get("silence", []) if not (STOP and int(x["bar"]) == STOP["bar"])),
                              f"the top note, {_PN[_hi % 12]}{_hi // 12 - 1}, on “{_tw}” (bar {_top['on'] // BAR + 1})",
                              "; ".join([f"{_kn(KEYNAME)}"] + [f"{_kn(k)} from bar {b + 1}" for b, k in KEY_AT[1:]]),
                              "; ".join(f"{t.get('text') or 'tempo'} " + ("easing from bar " + str(t['bar']) + " to the end" if t.get("shape") == "rit" else f"at bar {t['bar']}") for t in MARKS.get("tempo", []))] if x)
TEMPO = f"\\tempo 4. = {BPM}" if METRE == "6/8" else f"\\tempo 4 = {BPM}"
GLOBAL = f"\\key {lyroot(KROOT)} \\{'minor' if MINOR else 'major'} \\time {METRE} {TEMPO}"
LAST_ON = max(n["on"] for n in R["melody"]["notes"])
def _rit_entries():
    """tempo marks shaped as a final slowing ('shape': 'rit'), each with the tempo before it, its start and end ticks"""
    out, cur = [], BPM
    for t in sorted(MARKS.get("tempo", []), key=lambda t: int(t["bar"])):
        t0 = (int(t["bar"]) - 1) * BAR
        if t.get("shape") == "rit":
            t1 = LAST_ON if LAST_ON > t0 else END - BAR
            out.append(dict(t, prior=cur, t0=t0, t1=t1))
        if t.get("bpm"): cur = t["bpm"]
    return out
RITS = _rit_entries()
def f1_tempo(prior, w, x, q=2.5):
    """research vector D6, F1 (final slowing): tempo = prior * [1 + (w^q - 1) x]^(1/q), x from 0 to 1"""
    return prior * (1 + (w ** q - 1) * x) ** (1 / q)
def changes_track():
    """Key and tempo changes from the marks, as a spacer line run beside every staff (a final slowing as an unprinted
    tempo set on every beat, shaped by F1)."""
    ev = []
    for b, k in KEY_AT[1:]:
        mi = k.endswith("m") and len(k) > 1; kr = k[:-1] if mi else k
        ev.append((b * BAR, 0, f'\\key {lyroot(kr)} \\{"minor" if mi else "major"}'))
    beat = "4." if METRE == "6/8" else "4"
    qmul = 1.5 if METRE == "6/8" else 1.0                  # the record's beat in quarters
    for t in MARKS.get("tempo", []):
        if t.get("shape") == "rit": continue
        txt = f'"{t["text"]}" ' if t.get("text") else ""
        ev.append(((int(t["bar"]) - 1) * BAR, 1, f"\\tempo {txt}" + (f"{beat} = {t['bpm']}" if t.get("bpm") else "")))
    step = 18 if METRE == "6/8" else 12
    for r in RITS:
        w = (r["bpm"] / r["prior"]) if r.get("bpm") else 0.6
        span = max(r["t1"] - r["t0"], 1)
        for tk_ in range(r["t0"], r["t1"] + 1, step):
            v = f1_tempo(r["prior"], w, min(1.0, (tk_ - r["t0"]) / span)) * qmul
            ev.append((tk_, 2, f"\\set Score.tempoWholesPerMinute = #(ly:make-moment {round(v * 100)} 400)"))
    if not ev: return "{ }"
    tk, pos = [], 0
    for t_, _, cmd in sorted(ev):
        if t_ > pos:
            g = t_ - pos
            tk.append(f"s{STD[BAR]}*{g // BAR}" if g % BAR == 0 and pos % BAR == 0 else spacer(g)); pos = t_
        tk.append(cmd)
    if END > pos: tk.append(spacer(END - pos) if (END - pos) % BAR or pos % BAR else f"s{STD[BAR]}*{(END - pos) // BAR}")
    return "{ " + " ".join(tk) + " }"
CHANGES = changes_track()

ly = ['\\version "2.24.0"', f'global = {{ {GLOBAL} }}', f'changes = {CHANGES}', f'marks = {{ {marks_line()} }}', f'chordNames = \\chordmode {{ {CHORDS} }}',
      '\\paper { #(set-paper-size "letter") print-page-number = ##t '
      'oddFooterMarkup = \\markup \\column { \\small \\wordwrap-field #\'header:footnotes \\fill-line { \\small "Words and music: Jason Bryant" \\fromproperty #\'page:page-number-string } } evenFooterMarkup = \\oddFooterMarkup }',
      f'\\header {{ title = "{FULLTITLE}" composer = "Words and music: Jason Bryant" poet = "{A.style}" footnotes = "{FOOT}" tagline = ##f }}']
def lyric_sheet():
    secs = list(locked.items()); total = sum(len(l) + 2 for _, l in secs); acc, cut = 0, len(secs)
    for i, (_, l) in enumerate(secs):
        acc += len(l) + 2
        if acc >= total / 2: cut = i + 1; break
    def col(items):
        c = ["\\column {"]
        for sec, lines in items:
            c.append(f'\\vspace #0.8 \\bold "{sec}"')
            for l in lines: c.append('\\line { "' + l.replace('"', '\\"') + '" }')
        return "\n".join(c + ["}"])
    return '\\bookpart { \\header { subtitle = "Lyric sheet" } \\markup \\fontsize #0.5 \\fill-line { ' + col(secs[:cut]) + " " + col(secs[cut:]) + " } }"
LAYOUT = '\\layout { \\context { \\Score \\override RehearsalMark.break-visibility = #end-of-line-invisible \\override RehearsalMark.self-alignment-X = #LEFT } }'
ly.append(LAYOUT)
ly.append("\\book {"); ly.append(f'\\bookOutputName "{SLUG}"'); ly.append(lyric_sheet())
ly.append('\\bookpart { \\header { subtitle = "Lead sheet: melody, chords and words" } \\score { << \\new ChordNames \\chordNames '
          f'\\new Staff {{ \\clef "treble" \\compressMMRests << \\marks \\changes \\new Voice = "lsl" {{ \\global {VOICE} }} >> }} '
          f'\\new Lyrics \\lyricsto "lsl" {{ {LYRICS} }} >> \\layout {{ indent = 0 }} }} }}')
fs = ["\\new ChordNames \\chordNames",
      f'\\new Staff \\with {{ instrumentName = "{A.voice}" shortInstrumentName = "V." }} {{ \\clef "treble" << \\marks \\changes \\new Voice = "fsl" {{ \\global {VOICE} }} >> }}',
      f'\\new Lyrics \\lyricsto "fsl" {{ {LYRICS} }}']
tracks = ["chord names", "voice"]
for k in PINFO:
    s, n = part_staves(k); fs.append(s); tracks += [k] * n
nstaves = 1 + sum(2 if PINFO[k]["staff"] == "grand" else 1 for k in PINFO)
size = 15 if nstaves <= 6 else (13 if nstaves <= 9 else 11)
_who = ", ".join([A.voice.lower()] + [PINFO[k]["name"].lower() for k in PINFO])
ly.append('\\bookpart { \\header { subtitle = "Full score: ' + _who + '" } \\score { << ' + "\n".join(fs) +
          f' >> \\midi {{ }} \\layout {{ #(layout-set-staff-size {size}) \\context {{ \\Staff \\RemoveEmptyStaves \\override VerticalAxisGroup.remove-first = ##t }} '
          '\\context { \\DrumStaff \\RemoveEmptyStaves \\override VerticalAxisGroup.remove-first = ##t } } } }')
ly.append("}")
open(os.path.join(OUT, SLUG + ".ly"), "w").write("\n".join(ly))

# the parts book: one part per player, with the section marks, chord names where asked, and the part's notes
pb = ['\\version "2.24.0"', LAYOUT, f'global = {{ {GLOBAL} }}', f'changes = {CHANGES}', f'marks = {{ {marks_line()} }}', f'chordNames = \\chordmode {{ {CHORDS} }}',
      '\\paper { #(set-paper-size "letter") }', f'\\header {{ title = "{FULLTITLE}" composer = "Words and music: Jason Bryant" tagline = ##f }}',
      "\\book {", f'\\bookOutputName "{SLUG}_parts"']
for k, d in PINFO.items():
    s, _ = part_staves(k, book=True)
    marks_v = "\\new Dynamics \\marks" if d["staff"] != "drums" else "\\new Dynamics \\marks"
    note = d.get("note", "")
    sn = d.get("section_notes", {})
    sn_line = ""
    if sn:
        tk, pos = [], 0
        for b, label in marks:
            if label in sn or any(label == x for x in sn):
                if b > pos: tk.append(f"s{STD[BAR]}*{b-pos}")
                tk.append(f'<>^\\markup \\italic "{sn[label]}"'); pos = b
        tk.append(f"s{STD[BAR]}*{max(0, NBARS-pos)}"); sn_line = "\\new Dynamics { " + " ".join(tk) + " }"
    pb.append(f'\\bookpart {{ \\header {{ subtitle = "{d["name"]}" }} ' + (f'\\markup \\italic "{note}" ' if note else "") +
              '\\score { << ' + ("\\new ChordNames \\chordNames " if d.get("chords") else "") + f"{marks_v} {sn_line} {s} >> \\layout {{ indent = 0 }} }} }}")
pb.append("}")
open(os.path.join(OUT, SLUG + "_parts.ly"), "w").write("\n".join(pb))

# per-part check files
CHECK = {"voice": ("Staff", VOICE, MEL_EVS)}
for k in PINFO: CHECK[k] = (None, None, DRUM_REC.get(k, parts[k]))
for k, (ctx, music, evs) in CHECK.items():
    f = os.path.join(OUT, "check_" + re.sub(r"\W+", "_", k))
    if k == "voice": body = f"\\new Staff << \\changes {{ \\global {music} }} >>"
    else: body = part_staves(k)[0]
    open(f + ".ly", "w").write(f'\\version "2.24.0"\nglobal = {{ {GLOBAL} }}\nchanges = {CHANGES}\n\\score {{ {body} \\midi {{ \\context {{ \\Staff \\remove "Staff_performer" }} \\context {{ \\Voice \\consists "Staff_performer" }} }} }}\n')
json.dump({"tracks": tracks, "parts": {k: dict(v) for k, v in PINFO.items()}}, open(os.path.join(OUT, "layout.json"), "w"), indent=1)
print("written", os.path.join(OUT, SLUG + ".ly"), "and", SLUG + "_parts.ly;", len(PINFO), "parts:", ", ".join(PINFO))

if A.no_compile: sys.exit(0)
for f in sorted(os.listdir(OUT)):
    if f.endswith(".ly"):
        r = subprocess.run(["lilypond", "-s", f], cwd=OUT, capture_output=True, text=True, timeout=1800)
        if r.returncode: print(r.stderr[-2000:]); raise SystemExit(f"LilyPond failed on {f}")

# ------------------------------------------------------------------ the check
def notes_of(track, scale):
    t_, on, got = 0, {}, []
    for msg in track:
        t_ += msg.time
        if msg.type == "note_on" and msg.velocity > 0: on.setdefault(msg.note, []).append(t_)
        elif msg.type in ("note_off", "note_on") and on.get(msg.note):
            s = on[msg.note].pop(0); got.append((round(s / scale, 3), round((t_ - s) / scale, 3), msg.note))
    return got
def want_of(evs): return collections.Counter((float(e["on"]), float(e["dur"]), p) for e in evs for p in e["p"])
def _self_overlap(evs):
    """a pitch that sounds again while it is still held, in one part (two voices on paper; one MIDI channel cuts it)"""
    by = collections.defaultdict(list)
    for e in evs:
        for p in e["p"]: by[p].append((e["on"], e["on"] + e["dur"]))
    return any(b[0] < a[1] for v in by.values() for a, b in zip(sorted(v), sorted(v)[1:]))
SELF_OVERLAP = {k for k, (_, _, evs) in CHECK.items() if _self_overlap(evs)}
res, bad = {"parts": {}}, False
for k, (_, _, evs) in CHECK.items():
    mf = mido.MidiFile(os.path.join(OUT, "check_" + re.sub(r"\W+", "_", k) + ".midi")); sc = mf.ticks_per_beat / Q
    got = collections.Counter(n for tr in mf.tracks for n in notes_of(tr, sc)); w = want_of(evs)
    if k in DRUM_REC: got = collections.Counter((a, p) for a, _, p in got.elements()); w = collections.Counter((a, p) for a, _, p in w.elements())
    same = got == w; distinct = set(got) == set(w); doubled = sum(v - 1 for v in w.values() if v > 1)
    ok = same or (distinct and not (got - w) and sum((w - got).values()) == doubled)
    bad |= not ok
    res["parts"][k] = dict(record=sum(w.values()), score=sum(got.values()), same=same, distinct_same=distinct, record_listed_twice=doubled)
    print(f"{k:16} record {sum(w.values()):5d}, score {sum(got.values()):5d}: " + ("SAME" if same else (f"SAME distinct notes; {doubled} record notes listed twice at one instant, written once" if ok else "DIFFERENT")))
mf = mido.MidiFile(os.path.join(OUT, SLUG + ".midi")); sc = mf.ticks_per_beat / Q
trs = [tr for tr in mf.tracks[1:] if any(m.type == "note_on" for m in tr)]
if len(trs) != len(tracks):
    print(f"full score: {len(trs)} MIDI tracks, {len(tracks)} expected"); bad = True
else:
    full = collections.defaultdict(set)
    for name, tr in zip(tracks, trs): full[name] |= set(notes_of(tr, sc))
    res["full score"] = {}
    for k, (_, _, evs) in CHECK.items():
        fk, wk = full[k], set(want_of(evs))
        if k in DRUM_REC or k in SELF_OVERLAP: fk, wk = {(a, p) for a, _, p in fk}, {(a, p) for a, _, p in wk}
        same = fk == wk; res["full score"][k] = same; bad |= not same
        print(f"full score {k:16}" + ("SAME distinct notes" if same else "DIFFERENT"))
res["chord names same as the record"] = True; res["words matched to the record"] = True
res["transposed from the record (semitones)"] = A.transpose
res["plan against the parts (warnings)"] = plan_against_parts()
res["marks printed"] = MARKS
res["full score compared on onset and pitch (a pitch held over itself in one part)"] = sorted(SELF_OVERLAP)
res["bars printed N.C. over the record's implied chord"] = sorted(b + 1 for b in NC_BARS)
res["tempo"] = TEMPO; res["key"] = KEYNAME; res["metre"] = METRE; res["bars"] = NBARS
json.dump(res, open(os.path.join(OUT, "check.json"), "w"), indent=1)
sys.exit(1 if bad else 0)
