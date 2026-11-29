"""Writes songs/p32/design.json: song 32's design in the design file's form (songs/DESIGN_FORM.md), every entry read from
melody_p32.py (the form, chords, ranges, designed lines, aimed words, summit, turn, tempo) and build_p32.py (silences, loud and soft,
the players' jobs). Positions: sections by name, lines from 1, bars of a line from 1, word as sung. Pitches as MIDI and name.
Line-relative onsets and lengths in eighths (6/8: a bar is 6), as melody_p32.py writes them; -1 is a pickup eighth."""
import json, os
PN = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "G#", "A", "Bb", "B"]
def nm(p): return f"{PN[p % 12]}{p // 12 - 1}"
def notes(cell): return [dict(on=o, dur=d, midi=p, name=nm(p)) for o, d, p in cell]
DMIN_L = [2, 4, 5, 7, 9, 10, 0]; DMAJ_L = [2, 4, 6, 7, 9, 11, 1]
def deg(p, scale):
    """the scale degree of a pitch counted from the tonic (scale[0]) at C-1, so differences are steps of the scale"""
    n = p - scale[0]; o, r = divmod(n, 12); pc = (scale[0] + r) % 12
    i = scale.index(pc) if pc in scale else min(range(7), key=lambda k: abs(((scale[k] - scale[0]) % 12) - r))
    return o * 7 + i
def contour(cell, words, scale, shape):
    """scale-degree steps from the line's first sung note (0 = the first note), the shape in words, and the peak's word"""
    ds = [deg(p, scale) for _, _, p in cell]; d0 = ds[0]; top = max(p for _, _, p in cell)
    k = [p for _, _, p in cell].index(top)
    whole = []; cur = []
    for w in words:
        cur.append(w)
        if not w.endswith("-"): whole += ["".join(x.strip("-") for x in cur)] * len(cur); cur = []
    return dict(degrees_from_first=[d - d0 for d in ds], shape=shape, peak_word=whole[k], peak_syllable=words[k], peak_degree=ds[k] - d0)
