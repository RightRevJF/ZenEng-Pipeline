"""The Luthier Who Could Not Hear (song 76): the full production record. The melody is the engine's record
(../again_own/lyric76.again_own.song.json, the LUTHIER_AGAIN_OWN=4 run) note for note, with two production changes, both logged
in HAND_EDITS: an 8-bar fiddle interlude after verse 4 and a 2-bar turn after verse 5 (so verse 5 and 6 start later), and verse 6
lifted a whole step into D major. Everything else here is the arrangement, written section by section:

  Intro (6): fingerpicked steel-string guitar alone.
  Verse 1: guitar and voice.                     Verse 2: the double bass comes in.
  Verse 3 ("so he broke the ratios"): the cello in on long notes; the chords take colour (E7 where the tune allows).
  Verse 4 ("late one night"): a hush. Guitar and bass out; soft held piano and the cello; major sevenths.
  Interlude (8): the fiddle plays verse 4's last four lines ("the shape was in the sound"), guitar and bass back under it.
  Verse 5 ("a girl stood in the cold"): guitar, bass, piano on the beats; the fiddle answers at the line ends; "ooh" under the last four lines.
  Turn (2): A7sus4, A7: the lift's doorway.
  Verse 6 (D major): the fullest. Strummed guitar, piano, bass, a cello countermelody, the fiddle's long notes above;
            harmony on every line, "ooh" under the last four; "to carry the song on" held into the outro.
  Outro (8): guitar and fiddle, softer each bar; the cello's last D; the final D chord rings.
"""
import json, pickle, collections, re, os, sys
import pyphen
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import harm68
SRC = json.load(open(f"{H}/../again_own/lyric76.again_own.song.json"))
BAR, BEAT = 36, 18; QB = 90; DOTTED = 60                                                    # dotted quarter 60 = quarter 90
# ---------------------------------------------------------------- the form, with the two inserted sections
REC_FORM = [(s, n) for s, _, n in SRC["form"]]
FORM = []
for s, n in REC_FORM:
    FORM.append((s, n))
    if s == "Verse 4": FORM.append(("Interlude", 8))
    if s == "Verse 5": FORM.append(("Turn", 2))
B0 = {}; t = 0
for s, n in FORM: B0[s] = t; t += n
NB = t; END = NB * BAR
RB0 = {}; t = 0
for s, n in REC_FORM: RB0[s] = t; t += n
LIFT = {"Verse 6": 2, "Outro": 2}
def shift(sec): return (B0[sec] - RB0[sec]) * BAR
HAND_EDITS = ["An 8-bar interlude after verse 4 (the fiddle plays verse 4's last four lines); verse 5 onward starts 8 bars later.",
              "A 2-bar turn (A7sus4, A7) after verse 5; verse 6 onward starts 10 bars later than in the engine's record.",
              "Verse 6 and the outro lifted a whole step, C major to D major (every sung note +2 semitones; the voice's top D5, inside the alto's range).",
              "Chord colours by verse (below); each colour kept only where every sung note on a beat or an eighth or longer is a tone of the new chord or its ninth."]
# ---------------------------------------------------------------- chords
PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
QUAL = {"": (0, 4, 7), "m": (0, 3, 7), "7": (0, 4, 7, 10), "maj7": (0, 4, 7, 11), "m7": (0, 3, 7, 10), "sus4": (0, 5, 7), "7sus4": (0, 5, 7, 10), "add9": (0, 4, 7, 2), "sus2": (0, 2, 7)}
def parse(c):
    base, _, bs = c.partition("/"); m = re.fullmatch(r"([A-G])([b#]?)(.*)", base)
    r = (PC[m.group(1)] + {"b": -1, "#": 1, "": 0}[m.group(2)]) % 12; q = m.group(3)
    b = None
    if bs: mb = re.fullmatch(r"([A-G])([b#]?)", bs); b = (PC[mb.group(1)] + {"b": -1, "#": 1, "": 0}[mb.group(2)]) % 12
    return r, q, b
def tones(c): r, q, _ = parse(c); return {(r + i) % 12 for i in QUAL[q]}
def root(c): return parse(c)[0]
def bassnote(c): r, _, b = parse(c); return r if b is None else b
NAMES_SHARP = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "Bb", "B"]
def transpose(c, k):
    if k == 0: return c
    r, q, b = parse(c); s = NAMES_SHARP[(r + k) % 12] + q
    return s + ("/" + NAMES_SHARP[(b + k) % 12] if b is not None else "")
