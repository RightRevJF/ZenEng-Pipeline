"""make_design.py: writes songs/p77/design.json, song 67 "A Door in the Coral", from the writer's seven design answers of 10 Dec 2026
(intake.py LOG, 08:47 to 13:31 ET). Each entry says which answer or rule gave it (the maintainer's 18:46 ruling: the ledger names which rule gave each choice)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
N = lambda m: dict(midi=m, name=["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"][m % 12] + str(m // 12 - 1))
R = lambda lo, cap: dict(low=N(lo), cap=N(cap))

VERSE = [["A", "F#m"], ["D", "A"], ["A", "F#m"], ["D", "E"], ["A", "F#m"], ["D", "A"], ["Bm", "D"], ["E", "E"]]
CHORUS = [["F#m", "A"], ["D", "A"], ["D", "D"], ["Bm", "E"], ["F#m", "A"]]
FINAL = [["F#m", "A"], ["D", "A"], ["D", "D"], ["Bm", "E"], ["D", "F#m"], ["F#m", "A"]]
BRIDGE = [["Bm", "Bm"], ["F#m", "E"], ["D", "D"], ["Bm", "E"]]
TAG = [["F#m", "D"], ["E", "A"]]
VR, CR, BR, TR = R(45, 52), R(52, 61), R(50, 61), R(45, 57)     # design 2 (verses A2 to E3, the chorus lifts a fifth to 'door'); design 4 (the bridge under its summit: D4 belongs to 'opened' alone; the route extends the summit line to 62; build 3, 10 Dec); design 4 (the tag low)

form = [dict(section="Intro", kind="instrumental", scale="A major", chords_by_bar=["A", "F#m", "D", "A"]),
        dict(section="Verse 1", kind="verse", scale="A major", lines=8, chords_by_line=VERSE, range=VR),
        dict(section="Chorus 1", kind="refrain", scale="A major", lines=5, chords_by_line=CHORUS, range=CR),
        dict(section="Verse 2", kind="verse", scale="A major", lines=8, chords_by_line=VERSE, range=VR),
        dict(section="Chorus 2", kind="refrain", scale="A major", lines=5, chords_by_line=CHORUS, range=CR),
        dict(section="Bridge", kind="bridge", scale="A major", lines=4, chords_by_line=BRIDGE, range=BR),
        dict(section="Verse 3", kind="verse", scale="A major", lines=8, chords_by_line=VERSE, range=VR),
        dict(section="Chorus 3", kind="refrain", scale="A major", lines=6, chords_by_line=FINAL, range=CR),
        dict(section="Tag", kind="verse", scale="A major", lines=2, chords_by_line=TAG, range=TR),
        dict(section="Outro", kind="instrumental", scale="A major", chords_by_bar=["F#m", "D", "A", "A"])]

door = lambda sec, line: dict(section=sec, line=line, word="door", lands=N(61), over="F#m or A (C# is a tone of both)", where="the line's top",
                              why="design 1: the hook's top on 'door'; design 5: C#4, the third of A major")
aimed = [door("Chorus 1", 1), door("Chorus 1", 5), door("Chorus 3", 5), door("Chorus 3", 6),
         dict(section="Tag", line=2, word="coral", lands=N(45), over="A", where="the song's last stressed syllable",
              why="design 4: the tag ends low and quiet, home on 'coral' over the tonic (A2)")]

ALL = ["Intro", "Verse 1", "Chorus 1", "Verse 2", "Chorus 2", "Bridge", "Verse 3", "Chorus 3", "Tag", "Outro"]
VERSES = ["Verse 1", "Verse 2", "Verse 3"]; CHORUSES = ["Chorus 1", "Chorus 2", "Chorus 3"]
players = [   # design 6 (A): NINES_PARTS.md rules 1 to 7 as events
    dict(name="guitar", jobs=[
        dict(job="figure", sections=["Intro", "Verse 1", "Verse 2", "Verse 3", "Tag", "Outro"], options=dict(steps=["root", "fifth", "octave", "tenth"], step_len=2, register=[40, 52]),
             note="reverb guitar, picked quarters: the bed (rule 1); quarters so the chorus strum lifts by density (rule 3; build 1 had the verse at 8 a bar, over the strum's 6)"),
        dict(job="chord_on_beats", sections=["Chorus 1", "Chorus 2"], options=dict(beats=[0, 2, 3, 4, 6, 7], low=52, n=4),
             note="strummed in the choruses: more attacks a bar than the verse's figure (rule 3, the lift by density)"),
        dict(job="chord_on_beats", sections=["Chorus 3"], options=dict(beats=[0, 1, 2, 3, 4, 5, 6, 7], low=52, n=4),
             note="the final chorus the fullest: strum in every eighth (rule 3)"),
        dict(job="silent", sections=["Bridge"], note="the turn: the bed stripped (rule 5)")]),
    dict(name="pad", jobs=[
        dict(job="pad", sections=ALL, options=dict(low=57, n=3, last_line_softer=8), note="the faint synth pad from the first bar (rule 2: the bed and one colour)")]),
    dict(name="bass", jobs=[
        dict(job="root_held", sections=["Chorus 1", "Verse 2", "Chorus 2", "Verse 3", "Chorus 3"], options=dict(register=[33, 45]),
             note="enters at Chorus 1 (rule 2, the entry ladder)"),
        dict(job="silent", sections=["Bridge"], note="the turn: the bed stripped (rule 5)"),
        dict(job="root_held", sections=["Tag", "Outro"], options=dict(register=[28, 40]), note="the end thins and drops low (rule 6)")]),
    dict(name="piano", jobs=[
        dict(job="chord_on_beats", sections=["Verse 2", "Verse 3"], options=dict(beats=[0, 4], low=57, n=3), note="enters at Verse 2: soft chords on beats 1 and 3 under the held line ends (the writer, 10 Dec, after build 6: the held ends leave no gaps for answers; rule 7's answers give way, logged)"),
        dict(job="chord_on_beats", sections=["Chorus 2", "Chorus 3"], options=dict(beats=[0, 4], low=60, n=3), note="sparse in the choruses"),
        dict(job="chord_on_beats", sections=["Bridge"], options=dict(beats=[0], hold=True, low=57, n=3), note="pad and piano alone under 'because it opened me' (rule 5)")]),
    dict(name="strings", jobs=[
        dict(job="pad", sections=["Chorus 2", "Chorus 3", "Tag", "Outro"], options=dict(low=62, n=2),
             note="the last new part, at Chorus 2 (about 0.47 of the song; rule 2); in the choruses and out of the verses (rule 4); the last thing heard (rule 6)")]),
]

design = dict(
    design_version=1, status="approved by the writer, 10 Dec 2026 (seven answers, intake.py LOG)", song="A Door in the Coral", number=67, lyric="songs/p77/lyric67.json",
    what_it_means="A man remembers a motel room in Atlanta at nineteen, the coral shells printed on the bedspread, a first love. It opened something in him that never closed. The turn is the bridge: not broken, opened.",
    aim=dict(song="bittersweet", by_section={"Bridge": "awe"}),
    metre="4/4", unit="sixteenth (a bar = 48 ticks, 12 to a quarter)",
    voice=dict(singer="a man remembering, close and quiet", type="baritone", range=dict(low=N(43), top=N(64))),
    form=form, key={"start": "A major", "turns": [], "note": "design 5: A major; no turn of key (the turn is in the words and the arrangement)"},
    tempo=[{"from": "start", "quarter": 70}], dynamics=[{"section": s, "mark": m} for s, m in
        [("Intro", "pp"), ("Verse 1", "p"), ("Chorus 1", "mp"), ("Verse 2", "p"), ("Chorus 2", "mf"), ("Bridge", "p"), ("Verse 3", "mp"), ("Chorus 3", "mf"), ("Tag", "p"), ("Outro", "pp")]],
    summit=dict(section="Bridge", line=3, word="opened", pitch=N(62), once=True, why="design 4: the song's peak on 'opened' in 'because it opened me', one scale step above 'door' (D4 over D)"),
    aimed=aimed, players=players, parts_mode="song",
    d2_note="design 7's silences are withdrawn at the writer's 13:32 word ('wasting a lot of time with this pause/silence thing ... otherwise we become formulaic'); the maintainer closed D2 as a line of work (13:32). No silence is designed; where the engine's own line ends leave one, it stands.",
    rules_followed=dict(NINES_PARTS={"1": "guitar figure and strum, bass: the bed; pad, piano, strings: colours", "2": "pad from bar 1; bass at C1; piano at V2; strings at C2 (0.47)",
                                      "3": "each chorus strums more than the verse before it; the final chorus the most", "4": "strings in choruses, out of verses",
                                      "5": "the bridge strips the bed to pad and piano, a change of a kind not heard before", "6": "the tag and outro thin; the bass drops to its low register; the strings last",
                                      "7": "piano answers only in the voice's gaps (timing)"},
                        departures="none from NINES_PARTS; drums are not written by the parts writer (no job on the fixed list) and are added at the record step"),
)
json.dump(design, open(os.path.join(HERE, "design.json"), "w"), indent=1)
print("design.json written:", len(form), "sections,", sum(len(f.get("chords_by_line", [])) * 2 + len(f.get("chords_by_bar", [])) for f in form), "bars")
