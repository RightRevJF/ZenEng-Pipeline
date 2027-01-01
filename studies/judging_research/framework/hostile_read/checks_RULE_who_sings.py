"""Hostile reading of test songs' RULE_who_sings (as amended to 1 Jan 08:24) and its count,
kept_songs/count_who_sings.py, as committed on main at 141e5d7e (door F). Judging research,
1 Jan 2027, 10:17 pass. No PDMX file is read; no song is opened. Every score here is made up
and written below; the script under test is run read-only, as committed, from a copy pulled
out of git (git show origin/main:<path>), never edited.

The question: does the committed code count what the rule says, and does what the rule says
count who sings? Forecasts, committed and pushed before the first run:

 R1  A lyric WORD is read as a marking. One voice, no marks, one syllable "All" (as in "All
     people that on earth") -> left out as "neither" (the rule would have it SOLO). The same
     with a rehearsal mark "Verse 2" -> JOINED "by marks", with one voice throughout.
 R2  Section names are read as who sings. One voice throughout, rehearsal marks "Verse" and
     "Chorus" (a lead sheet for one singer) -> JOINED by marks.
 R3  Instruments pass as voices. Each of "Electric Bass", "Bassoon", "Harmonica", "Baritone
     Horn", "Tenor Trombone", "Contrabass", "Alto Recorder" passes voice_parts() with no lyric;
     a solo voice with any of them playing on some lines only -> JOINED by voices.
 R4  Harmony inside one part is not seen. A four-voice hymn in short score (one part: chords
     on voice 1, or a second voice on the same staff), no marks -> SOLO.
 R5  The joined lines need not be the returning lines. A song whose refrain is sung by one
     voice and whose verse lines are doubled by a second -> JOINED; and in a song whose refrain
     is in a "Choir" part while a "Solo" part (more syllables) sings the verses, R and V are
     both taken from the solo part alone.
 R6  "One telling" is not found. A tune written out twice (two stanzas in full, no refrain)
     -> every line recurs, V is empty, the song drops; with a refrain and a one-off last line,
     R holds the four verse lines and the refrain (n_R = 5) and V only the last line.
 R7  The van Elteren weight is not "each genre alike": with the same shift (every SOLO above
     every JOINED) a genre of 50 + 50 adds about ten times what a genre of 5 + 5 adds to T - E.
 R8  Power (made-up normal G, one-sided .05, van Elteren in one genre): 80% needs a shift of
     about 0.45 SD at 60 a set and about 0.65 SD at 30 a set; at 0.2 SD power is below 0.3.
"""
import os, sys, math, random, subprocess, tempfile, importlib.util, json

REPO = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(REPO, ".git")): REPO = os.path.dirname(REPO)
SRC_COMMIT = "141e5d7e"
src = subprocess.run(["git", "-C", REPO, "show", f"{SRC_COMMIT}:studies/math_checks_test_songs/kept_songs/count_who_sings.py"],
                     capture_output=True, text=True, check=True).stdout
TMP = tempfile.mkdtemp()
open(os.path.join(TMP, "count_who_sings.py"), "w").write(src)
spec = importlib.util.spec_from_file_location("cws", os.path.join(TMP, "count_who_sings.py"))
cws = importlib.util.module_from_spec(spec); spec.loader.exec_module(cws)

STEPS = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}

def note(ev, voice=1, lyric="la", chord=False):
    if ev == "r": return f'<note><rest/><duration>1</duration><voice>{voice}</voice></note>'
    st, oc = ev[0], int(ev[1])
    ly = f'<lyric><text>{lyric}</text></lyric>' if lyric else ''
    ch = '<chord/>' if chord else ''
    return f'<note>{ch}<pitch><step>{st}</step><octave>{oc}</octave></pitch><duration>1</duration><voice>{voice}</voice>{ly}</note>'

