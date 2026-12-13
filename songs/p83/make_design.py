"""make_design.py: writes songs/p83/design.json, song 73 "The Snow Remembers": designs 1 to 3 the writer's answers (13 Dec 2026, 13:52 to 14:04 ET);
designs 4 to 6 the recommendations, taken by his word of 14:04 ('for this song only, just take your recommended selections'). intake.py LOG."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
N = lambda m: dict(midi=m, name=["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"][m % 12] + str(m // 12 - 1))
R = lambda lo, cap: dict(low=N(lo), cap=N(cap))

# design 5: A minor. 6/8; two bars a line, one chord a bar.
VERSE = [["Am", "C"], ["G", "Am"], ["Am", "C"], ["G", "Em"], ["F", "C"], ["G", "Am"], ["F", "C"], ["Em", "Am"]]   # line 8: 'snow' G4 over Em
V5 = VERSE + [["Dm", "Am"]]                      # the closing line 'the snow remembers', home on A
VR = R(57, 64)    # design 2: verses A3 to E4, close to speech; 'snow' G4 a third above the cap (749.286b); room above for the peak

secs = ["Verse 1", "Verse 2", "Verse 3", "Verse 4", "Verse 5"]
form = ([dict(section="Intro", kind="instrumental", scale="A minor", chords_by_bar=["Am", "Am"])]
        + [dict(section=s, kind="verse", scale="A minor", lines=8, chords_by_line=VERSE, range=VR) for s in secs[:4]]
        + [dict(section="Verse 5", kind="verse", scale="A minor", lines=9, chords_by_line=V5, range=VR),
           dict(section="Outro", kind="instrumental", scale="A minor", chords_by_bar=["Am", "Am"])])

snow = lambda s: dict(section=s, line=8, word="snow", lands=N(67), over="", where="the line's top",
                      why="design 1: the returning line peaks on 'snow', 'remembers' falling away; design 2: G4, a third above the verse")
aimed = [snow(s) for s in secs]
aimed += [dict(section="Verse 1", line=8, word="remembers", lands=N(60), over="Am", where="the line's last word (its stress, the rest held)",
               why="design 1: 'remembers' falls away from 'snow' to rest, C4 over A minor, a fifth down (build 2; build 1 ended each verse on D4, unresolved). Verses 2-5 copy Verse 1's tune")]
aimed += [dict(section="Verse 5", line=9, word="remembers", lands=N(57), over="Am", where="the song's last word (its stress, the rest held)",
               why="design 4: the last line low and quiet, home on A3")]
fresh = [dict(section="Verse 5", line=5, why="design 4: the peak's line; later verses copy Verse 1's tune line for line, so this line is drawn fresh for its pin to apply (749.316)"),
         dict(section="Verse 5", line=9, why="design 4: the closing line is new words; drawn fresh so its pin applies")]

players = [   # design 6 (the recommendation), NINES_PARTS.md's entry ladder; the lyric's note asks the music to vary verse to verse
    dict(name="acoustic guitar", jobs=[
        dict(job="figure", sections=[f["section"] for f in form], options=dict(steps=["root", "fifth", "octave", "tenth", "octave", "fifth"], step_len=1, register=[40, 52]),
             note="design 3 and 6: fingerpicked eighths, a slow walk in six, from the first bar to the last; alone in Verse 1 and at the end")]),
    dict(name="cello", jobs=[
        dict(job="root_held", sections=["Verse 2", "Verse 3", "Verse 4"], options=dict(register=[36, 48]), note="design 6: long low notes from Verse 2"),
        dict(job="swell", sections=["Verse 5"], options=dict(low=45, n=1, step=4), note="design 6: the cello swells through Verse 5 under the peak")]),
    dict(name="piano", jobs=[
        dict(job="chord_on_beats", sections=["Verse 3", "Verse 4", "Verse 5"], options=dict(beats=[0, 3], low=55, n=3), note="design 6: soft piano on the big beats from Verse 3")]),
    dict(name="fiddle", jobs=[
        dict(job="answer", sections=["Verse 4"], options=dict(n=2, displace=12, after_lead=True), note="design 6: the fiddle answers her lines in Verse 4, after her note has ended (749.314)")]),
]

design = dict(
    design_version=1, status="designs 1-3 the writer's answers; 4-6 the recommendations by his word, 13 Dec 2026 (intake.py LOG)", song="The Snow Remembers", number=73, lyric="songs/p83/lyric73.json",
    what_it_means="A ballad for Renee Good and Alex Pretti, killed in Minneapolis in January 2026, told through the city in winter. Five verses, each ending on the snow as witness; the last carries their names downstream with the thaw.",
    aim=dict(song="grieving, steady, a vigil", by_section={"Verse 5": "the one rise, then home"}),
    metre="6/8", unit="sixteenth (a bar = 36 ticks, 6 to an eighth)",
    voice=dict(singer="a woman's voice, clear and grieving", type="alto", range=dict(low=N(55), top=N(72))),
    form=form, key={"start": "A minor", "turns": [], "note": "design 5: A minor"},
    tempo=[{"from": "start", "quarter": 75}], dynamics=[{"section": s, "mark": m} for s, m in
        [("Intro", "p"), ("Verse 1", "p"), ("Verse 2", "mp"), ("Verse 3", "mp"), ("Verse 4", "mf"), ("Verse 5", "mf"), ("Outro", "pp")]],
    summit=dict(section="Verse 5", line=5, word="names", pitch=N(69), once=True, why="design 4: the one peak on 'names' in 'the thaw will carry their names downstream', A4, one step above 'snow'"),
    aimed=aimed, fresh=fresh, players=players, parts_mode="song",
    rules_followed=dict(NINES_PARTS={"1": "the fingerpicked guitar the bed; cello and piano the floor and colour; the fiddle the answer",
                                      "2": "guitar from bar 1; cello at V2; piano at V3; fiddle at V4",
                                      "3": "each verse fuller than the one before, to Verse 4", "4": "the fiddle in Verse 4 alone",
                                      "5": "Verse 5 drops the fiddle, the cello turning to a swell", "6": "the guitar alone at the end"},
                        departures="no chorus: the build is carried by texture and dynamics verse to verse, as the lyric's note asks"),
)
json.dump(design, open(os.path.join(HERE, "design.json"), "w"), indent=1)
print("design.json written:", len(form), "sections,", sum(len(f.get("chords_by_line", [])) * 2 + len(f.get("chords_by_bar", [])) for f in form), "bars")
