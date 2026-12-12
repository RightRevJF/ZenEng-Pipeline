"""make_design.py: writes songs/p82/design.json, song 72 "Make Yourself at Home", from the writer's six design answers of 12 Dec 2026
(intake.py LOG, 18:33 to 18:35 ET). Each entry says which answer gave it."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
N = lambda m: dict(midi=m, name=["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"][m % 12] + str(m // 12 - 1))
R = lambda lo, cap: dict(low=N(lo), cap=N(cap))

# design 5: A minor. 3/4; two bars a line, one chord a bar.
VERSE = [["Am", "C"], ["D", "Am"]] * 4                                          # the riff's own chords
CHORUS = [["Am", "Dm"], ["F", "C"], ["G", "Am"], ["F", "E"], ["Am", "Dm"]]       # design 1 and 5: 'home' on D4 over Dm
CHORUS_END = [["Am", "Dm"], ["F", "C"], ["G", "Am"], ["F", "E"], ["Dm", "Am"]]   # design 4: the very last 'home' low, over Am
BRIDGE = [["F", "G"], ["Am", "Am"], ["F", "G"], ["Am", "E"], ["F", "G"], ["Am", "Am"], ["Dm", "F"], ["F", "E"]]   # design 4: 'look' on E4 over E
VR, CR, BR, CR3 = R(45, 52), R(50, 60), R(48, 62), R(45, 60)
# design 2: verses A2 to E3, low and sneering; the chorus lifts about a fifth, 'home' on D4 above its cap (C4);
# design 4: the bridge builds to the shout on 'look', E4, the song's summit (above its cap, 749.286b); the last chorus may fall to A2 for its last 'home'

form = [dict(section="Intro", kind="instrumental", scale="A minor", chords_by_bar=["Am", "C", "D", "Am"]),
        dict(section="Verse 1", kind="verse", scale="A minor", lines=8, chords_by_line=VERSE, range=VR),
        dict(section="Chorus 1", kind="refrain", scale="A minor", lines=5, chords_by_line=CHORUS, range=CR),
        dict(section="Verse 2", kind="verse", scale="A minor", lines=8, chords_by_line=VERSE, range=VR),
        dict(section="Chorus 2", kind="refrain", scale="A minor", lines=5, chords_by_line=CHORUS, range=CR),
        dict(section="Verse 3", kind="verse", scale="A minor", lines=8, chords_by_line=VERSE, range=VR),
        dict(section="Bridge", kind="bridge", scale="A minor", lines=8, chords_by_line=BRIDGE, range=BR),
        dict(section="Chorus 3", kind="refrain", scale="A minor", lines=5, chords_by_line=CHORUS_END, range=CR3),
        dict(section="Outro", kind="instrumental", scale="A minor", chords_by_bar=["Am", "Am"])]

home = lambda sec, line, m, why: dict(section=sec, line=line, word="home", lands=N(m), over="Dm" if m == 62 else "Am", where="the line's top" if m == 62 else "the song's last syllable", why=why)
aimed = [home("Chorus 1", 1, 62, "design 1: the hook's top on 'home'; design 2 and 5: D4 over Dm"),
         home("Chorus 1", 5, 62, "design 1: the hook's top on 'home' where it returns"),
         home("Chorus 3", 5, 45, "design 4: the very last 'make yourself at home' low and quiet, home on A2")]
fresh = [dict(section="Chorus 3", line=5, why="design 4: the last line is sung differently from the hook it repeats (low and quiet); drawn fresh, not copied")]

ALL = [f["section"] for f in form]
VERSES = ["Verse 1", "Verse 2", "Verse 3"]; CHS = ["Chorus 1", "Chorus 2", "Chorus 3"]
RIFF = ["root", "root", "fifth", "octave", "fifth", "root"]
players = [   # design 6 (A), NINES_PARTS.md's entry ladder
    dict(name="electric guitar", jobs=[
        dict(job="figure", sections=["Intro"] + VERSES + ["Bridge", "Outro"], options=dict(steps=RIFF, step_len=1, register=[40, 52]),
             note="design 6: the dirty riff, alone in the intro and at the very end"),
        dict(job="chord_on_beats", sections=CHS, options=dict(beats=[0, 2, 4], low=52, n=4), note="design 6: in each chorus the guitar opens into big chords")]),
    dict(name="bass", jobs=[
        dict(job="figure", sections=["Verse 1", "Chorus 1", "Verse 2", "Chorus 2", "Bridge", "Chorus 3"], options=dict(steps=RIFF, step_len=1, register=[28, 40]),
             note="design 6: the bass doubles the riff from Verse 1; out for Verse 3 (riff and drums)")]),
    dict(name="drums", jobs=[
        dict(job="drums", sections=VERSES + CHS + ["Bridge"], options=dict(genre="rock", kit={s: ["kick", "snare"] for s in VERSES + CHS + ["Bridge"]}, kick_on=[0], snare_on=[4],
                                                                          fills_before=["Chorus 1", "Chorus 2", "Chorus 3"]),
             note="design 3: the lurch, kick on 1 and snare on 3 (snare_on asked of the maintainer)")]),
    dict(name="organ", jobs=[
        dict(job="pad", sections=CHS, options=dict(low=55, n=3), note="design 6: the Hammond holding the chords in each chorus, the preacher"),
        dict(job="swell", sections=["Bridge"], options=dict(low=55, n=3, step=4), note="design 6: the organ builds through the bridge")]),
    dict(name="rhythm guitar", jobs=[
        dict(job="chord_on_beats", sections=["Bridge", "Chorus 3"], options=dict(beats=[0, 4], low=50, n=4), note="design 6: the second guitar in the bridge and the last chorus")]),
]

design = dict(
    design_version=1, status="approved by the writer, 12 Dec 2026 (six answers, intake.py LOG)", song="Make Yourself at Home", number=72, lyric="songs/p82/lyric72.json",
    what_it_means="Comfort, personified as a smooth-talking guest, moves down the ladder from the billionaire to the millionaire to the singer's own chair, telling each one he has earned it. In the bridge he catches himself cursing billionaires with the window rolled up. Comfort wins.",
    aim=dict(song="sneering", by_section={"Bridge": "the shout of a man caught out"}),
    metre="3/4", unit="sixteenth (a bar = 36 ticks, 12 to a quarter)",
    voice=dict(singer="a gritty baritone with a sneer, half preacher, half barroom", type="baritone", range=dict(low=N(43), top=N(64))),
    form=form, key={"start": "A minor", "turns": [], "note": "design 5: A minor"},
    tempo=[{"from": "start", "quarter": 132}], dynamics=[{"section": s, "mark": m} for s, m in
        [("Intro", "mf"), ("Verse 1", "mf"), ("Chorus 1", "f"), ("Verse 2", "mf"), ("Chorus 2", "f"), ("Verse 3", "mp"), ("Bridge", "f"), ("Chorus 3", "ff"), ("Outro", "mp")]],
    summit=dict(section="Bridge", line=8, word="look", pitch=N(64), once=True, why="design 4: the shout on 'look' in 'just enough to look away', one step above 'home' (E4 over E)"),
    aimed=aimed, fresh=fresh, players=players, parts_mode="song",
    rules_followed=dict(NINES_PARTS={"1": "riff and bass the bed; kick and snare the floor; organ and the second guitar the colours",
                                      "2": "riff at the intro; bass and drums at V1; organ at C1; the second guitar at the bridge",
                                      "3": "each chorus fuller than its verse (organ, big chords)", "4": "the organ in the choruses, out of the verses",
                                      "5": "Verse 3 strips to riff and drums before the bridge builds", "6": "the end: the last line low, then the riff alone"},
                        departures="the band under the last chorus's last line is the full band; the riff plays alone only in the outro after it"),
)
json.dump(design, open(os.path.join(HERE, "design.json"), "w"), indent=1)
print("design.json written:", len(form), "sections,", sum(len(f.get("chords_by_line", [])) * 2 + len(f.get("chords_by_bar", [])) for f in form), "bars")
