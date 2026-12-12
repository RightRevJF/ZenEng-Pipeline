"""make_design.py: writes songs/p79/design.json, song 69 "Learned It from My Hands", from the writer's six design answers of 12 Dec 2026
(intake.py LOG, 16:57 to 16:59 ET). Each entry says which answer gave it."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
N = lambda m: dict(midi=m, name=["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"][m % 12] + str(m // 12 - 1))
R = lambda lo, cap: dict(low=N(lo), cap=N(cap))

# design 5: D minor. 6/8; two bars a line, one chord a bar.
VERSE = [["Dm", "C"], ["Bb", "A"]] * 4
CHORUS = [["Bb", "Dm"], ["F", "C"], ["Bb", "F"], ["Gm", "A"], ["Bb", "Dm"]]       # design 1 and 5: 'hands' on D4 over Dm, the home note
FINAL = [["Bb", "Dm"], ["F", "C"], ["Bb", "F"], ["C", "A"], ["Bb", "Dm"]]          # design 4 and 5: 'pays' on E4 over C
BRIDGE = [["F", "C"], ["Dm", "A"], ["Bb", "F"], ["Gm", "A"]] * 2
VR, CR, BR = R(45, 52), R(50, 60), R(47, 60)
# design 2: verses A2 to E3, low and close; the chorus lifts about a fifth, 'hands' on D4 above its cap (C4);
# design 4: the bridge climbs under the hook; the final chorus's 'pays' on E4 the song's peak (above its cap, 749.286b)

form = [dict(section="Intro", kind="instrumental", scale="D minor", chords_by_bar=["Dm", "Dm"]),
        dict(section="Verse 1", kind="verse", scale="D minor", lines=8, chords_by_line=VERSE, range=VR),
        dict(section="Chorus 1", kind="refrain", scale="D minor", lines=5, chords_by_line=CHORUS, range=CR),
        dict(section="Verse 2", kind="verse", scale="D minor", lines=8, chords_by_line=VERSE, range=VR),
        dict(section="Chorus 2", kind="refrain", scale="D minor", lines=5, chords_by_line=CHORUS, range=CR),
        dict(section="Verse 3", kind="verse", scale="D minor", lines=8, chords_by_line=VERSE, range=VR),
        dict(section="Bridge", kind="bridge", scale="D minor", lines=8, chords_by_line=BRIDGE, range=BR),
        dict(section="Final chorus", kind="refrain", scale="D minor", lines=5, chords_by_line=FINAL, range=CR),
        dict(section="Outro", kind="instrumental", scale="D minor", chords_by_bar=["Dm", "Dm"])]

hands = lambda sec, line, m, why: dict(section=sec, line=line, word="hands", lands=N(m), over="Dm", where="the line's top" if m == 62 else "the song's last stressed syllable", why=why)
TOP = "design 1: the hook's top on 'hands'; design 2 and 5: D4, the home note"
aimed = [hands("Chorus 1", 1, 62, TOP), hands("Chorus 1", 5, 62, TOP), hands("Chorus 2", 1, 62, TOP), hands("Chorus 2", 5, 62, TOP),
         hands("Final chorus", 1, 62, TOP),
         hands("Final chorus", 5, 50, "design 4 and 5: the end low and quiet, 'hands' on D3, home an octave down")]

ALL = [f["section"] for f in form]
players = [   # design 6 (A), NINES_PARTS.md's entry ladder
    dict(name="acoustic guitar", jobs=[
        dict(job="figure", sections=ALL, options=dict(steps=["root", "fifth", "octave", "tenth", "octave", "fifth"], step_len=1, register=[38, 50]),
             note="design 3 and 6: fingerpicked eighths, one-two-three four-five-six, from the first bar to the last; the guitar alone at the end")]),
    dict(name="harmonica", jobs=[
        dict(job="answer", sections=["Chorus 1", "Chorus 2"], options=dict(n=3, displace=12),
             note="design 6: the harmonica answers after his chorus lines, his last notes an octave up")]),
    dict(name="upright bass", jobs=[
        dict(job="root_held", sections=["Verse 2", "Chorus 2", "Verse 3", "Bridge", "Final chorus"], options=dict(register=[33, 45]),
             note="design 6: from Verse 2")]),
    dict(name="drums", jobs=[
        dict(job="drums", sections=["Verse 2", "Chorus 2", "Bridge", "Final chorus"], options=dict(genre="folk", kit={s: ["kick"] for s in ["Verse 2", "Chorus 2", "Bridge", "Final chorus"]},
                                                                                              level={"Verse 2": 0.5, "Chorus 2": 0.6, "Bridge": 0.7, "Final chorus": 0.8}),
             note="design 3 and 6: the soft kick from Verse 2, out for Verse 3, building through the bridge")]),
    dict(name="strummed guitar", jobs=[
        dict(job="chord_on_beats", sections=["Chorus 2", "Bridge", "Final chorus"], options=dict(beats=[0, 3], low=50, n=4),
             note="design 6: a second guitar strummed on the big beats from Chorus 2")]),
    dict(name="men singing", jobs=[
        dict(job="sing", sections=["Final chorus"], options=dict(source=dict(section="Final chorus", lines=[1, 2, 3, 4, 5]), displace=0),
             note="design 4 and 6: the men from the line sing the final chorus with him, on his notes")]),
]

design = dict(
    design_version=1, status="approved by the writer, 12 Dec 2026 (six answers, intake.py LOG)", song="Learned It from My Hands", number=69, lyric="songs/p79/lyric69.json",
    what_it_means="An auto worker wore the sleeves that recorded his hands until the arm could do his job. Anger without cliche: the arm signed nothing; somebody upstairs did. His friend Ray takes the job of teaching the next arm.",
    aim=dict(song="anger held down", by_section={"Final chorus": "anger out loud"}),
    metre="6/8", unit="sixteenth (a bar = 36 ticks, 6 to an eighth)",
    voice=dict(singer="a man who lost his job to the arm he trained, plain and close", type="baritone", range=dict(low=N(43), top=N(64))),
    form=form, key={"start": "D minor", "turns": [], "note": "design 5: D minor; no turn"},
    tempo=[{"from": "start", "quarter": 90}], dynamics=[{"section": s, "mark": m} for s, m in
        [("Intro", "p"), ("Verse 1", "p"), ("Chorus 1", "mp"), ("Verse 2", "mp"), ("Chorus 2", "mf"), ("Verse 3", "p"), ("Bridge", "mf"), ("Final chorus", "f"), ("Outro", "pp")]],
    summit=dict(section="Final chorus", line=4, word="pays", pitch=N(64), once=True, why="design 4: the song's peak on 'pays' in 'and no one pays for that', one step above 'hands' (E4 over C)"),
    aimed=aimed, players=players, parts_mode="song",
    rules_followed=dict(NINES_PARTS={"1": "the fingerpicked guitar the bed; bass and kick the floor; harmonica, strummed guitar and the men the colours",
                                      "2": "guitar from bar 1; harmonica at C1; bass and kick at V2; strummed guitar at C2; the men at the final chorus",
                                      "3": "each chorus fuller than its verse", "4": "the harmonica in the choruses, out of the verses",
                                      "5": "Verse 3 drops back to guitar and bass before the bridge builds", "6": "the end thins to the guitar alone"},
                        departures="the kick falls on 1 only, not on 1 and 4 (the drums job's 6/8 bar has the kick on the first beat); the guitar is alone in the outro, after the final chorus's last line, not under it"),
)
json.dump(design, open(os.path.join(HERE, "design.json"), "w"), indent=1)
print("design.json written:", len(form), "sections,", sum(len(f.get("chords_by_line", [])) * 2 + len(f.get("chords_by_bar", [])) for f in form), "bars")
