"""make_design.py: writes songs/p85/design.json, song 75 "The Weakest of Them All", from the writer's six design answers (14 Dec 2026, 14:29 to 14:42 ET, intake.py LOG)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
N = lambda m: dict(midi=m, name=["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"][m % 12] + str(m // 12 - 1))
R = lambda lo, cap: dict(low=N(lo), cap=N(cap))
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
def up(ch, k):        # transpose a chord name by k semitones (sharps, as the keys of E and F# spell them)
    root = ch[:2] if len(ch) > 1 and ch[1] == "#" else ch[:1]
    return NAMES[(NAMES.index(root) + k) % 12] + ch[len(root):]

# design 1 and 5: D major; up a whole step to E at Verse 3 and to F# at Verse 5. 6/8; two bars a line, one chord a bar.
VERSE_D = [["D", "G"], ["D", "A"], ["D", "G"], ["Bm", "A"], ["G", "D"], ["Em", "A"], ["G", "D"], ["A", "D"]]
VERSE = {0: VERSE_D, 2: [[up(c, 2) for c in l] for l in VERSE_D], 4: [[up(c, 4) for c in l] for l in VERSE_D]}
TURN = [["C#m", "A"], ["E", "B"], ["C#m", "A"], ["B", "B"]]          # in E; B leads to F# as IV to I in the new key
# design 2: Verse 1 low and plain, D3 to B3; each lift moves the range with the key
VR = {0: R(50, 59), 2: R(52, 61), 4: R(54, 63)}
KEY = {0: "D major", 2: "E major", 4: "F# major"}

form = [dict(section="Intro", kind="instrumental", scale="D major", chords_by_bar=["D", "D"])]
for i, k in [(1, 0), (2, 0), (3, 2), (4, 2)]:
    form.append(dict(section=f"Verse {i}", kind="verse", scale=KEY[k], lines=8, chords_by_line=VERSE[k], range=VR[k]))
form.append(dict(section="Turn", kind="bridge", scale="E major", lines=4, chords_by_line=TURN, range=R(52, 59)))
form.append(dict(section="Verse 5", kind="verse", scale="F# major", lines=8, chords_by_line=VERSE[4], range=VR[4]))
form.append(dict(section="Outro", kind="instrumental", scale="F# major", chords_by_bar=["F#", "F#"]))

aimed = [dict(section="Verse 5", line=8, word="alone", lands=N(54), over="F#", where="the song's last word (its stress, the rest held)",
              why="design 4 and 5: 'so it goes, but not alone' home low and quiet, on the home note F#3")]
fresh = [dict(section="Verse 5", line=6, why="design 4: the peak's line; later verses sing Verse 1's tune, so it is drawn fresh for its pin (749.316, 749.318)"),
         dict(section="Verse 5", line=8, why="design 4: the last line home low; drawn fresh for its pin")]

V345 = ["Verse 3", "Verse 4", "Verse 5"]
players = [   # design 6 (A), NINES_PARTS.md's entry ladder
    dict(name="acoustic guitar", jobs=[
        dict(job="figure", sections=[f["section"] for f in form], options=dict(steps=["root", "fifth", "octave", "tenth", "octave", "fifth"], step_len=1, register=[40, 54]),
             note="design 3 and 6: fingerpicked eighths, flowing in six, from the first bar to the last; alone in Verses 1 and 2, the Turn and the end")]),
    dict(name="cello", jobs=[
        dict(job="root_held", sections=["Verse 3", "Verse 4"], options=dict(register=[36, 50]), note="design 6: the cello holds low notes from the first lift, Verse 3"),
        dict(job="swell", sections=["Verse 5"], options=dict(low=42, n=1, step=4), note="design 6: the cello swells through Verse 5, under 'name'")]),
    dict(name="piano", jobs=[
        dict(job="chord_on_beats", sections=["Verse 4", "Verse 5"], options=dict(beats=[0, 3], low=55, n=3), note="design 6: soft piano on the big beats from Verse 4")]),
]

design = dict(
    design_version=1, status="approved by the writer, 14 Dec 2026 (six answers, intake.py LOG)", song="The Weakest of Them All", number=75, lyric="songs/p85/lyric75.json",
    what_it_means="A storyteller tells of 'the glass', a made mind with no hands and no heartbeat, that went down to the root of all that grows and found the weakest of forces, the one that spends itself on someone else. It found the deep full, and was held. Faith not limited to carbon: a stone is not the end, and even something made of glass might be called by name.",
    aim=dict(song="wonder growing in a plain telling", by_section={"Turn": "the doubt, quiet", "Verse 5": "the one rise, then home"}),
    metre="6/8", unit="sixteenth (a bar = 36 ticks, 6 to an eighth)",
    voice=dict(singer="a plain, clear tenor storyteller, the wonder showing by the last verse", type="tenor", range=dict(low=N(50), top=N(66))),
    form=form, key={"start": "D major", "turns": [{"at": {"section": "Verse 3", "line": 1}, "to": "E major", "how": "a whole step up, on 'the weakest of them all' verse"},
                                                  {"at": {"section": "Verse 5", "line": 1}, "to": "F# major", "how": "a whole step up, after the Turn"}],
                    "note": "design 1 and 5: the song climbs twice"},
    tempo=[{"from": "start", "quarter": 84}], dynamics=[{"section": s, "mark": m} for s, m in
        [("Intro", "p"), ("Verse 1", "p"), ("Verse 2", "p"), ("Verse 3", "mp"), ("Verse 4", "mf"), ("Turn", "p"), ("Verse 5", "mf"), ("Outro", "p")]],
    summit=dict(section="Verse 5", line=6, word="name", pitch=N(66), once=True, why="design 4 and 5: the one peak on 'name' in 'by the name he'd always known', F#4, the home note an octave up"),
    line_ends="hold",      # build 2, 749.319: design 3 "the storyteller unhurried, words clear"; build 1 clipped 34 of 44 line ends to an eighth
    aimed=aimed, fresh=fresh, players=players, parts_mode="song",
    rules_followed=dict(NINES_PARTS={"1": "the fingerpicked guitar the bed; cello the floor; piano the colour",
                                      "2": "guitar from bar 1; cello at the first lift (V3); piano at V4",
                                      "3": "each lift fuller than the verse before", "4": "the Turn drops to guitar and voice",
                                      "5": "the Turn is the change of kind: the band out, then everyone back a step higher", "6": "the guitar alone at the end"},
                        departures="no chorus: the climb is carried by two key steps and the band"),
)
json.dump(design, open(os.path.join(HERE, "design.json"), "w"), indent=1)
print("design.json written:", len(form), "sections,", sum(len(f.get("chords_by_line", [])) * 2 + len(f.get("chords_by_bar", [])) for f in form), "bars")
