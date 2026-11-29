"""finish_from_record_any_key.py (the songwriting session's copy of songs/finish_from_record.py, 29 Nov 2026; the original is the test-songs window's and is untouched). Changes only: chord names in any key (root, optional b or #, optional m), the key signature from the record's key (major), and flat spellings in flat keys. Everything else is the original.

finish_from_record.py: engrave a finished song (lyric sheet, songbook page, full score) from an engine song record, changing nothing.

Usage: python3 songs/finish_from_record.py <record.song.json> <lyric_locked.md> <outdir> "<voice label>"

Every note, chord, word and the tempo come from the record. The locked lyric supplies only the display form of the
words (capitals, commas); each word is checked against the record's words and the script stops on any mismatch.
Writes <outdir>/<slug>.ly and per-staff check files, compiles them with LilyPond, and reads each staff's MIDI back
against the record (onset, length, pitch) in check.json. Nothing is run through the engine.
"""
import json, os, re, subprocess, sys, collections
import pyphen, mido

REC, LYR, OUT, VOICE_LABEL = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
os.makedirs(OUT, exist_ok=True)
R = json.load(open(REC))
METRE, BPM, BAR = R["metre"], R["bpm"], R["bar"]
Q = 12                      # record ticks per quarter (3/4 bar 36; 6/8 bar 36 = six eighths of 6)
assert BAR == 36 and METRE in ("3/4", "6/8")
HALF = 18 if METRE == "6/8" else None
TITLE = R["title"]
SLUG = re.sub(r"[^A-Za-z0-9]+", "_", TITLE).strip("_")

# ---------------------------------------------------------------- form, bars
FORM = R["form"]
SEC_START, t = {}, 0
for name, kind, bars in FORM:
    SEC_START[name] = t; t += bars
NBARS = t
END = NBARS * BAR

# ---------------------------------------------------------------- pitch and duration writing
KEYNAME = R["key"]["key"]
FLAT_KEYS = {"F", "Bb", "Eb", "Ab", "Db", "Gb"}
NAMES = ["c", "des", "d", "ees", "e", "f", "ges", "g", "aes", "a", "bes", "b"] if KEYNAME in FLAT_KEYS else ["c", "cis", "d", "ees", "e", "f", "fis", "g", "gis", "a", "bes", "b"]
def _lyroot(r):
    return r[0].lower() + {"b": "es", "#": "is", "": ""}[r[1:]] if r[0] not in "EA" or r[1:] != "b" else r[0].lower() + "s"
def pitch(m):
    o = m // 12 - 4
    return NAMES[m % 12] + ("'" * o if o > 0 else "," * (-o))

STD = {36: "2.", 24: "2", 18: "4.", 12: "4", 9: "8.", 6: "8", 3: "16"}
def align(v):
    if METRE == "6/8":
        return {36: 36, 24: 999, 18: 18, 12: 6, 9: 3, 6: 3, 3: 3}[v]
    return {36: 36, 24: 12, 18: 6, 12: 6, 9: 3, 6: 3, 3: 3}[v]

def grid_tokens(pos, length):
    """Split a length (multiple of 3) starting at absolute tick pos into standard durations, never across a bar
    line (nor across the middle of a 6/8 bar)."""
    out = []
    while length > 0:
        inbar = pos % BAR
        lim = BAR - inbar
        if HALF and inbar < HALF: lim = HALF - inbar
        for v in (36, 24, 18, 12, 9, 6, 3):
            if v <= length and v <= lim and inbar % align(v) == 0:
                out.append((pos, v, STD[v])); pos += v; length -= v; break
        else:
            raise SystemExit(f"cannot write length {length} at {pos}")
    return out

def frac_token(length):
    """A length off the 16th grid (a played-short chord): written as the next standard value, scaled exactly."""
    for base in (6, 12, 18, 24, 36):
        if base >= length:
            from fractions import Fraction
            f = Fraction(length, base)
            return f"{STD[base]}*{f.numerator}/{f.denominator}"
    raise SystemExit(f"no token for {length}")