# the engine's chords, a bar each ("Dm G": two halves)
RCH = SRC["chords"]
def rec_bar_chords(sec, k):
    c = RCH[sec][k].split(); return (c[0], c[-1]) if len(c) > 1 else (c[0], c[0])
# ---------------------------------------------------------------- the melody, moved and lifted
SCALE_C = {0, 2, 4, 5, 7, 9, 11}; SCALE_D = {2, 4, 6, 7, 9, 11, 1}
raw = sorted(SRC["melody"]["notes"], key=lambda n: n["on"])
mel = []
for n in raw:
    s = n["sec"]; mel.append(dict(n, on=n["on"] + shift(s), midi=n["midi"] + LIFT.get(s, 0)))
# ---------------------------------------------------------------- the chord plan: colours where the tune allows
def bar_notes(b, half=None):
    a, z = b * BAR, (b + 1) * BAR
    if half == 0: z = a + BEAT
    if half == 1: a = a + BEAT
    return [n for n in mel if n["on"] < z and n["on"] + n["dur"] > a]
def fits(c, ns):
    T = tones(c); r = root(c)
    for n in ns:
        strong = n["on"] % BEAT == 0 or n["dur"] >= 6
        pc = n["midi"] % 12
        if strong and pc not in T and pc != (r + 2) % 12: return False
        if any((pc - x) % 12 in (1, 11) for x in T) and pc not in T and pc != (r + 2) % 12: return False
    return True
COLOUR = {   # verse: {engine chord: colour} tried in order
    "Verse 2": {"C": ["C/E"], "F": ["Fadd9"]},
    "Verse 3": {"Em": ["E7"], "Dm": ["Dm7"], "G": ["G7"], "Am": ["Am7"]},
    "Verse 4": {"C": ["Cmaj7"], "F": ["Fmaj7"], "Am": ["Am7"], "Dm": ["Dm7"], "Em": ["Em7"]},
    "Verse 5": {"F": ["Fadd9"], "G": ["G/B"], "C": ["C/E"]},
    "Verse 6": {"G": ["Gmaj7"], "D": ["D/F#"], "Bm": ["Bm7"], "A": ["A7"]},
}
bars = []; colour_log = collections.Counter(); colour_kept = collections.Counter()
for s, n in FORM:
    for k in range(n):
        b = B0[s] + k
        if s == "Intro": a_, b_ = ["C", "C", "F/C", "C", "Am", "G"][k], None
        elif s == "Interlude": a_, b_ = rec_bar_chords("Verse 4", 8 + k)
        elif s == "Turn": a_, b_ = ("A7sus4", "A7")[k], None
        elif s == "Outro": a_, b_ = rec_bar_chords("Outro", k)
        else: a_, b_ = rec_bar_chords(s, k)
        b_ = b_ or a_
        a_, b_ = transpose(a_, LIFT.get(s, 0)), transpose(b_, LIFT.get(s, 0))
        if s == "Outro" and k == n - 1: a_ = b_ = "D"
        if s in COLOUR:
            out = []
            for h, c in ((0, a_), (1, b_) if a_ != b_ else (None, b_)):
                for cand in COLOUR[s].get(c, []):
                    colour_log[(s, c, cand)] += 1
                    # alternate bars only, so the colour is a colour and not a new default
                    if (k % 2 == 1 or s in ("Verse 3", "Verse 4", "Verse 6")) and fits(cand, bar_notes(b, h)):
                        colour_kept[(s, c, cand)] += 1; c = cand; break
                out.append(c)
            a_, b_ = out[0], (out[1] if len(out) > 1 else out[0])
        bars.append(dict(sec=s, kind=s.split()[0], k=k, n=n, b=b, meter="6/8", start=b * BAR, len=BAR, chord=a_, chord2=b_, qbpm=QB,
                         key="D major" if s in LIFT or s == "Turn" else "C major", movement=s, stop=False))
