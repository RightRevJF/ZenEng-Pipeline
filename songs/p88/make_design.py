"""make_design.py: writes songs/p88/design.json, song 78 "Play It at My Wake", from the writer's six design answers (14 Dec 2026, 18:08 to 18:31 ET, intake.py LOG)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
N = lambda m: dict(midi=m, name=["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"][m % 12] + str(m // 12 - 1))
R = lambda lo, cap: dict(low=N(lo), cap=N(cap))

# design 5: D major, a fiddle's home key. 6/8; two bars a line, one chord a bar.
VERSE = [["D", "D"], ["G", "D"], ["D", "Bm"], ["Em", "A"], ["D", "G"], ["D", "A"], ["G", "D"], ["A", "D"]]
CHORUS = [["G", "D"], ["G", "A"], ["G", "D"], ["A", "D"]]          # 'wake' lands in each hook line's second bar, over D
VR, CR = R(47, 55), R(50, 59)   # design 2: verses B2 to G3 near speech; the chorus about D3 to B3, its cap under the 'wake' pin so it stands alone

form = [dict(section="Intro", kind="instrumental", scale="D major", chords_by_bar=["D", "G", "A", "D"])]
for i in (1, 2, 3):
    form.append(dict(section=f"Verse {i}", kind="verse", scale="D major", lines=8, chords_by_line=VERSE, range=VR))
    form.append(dict(section=f"Chorus {i}", kind="chorus", scale="D major", lines=4, chords_by_line=CHORUS, range=CR))
form.append(dict(section="Outro", kind="instrumental", scale="D major", chords_by_bar=["D", "D"]))

wake = lambda s, line: dict(section=s, line=line, word="wake", lands=N(62), over="D", where="the hook line's last word",
                            why="design 1: the hook climbs to 'wake' and holds, an order he means kept; design 2 and 5: D4, the home note")
aimed = [wake("Chorus 1", 1), wake("Chorus 1", 3), wake("Chorus 3", 1), wake("Chorus 3", 3)]   # Chorus 2 sings Chorus 1's tune; Chorus 3's past tense is new words
aimed += [dict(section="Chorus 3", line=4, word="room", lands=N(50), over="D", where="the song's last word",
               why="design 4 and 5: the last chorus comes home steady, 'room' on the home note an octave down, D3")]
fresh = [dict(section="Verse 3", line=8, why="design 4: the peak's line; verses sing Verse 1's tune, so it is drawn fresh for its pin (749.316, 749.318)")]

ALL = [f["section"] for f in form]
V2_C3 = ALL[ALL.index("Verse 2"):ALL.index("Outro")]
CH = ["Chorus 1", "Chorus 2", "Chorus 3"]
players = [   # design 6 (A), NINES_PARTS.md's entry ladder
    dict(name="acoustic guitar", jobs=[
        dict(job="chord_on_beats", sections=ALL[:-1], options=dict(beats=[0, 1, 2, 3, 4, 5], low=48, n=4),
             note="design 3 and 6: strummed, a dance in six, every eighth (build 2; build 1 struck four of six), from the first bar")]),
    dict(name="fiddle", jobs=[
        dict(job="answer", sections=CH, options=dict(n=2, displace=12, after_lead=True),
             note="design 6: the fiddle answers his lines in every chorus from Chorus 1, after his note has ended (749.314)"),
        dict(job="figure", sections=["Outro"], options=dict(steps=["root", "tenth", "fifth", "octave", "fifth", "tenth"], step_len=1, register=[62, 74]),
             note="design 6: one last dance phrase, the fiddle alone")]),
    dict(name="bass", jobs=[
        dict(job="root_held", sections=V2_C3, options=dict(register=[33, 45]), note="design 6: the bass from Verse 2")]),
    dict(name="drums", jobs=[
        dict(job="drums", sections=V2_C3, options=dict(genre="folk", kit={s: ["kick"] for s in V2_C3},
                                                       level={"Verse 2": 0.5, "Chorus 2": 0.65, "Verse 3": 0.55, "Chorus 3": 0.75}, kick_on=[0, 3]),
             note="design 6: a stomping foot on both big beats from Verse 2 (749.315)")]),
    dict(name="neighbours singing", jobs=[
        dict(job="sing", sections=["Chorus 3"], options=dict(source=dict(section="Chorus 3", lines=[1, 2, 3, 4]), displace=0),
             note="design 6: the neighbours sing the last chorus together, on his notes")]),
]

design = dict(
    design_version=1, status="approved by the writer, 14 Dec 2026 (six answers, intake.py LOG)", song="Play It at My Wake", number=78, lyric="songs/p88/lyric78.json",
    what_it_means="An old fiddle-maker's father raised a barn sixty years ago; the county is tearing it down. He saves one beam and makes his last fiddle from it, with less time left than the varnish needs to cure. His order: play it at my wake, not a hymn, a dancing tune. The last chorus is sung after he's gone, by the neighbours.",
    aim=dict(song="a dance with grief under it", by_section={"Verse 3": "his last order, the peak", "Chorus 3": "the neighbours, steady, home"}),
    metre="6/8", unit="sixteenth (a bar = 36 ticks, 6 to an eighth)",
    voice=dict(singer="a weathered baritone, an old craftsman telling it plainly", type="baritone", range=dict(low=N(47), top=N(64))),
    form=form, key={"start": "D major", "turns": [], "note": "design 5: D major"},
    tempo=[{"from": "start", "quarter": 108}], dynamics=[{"section": s, "mark": m} for s, m in
        [("Intro", "mf"), ("Verse 1", "mp"), ("Chorus 1", "mf"), ("Verse 2", "mf"), ("Chorus 2", "f"), ("Verse 3", "mf"), ("Chorus 3", "f"), ("Outro", "mf")]],
    summit=dict(section="Verse 3", line=8, word="dance", pitch=N(64), once=True, why="design 4: the one peak on 'dance' in 'let the barn dance on the floor', E4, a step above 'wake'"),
    line_ends="hold",      # design 3: the verse line ends held so his telling is never rushed (749.319)
    aimed=aimed, fresh=fresh, players=players, parts_mode="song",
    rules_followed=dict(NINES_PARTS={"1": "the strummed guitar the bed; bass and foot the floor; the fiddle and the neighbours the colours",
                                      "2": "guitar from bar 1; fiddle at C1; bass and foot at V2; the neighbours at C3",
                                      "3": "each chorus fuller than its verse (the fiddle's answers)", "4": "the fiddle answers in the choruses",
                                      "5": "the last chorus turns to the past and to other voices", "6": "the fiddle alone at the end"},
                        departures="the peak is in the last verse, not a chorus; the last chorus is sung by the neighbours"),
)
json.dump(design, open(os.path.join(HERE, "design.json"), "w"), indent=1)
print("design.json written:", len(form), "sections,", sum(len(f.get("chords_by_line", [])) * 2 + len(f.get("chords_by_bar", [])) for f in form), "bars")
