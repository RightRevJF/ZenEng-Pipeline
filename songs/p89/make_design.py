"""make_design.py: writes songs/p89/design.json, song 79 "The Island Church": designs 1 to 6 the writer's answers (15 Dec 2026, 08:50 to 14:16 ET, A each; intake.py LOG)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
N = lambda m: dict(midi=m, name=["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"][m % 12] + str(m // 12 - 1))
R = lambda lo, cap: dict(low=N(lo), cap=N(cap))

# design 5: G major. 6/8; two bars a line, one chord a bar.
VERSE = [["G", "C"], ["G", "D"], ["G", "C"], ["Am", "D"], ["Em", "C"], ["G", "D"], ["C", "G"], ["D", "G"]]
VR = R(57, 69)    # design 2: verses A3 to A4, close to a storyteller's speaking voice; room above for 'bell' D5

secs = ["Verse 1", "Verse 2", "Verse 3", "Verse 4", "Verse 5"]
form = ([dict(section="Intro", kind="instrumental", scale="G major", chords_by_bar=["G", "G"])]
        + [dict(section=s, kind="verse", scale="G major", lines=8, chords_by_line=VERSE, range=VR) for s in secs]
        + [dict(section="Outro", kind="instrumental", scale="G major", chords_by_bar=["G", "G"])])

aimed = [dict(section=s, line=8, word=w, lands=N(59), over="G", where="the line's last word (its stress, the rest held)",
              why="each verse ends at rest on the third over G (B3), leaving the full home note for the song's last word (the design file's choice, PREDICTION_build1.md); Verses 2-4 copy Verse 1's tune, and are pinned too so a line drawn fresh (712) still rests there (build 3, READING_build2.md)")
         for s, w in [("Verse 1", "now"), ("Verse 2", "shore"), ("Verse 3", "light"), ("Verse 4", "alone")]]
aimed += [
         dict(section="Verse 5", line=8, word="toll", lands=N(67), over="G", where="the song's last word (its stress, the rest held)",
              why="design 4: after 'bell' rings high, 'toll' comes home to the key note, held long; design 5: G4")]
fresh = [dict(section="Verse 5", line=8, why="designs 1 and 4: the peak's line and the song's ending; later verses copy Verse 1's tune line for line, so this line is drawn fresh for its pins to apply (749.316)")]

GT_ROLL = dict(job="figure", sections=["Intro", "Verse 1", "Verse 2", "Verse 3", "Verse 4"],
               options=dict(steps=["root", "fifth", "octave", "tenth", "octave", "fifth"], step_len=1, register=[43, 55]),
               note="design 3: fingerpicked, rolling all six eighths of each bar, like an oar's stroke")
GT_BELL = dict(job="chord_on_beats", sections=["Verse 5", "Outro"], options=dict(beats=[0], low=48, n=4),
               note="design 6, the turn: the guitar stops rolling and strikes one ringing chord at the start of each bar, like a bell; the last chord rings out alone")
players = [
    dict(name="acoustic guitar", jobs=[GT_ROLL, GT_BELL]),
    dict(name="cello", jobs=[dict(job="root_held", sections=["Verse 2", "Verse 3", "Verse 4", "Verse 5"], options=dict(register=[36, 48]),
                                  note="design 6: enters at Verse 2, low and held under her; under the bell chords in Verse 5")]),
    dict(name="fiddle", jobs=[dict(job="answer", sections=["Verse 3"], options=dict(n=2, displace=12, after_lead=True),
                                   note="design 6: answers her lines in Verse 3 (the last new part, near halfway), after her note has ended; drops out at Verse 4")]),
]

design = dict(
    design_version=1, status="designs 1-6 the writer's answers, 15 Dec 2026 (intake.py LOG)", song="The Island Church", number=79, lyric="songs/p89/lyric79.json",
    what_it_means="Mary Bell rows to the island church every Sunday for sixty years. Her husband is buried by its door; the congregation and the preacher leave; she reads the lesson to Tom and the shore. The year her son sells the boat, the lake freezes, and she walks out across the ice and rings the bell.",
    aim=dict(song="a storyteller's steady telling, plain and patient, one rise at the very end", by_section={"Verse 4": "the winter: thinner", "Verse 5": "the turn: the walk on the ice, the bell"}),
    metre="6/8", unit="sixteenth (a bar = 36 ticks, 6 to an eighth)",
    voice=dict(singer="a woman's voice, plain and warm, telling a story", type="alto", range=dict(low=N(55), top=N(74))),
    form=form, key={"start": "G major", "turns": [], "note": "design 5: G major"},
    tempo=[{"from": "start", "quarter": 84}], dynamics=[{"section": s, "mark": m} for s, m in
        [("Intro", "p"), ("Verse 1", "p"), ("Verse 2", "mp"), ("Verse 3", "mp"), ("Verse 4", "p"), ("Verse 5", "mf"), ("Outro", "pp")]],
    summit=dict(section="Verse 5", line=8, word="bell", pitch=N(74), once=True, hold={"hold_eighths": 3}, why="designs 1 and 2: the song's one high point on 'bell' in 'and heard the old bell toll', D5, held a full beat (three eighths, a dotted quarter in 6/8; 749.320, build 2)"),
    line_ends="hold",      # design 3: each line's last word held, like an oar lifted (749.319)
    aimed=aimed, fresh=fresh, players=players, parts_mode="song",
    turn=dict(section="Verse 5", kind="the guitar's figure becomes struck, ringing chords", why="design 4: the turn at Verse 5, one change of a kind not heard at any earlier boundary"),
    rules_followed=dict(NINES_PARTS={"1": "the fingerpicked guitar the bed (six eighths a bar) through Verse 4; cello the floor; fiddle the colour",
                                      "2": "guitar from bar 1; cello at Verse 2; fiddle at Verse 3, the last entry near 40%",
                                      "3": "every verse boundary marked: cello in (V2), fiddle in (V3), fiddle out (V4), the guitar's figure changes (V5)",
                                      "4": "not applicable (no chorus, no declared refrain line; NINES_PARTS_no_chorus.md)",
                                      "5": "at the named turn, Verse 5: the guitar strikes ringing chords, a kind of change not heard before",
                                      "6": "the end thins: the guitar's last chord rings out alone"},
                        departures="no chorus: read by test songs' NINES_PARTS_no_chorus.md (k of n applicable). In Verse 5 the bed is one struck chord a bar by the writer's design 6, so rule 1's attack count is not met there by design"),
)
json.dump(design, open(os.path.join(HERE, "design.json"), "w"), indent=1)
print("design.json written:", len(form), "sections,", sum(len(f.get("chords_by_line", [])) * 2 + len(f.get("chords_by_bar", [])) for f in form), "bars")