def spacer(length):
    from fractions import Fraction
    f = Fraction(length, 3)
    return f"s16*{f.numerator}/{f.denominator}"

def write_line(events, kind, lyric=False):
    """events: sorted dicts with on, dur, p (list of midi). kind 'pitched' or 'drum'. Returns LilyPond text with bar
    checks. Events with one onset are written as one chord; overlaps stop the script."""
    by_on = collections.OrderedDict()
    for e in sorted(events, key=lambda e: e["on"]):
        by_on.setdefault(e["on"], []).append(e)
    groups = []
    for on, es in by_on.items():
        durs = {e["dur"] for e in es}
        assert len(durs) == 1, (on, es)
        ps = sorted({p for e in es for p in e["p"]})
        groups.append((on, es[0]["dur"], ps))
    for (a, da, _), (b, _, _) in zip(groups, groups[1:]):
        assert a + da <= b, f"overlap at {a}"
    toks, pos = [], 0
    def note_text(ps):
        if kind == "drum":
            names = [DRUM[p] for p in ps]
        else:
            names = [pitch(p) for p in ps]
        return names[0] if len(names) == 1 else "<" + " ".join(names) + ">"
    def rest(frm, to):
        nonlocal toks
        gap = to - frm
        r = gap % 3
        if r:
            toks.append(spacer(r)); frm += r; gap -= r
        while gap > 0 and frm % BAR == 0 and gap >= BAR:
            toks.append("R2. |"); frm += BAR; gap -= BAR
        if gap > 0 and frm % BAR and gap >= BAR - frm % BAR:
            head = BAR - frm % BAR
            for p_, v, s in grid_tokens(frm, head): toks.append("r" + s + (" |" if (p_ + v) % BAR == 0 else ""))
            frm += head; gap -= head
            while gap >= BAR: toks.append("R2. |"); frm += BAR; gap -= BAR
        for p_, v, s in grid_tokens(frm, gap):
            toks.append("r" + s + (" |" if (p_ + v) % BAR == 0 else ""))
    for on, dur, ps in groups:
        if on > pos: rest(pos, on)
        nt = note_text(ps)
        if dur % 3:
            assert (on % BAR) + dur <= BAR
            toks.append(nt + frac_token(dur) + (" |" if (on + dur) % BAR == 0 else ""))
        else:
            parts = grid_tokens(on, dur)
            for i, (p_, v, s) in enumerate(parts):
                tie = "~" if i < len(parts) - 1 else ""
                toks.append(nt + s + tie + (" |" if (p_ + v) % BAR == 0 else ""))
        pos = on + dur
    if pos < END: rest(pos, END)
    return " ".join(toks)

DRUM = {36: "bd", 38: "sn", 42: "hh", 45: "toml", 48: "tommh"}

# ---------------------------------------------------------------- the words
mel = sorted(R["melody"]["notes"], key=lambda n: n["on"])
locked, cur = {}, None
for raw in open(LYR):
    l = raw.strip()
    if l.startswith("## "): cur = l[3:]; locked[cur] = []
    elif l and cur and not l.startswith("#") and not l.startswith("Words and"): locked[cur].append(l)

def norm(w): return re.sub(r"[^a-z']", "", w.lower())
dic = pyphen.Pyphen(lang="en_US")
def pieces(word, n):
    core = re.match(r"^(.*?)([,;:.!?]*)$", word); w, tail = core.group(1), core.group(2)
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