def chord_at(t):
    x = bars[min(NB - 1, t // BAR)]; return x["chord"] if t % BAR < BEAT else x["chord2"]
# ---------------------------------------------------------------- the words: display form from the locked lyric, split into the sung syllables
LOCK = {}; sec = None
for l in open(f"{H}/../lyric_locked.md"):
    l = l.rstrip("\n")
    if l.startswith("## "): sec = l[3:]; LOCK[sec] = []; continue
    if sec and l.strip(): LOCK[sec].append(l.strip())
PY = pyphen.Pyphen(lang="en_US")
HFIX = {"luthier": ["lu", "thi", "er"], "varnished": ["var", "nished"], "ratios": ["ra", "ti", "os"], "into": ["in", "to"], "silent": ["si", "lent"],
        "never": ["nev", "er"], "people": ["peo", "ple"], "faces": ["fa", "ces"], "record": ["rec", "ord"], "stillness": ["still", "ness"],
        "purpose": ["pur", "pose"], "argue": ["ar", "gue"], "opened": ["o", "pened"], "letters": ["let", "ters"], "designed": ["de", "signed"],
        "underneath": ["un", "der", "neath"], "window": ["win", "dow"], "fiddle": ["fid", "dle"], "isn't": ["is", "n't"], "singer": ["sing", "er"],
        "carry": ["car", "ry"], "water": ["wa", "ter"], "catching": ["catch", "ing"], "always": ["al", "ways"], "again": ["a", "gain"], "away": ["a", "way"], "undone": ["un", "done"]}
def norm(w): return re.sub(r"[^a-z']", "", w.lower().replace("’", "'"))
def syls(word, k):
    core = word.rstrip(",.;:?!"); tail = word[len(core):]
    parts = list(HFIX.get(norm(core)) or PY.inserted(core).split("-"))
    if [p.lower() for p in parts] != [p.lower() for p in parts]: pass
    if HFIX.get(norm(core)) and core[:1].isupper(): parts[0] = parts[0][:1].upper() + parts[0][1:]
    while len(parts) > k: j = min(range(len(parts) - 1), key=lambda i: len(parts[i]) + len(parts[i + 1])); parts[j:j + 2] = [parts[j] + parts[j + 1]]
    while len(parts) < k: j = max(range(len(parts)), key=lambda i: len(parts[i])); w = parts[j]; h = max(1, len(w) // 2); parts[j:j + 1] = [w[:h], w[h:]]
    parts[-1] += tail; return parts
lines = collections.OrderedDict()
for n in mel: lines.setdefault((n["sec"], n["line"]), []).append(n)
lead = []; TEXT = {}
for (s, i), ns in lines.items():
    disp = LOCK[s][i].split()
    runs = []
    for n in ns:
        if runs and (runs[-1][0] == n["text"] or n.get("melisma") == "second"): runs[-1][1].append(n)
        else: runs.append([n["text"], [n]])
    groups = []; di = 0
    for wt, rn in runs:
        r = 1
        while di + r < len(disp) and norm(disp[di + r]) == norm(wt): r += 1
        firsts = [j for j, n in enumerate(rn) if n.get("melisma") != "second"]; per = len(firsts) // r
        assert per * r == len(firsts), (s, i, wt, len(firsts), r)
        for q in range(r):
            a_ = firsts[q * per]; z_ = firsts[(q + 1) * per] if q + 1 < r else len(rn)
            groups.append([wt, rn[a_:z_], per])
        di += r
    assert len(groups) == len(disp), (s, i, [g[0] for g in groups], disp)
    TEXT.setdefault(s, [])
    toks = []
    for (wt, gn, k), dw in zip(groups, disp):
        assert norm(wt) == norm(dw), (s, i, wt, dw)
        sy = syls(dw, k); j = -1
        for n in gn:
            first = n.get("melisma") != "second"
            if first: j += 1
            lead.append(dict(on=n["on"], dur=n["dur"], midi=n["midi"], sec=s, line=i, syl=len(toks) + j, first=first, text=sy[j] if first else "_",
                             hyph=first and j < k - 1, stress=n["stress"], role="line", singer="voice"))
        toks += [(x, q < k - 1) for q, x in enumerate(sy)]
    TEXT[s].append(toks)
# ---------------------------------------------------------------- the band
parts = collections.defaultdict(list)
def ev(part, on, dur, p, vel, art=""): parts[part].append(dict(on=on, dur=dur, p=p if isinstance(p, list) else [p], vel=int(max(1, min(127, vel))), art=art))
def voicing(ch, lo, n):
    """n chord tones from lo up, never a second below C4 or a third below F3 (749.21's low-interval limits)."""
    out, p = [], lo
    while len(out) < n:
        if p % 12 in tones(ch) and not (out and ((p - out[-1] <= 2 and out[-1] < 60) or (p - out[-1] <= 4 and out[-1] < 53))): out.append(p)
        p += 1
    return out
def gbass(ch): r = bassnote(ch); return 40 + (r - 40) % 12
def pick_a(st, x, vel):        # the plain pattern: bass on 1 and 4, the chord's upper notes between
    for half, ch in ((0, x["chord"]), (1, x["chord2"])):
        r = gbass(ch); up = voicing(ch, 55, 3); o = st + half * BEAT
        for e, p in ((0, r), (6, up[0]), (12, up[1])) if half == 0 else ((0, r + 7 if r + 7 <= 52 and x["chord"] == x["chord2"] else r), (6, up[2]), (12, up[1])):
            ev("guitar", o + e, 12 if e == 0 else 6, p, vel + (6 if e == 0 else -4))
def pick_b(st, x, vel):        # verse 2 and 5: the upper notes climb and turn (1-3-5-8-5-3), the thumb alternating
    for half, ch in ((0, x["chord"]), (1, x["chord2"])):
        r = gbass(ch); up = voicing(ch, 55, 4); o = st + half * BEAT
        seq = ((0, r), (6, up[1]), (12, up[3])) if half == 0 else ((0, r + 7 if r + 7 <= 52 else r - 5), (6, up[2]), (12, up[0]))
        for e, p in seq: ev("guitar", o + e, 12 if e == 0 else 6, p, vel + (6 if e == 0 else -4))
def strum(st, x, vel):         # verse 6: strummed in six, accents on the two beats
    for half, ch in ((0, x["chord"]), (1, x["chord2"])):
        o = st + half * BEAT; v = voicing(ch, max(52, gbass(ch) + 5), 5)
        ev("guitar", o, 12, [gbass(ch)] + v, vel + 6); ev("guitar", o + 12, 6, v[1:], vel - 8)
def piano_beats(st, x, vel):
    ev("piano", st, 18, voicing(x["chord"], 55, 3), vel); ev("piano", st + 18, 18, voicing(x["chord2"], 55, 3), vel - 6)
def piano_hold(st, x, vel, lo=50, n=4):
    if x["chord"] == x["chord2"]: ev("piano", st, 36, voicing(x["chord"], lo, n), vel)
    else: ev("piano", st, 18, voicing(x["chord"], lo, n), vel); ev("piano", st + 18, 18, voicing(x["chord2"], lo, n), vel)
def dbass(st, x, nxt, vel):
    a, b = x["chord"], x["chord2"]; r = 33 + (bassnote(a) - 33) % 12; ev("bass", st, 18, r, vel)
    if a != b: ev("bass", st + 18, 18, 33 + (bassnote(b) - 33) % 12, vel - 4); return
    tgt = 33 + (bassnote(nxt) - 33) % 12; sc = SCALE_D if x["key"].startswith("D") else SCALE_C
    ap = tgt - 2 if abs(tgt - 2 - r) <= 7 and (tgt - 2) % 12 in sc else (tgt + 1 if (tgt + 1) % 12 in sc and abs(tgt + 1 - r) <= 7 else (r + 7 if r + 7 <= 52 else r - 5))
    ev("bass", st + 18, 18, ap, vel - 6)
def cello_long(st, x, vel, dur=36):
    ev("cello", st, dur, 36 + (bassnote(x["chord"]) - 36) % 12 + 12, vel)
VOICE_AT = lambda t: [n for n in mel if n["on"] <= t < n["on"] + n["dur"]]
cello_prev = [55]
def cello_counter(st, x, vel):  # verse 6: a line of its own, a chord's third or fifth nearest the last note, never a unison or octave with the voice
    for half, ch in ((0, x["chord"]), (1, x["chord2"])) if x["chord"] != x["chord2"] else ((0, x["chord"]),):
        r = root(ch); want = {(r + i) % 12 for i in QUAL[parse(ch)[1]][1:3]}
        o = st + half * BEAT; vs = [n["midi"] % 12 for n in VOICE_AT(o)]
        cands = [p for p in range(48, 63) if p % 12 in want and p % 12 not in vs]
        if not cands: cands = [p for p in range(48, 63) if p % 12 in tones(ch)]
        p = min(cands, key=lambda q: (abs(q - cello_prev[0]), q)); cello_prev[0] = p
        ev("cello", o, 36 if x["chord"] == x["chord2"] else 18, p, vel)
def fiddle_long(st, x, vel):   # verse 6: long notes above the voice, chord tones, a fifth to a tenth over it
    vs = [n["midi"] for n in mel if st <= n["on"] < st + BAR]; top = max(vs) if vs else 69
    cands = [p for p in range(max(top + 3, 74), 86) if p % 12 in tones(x["chord"])]
    if cands: ev("fiddle", st, 36, cands[0], vel)
def gaps_after_lines(sec):
    out = []
    ln = [v for (s, i), v in lines.items() if s == sec]
    for a, b in zip(ln, ln[1:] + [None]):
        e = a[-1]["on"] + a[-1]["dur"]; nx = b[0]["on"] if b else (B0[sec] + dict(FORM)[sec]) * BAR
        if nx - e >= 12: out.append((e, nx, a))
    return out
# section by section
DYN = {"Intro": 52, "Verse 1": 54, "Verse 2": 58, "Verse 3": 62, "Verse 4": 48, "Interlude": 62, "Verse 5": 64, "Turn": 66, "Verse 6": 72, "Outro": 58}
for x in bars:
    s, st, k, n = x["sec"], x["start"], x["k"], x["n"]; v = DYN[s]
    nxt = bars[min(NB - 1, x["b"] + 1)]["chord"]
    if s == "Intro": pick_a(st, x, v + (4 if k >= 4 else 0))
    elif s == "Verse 1": pick_a(st, x, v)
    elif s == "Verse 2": pick_b(st, x, v); dbass(st, x, nxt, v - 4)
    elif s == "Verse 3":
        pick_b(st, x, v) if k < 8 else pick_a(st, x, v); dbass(st, x, nxt, v - 2)
        if k % 2 == 0: cello_long(st, x, v - 10, 72 if k + 1 < n else 36)
    elif s == "Verse 4":
        piano_hold(st, x, v - 6 + (k // 4) * 2); 
        if k % 2 == 0: cello_long(st, x, v - 8 + (k // 4) * 2, 72 if k + 1 < n else 36)
    elif s == "Interlude":
        pick_a(st, x, v - 4); dbass(st, x, nxt, v - 6)
        if k >= 4: piano_hold(st, x, v - 14, 60, 3)
    elif s == "Verse 5":
        pick_b(st, x, v - 2); dbass(st, x, nxt, v - 2); piano_beats(st, x, v - 18)
        if k % 4 == 0: cello_long(st, x, v - 12, 72)
    elif s == "Turn":
        strum(st, x, v - 4); ev("bass", st, 36, 45, v - 2); ev("cello", st, 36, 57, v - 6); piano_hold(st, x, v - 10, 55, 4)
    elif s == "Verse 6":
        strum(st, x, v - 6); dbass(st, x, nxt, v); piano_beats(st, x, v - 14); cello_counter(st, x, v - 6)
        if k % 2 == 0 and k < n - 1: fiddle_long(st, x, v - 12)
    elif s == "Outro":
        if k < n - 1: pick_a(st, x, v - 3 * k); 
        if k < 4: cello_long(st, x, v - 8 - 2 * k)
        if k == n - 1:
            ev("guitar", st, 36, voicing("D", 50, 5), 50); ev("cello", st, 36, 38, 46); ev("bass", st, 36, 38, 46); ev("piano", st, 36, voicing("D", 62, 3), 40)
# the fiddle: verse 4's last four lines in the interlude, an octave up
src4 = [n for n in mel if n["sec"] == "Verse 4" and n["line"] >= 4]
off = B0["Interlude"] * BAR - (B0["Verse 4"] + 8) * BAR
for n in src4:
    on = n["on"] + off
    if B0["Interlude"] * BAR <= on < B0["Verse 5"] * BAR: ev("fiddle", on, min(n["dur"], B0["Verse 5"] * BAR - on), n["midi"] + 12, 66 if n["stress"] else 58)
# the fiddle answers at verse 5's line ends: the line's last two notes, an octave up, as chord tones where they are not
for e, nx, a in gaps_after_lines("Verse 5"):
    t0 = e + (6 - e % 6) % 6
    for j, n in enumerate(a[-2:]):
        on = t0 + 6 * j
        if on + 6 > nx: break
        T = tones(chord_at(on)); p = n["midi"] + 12
        if p % 12 not in T: p = min((q for q in range(p - 2, p + 3) if q % 12 in T), key=lambda q: abs(q - p))
        ev("fiddle", on, 6 if j == 0 else min(12, nx - on), p, 56)
# the outro: the fiddle sings verse 6's last line again
src6 = [n for n in mel if n["sec"] == "Verse 6" and n["line"] == 7]
off6 = B0["Outro"] * BAR - src6[0]["on"] // BAR * BAR
for n in src6:
    on = n["on"] + off6
    if on < (B0["Outro"] + 3) * BAR: ev("fiddle", on, n["dur"], n["midi"] + 12, 54)
ev("fiddle", (B0["Outro"] + 4) * BAR, 72, 78, 46)
# ---------------------------------------------------------------- harmony vocals (lines, 749.9)
def span(pred): return [n for n in lead if n["first"] and pred(n)]
HI = span(lambda n: n["sec"] == "Verse 6")
LO = span(lambda n: n["sec"] in ("Verse 5", "Verse 6") and n["line"] >= 4)
harm68.SCALE = SCALE_D; _hp = harm68.high(HI, lambda t: tones(chord_at(t)), lo=59, hi=79)
harm_hi = [dict(n, midi=p, singer="harmony high") for n, p in zip(HI, _hp)]
harm_lo = []
for sec_, sc in (("Verse 5", SCALE_C), ("Verse 6", SCALE_D)):
    harm68.SCALE = sc
    harm_lo += [dict(n, singer="harmony low", stress=False, first=True, hyph=False, role="ooh") for n in harm68.low([m for m in LO if m["sec"] == sec_], lambda t: tones(chord_at(t)), lo=53, hi=67)]
def tidy(lst):
    lst.sort(key=lambda e: (e["on"], e["p"][0])); out = []
    for e in lst:
        if out and out[-1]["on"] == e["on"]: out[-1]["p"] = sorted(set(out[-1]["p"] + e["p"])); out[-1]["vel"] = max(out[-1]["vel"], e["vel"]); out[-1]["dur"] = max(out[-1]["dur"], e["dur"]); continue
        out.append(e)
    for j in range(len(out) - 1):
        if out[j]["on"] + out[j]["dur"] > out[j + 1]["on"]: out[j]["dur"] = out[j + 1]["on"] - out[j]["on"]
    return out
PARTS = {k: tidy(v) for k, v in parts.items()}
plan = [(nm, nb, B0[nm] * BAR, ["6/8"] * nb, nm) for nm, nb in FORM]
secs = NB * BAR / 12 * 60 / QB
rec = dict(title=SRC["title"], file_title=SRC["title"] + " (full production)", edition="full production", nbars=NB, bars=bars, plan=plan, lead=lead,
           harm_hi=harm_hi, harm_lo=harm_lo, parts=PARTS, qbpm=QB, dotted=DOTTED, seconds=secs, end=END, text=TEXT, form=FORM, B0=B0,
           hand_edits=HAND_EDITS, colours=dict(tried={"|".join(k): v for k, v in colour_log.items()}, kept={"|".join(k): v for k, v in colour_kept.items()}),
           source="songs/p86/again_own/lyric76.again_own.song.json")
os.makedirs(f"{H}/out", exist_ok=True)
pickle.dump(rec, open(f"{H}/out/song_record.pkl", "wb"))
json.dump(dict(rec, parts={k: v for k, v in PARTS.items()}), open(f"{H}/song_record.json", "w"))
if __name__ == "__main__":
    print(NB, "bars,", f"{secs:.0f} s;", len(lead), "sung;", {k: len(v) for k, v in PARTS.items()}, "harmony", len(harm_hi), len(harm_lo))
    print("colours kept:", dict(colour_kept)); print("colours tried:", dict(colour_log))
    for s in ("Verse 1", "Verse 6"):
        for i, ws in enumerate(TEXT[s]): print(s, i, " ".join(t + ("-" if h else "") for t, h in ws))