def score(parts):
    """parts: list of (name, bars); a bar is a list of events; an event is 'r', 'C4', or a dict
    {'n': 'C4', 'ly': text or None, 'chord': ['E4','G4'], 'v2': 'A3'} ; marks: ('mark', text)."""
    head = '<?xml version="1.0"?><score-partwise><part-list>' + "".join(
        f'<score-part id="P{i}"><part-name>{n}</part-name></score-part>' for i, (n, _) in enumerate(parts)) + '</part-list>'
    body = ""
    for i, (n, bars) in enumerate(parts):
        body += f'<part id="P{i}">'
        for bi, bar in enumerate(bars):
            body += '<measure>' + ('<attributes><divisions>1</divisions><time><beats>4</beats><beat-type>4</beat-type></time></attributes>' if bi == 0 else '')
            v2 = []
            for ev in bar:
                if isinstance(ev, tuple) and ev[0] == "mark":
                    body += f'<direction><direction-type><rehearsal>{ev[1]}</rehearsal></direction-type></direction>'; continue
                if isinstance(ev, dict):
                    body += note(ev["n"], lyric=ev.get("ly", "la"))
                    for c in ev.get("chord", []): body += note(c, lyric=None, chord=True)
                    if "v2" in ev: v2.append(ev["v2"])
                else:
                    body += note(ev, lyric=("la" if ev != "r" else None))
            if v2:
                body += f'<backup><duration>{len(v2)}</duration></backup>' + "".join(note(x, voice=2, lyric=None) for x in v2)
            body += '</measure>'
        body += '</part>'
    return head + body + '</score-partwise>'

def run(name, parts):
    f = os.path.join(TMP, name + ".xml"); open(f, "w").write(score(parts))
    g = cws.song_G(f)
    short = None if g is None else {k: (round(v, 3) if isinstance(v, float) else v) for k, v in g.items() if k in ("kind", "why", "G", "n_R", "n_V", "n_lines")}
    print(f"  {name:38s} -> {short}")
    return g

A = ["C4", "D4", "E4", "r"]; B = ["G4", "E4", "C4", "r"]; C = ["E4", "G4", "A4", "r"]; X = ["A4", "G4", "F4", "r"]
SONG = [A, B, A, C, A, X, A, B]          # A returns four times, B twice; C and X once
REST = ["r"] * 4

print("R1  a lyric word read as a marking")
sung_all = [[{"n": "C4", "ly": "All"}, "D4", "E4", "r"]] + SONG[1:]
r1a = run("one_voice_lyric_All", [("Voice", sung_all)])
r1b = run("one_voice_lyric_All_plus_Verse2", [("Voice", [[("mark", "Verse 2")] + sung_all[0]] + sung_all[1:])])
r1c = run("one_voice_plain (control)", [("Voice", SONG)])
R1 = (r1a["kind"] is None) and (r1b["kind"] == "JOINED" and r1b["why"] == "marks") and r1c["kind"] == "SOLO"

print("R2  section names read as who sings")
lead_sheet = [[("mark", "Verse")] + SONG[0]] + SONG[1:2] + [[("mark", "Chorus")] + SONG[2]] + SONG[3:]
r2 = run("one_voice_Verse_Chorus_marks", [("Voice", lead_sheet)])
R2 = r2["kind"] == "JOINED" and r2["why"] == "marks"

print("R3  instruments pass as voices (no lyric; notes only)")
R3 = True
for inst in ["Electric Bass", "Bassoon", "Harmonica", "Baritone Horn", "Tenor Trombone", "Contrabass", "Alto Recorder", "Piano (control)", "Violin (control)"]:
    part = {"name": inst, "notes": [(0, 1, 40, False)], "n_lyrics": 0}
    passes = bool(cws.voice_parts([part]))
    print(f"  {inst:20s} passes voice_parts: {passes}")
    if "control" in inst: R3 &= not passes
    else: R3 &= passes
inst_bars = [["C3", "C3", "C3", "r"] if i in (0, 2, 4, 6) else REST for i in range(8)]
r3 = run("solo_voice_plus_Electric_Bass", [("Voice", SONG), ("Electric Bass", [[{"n": e, "ly": None} if e != "r" else "r" for e in b] for b in inst_bars])])
R3 &= r3["kind"] == "JOINED" and r3["why"] == "voices"