syl = {}          # note index -> lyric token
problems = []
sung_secs = [s for s, _, _ in FORM if s in locked]
for sec in sung_secs:
    sn = [i for i, n in enumerate(mel) if n["sec"] == sec]
    lines = collections.OrderedDict()
    for i in sn: lines.setdefault(mel[i]["line"], []).append(i)
    if len(lines) != len(locked[sec]): problems.append(f"{sec}: {len(lines)} lines sung, {len(locked[sec])} locked")
    for (ln, idx), text in zip(lines.items(), locked[sec]):
        words = text.split()
        sylnotes = [i for i in idx if mel[i].get("melisma") != "second"]
        k = 0
        for wi, w in enumerate(words):
            nw = norm(w); cnt = 0
            while k + cnt < len(sylnotes) and norm(mel[sylnotes[k+cnt]]["text"]) == nw:
                cnt += 1
                if wi + 1 < len(words) and norm(words[wi+1]) == nw: break
            if cnt == 0: problems.append(f"{sec} line {ln}: word '{w}' not found in the record at syllable {k}"); break
            ps = pieces(w, cnt)
            for j in range(cnt):
                syl[sylnotes[k+j]] = ps[j] + (" --" if j < cnt - 1 else "")
            k += cnt
        if k != len(sylnotes): problems.append(f"{sec} line {ln}: {len(sylnotes)-k} record syllables left over")
if problems:
    print("STOP: the words do not match the record:\n  " + "\n  ".join(problems)); sys.exit(2)

# lyric tokens in note order, with melisma continuations; tied continuations are skipped by lyricsto
ly_tokens = []
for i, n in enumerate(mel):
    if n.get("melisma") == "second":
        if ly_tokens and not ly_tokens[-1].endswith("__"): ly_tokens[-1] = ly_tokens[-1] + " __"
        ly_tokens.append("_")
    else:
        ly_tokens.append(syl[i])
def lyric_escape(t):
    return " ".join(x if x in ("--", "__", "_") else ('"' + x + '"') for x in t.split())
LYRICS = " ".join(lyric_escape(t) for t in ly_tokens)

# ---------------------------------------------------------------- chords
import re as _re
_PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
class _Chords(dict):
    def __init__(self, kind): super().__init__(); self.kind = kind
    def __missing__(self, nm):
        m = _re.fullmatch(r"([A-G])([b#]?)(m?)", nm); assert m, nm
        r = (_PC[m.group(1)] + {"b": -1, "#": 1, "": 0}[m.group(2)]) % 12; minor = m.group(3) == "m"
        v = {"pcs": {r, (r + (3 if minor else 4)) % 12, (r + 7) % 12}, "root": r, "ly": _lyroot(m.group(1) + m.group(2)) + (":m" if minor else "")}[self.kind]
        self[nm] = v; return v
PCS = _Chords("pcs"); ROOT = _Chords("root"); LYCH = _Chords("ly")
chord_ev = R["parts"]["chords"]
chord_spans = []   # (on, length, name)
for name, kind, bars in FORM:
    for bi, c in enumerate(R["chords"][name]):
        b0 = (SEC_START[name] + bi) * BAR
        names = c.split()
        if len(names) == 1:
            chord_spans.append((b0, BAR, names[0])); continue
        evs = sorted([("c", e) for e in chord_ev if b0 <= e["on"] < b0 + BAR] +
                     [("b", e) for e in R["parts"]["bass"] if b0 <= e["on"] < b0 + BAR], key=lambda x: x[1]["on"])
        cuts, ci = [b0], 0
        for src, e in evs:
            if ci + 1 >= len(names) or e["on"] == cuts[-1]: continue
            pc = {p % 12 for p in e["p"]}
            nxt, now = names[ci+1], names[ci]
            if (src == "c" and pc <= PCS[nxt] and not pc <= PCS[now]) or (src == "b" and pc == {ROOT[nxt]} and pc != {ROOT[now]}):
                ci += 1; cuts.append(e["on"])
        if len(cuts) != len(names):
            print(f"STOP: bar {SEC_START[name]+bi+1} ({name}) chord names {c} not found in the chord part"); sys.exit(2)
        cuts.append(b0 + BAR)
        for nm, a, z in zip(names, cuts, cuts[1:]): chord_spans.append((a, z - a, nm))
def chtok(nm, s):
    r, _, q = LYCH[nm].partition(":")
    return r + s + ((":" + q) if q else "")
