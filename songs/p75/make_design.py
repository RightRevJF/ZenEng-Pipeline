"""make_design.py: writes songs/p75/design.json, song 65 "Hold It All Together", from the writer's six design answers of 12 Dec 2026
(intake.py LOG, 08:16 to 08:18 ET). Each entry says which answer or rule gave it."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
N = lambda m: dict(midi=m, name=["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"][m % 12] + str(m // 12 - 1))
R = lambda lo, cap: dict(low=N(lo), cap=N(cap))

# design 5: D major. Two bars a line, one chord a bar.
VERSE = [["D", "Bm"], ["Em", "A"], ["D", "Bm"], ["G", "A"]]
PRE = [["G", "A"], ["F#m", "Bm"], ["G", "A"], ["Em", "A"]]                 # design 2: the pre-chorus climbs, ends on A into the chorus
CHORUS = [["D", "A"], ["Bm", "G"], ["Em", "A"], ["D", "A"]]                 # design 1 and 5: 'hold' on A4, a tone of both D and A
BRIDGE = [["Bm", "F#m"], ["G", "D"], ["Bm", "F#m"], ["Em", "G"]]           # design 5: 'hand' on B4 over G
TAG = [["G", "D"]]                                                          # design 4: home
VR, PR, CR, BR, TR = R(55, 62), R(57, 66), R(59, 67), R(57, 69), R(57, 64)      # build 2: the chorus cap 67, below the pin on "hold" (build 1: the cap equalled the pin, and "-er", "I'm" and "before" reached 69)
# design 2: verses G3 to D4, low-middle and close; the pre-chorus climbs by steps (A3 to F#4); the chorus lifts about a fifth to 'hold' on A4, its top;
# design 4: the bridge under its summit (B4 belongs to 'hand' alone, 749.286b); the tag low and quiet (A3 to E4), home on D4

form = [dict(section="Intro", kind="instrumental", scale="D major", chords_by_bar=["D", "Bm", "G", "A"]),
        dict(section="Verse 1", kind="verse", scale="D major", lines=4, chords_by_line=VERSE, range=VR),
        dict(section="Pre-chorus 1", kind="pre", scale="D major", lines=4, chords_by_line=PRE, range=PR),
        dict(section="Chorus 1", kind="refrain", scale="D major", lines=4, chords_by_line=CHORUS, range=CR),
        dict(section="Verse 2", kind="verse", scale="D major", lines=4, chords_by_line=VERSE, range=VR),
        dict(section="Pre-chorus 2", kind="pre", scale="D major", lines=4, chords_by_line=PRE, range=PR),
        dict(section="Chorus 2", kind="refrain", scale="D major", lines=4, chords_by_line=CHORUS, range=CR),
        dict(section="Bridge", kind="bridge", scale="D major", lines=4, chords_by_line=BRIDGE, range=BR),
        dict(section="Chorus 3", kind="refrain", scale="D major", lines=4, chords_by_line=CHORUS, range=CR),
        dict(section="Tag", kind="verse", scale="D major", lines=1, chords_by_line=TAG, range=TR),
        dict(section="Outro", kind="instrumental", scale="D major", chords_by_bar=["D", "D"])]

hold = lambda line: dict(section="Chorus 1", line=line, word="hold", lands=N(69), over="D or A (A is a tone of both)", where="the line's top",
                         why="design 1: the hook's top on 'hold'; design 2 and 5: A4, a fifth above the verses")
aimed = [hold(1), hold(4),
         dict(section="Tag", line=1, word="together", lands=N(62), over="D", where="the song's last stressed syllable",
              why="design 4: the tag low and quiet, home on 'together' over the tonic (D4)")]

ALL = ["Intro", "Verse 1", "Pre-chorus 1", "Chorus 1", "Verse 2", "Pre-chorus 2", "Chorus 2", "Bridge", "Chorus 3", "Tag", "Outro"]
BAND = ["Intro", "Verse 1", "Pre-chorus 1", "Chorus 1", "Verse 2", "Pre-chorus 2", "Chorus 2", "Bridge", "Chorus 3"]
CHORUSES = ["Chorus 1", "Chorus 2", "Chorus 3"]
players = [   # design 6 (A), as NINES_PARTS.md's entry ladder
    dict(name="drums", jobs=[
        dict(job="drums", sections=BAND, options=dict(genre="pop", level={"Intro": 0.8, "Verse 1": 0.8, "Verse 2": 0.8, "Bridge": 0.4},
                                                          fills_before=["Chorus 1", "Chorus 2", "Chorus 3"]),
             note="design 3: four on the floor (the tables hold no disco; pop's commonest kept kick is on every beat, snare on 2 and 4, eighth hats); "
                  "design 6: from the first bar; the bridge low (the job plays the whole kit; kick alone is not one of its options)")]),
    dict(name="bass", jobs=[
        dict(job="figure", sections=BAND, options=dict(steps=["root", "octave"] * 4, step_len=1, register=[38, 50]),
             note="design 3: the octave-bouncing bass in eighths; design 6: from the first bar, and with the kick through the bridge")]),
    dict(name="guitar", jobs=[
        dict(job="chord_on_beats", sections=["Verse 1", "Pre-chorus 1", "Chorus 1", "Verse 2", "Pre-chorus 2", "Chorus 2", "Chorus 3"], options=dict(beats=[1, 3, 5, 7], low=62, n=3),
             note="design 6: enters at Verse 1, chopping chords on the off-beats"),
        dict(job="silent", sections=["Bridge"], note="design 6: the bridge strips to kick and bass")]),
    dict(name="electric piano", jobs=[
        dict(job="chord_on_beats", sections=["Pre-chorus 1", "Chorus 1", "Verse 2", "Pre-chorus 2", "Chorus 2", "Chorus 3"], options=dict(beats=[0, 3, 6], low=57, n=3),
             note="design 6: enters at the first pre-chorus"),
        dict(job="silent", sections=["Bridge"], note="design 6: the bridge strips to kick and bass"),
        dict(job="held_chord", sections=["Tag", "Outro"], options=dict(low=57, n=3), note="design 6: the tag is electric piano and voice")]),
    dict(name="backing singers", jobs=[
        dict(job="answer", sections=CHORUSES + ["Bridge", "Tag"], options=dict(n=2, displace=0),
             note="design 6: 'all things' after each chorus line (Paul's four times), 'hold on' after each bridge line, one last 'all things' after the tag; "
                  "the answer sings back the lead's last two notes; the words are in the plan and on the lyric sheet")]),
    dict(name="strings", jobs=[
        dict(job="pad", sections=["Chorus 2", "Chorus 3"], options=dict(low=62, n=2), note="design 6: the last new sound, at Chorus 2 (near halfway)"),
        dict(job="swell", sections=["Bridge"], options=dict(low=62, n=2, step=6), note="design 6: the strings swell back through the bridge")]),
]

design = dict(
    design_version=1, status="approved by the writer, 12 Dec 2026 (six answers, intake.py LOG)", song="Hold It All Together", number=65, lyric="songs/p75/lyric65.json",
    what_it_means="A dance song to 'you' who holds everything together, from the first light of the universe to the girl in the corner. Underneath, Colossians 1:15-17, never named.",
    aim=dict(song="joyful", by_section={"Bridge": "awe"}),
    metre="4/4", unit="sixteenth (a bar = 48 ticks, 12 to a quarter)",
    voice=dict(singer="a woman out front, warm and strong, backing singers answering", type="alto", range=dict(low=N(53), top=N(72))),
    form=form, key={"start": "D major", "turns": [], "note": "design 5: D major; no key change (design 4 chose the bridge peak over a last-chorus lift)"},
    tempo=[{"from": "start", "quarter": 116}], dynamics=[{"section": s, "mark": m} for s, m in
        [("Intro", "mf"), ("Verse 1", "mf"), ("Pre-chorus 1", "mf"), ("Chorus 1", "f"), ("Verse 2", "mf"), ("Pre-chorus 2", "f"), ("Chorus 2", "f"),
         ("Bridge", "mp"), ("Chorus 3", "ff"), ("Tag", "p"), ("Outro", "pp")]],
    summit=dict(section="Bridge", line=4, word="hand", pitch=N(71), once=True, why="design 4: the song's peak on 'hand' in 'You've got her by the hand', one step above 'hold' (B4 over G)"),
    aimed=aimed, players=players, parts_mode="song",
    rules_followed=dict(NINES_PARTS={"1": "bass and drums the floor from bar 1; guitar the off-beat chop; electric piano, strings and singers the colours",
                                      "2": "drums and bass at the intro; guitar at V1; electric piano at PC1; singers at C1; strings at C2 (the last new part, near halfway)",
                                      "3": "each chorus fuller than its verse (singers, then strings)", "4": "strings in the choruses and the bridge, out of the verses",
                                      "5": "the bridge strips to kick and bass, then builds (singers' 'hold on', strings swelling)", "6": "the tag thins to electric piano and voice"},
                        departures="the drums job plays the whole kit at a lower level in the bridge (design 6 asked for kick alone), and its hats are closed eighths, not open hats on the off-beats (design 3); "
                                   "the backing singers are one part (design 6 asked for three voices stacking in the bridge): asked of the maintainer"),
)
json.dump(design, open(os.path.join(HERE, "design.json"), "w"), indent=1)
print("design.json written:", len(form), "sections,", sum(len(f.get("chords_by_line", [])) * 2 + len(f.get("chords_by_bar", [])) for f in form), "bars")