print("R4  harmony inside one part")
hymn_chords = [[({"n": e, "chord": ["G3", "E3"]} if e != "r" else "r") for e in b] for b in SONG]
r4a = run("SATB_short_score_chords", [("Voice", hymn_chords)])
hymn_v2 = [[({"n": e, "v2": "C3"} if e != "r" else "r") for e in b] for b in SONG]
r4b = run("SATB_short_score_voice2", [("Soprano Alto", hymn_v2)])
R4 = r4a["kind"] == "SOLO" and r4b["kind"] == "SOLO"

print("R5  the joined lines need not be the returning lines")
dbl = [["E3", "F3", "G3", "r"] if i in (3, 5) else REST for i in range(8)]   # a second voice doubles only the one-off lines C and X
r5a = run("second_voice_on_verse_lines_only", [("Soprano", SONG), ("Alto", dbl)])
solo_v = [C, REST, X, REST, ["D4", "F4", "A4", "r"], REST, ["B3", "D4", "G4", "r"], REST,
          ["C4", "E4", "G4", "r"], ["F4", "E4", "D4", "r"], ["E4", "D4", "C4", "r"], ["G4", "A4", "B4", "r"]]
choir_r = [REST, A, REST, A, REST, A, REST, A] + [REST] * 4
r5b = run("Solo_verses_Choir_refrain", [("Solo", solo_v), ("Choir", choir_r)])
lead5 = max(cws.voice_parts(cws.read_score(os.path.join(TMP, "Solo_verses_Choir_refrain.xml"))[0]), key=lambda p: (p["n_lyrics"], len(p["notes"])))
lines5 = cws.cut_lines(lead5["notes"], (4, 4))
has_A = any(cws.shape(l) == tuple((60 + STEPS[x[0]] + 12 * (int(x[1]) - 4), 1.0) for x in A[:3]) for l in lines5)
print(f"  lead taken: {lead5['name']!r}; its lines: {len(lines5)}; the choir's refrain among them: {has_A}")
R5 = r5a["kind"] == "JOINED" and lead5["name"] == "Solo" and not has_A

print("R6  one telling is not found")
D_ = ["F4", "A4", "G4", "r"]; Y = ["D4", "C4", "B3", "r"]
stanza = [A, B, C, D_]
r6a = run("tune_written_out_twice", [("Voice", stanza + stanza)])
r6b = run("tune_twice_with_refrain_and_coda", [("Voice", stanza + [X, X] + stanza + [X, X, Y])])
print(f"  (in the second, R holds the verse lines as well as the refrain: n_R = {r6b.get('n_R')}, n_V = {r6b.get('n_V')})")
R6 = r6a.get("G") is None and r6b.get("n_R") == 5 and r6b.get("n_V") == 1

print("R7  van Elteren weight by genre size")
def contrib(m, n):
    s = {"g": {"SOLO": [1.0 + i for i in range(m)], "JOINED": [-1.0 - i for i in range(n)]}}
    N = m + n; w = 1 / (N + 1)
    W = sum(range(n + 1, N + 1))
    return w * (W - m * (N + 1) / 2)
big, small = contrib(50, 50), contrib(5, 5)
print(f"  T - E from a genre of 50+50: {big:.2f}; of 5+5: {small:.2f}; ratio {big/small:.1f}")
R7 = 8 <= big / small <= 12

print("R8  power of the rule's test, made-up normal G, one genre, one-sided .05")
random.seed(20270101)
def power(n, d, reps=2000):
    hit = 0
    for _ in range(reps):
        s = {"g": {"SOLO": [random.gauss(d, 1) for _ in range(n)], "JOINED": [random.gauss(0, 1) for _ in range(n)]}}
        hit += cws.van_elteren(s, "SOLO")["p_one_sided"] < 0.05
    return hit / reps
table = {}
for n in (30, 60):
    for d in (0.2, 0.45, 0.65):
        table[(n, d)] = power(n, d); print(f"  n = {n} a set, shift {d} SD: power {table[(n, d)]:.2f}")
R8 = abs(table[(60, 0.45)] - 0.8) < 0.1 and abs(table[(30, 0.65)] - 0.8) < 0.1 and table[(60, 0.2)] < 0.3

print()
for k, v in [("R1", R1), ("R2", R2), ("R3", R3), ("R4", R4), ("R5", R5), ("R6", R6), ("R7", R7), ("R8", R8)]:
    print(f"{k}: {'as forecast' if v else 'FORECAST FAILED'}")