MAJ = {5: 6, 0: 1, 10: 11}
def to_major(p): return p + 1 if p % 12 in MAJ else p
W_CELL = ["I", "took", "him", "for", "the", "gar-", "-den-", "-er"]
W_EARTH = ["his", "hands", "in", "the", "earth", "a-", "-gain"]
W_MARY = ["Ma-", "-ry", "and", "I", "said", "rab-", "-bo-", "-ni"]
W_GOD = ["God", "walked", "the", "first", "gar-", "-den", "in", "the", "eve-", "-ning"]
W_V4L2 = ["and", "called", "the", "man", "he'd", "made", "by", "name"]
W_V4L3 = ["I", "walked", "this", "one", "in", "the", "dark", "and", "called"]
W_V4L4 = ["and", "he", "an-", "-swered", "with", "my", "name"]
W_LAST5 = W_CELL + ["and", "he", "was"]
W_SEED_V1 = ["it", "was", "still", "dark", "I", "brought", "the", "spi-", "-ces"]
W_SEED_V2 = ["I", "found", "his", "lin-", "-en", "ly-", "-ing", "flat"]
W_SEED_V3 = ["Two", "sat", "in", "white", "on", "ei-", "-ther", "side"]
# ---- copied verbatim from melody_p32.py (lines 41-46, 536-545) ----
VERSE = [["Dm", "Bb"], ["Gm", "A"], ["Dm", "F"], ["Gm", "A"]]
REF = [["Dm", "Bb"], ["Gm", "F"], ["Bb", "C"], ["Gm", "A"]]
NAMEC = [["Bb", "Gm"], ["Dm", "A"], ["Gm", "A"], ["D", "D", "G", "A"]]
V4C = [["D", "G"], ["Em", "A"], ["D", "G"], ["Bm", "A"]]
LASTC = [["D", "G"], ["G", "D"], ["G", "D"], ["Em", "A"], ["D", "G", "A", "D"]]
TITLE_CELL = [(-1, 1, 65), (0, 2, 69), (2, 1, 67), (3, 2, 69), (5, 1, 72), (6, 1, 74), (7, 1, 74), (8, 1, 74)]
SEED8 = [(-1, 1, 65), (0, 2, 69), (2, 1, 67), (3, 2, 69), (5, 1, 67), (6, 2, 70), (8, 1, 69), (9, 1, 65)]
SEED_V1 = [(-2, 1, 62), (-1, 1, 64), (0, 3, 65), (3, 1, 69), (5, 1, 67), (6, 2, 70), (8, 1, 69), (9, 1, 65), (10, 1, 65)]
MARY = [(0, 4, 78), (4, 1, 78), (13, 1, 71), (14, 1, 71), (15, 1, 74), (17, 1, 69), (18, 2, 76), (20, 1, 76)]
GOD = [(-1, 1, 69), (0, 1, 74), (1, 1, 73), (2, 1, 71), (3, 2, 69), (5, 1, 67), (6, 1, 71), (7, 1, 73), (9, 1, 74), (10, 1, 74)]
V4L2 = [(0, 1, 67), (1, 1, 71), (2, 1, 69), (3, 2, 71), (5, 1, 73), (6, 2, 76), (8, 1, 74), (9, 1, 73)]
V4L3 = [(-1, 1, 69), (0, 2, 74), (2, 1, 73), (3, 1, 69), (4, 1, 71), (5, 1, 73), (6, 1, 74), (7, 1, 74), (8, 1, 76)]
V4L4 = [(-2, 1, 74), (-1, 1, 76), (0, 2, 78), (2, 1, 78), (3, 2, 76), (5, 1, 74), (6, 4, 73)]
EARTH = [(-1, 1, 69), (0, 3, 74), (3, 1, 76), (5, 1, 78), (6, 2, 81), (8, 1, 79), (9, 2, 78)]
LAST5 = [(o, d, to_major(p)) for o, d, p in TITLE_CELL] + [(16, 1, 69), (17, 1, 73), (18, 5, 74)]
CAP = {"Verse 1": 70, "Verse 2": 70, "Verse 3": 70, "Refrain 1": 74, "Refrain 2": 74, "The Name": 76, "Verse 4": 78, "Refrain 3": 79}
LOW = {"Verse 4": 64, "Refrain 3": 64}
DYN = {"Intro": 48, "Verse 1": 44, "Refrain 1": 56, "Verse 2": 52, "Refrain 2": 62, "Interlude": 52, "Verse 3": 56, "The Name": 52, "Verse 4": 72, "Refrain 3": 82, "Coda": 48}
def mark(v): return "pp" if v <= 46 else "p" if v <= 53 else "mp" if v <= 59 else "mf" if v <= 67 else "f" if v <= 77 else "ff"
def sec(name, chords=None, lines=None, bars=None, scale="D minor", lo=62, cap=None):
    d = dict(section=name, kind="instrumental" if lines is None else ("refrain" if name.startswith("Refrain") else "bridge" if name == "The Name" else "verse"), scale=scale)
    if lines is None: d.update(bars=len(chords), chords_by_bar=chords)
    else: d.update(lines=lines, chords_by_line=chords, range=dict(low=dict(midi=lo, name=nm(lo)), cap=dict(midi=cap, name=nm(cap))))
    return d
