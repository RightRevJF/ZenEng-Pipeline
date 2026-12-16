"""make_design_writer.py: writes songs/p86/design_writer.json, song 76 "The Luthier Who Could Not Hear": designs 1 to 6 the writer's answers (15 Dec 20:46 to 16 Dec 09:46 ET, A each; intake.py LOG).
The 29 Nov draft design.json and lyric76.run.song.json are other windows' records and are not touched."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
N = lambda m: dict(midi=m, name=["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"][m % 12] + str(m // 12 - 1))
R = lambda lo, cap: dict(low=N(lo), cap=N(cap))

VERSE = [["D", "D"], ["G", "D"], ["D", "Bm"], ["Em", "A"], ["D", "G"], ["D", "A"], ["G", "D"], ["A", "D"]]   # design 5: D major
VR = R(55, 67)   # design 2: verses G3 to G4, a parable passed down; room above for 'Sing-' D5
secs = [f"Verse {i}" for i in range(1, 7)]
form = ([dict(section="Intro", kind="instrumental", scale="D major", chords_by_bar=["D", "D"])]
        + [dict(section=s, kind="verse", scale="D major", lines=8, chords_by_line=VERSE, range=VR) for s in secs]
        + [dict(section="Outro", kind="instrumental", scale="D major", chords_by_bar=["D", "G", "A", "D"])])

ENDS = [("Verse 1", "sky"), ("Verse 2", "there"), ("Verse 3", "well"), ("Verse 4", "sound"), ("Verse 5", "do")]
aimed = [dict(section=s, line=8, word=w, lands=N(66), over="D", where="the line's last word (its stress, the rest held)",
              why="each verse ends at rest on the third over D (F#4), keeping the full home note for the song's last word (the design file's choice, as in song 79); every verse pinned, since a copied line may be drawn fresh (712)") for s, w in ENDS]
aimed.append(dict(section="Verse 6", line=8, word="on", lands=N(62), over="D", where="the song's last word", hold={"hold_eighths": 6},
                  why="design 4: 'to carry the song on' comes home on the key note, held long; design 5: D4, an octave below 'Sing-'; build 2: held a full bar (749.320), the design-file gap of build 1"))
fresh = [dict(section="Verse 6", line=7, why="designs 1 and 2: the peak's line; later verses copy Verse 1's tune, so it is drawn fresh for its pin to apply (749.316)"),
         dict(section="Verse 6", line=8, why="design 4: the song's last line, home to D4; drawn fresh for its pin")]

GT = dict(steps=["root", "fifth", "octave", "tenth", "octave", "fifth"], step_len=1, register=[38, 50])
players = [
    dict(name="acoustic guitar", jobs=[dict(job="figure", sections=["Intro"] + secs, options=GT, note="design 3: fingerpicked, all six eighths, a workbench rhythm; out for the Outro")]),
    dict(name="cello", jobs=[dict(job="root_held", sections=["Verse 2", "Verse 4", "Verse 5", "Verse 6"], options=dict(register=[36, 50]),
                                  note="design 6: in at Verse 2; out for Verse 3 (he breaks the ratios: something missing); back at Verse 4")]),
    dict(name="pump organ", jobs=[dict(job="pad", sections=["Verse 4", "Verse 5", "Verse 6"], options=dict(low=43, n=3),
                                       note="design 6: soft and low underneath from Verse 4, under the voice")]),
    dict(name="fiddle", jobs=[
        dict(job="answer", sections=["Verse 5", "Verse 6"], options=dict(n=2, displace=12, after_lead=True),
             note="design 6, the turn: heard for the first time when the girl draws the bow, answering her lines after each has ended"),
        dict(job="figure", sections=["Outro"], options=dict(steps=["root", "fifth", "octave", "tenth", "octave", "fifth"], step_len=2, register=[62, 79]),
             note="design 4: after 'on', the fiddle plays on alone, carrying the song on")]),
]

design = dict(
    design_version=1, status="approved by the writer, 16 Dec 2026 (six answers, intake.py LOG)", song="The Luthier Who Could Not Hear", number=76, lyric="songs/p86/lyric76.json",
    what_it_means="From the writer's parable: a luthier born deaf makes instruments that make people weep, and reads their faces as his record. He breaks the ratios once and the faces come undone; he learns that the shape was found in the sound, not designed. A girl draws a bow on one of his fiddles and he sees what faces do. His last page: the voice is real, and the ratios hold true. The Singer needed hands to carry the song on.",
    aim=dict(song="a parable told plainly, one rise at the very end, then the song carried on by an instrument alone", by_section={"Verse 3": "something missing", "Verse 5": "the turn: a fiddle heard for the first time"}),
    metre="6/8", unit="sixteenth (a bar = 36 ticks, 6 to an eighth)",
    voice=dict(singer="a woman's voice, like a parable passed down", type="alto", range=dict(low=N(55), top=N(74))),
    form=form, key={"start": "D major", "turns": [], "note": "design 5: D major"},
    tempo=[{"from": "start", "quarter": 81}], dynamics=[{"section": s, "mark": m} for s, m in
        [("Intro", "p"), ("Verse 1", "p"), ("Verse 2", "mp"), ("Verse 3", "p"), ("Verse 4", "mp"), ("Verse 5", "mf"), ("Verse 6", "mf"), ("Outro", "p")]],
    summit=dict(section="Verse 6", line=7, word="Singer", pitch=N(74), once=True, hold={"hold_eighths": 3},
                why="designs 1, 2 and 5: the song's one peak on 'Sing-' in 'for the Singer needed hands', D5, the home note high, held a full beat (749.320)"),
    line_ends="hold", aimed=aimed, fresh=fresh, players=players, parts_mode="song",
    turn=dict(section="Verse 5", kind="a bowed instrument heard for the first time", why="design 4: the turn at Verse 5"),
    rules_followed=dict(NINES_PARTS={"1": "the guitar the bed; cello and organ the floor; the fiddle the colour",
                                      "2": "guitar from bar 1; cello at Verse 2; organ at Verse 4 (the last entry before the turn, near halfway); the fiddle at the named turn, Verse 5",
                                      "3": "every verse boundary marked: cello in (V2), cello out (V3), cello and organ in (V4), fiddle in (V5), the fiddle's answers through V6 against the full band",
                                      "4": "not applicable (no chorus)", "5": "at Verse 5 a bowed instrument, heard nowhere before",
                                      "6": "the end thins to the fiddle alone"},
                        departures="no chorus: NINES_PARTS_no_chorus.md; the fiddle's entry at Verse 5 is the design's named turn, not part of the ladder"),
)
json.dump(design, open(os.path.join(HERE, "design_writer.json"), "w"), indent=1)
print("design_writer.json written:", len(form), "sections")