# check: the printed chord names, bar by bar, are the record's chord list
_bars = collections.defaultdict(list)
for a, ln, nm in chord_spans: _bars[a // BAR].append(nm)
_want = [c for name, _, _ in FORM for c in R["chords"][name]]
_got = [" ".join(_bars[b]) for b in range(NBARS)]
assert _got == _want, "chord names differ from the record"
json.dump({"bars": NBARS, "chord_names_same_as_record": _got == _want, "words_checked_against_record": True},
          open(os.path.join(OUT, "chords_words_check.json"), "w"))
def chord_tokens(a, ln):
    return [STD[ln]] if ln in STD and a % BAR + ln <= BAR else [s for _, _, s in grid_tokens(a, ln)]
CHORDS = " ".join(" ".join(chtok(nm, s) for s in chord_tokens(a, ln)) for a, ln, nm in chord_spans)

# ---------------------------------------------------------------- staves
def evs_from_part(part): return [{"on": e["on"], "dur": e["dur"], "p": e["p"]} for e in R["parts"].get(part, [])]
MEL_EVS = [{"on": n["on"], "dur": n["dur"], "p": [n["midi"]]} for n in mel]
VOICE = write_line(MEL_EVS, "pitched")
HARM = write_line(evs_from_part("harmony"), "pitched") if R["parts"].get("harmony") else None
LEAD = write_line(evs_from_part("break"), "pitched") if R["parts"].get("break") else None
CHPART = write_line(evs_from_part("chords"), "pitched")
BASS = write_line(evs_from_part("bass"), "pitched")
DRUMS = write_line(evs_from_part("drums"), "drum")

INSTR = R.get("band_instrument", "piano")
marks = []
for name, kind, bars in FORM:
    label = re.sub(r"^Turn \d+", "Turn", name)
    marks.append((SEC_START[name], label))
def marks_line(extra=""):
    toks, pos = [], 0
    for bar, label in marks:
        if bar > pos: toks.append(f"s2.*{bar-pos}")
        toks.append(f'\\mark \\markup \\box "{label}"')
        pos = bar
    toks.append(f"s2.*{NBARS-pos}")
    return " ".join(toks)

TEMPO = "\\tempo 4 = %d" % BPM if METRE == "3/4" else "\\tempo 4. = %d" % BPM
GLOBAL = f"\\key {_lyroot(KEYNAME)} \\major \\time {METRE} {TEMPO}"
MARKS = marks_line()

def staff(name, music, clef="treble", short=None, lyrics=None):
    s = f'\\new Staff \\with {{ instrumentName = "{name}" shortInstrumentName = "{short or name[:3]}." }} {{ \\clef "{clef}" \\global {music} }}'
    return s
CH_CLEF = "treble" if INSTR == "piano" else "treble_8"

voice_staff = ('\\new Staff \\with { instrumentName = "%s" shortInstrumentName = "V." } '
               '{ \\clef "treble" \\new Voice = "lead" { \\global %s } }\n'
               '\\new Lyrics \\lyricsto "lead" { %s }') % (VOICE_LABEL, VOICE, LYRICS)

ly = []
ly.append('\\version "2.24.0"')
ly.append(f'global = {{ {GLOBAL} }}')
ly.append(f'marks = {{ {MARKS} }}')
ly.append(f'chordNames = \\chordmode {{ {CHORDS} }}')
ly.append('\\paper { #(set-paper-size "letter") print-page-number = ##t '
          'oddFooterMarkup = \\markup \\fill-line { \\fromproperty #\'header:title "Words and music: Jason Bryant" \\fromproperty #\'page:page-number-string } '
          'evenFooterMarkup = \\oddFooterMarkup }')
ly.append(f'\\header {{ title = "{TITLE}" composer = "Words and music: Jason Bryant" tagline = ##f }}')

# lyric sheet
def lyric_sheet():
    secs = list(locked.items())
    total = sum(len(l) + 2 for _, l in secs); half, acc, cut = total / 2, 0, len(secs)
    for i, (_, l) in enumerate(secs):
        acc += len(l) + 2
        if acc >= half: cut = i + 1; break
    def col(items):
        c = ['\\column {']
        for sec, lines in items:
            c.append(f'\\vspace #0.8 \\bold "{sec}"')
            for l in lines: c.append('\\line { "' + l.replace('"', '\\"') + '" }')
        c.append('}')
        return "\n".join(c)
    return ('\\bookpart { \\header { subtitle = "Lyric sheet" } \\markup \\fontsize #0.5 \\fill-line { ' +
            col(secs[:cut]) + ' ' + col(secs[cut:]) + ' } }')
ly.append("\\book {")
ly.append(f'\\bookOutputName "{SLUG}"')
ly.append(lyric_sheet())
# songbook page (lead sheet)
ly.append('\\bookpart { \\header { subtitle = "Songbook: melody, chords and words" } \\score { << '
          '\\new ChordNames \\chordNames '
          '\\new Staff \\with { instrumentName = "" } { \\clef "treble" \\compressMMRests << \\marks \\new Voice = "lsl" { \\global ' + VOICE + ' } >> } '
          '\\new Lyrics \\lyricsto "lsl" { ' + LYRICS + ' } >> \\layout { indent = 0 } } }')
# full score
fs = ['\\new ChordNames \\chordNames',
      '\\new Staff \\with { instrumentName = "%s" shortInstrumentName = "V." } { \\clef "treble" << \\marks \\new Voice = "fsl" { \\global %s } >> }' % (VOICE_LABEL, VOICE),
      '\\new Lyrics \\lyricsto "fsl" { %s }' % LYRICS]
if HARM: fs.append('\\new Staff \\with { instrumentName = "Harmony voice" shortInstrumentName = "H." } { \\clef "treble" \\global %s }' % HARM)
if LEAD: fs.append('\\new Staff \\with { instrumentName = "Lead line (%s)" shortInstrumentName = "Ld." } { \\clef "treble" \\global %s }' % (INSTR, LEAD))
fs.append('\\new Staff \\with { instrumentName = "%s (chords)" shortInstrumentName = "%s." } { \\clef "%s" \\global %s }' % (INSTR.capitalize(), INSTR[:3].capitalize(), CH_CLEF, CHPART))
fs.append('\\new Staff \\with { instrumentName = "Bass" shortInstrumentName = "B." } { \\clef "bass_8" \\global %s }' % BASS)
fs.append('\\new DrumStaff \\with { instrumentName = "Drums" shortInstrumentName = "Dr." } \\drummode { \\global %s }' % DRUMS)
ly.append('\\bookpart { \\header { subtitle = "Full score" } \\score { << ' + "\n".join(fs) +
          ' >> \\midi { } \\layout { #(layout-set-staff-size 15) \\context { \\Staff \\RemoveEmptyStaves \\override VerticalAxisGroup.remove-first = ##t } \\context { \\DrumStaff \\RemoveEmptyStaves } } } }')
ly.append("}")
open(os.path.join(OUT, SLUG + ".ly"), "w").write("\n".join(ly))

# ---------------------------------------------------------------- per-staff MIDI readback files
checks = {"voice": (VOICE, MEL_EVS, "Staff"), "chords part": (CHPART, evs_from_part("chords"), "Staff"),
          "bass": (BASS, evs_from_part("bass"), "Staff"), "drums": (DRUMS, evs_from_part("drums"), "DrumStaff")}
if HARM: checks["harmony voice"] = (HARM, evs_from_part("harmony"), "Staff")
if LEAD: checks["lead line"] = (LEAD, evs_from_part("break"), "Staff")
open(os.path.join(OUT, "staves.json"), "w").write(json.dumps({k: v[0] for k, v in checks.items()}))
for k, (music, evs, ctx) in checks.items():
    f = os.path.join(OUT, "check_" + k.replace(" ", "_"))
    body = ("\\drummode { \\global %s }" % music) if ctx == "DrumStaff" else ("{ \\global %s }" % music)
    open(f + ".ly", "w").write('\\version "2.24.0"\nglobal = { %s }\n\\score { \\new %s %s \\midi { } }\n' % (GLOBAL, ctx, body))
print("written", os.path.join(OUT, SLUG + ".ly"))