D = {
 "design_version": 3,
 "song": "I Took Him for the Gardener", "number": 32, "lyric": "songs/p32/lyric.py",
 "source": "read from songs/p32/melody_p32.py and songs/p32/build_p32.py (9 Nov 2026); the writer's choices in songs/p32/intake.py",
 "what_it_means": {"story": "Mary Magdalene at the tomb, first person (John 20:1-18)",
                   "turn": "the gardener was right: 'I took him for the gardener, and he was': her mistake was the truth (intake TURN)",
                   "arc": "minor while she weeps; the music turns to its major on MARY: the name is the sunrise (intake q5, answer A)"},
 "metre": "6/8", "unit": "eighth (a bar = 6)",
 "voice": {"singer": "Mary, first person", "type": "soprano", "range": {"low": {"midi": 62, "name": "D4"}, "top": {"midi": 81, "name": "A5"}},
           "editions": [{"name": "mezzo", "transpose": -3}]},
 "form": [sec("Intro", ["Dm", "Bb", "Gm", "A"]),
          sec("Verse 1", VERSE, 4, cap=CAP["Verse 1"]), sec("Refrain 1", REF, 4, cap=CAP["Refrain 1"]),
          sec("Verse 2", VERSE, 4, cap=CAP["Verse 2"]), sec("Refrain 2", REF, 4, cap=CAP["Refrain 2"]),
          sec("Interlude", ["Dm", "Bb", "Gm", "A"]),
          sec("Verse 3", VERSE, 4, cap=CAP["Verse 3"]), sec("The Name", NAMEC, 4, cap=CAP["The Name"]),
          sec("Verse 4", V4C, 4, scale="D major", lo=LOW["Verse 4"], cap=CAP["Verse 4"]), sec("Refrain 3", LASTC, 5, scale="D major", lo=LOW["Refrain 3"], cap=CAP["Refrain 3"]),
          sec("Coda", ["D", "G", "D", "D"], scale="D major")],
 "key": {"start": "D minor",
         "turns": [{"at": {"section": "The Name", "line": 4, "word": "Mary"}, "to": "D major", "how": "everything from this line on in D major (the scale's F, C, B-flat raised); no F-sharp sung before it",
                    "why": "the name is the sunrise"}]},
 "tempo": [{"from": "start", "dotted_quarter": 52, "quarter": 78},
           {"from": {"section": "Refrain 3"}, "quarter": 72, "mark": "broadening"},
           {"from": {"section": "Coda"}, "quarter": 66, "mark": "slower"}],
 "dynamics": [dict(section=s, mark=mark(v), velocity=v) for s, v in DYN.items()] + [
           {"section": "The Name", "lines": [1, 2], "change": "crescendo, a little each bar"},
           {"at": {"section": "The Name", "line": 4, "word": "Mary"}, "change": "soft and full: everyone back, a little louder than the bars before"},
           {"at": {"section": "Refrain 3", "line": 5}, "change": "the band drops back under the last line"}],
 "summit": {"section": "Refrain 3", "line": 3, "word": "earth", "pitch": {"midi": 81, "name": "A5"}, "once": True,
            "why": "his hands in the earth again: the gardener; the song's one top note"},
 "silences": [
     {"who": "band", "at": {"section": "The Name", "line": 3, "bar_of_line": 2}, "bars": 1, "chord": "N.C. (A implied)", "voice": "sings 'said my name' alone"},
     {"who": "voice", "between": {"section": "The Name", "line": 4, "after_word": "Mary", "before_word": "and"}, "bars": 1, "band": "holds the D major chord through it"},
     {"who": "voice and piano and cello", "between": {"section": "Refrain 3", "line": 5, "after_word": "gardener", "before_word": "and"}, "at": {"section": "Refrain 3", "line": 5, "bar_of_line": 3}, "bars": 1, "band": "the strings alone hold A", "then": "'and he WAS'"}],
 "title_cell": {"line": {"section": "Refrain 1", "line": 1}, "words": "I took him for the gardener",
                "contour": contour(TITLE_CELL, W_CELL, DMIN_L, "climb"),
                "shape": "a climb by step and a third to the octave: F A G A C | D, the peak on GAR- held through -den-er (over Dm | Bb)",
                "notes": notes(TITLE_CELL),
                "returns": [{"section": "Refrain 2", "line": 1, "how": "the same notes"},
                            {"section": "Refrain 3", "line": 1, "how": "in D major (F-sharp, C-sharp)", "notes": notes([(o, d, to_major(p)) for o, d, p in TITLE_CELL])},
                            {"section": "Refrain 3", "line": 5, "how": "in D major, then a bar of silence, then 'and he WAS' on D5 over D, closed", "notes": notes(LAST5)},
                            {"section": "Coda", "how": "the piano alone states it in D major (refrain 3's line 1 notes)"}],
                "seeds": [{"sections": ["Verse 1", "Verse 2", "Verse 3"], "line": 1, "how": "opens on the cell's first four notes (F A G A) and turns down to F4 where the title climbs to D5",
                           "contour": {"keep_first": 4, "then": "fall", "end_degree_from_first": 0,
                                       "Verse 1": contour(SEED_V1, W_SEED_V1, DMIN_L, "arch"), "Verse 2": contour(SEED8, W_SEED_V2, DMIN_L, "arch"), "Verse 3": contour(SEED8, W_SEED_V3, DMIN_L, "arch")},
                           "notes": {"Verse 1": notes(SEED_V1), "Verse 2": notes(SEED8), "Verse 3": notes(SEED8)}}]},
 "line_shapes": [
     {"section": "Refrain 1", "line": 1, "contour": contour(TITLE_CELL, W_CELL, DMIN_L, "climb"), "note": "the title cell"},
     {"section": "The Name", "line": 4, "contour": contour(MARY, W_MARY, DMAJ_L, "fall"), "note": "MA-ry held high, then 'and I said, rab-BO-ni' rising to E5"},
     {"section": "Verse 4", "line": 1, "contour": contour(GOD, W_GOD, DMAJ_L, "arch")},
     {"section": "Verse 4", "line": 2, "contour": contour(V4L2, W_V4L2, DMAJ_L, "climb")},
     {"section": "Verse 4", "line": 3, "contour": contour(V4L3, W_V4L3, DMAJ_L, "arch")},
     {"section": "Verse 4", "line": 4, "contour": contour(V4L4, W_V4L4, DMAJ_L, "fall")},
     {"section": "Refrain 3", "line": 3, "contour": contour(EARTH, W_EARTH, DMAJ_L, "climb"), "note": "climbs by step to the summit on 'earth'"},
     {"section": "Refrain 3", "line": 5, "contour": contour(LAST5, W_LAST5, DMAJ_L, "climb"), "note": "the cell, a bar's silence, then 'and he WAS' home on D5"}],
 "stress": [{"word": "Rabboni", "pattern": [0, 1, 0], "why": "rab-BO-ni: the lexicon gives the first syllable"}],
 "aimed": [
     {"section": "Refrain 1", "line": 2, "word": "dawn", "lands": {"midi": 69, "name": "A4"}, "over": "F", "where": "the line's second downbeat", "meaning": "the fifth: light coming", "also": "Refrain 2"},
     {"section": "Refrain 1", "line": 4, "word": "gone", "lands": {"midi": 69, "name": "A4"}, "over": "A", "meaning": "a half cadence: she does not know where he is", "also": "Refrain 2"},
     {"section": "The Name", "line": 3, "word": "name", "lands": {"midi": 69, "name": "A4"}, "over": "N.C.", "meaning": "the band silent"},
     {"section": "The Name", "line": 4, "word": "Mary", "lands": {"midi": 78, "name": "F#5"}, "over": "D", "meaning": "the song's first F-sharp, as D major arrives"},
     {"section": "The Name", "line": 4, "word": "Rabboni", "lands": {"midi": 76, "name": "E5"}, "over": "A"},
     {"section": "Verse 4", "line": 4, "word": "name", "lands": {"midi": 73, "name": "C#5"}, "over": "A"},
     {"section": "Refrain 3", "line": 4, "word": "own", "lands": {"midi": 73, "name": "C#5"}, "over": "A"},
     {"section": "Refrain 3", "line": 5, "word": "was", "lands": {"midi": 74, "name": "D5"}, "over": "D", "meaning": "closed: home"}],
 "designed_lines": {
     "note": "Form (a), the maintainer 29 Nov 11:50: the engine does not read these notes (nor title_cell.notes); they stay as the record of what song 32 sang. The engine reaches the cell's shape, the aims, the summit and the turn by its own search.",
     "lines": [{"section": "Refrain 1", "line": 1, "notes": notes(TITLE_CELL)},
               {"section": "The Name", "line": 4, "words": "Mary. And I said, Rabboni.", "notes": notes(MARY), "shape": "MA-ry on F#5 held; a bar's silence; 'and I said, rab-BO-ni' to E5 over A"},
               {"section": "Verse 4", "line": 1, "notes": notes(GOD), "shape": "God WALKED the first GAR-den in the EVE-ning: GAR on A4, EVE on D5"},
               {"section": "Verse 4", "line": 2, "notes": notes(V4L2), "shape": "MADE on E5"},
               {"section": "Verse 4", "line": 3, "notes": notes(V4L3), "shape": "and CALLED on E5, syncopated"},
               {"section": "Verse 4", "line": 4, "notes": notes(V4L4), "shape": "and he AN-swered on F#5, NAME on C#5 over A"},
               {"section": "Refrain 3", "line": 2, "how": "refrain 1's line 2 in D major"},
               {"section": "Refrain 3", "line": 3, "notes": notes(EARTH), "shape": "climbs to EARTH on A5"},
               {"section": "Refrain 3", "line": 5, "notes": notes(LAST5)}]},
 "line_plans": {"Verse 1-3": "line 1 the seed; lines 2-4 searched, low (the dark): centre 2.5 to 5 semitones over the section's low",
                "Refrain 1": "line 1 the cell; lines 2-4 searched; line 2 open", "The Name": "lines 1-3 searched, centre 68 to 70; line 4 designed",
                "Refrain 3": "lines 1, 2, 3, 5 designed; line 4 searched, to C#5 over A"},
 "players": [
     {"name": "piano", "jobs": [
         {"job": "figure", "sections": ["Intro", "Refrain 1", "Verse 2", "Refrain 2", "Interlude", "Verse 3", "The Name", "Verse 4", "Refrain 3"],
          "options": {"hand": "left", "steps": ["root", "fifth", "tenth", "octave", "tenth", "fifth"], "step_len": 1, "register": [36, 47]},
          "note": "the walking figure in the left hand, rocking in eighths"},
         {"job": "bare", "sections": ["Verse 1"], "options": {"hand": "left", "steps": ["root", "fifth"], "step_len": 3, "register": [36, 47]},
          "note": "bare: the root and fifth in dotted quarters, the dark"},
         {"job": "chord_on_beats", "sections": ["Intro"], "bars": [1, 3], "options": {"hand": "right", "beats": [0], "hold": True, "low": 62, "n": 3}, "note": "a right-hand chord in bars 1 and 3"},
         {"job": "chord_on_beats", "sections": ["Refrain 1", "Refrain 2", "The Name"], "options": {"hand": "right", "beats": [0], "hold": True, "low": 62, "n": 3},
          "note": "a chord on each bar's first beat, held"},
         {"job": "held_chord", "at": {"section": "The Name", "line": 4, "word": "Mary"}, "until": "section end", "options": {"left": ["root", "fifth", "tenth"], "right_low": 62, "n": 3},
          "note": "one D major chord a bar, held, no figure"},
         {"job": "chord_on_beats", "sections": ["Verse 4", "Refrain 3"], "options": {"hand": "right", "beats": [0, 3], "hold": False, "low": 66, "n": 3, "last_line_n": 2},
          "note": "full: a chord on both beats, higher"},
         {"job": "silent", "at": {"section": "Refrain 3", "line": 5, "bar_of_line": 3}, "bars": 1},
         {"job": "bare", "sections": ["Coda"], "bars": [1, 2], "options": {"hand": "left", "steps": ["root", "fifth"], "together": True, "step_len": 6, "register": [36, 47]}},
         {"job": "state_cell", "sections": ["Coda"], "options": {"hand": "right", "source": {"section": "Refrain 3", "line": 1}, "displace": 0},
          "note": "the title cell in D major (refrain 3's line 1, the voice's own notes)"},
         {"job": "held_chord", "sections": ["Coda"], "bars": [3], "options": {"left": ["root", "fifth"], "right_low": 62, "n": 3}},
         {"job": "held_chord", "sections": ["Coda"], "bars": [4], "options": {"left": ["root", "fifth"], "right": [62, 64, 66, 69], "ring": True},
          "note": "the open D chord with an added E, A4 on top, let ring"}]},
     {"name": "cello", "jobs": [
         {"job": "root_held", "sections": ["Verse 2", "Refrain 2", "Verse 3", "The Name", "Verse 4", "Refrain 3"], "options": {"register": [36, 52], "prefer_upper": True},
          "note": "the root a bar, held (from verse 4 a held bass line)"},
         {"job": "answer", "sections": ["Verse 2", "Verse 3"], "options": {"n": 3, "displace": -12, "start": "last_onset+1", "step_len": 1, "end": "line_start+2bars"},
          "note": "each line's last three notes an octave below, in eighths, after the singer lands, ending by the next line's downbeat"},
         {"job": "sing", "sections": ["Interlude"], "options": {"source": {"section": "Refrain 1", "lines": [1, 2]}, "displace": -12,
                                                                 "changes": [{"word": "dawn", "to": "leading_tone", "hold_to": "section_end"}]},
          "note": "the refrain's first two lines an octave below the voice, one note changed: DAWN's A3 rises to C#4 over A, the leading tone"},
         {"job": "silent", "at": {"section": "Refrain 3", "line": 5, "bar_of_line": 3}, "bars": 1}]},
     {"name": "strings", "jobs": [
         {"job": "pad", "sections": ["Refrain 1", "Refrain 2", "Verse 4", "Refrain 3"], "options": {"low": 57, "n": 3, "add_top_in": {"Refrain 3": 74}, "last_line_softer": 18},
          "note": "a soft pad; a high note added in refrain 3"},
         {"job": "swell", "sections": ["Interlude"], "bars": [3, 4], "options": {"low": 57, "n": 3, "step": 8}, "note": "swell into verse 3"},
         {"job": "build", "sections": ["The Name"], "lines": [1, 2], "options": {"low": 57, "n": 3, "step": 2}, "note": "build through the first two lines"},
         {"job": "pad", "at": {"section": "The Name", "line": 4, "word": "Mary"}, "until": "section end", "options": {"low": 57, "n": 3, "add_top": 69}, "note": "the pad with a high A added"},
         {"job": "hold", "at": {"section": "Refrain 3", "line": 5, "bar_of_line": 3}, "bars": 1, "options": {"chord": True, "low": 57, "n": 3}, "note": "the strings alone, holding the A chord"}]}],
 "aim": {"song": "bittersweet to joyful", "by_section": {"Verse 1": "sad", "Verse 2": "sad", "Verse 3": "sad", "The Name": "tender, then joyful from 'Mary'", "Verse 4": "joyful", "Refrain 3": "joyful"},
         "words": "minor while she weeps; the name is the sunrise"},
 "checks_song_32_passed": ["A5 once, on 'earth'", "no F-sharp before 'Mary'", "the band silent in the bar of 'said my name'", "the strings alone in refrain 3 line 5's third bar",
                           "the cello's interlude: DAWN raised to C#4 over A", "the coda's pickup clears the voice"]}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "design.json")
json.dump(D, open(out, "w"), indent=1, ensure_ascii=False)
print("ok", out, len(json.dumps(D)))
