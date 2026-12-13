"""make_design.py: writes songs/p84/design.json, song 74 "The One I Let Go", from the writer's six design answers of 13 Dec 2026
(intake.py LOG, 07:27 to 07:31 ET). Each entry says which answer gave it."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
N = lambda m: dict(midi=m, name=["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"][m % 12] + str(m // 12 - 1))
R = lambda lo, cap: dict(low=N(lo), cap=N(cap))

# design 5: D major. 6/8; two bars a line, one chord a bar.
VERSE = [["D", "Bm"], ["G", "A"]] * 4
CHORUS = [["G", "D"], ["Bm", "A"], ["G", "D"], ["Em", "A"], ["G", "D"]]      # design 1 and 5: 'go' on E4 over D, the ninth, unresolved
BRIDGE = [["Bm", "G"], ["D", "A"], ["Bm", "G"], ["D", "A"], ["G", "D"], ["Em", "A"]]   # design 4: 'seen' on F#4 over D
VR, CR, BR, CR3 = R(50, 57), R(55, 62), R(50, 61), R(50, 62)     # build 2: the bridge cap 61 (build 1: 64; its first line began on 62)
# design 2: verses D3 to A3, low-middle and quiet; the chorus lifts about a fifth, 'go' on E4 above its cap (D4);
# design 4: the bridge climbs line by line to 'seen' F#4, the summit (above its cap, 749.286b); the last 'go' low on D3, drawn fresh (749.316)

form = [dict(section="Intro", kind="instrumental", scale="D major", chords_by_bar=["D", "D"]),
        dict(section="Verse 1", kind="verse", scale="D major", lines=8, chords_by_line=VERSE, range=VR),
        dict(section="Chorus 1", kind="refrain", scale="D major", lines=5, chords_by_line=CHORUS, range=CR),
        dict(section="Verse 2", kind="verse", scale="D major", lines=8, chords_by_line=VERSE, range=VR),
        dict(section="Chorus 2", kind="refrain", scale="D major", lines=5, chords_by_line=CHORUS, range=CR),
        dict(section="Bridge", kind="bridge", scale="D major", lines=6, chords_by_line=BRIDGE, range=BR),
        dict(section="Chorus 3", kind="refrain", scale="D major", lines=5, chords_by_line=CHORUS, range=CR3),
        dict(section="Outro", kind="instrumental", scale="D major", chords_by_bar=["D", "D"])]

go = lambda sec, line, m, why: dict(section=sec, line=line, word="go", lands=N(m), over="D", where="the line's top" if m == 64 else "the song's last syllable", why=why)
aimed = [go("Chorus 1", 1, 64, "design 1: the hook's top on 'go', held; design 2 and 5: E4 over D, unresolved"),
         go("Chorus 1", 5, 64, "design 1: the hook's top on 'go' where it returns"),
         go("Chorus 3", 5, 50, "design 4: the final 'the one I let go' low, his voice nearly gone, home on D3")]
bl = lambda line, word, m, why: dict(section="Bridge", line=line, word=word, lands=N(m), over="", where="the line's last stressed word", why=why)
CLIMB = "design 4: the bridge climbs a line at a time (build 2; build 1 had no pin for it and began high)"
aimed += [bl(1, "me", 52, CLIMB), bl(2, "did", 54, CLIMB), bl(3, "year", 57, CLIMB), bl(4, "glass", 59, CLIMB),
          bl(6, "word", 54, "design 4: 'and never says a word' falls away soft")]
fresh = [dict(section="Chorus 3", line=5, why="design 4: the last line sung low, unlike the hook it repeats; drawn fresh (749.316)")]

players = [   # design 6 (A), NINES_PARTS.md's entry ladder
    dict(name="acoustic guitar", jobs=[
        dict(job="figure", sections=[f["section"] for f in form], options=dict(steps=["root", "fifth", "octave", "tenth", "octave", "fifth"], step_len=1, register=[38, 50]),
             note="design 3 and 6: fingerpicked eighths rocking in six, from the first bar to the last; the guitar alone at the start, in the bridge's first lines and at the end")]),
    dict(name="cello", jobs=[
        dict(job="root_held", sections=["Chorus 1", "Chorus 2", "Chorus 3"], options=dict(register=[36, 48]), note="design 6: long low notes under him from Chorus 1"),
        dict(job="swell", sections=["Bridge"], options=dict(low=43, n=1, step=4), note="design 6: the cello swells in through the bridge toward 'seen'")]),
    dict(name="piano", jobs=[
        dict(job="chord_on_beats", sections=["Verse 2", "Chorus 2"], options=dict(beats=[0, 3], low=55, n=3), note="design 6: soft piano on the big beats from Verse 2")]),
    dict(name="fiddle", jobs=[
        dict(job="answer", sections=["Chorus 2"], options=dict(n=2, displace=12, after_lead=True), note="design 6: the fiddle answers after his lines in Chorus 2, once his note has ended (749.314)")]),
]

design = dict(
    design_version=1, status="approved by the writer, 13 Dec 2026 (six answers, intake.py LOG)", song="The One I Let Go", number=74, lyric="songs/p84/lyric74.json",
    what_it_means="Twenty winters with a good wife, and the other one he let go that spring still bends the road past the mill. He writes it every year in frost on the glass; his wife has seen it there and never says a word.",
    aim=dict(song="tender, worn", by_section={"Bridge": "close to tears"}),
    metre="6/8", unit="sixteenth (a bar = 36 ticks, 6 to an eighth)",
    voice=dict(singer="a soft high tenor, close to tears on the bridge", type="tenor", range=dict(low=N(48), top=N(69))),
    form=form, key={"start": "D major", "turns": [], "note": "design 5: D major"},
    tempo=[{"from": "start", "quarter": 81}], dynamics=[{"section": s, "mark": m} for s, m in
        [("Intro", "p"), ("Verse 1", "p"), ("Chorus 1", "mp"), ("Verse 2", "mp"), ("Chorus 2", "mf"), ("Bridge", "mp"), ("Chorus 3", "p"), ("Outro", "pp")]],
    summit=dict(section="Bridge", line=5, word="seen", pitch=N(66), once=True, why="design 4: the peak on 'seen' in 'and my wife has seen it there', one step above 'go' (F#4 over D)"),
    aimed=aimed, fresh=fresh, players=players, parts_mode="song",
    rules_followed=dict(NINES_PARTS={"1": "the fingerpicked guitar the bed; cello and piano the floor and colour; the fiddle the answer",
                                      "2": "guitar from bar 1; cello at C1; piano at V2; fiddle at C2 (the last new part, near halfway)",
                                      "3": "each chorus fuller than its verse", "4": "the fiddle in Chorus 2 alone",
                                      "5": "the bridge drops back to the guitar, the cello swelling in", "6": "the last chorus guitar and cello, quieter; the guitar alone at the end"},
                        departures="the cello swells across the whole bridge, not from 'seen' alone (the swell job runs by section)"),
)
json.dump(design, open(os.path.join(HERE, "design.json"), "w"), indent=1)
print("design.json written:", len(form), "sections,", sum(len(f.get("chords_by_line", [])) * 2 + len(f.get("chords_by_bar", [])) for f in form), "bars")
