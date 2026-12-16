"""make_design.py: writes songs/p81/design.json, song 71 "Never Keep Perfect Time": designs 1 to 6 the writer's answers (15 Dec 2026, 17:32 to 19:23 ET, A each; intake.py LOG)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
N = lambda m: dict(midi=m, name=["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"][m % 12] + str(m // 12 - 1))
R = lambda lo, cap: dict(low=N(lo), cap=N(cap))

# design 5: E minor, old and modal. 6/8; two bars a line, one chord a bar.
VERSE = [["Em", "Em"], ["D", "Em"], ["Em", "G"], ["D", "Em"], ["C", "G"], ["D", "Em"], ["Am", "Em"], ["D", "Em"]]
CHORUS = [["C", "Em"], ["G", "D"], ["Am", "Em"], ["C", "D"], ["C", "Em"]]      # 'time' lands in lines 1 and 5's second bar, over Em
CHORUS3 = CHORUS + [["C", "D"]]                                                 # line 6 'never keep perfect' breaks off over D, home never reached
BRIDGE = [["Am", "Em"], ["C", "D"], ["Am", "Em"], ["C", "D"], ["G", "D"], ["Em", "C"], ["G", "D"], ["C", "D"]]
VR, CR, BR = R(50, 57), R(55, 62), R(52, 62)   # design 2: verses D3 to A3, low and close; the chorus a fifth up, its cap under 'time' (E4) so it stands alone; the bridge room for the peak above

form = [dict(section="Intro", kind="instrumental", scale="E minor", chords_by_bar=["Em", "Em"])]
for i in (1, 2):
    form.append(dict(section=f"Verse {i}", kind="verse", scale="E minor", lines=8, chords_by_line=VERSE, range=VR))
    form.append(dict(section=f"Chorus {i}", kind="chorus", scale="E minor", lines=5, chords_by_line=CHORUS, range=CR))
form += [dict(section="Verse 3", kind="verse", scale="E minor", lines=8, chords_by_line=VERSE, range=VR),
         dict(section="Bridge", kind="bridge", scale="E minor", lines=8, chords_by_line=BRIDGE, range=BR),
         dict(section="Chorus 3", kind="chorus", scale="E minor", lines=6, chords_by_line=CHORUS3, range=CR),
         dict(section="Outro", kind="instrumental", scale="E minor", chords_by_bar=["Em"])]

time_ = lambda s, line: dict(section=s, line=line, word="time", lands=N(64), over="Em", where="the hook line's last word",
                             why="design 1: the hook climbs to 'time' and holds its open vowel; designs 2 and 5: E4, the home note")
aimed = [time_(s, l) for s in ("Chorus 1", "Chorus 2", "Chorus 3") for l in (1, 5)]   # choruses 2 and 3 copy Chorus 1; pinned in each so a line drawn fresh (712) keeps it
aimed += [dict(section="Chorus 3", line=6, word="perfect", lands=N(62), over="D", where="the song's last sung word",
               why="design 4: the last line breaks off on 'perfect', D4 over D, a step short of the home note 'time' would have given")]

SEC = [f["section"] for f in form]
CH = ["Chorus 1", "Chorus 2", "Chorus 3"]
players = [   # design 6 (A), NINES_PARTS.md's entry ladder
    dict(name="acoustic guitar", jobs=[
        dict(job="figure", sections=["Intro", "Verse 1", "Chorus 1", "Verse 2", "Chorus 2", "Verse 3", "Chorus 3"],
             options=dict(steps=["root", "fifth", "octave", "tenth", "octave", "fifth"], step_len=1, register=[40, 52]),
             note="design 3: fingerpicked, all six eighths, from the first bar"),
        dict(job="figure", sections=["Bridge"], lines=[5, 6, 7, 8], options=dict(steps=["root", "fifth", "octave", "tenth", "octave", "fifth"], step_len=1, register=[40, 52]),
             note="design 6: back in at 'so sing it ragged'")]),
    dict(name="frame drum", jobs=[
        dict(job="drums", sections=SEC, options=dict(genre="folk", kit={s: ["kick"] for s in SEC}, kick_on=[0, 3],
                                                    level={"Intro": 0.5, "Verse 1": 0.5, "Bridge": 0.6, "Chorus 3": 0.8, "Outro": 0.6}),
             note="design 3: the heartbeat on the two big beats of every bar, from the first bar; alone with the voice in the bridge's first half; twice alone at the end")]),
    dict(name="fiddle", jobs=[
        dict(job="answer", sections=["Chorus 1", "Verse 2", "Chorus 2", "Verse 3", "Chorus 3"], options=dict(n=2, displace=12, after_lead=True),
             note="design 6: from Chorus 1 the fiddle skips around his lines, answering once his note has ended (749.314); out for the bridge, back for the last chorus")]),
    dict(name="upright bass", jobs=[
        dict(job="root_held", sections=["Verse 2", "Chorus 2", "Verse 3", "Chorus 3"], options=dict(register=[28, 43]), note="design 6: from Verse 2"),
        dict(job="root_held", sections=["Bridge"], lines=[5, 6, 7, 8], options=dict(register=[28, 43]), note="design 6: back with the build")]),
    dict(name="tin whistle", jobs=[
        dict(job="answer", sections=["Chorus 2", "Chorus 3"], options=dict(n=2, displace=24, after_lead=True),
             note="design 6: in the choruses only, from Chorus 2, the whistle doubles the fiddle's answer an octave higher, after his note has ended; the last new part, near halfway (a held whistle note over the voice would be moved under it, 749.291 V1)")]),
]

design = dict(
    design_version=1, status="approved by the writer, 15 Dec 2026 (six answers, intake.py LOG)", song="Never Keep Perfect Time", number=71, lyric="songs/p81/lyric71.json",
    what_it_means="A creation myth from the writer's paper 'The Heartbeat of Spacetime', told by an old ballad-singer: the dark lay folded four ways round, and where the corners met a small thing woke and beat, caught and lost and caught again. That stumbling beat went into the fiddle, the drunkard's feet, the widow's breath. A heart that keeps perfect time is a dying one; the old ones hush the clocks. The song breaks off before its last word.",
    aim=dict(song="an old tale with a heartbeat under it, never quite even", by_section={"Bridge": "the hush, then the ragged build to the one peak", "Chorus 3": "fullest, then broken off"}),
    metre="6/8", unit="sixteenth (a bar = 36 ticks, 6 to an eighth)",
    voice=dict(singer="a clear high tenor, otherworldly, an old singer telling the tale", type="tenor", range=dict(low=N(50), top=N(66))),
    form=form, key={"start": "E minor", "turns": [], "note": "design 5: E minor"},
    tempo=[{"from": "start", "quarter": 90}], dynamics=[{"section": s, "mark": m} for s, m in
        [("Intro", "mp"), ("Verse 1", "mp"), ("Chorus 1", "mf"), ("Verse 2", "mf"), ("Chorus 2", "f"), ("Verse 3", "mf"), ("Bridge", "mp"), ("Chorus 3", "f"), ("Outro", "p")]],
    summit=dict(section="Bridge", line=7, word="farthest", pitch=N(66), once=True, hold={"hold_eighths": 2}, why="design 4: the one peak on 'far-' in 'the cracked bell carries farthest out', F#4, a step above 'time'; held at least a quarter (749.320) so the peak is not a sixteenth, as the smoke draw gave it (the design file's choice, said in PREDICTION_build1.md)"),
    line_ends="hold",      # design 3: each line's last word held (749.319)
    aimed=aimed, players=players, parts_mode="song",
    rules_followed=dict(NINES_PARTS={"1": "the fingerpicked guitar the bed; the frame drum and bass the floor; fiddle and whistle the colours",
                                      "2": "guitar and drum from bar 1; fiddle at Chorus 1; bass at Verse 2; whistle at Chorus 2, the last entry near halfway",
                                      "3": "each chorus fuller than its verse (fiddle at C1, whistle at C2 and C3)", "4": "the whistle in the choruses only",
                                      "5": "the bridge strips to drum and voice for its first half, a kind of change heard nowhere before, then builds back", "6": "the drum alone at the end, twice"},
                        departures="the song ends broken off, a line short of its home note, by design 4"),
)
json.dump(design, open(os.path.join(HERE, "design.json"), "w"), indent=1)
print("design.json written:", len(form), "sections,", sum(len(f.get("chords_by_line", [])) * 2 + len(f.get("chords_by_bar", [])) for f in form), "bars")
