"""make_design.py: writes songs/p80/design.json, song 70 "Strangers Till the Chorus", from the writer's six design answers of 12 Dec 2026
(intake.py LOG, 13:35 to 13:44 ET). It replaces the proposer's draft (not approved, not in the route's form). Each entry says which answer gave it."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
N = lambda m: dict(midi=m, name=["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"][m % 12] + str(m // 12 - 1))
R = lambda lo, cap: dict(low=N(lo), cap=N(cap))

# design 5: G major, A major for the last chorus. 3/4; two bars a line, one chord a bar.
VERSE = [["G", "D"], ["Em", "C"]] * 4
PRE = [["C", "D"], ["Em", "D"], ["C", "D"], ["Am", "D"]]                       # design 2: the pre-chorus climbs, ends on D into the chorus
CHORUS = [["G", "Em"], ["C", "D"], ["G", "Em"], ["C", "D"], ["G", "Em"], ["C", "G"]]          # design 1 and 5: 'stran-' on B4, a tone of G and of Em
CHORUS_A = [["A", "F#m"], ["D", "E"], ["A", "F#m"], ["D", "E"], ["A", "F#m"], ["D", "A"]]    # design 4 and 5: the last chorus a whole step up
BRIDGE = [["Em", "C"], ["G", "D"], ["Em", "C"], ["G", "D"], ["Em", "C"], ["G", "D"], ["C", "D"], ["Am", "D"]]
VR, PR, CR, BR, C4R = R(57, 64), R(59, 67), R(62, 69), R(57, 66), R(64, 71)
# design 2: verses A3 to E4, low-middle and talky; the pre-chorus climbs (B3 to G4); the chorus lifts about a fifth, 'stran-' on B4 above its cap (A4);
# design 4: Chorus 4 in A, 'stran-' on C#5 the song's peak (above its section's cap B4, 749.286b); the bridge low, voice alone, then the crowd

form = [dict(section="Intro", kind="instrumental", scale="G major", chords_by_bar=["G", "G", "Em", "D"]),
        dict(section="Verse 1", kind="verse", scale="G major", lines=8, chords_by_line=VERSE, range=VR),
        dict(section="Pre-chorus 1", kind="pre", scale="G major", lines=4, chords_by_line=PRE, range=PR),
        dict(section="Chorus 1", kind="refrain", scale="G major", lines=6, chords_by_line=CHORUS, range=CR),
        dict(section="Verse 2", kind="verse", scale="G major", lines=8, chords_by_line=VERSE, range=VR),
        dict(section="Pre-chorus 2", kind="pre", scale="G major", lines=4, chords_by_line=PRE, range=PR),
        dict(section="Chorus 2", kind="refrain", scale="G major", lines=6, chords_by_line=CHORUS, range=CR),
        dict(section="Bridge", kind="bridge", scale="G major", lines=8, chords_by_line=BRIDGE, range=BR),
        dict(section="Chorus 3", kind="refrain", scale="G major", lines=6, chords_by_line=CHORUS, range=CR),
        dict(section="Break", kind="instrumental", scale="A major", chords_by_bar=["E"]),
        dict(section="Chorus 4", kind="refrain", scale="A major", lines=6, chords_by_line=CHORUS_A, range=C4R),
        dict(section="Outro", kind="instrumental", scale="A major", chords_by_bar=["D", "A"])]

stran = lambda sec, line, m, why: dict(section=sec, line=line, word="strangers", lands=N(m), over="G or Em (B is a tone of both)" if m == 71 else "A or F#m", where="the line's top", why=why)
aimed = [stran("Chorus 1", 1, 71, "design 1: the hook's top on 'stran-'; design 2 and 5: B4, the third of G"),
         stran("Chorus 1", 5, 71, "design 1: the hook's top on 'stran-' where the hook returns"),
         dict(section="Chorus 4", line=6, word="anywhere", lands=N(69), over="D", where="the song's last stressed syllable",
              why="design 4: ends home on 'anywhere' (A4, the new tonic)")]

ALL = [f["section"] for f in form]
BAND_OUT = {"Bridge", "Chorus 3", "Break"}
CH = ["Chorus 1", "Chorus 2", "Chorus 3", "Chorus 4"]
crowd_jobs = [dict(job="sing", sections=[c], options=dict(source=dict(section=c, lines=[1, 2, 3, 4, 5, 6]), displace=-12),
                   note="design 6: the crowd sings the chorus with her, an octave below") for c in CH]
crowd_jobs += [dict(job="sing", sections=["Bridge"], options=dict(source=dict(section="Bridge", lines=[5, 6, 7, 8]), displace=-12),
                    note="design 4 and 6: 'then the voice behind me starts': the crowd joins her for the bridge's last four lines"),
               dict(job="answer", sections=CH, options=dict(n=2, displace=0, sung=True),
                    note="design 6: the crowd's 'oh-oh' after each chorus line, on her last two notes")]
players = [   # design 6 (A), NINES_PARTS.md's entry ladder
    dict(name="drums", jobs=[
        dict(job="drums", sections=[s for s in ALL if s != "Break"],
             options=dict(genre="pop", kit={"Intro": ["kick", "snare"], "Bridge": ["kick", "snare"], "Chorus 3": ["kick", "snare"]}, from_line={"Bridge": 5}, level={"Intro": 0.8, "Verse 1": 0.8, "Verse 2": 0.8},
                          fills_before=["Chorus 1", "Chorus 2"]),
             note="design 3: the stomp on 1 and the claps on 2 and 3 (the route's 3/4 bar: kick on the first beat, snare on the others); "
                  "design 6: stomps and claps alone in the intro and in Chorus 3; in the bridge from line 5 ('then the voice behind me starts', 749.309b); out for the silent bar")]),
    dict(name="synth pad", jobs=[
        dict(job="pad", sections=[s for s in ALL if s not in BAND_OUT], options=dict(low=55, n=3), note="design 6: the synth pad from the intro")]),
    dict(name="synth", jobs=[
        dict(job="figure", sections=[s for s in ALL[1:] if s not in BAND_OUT and s != "Outro"], options=dict(steps=["root", "fifth", "octave", "fifth", "root", "fifth"], step_len=1, register=[50, 62]),
             note="design 6: the pulsing synth in eighths from Verse 1")]),
    dict(name="bass", jobs=[
        dict(job="figure", sections=[s for s in ALL[1:] if s not in BAND_OUT], options=dict(steps=["root", "root", "root"], step_len=2, register=[36, 48]),
             note="design 6: bass from Verse 1, a root on every beat")]),
    dict(name="piano", jobs=[
        dict(job="chord_on_beats", sections=["Pre-chorus 1", "Chorus 1", "Verse 2", "Pre-chorus 2", "Chorus 2", "Chorus 4"], options=dict(beats=[0, 2, 4], low=55, n=3),
             note="design 6: piano chords on the beat from the first pre-chorus")]),
    dict(name="crowd singers", jobs=crowd_jobs),
    dict(name="strings", jobs=[
        dict(job="pad", sections=["Chorus 2", "Chorus 4", "Outro"], options=dict(low=62, n=2), note="design 6: the last new sound, at Chorus 2")]),
]

design = dict(
    design_version=1, status="approved by the writer, 12 Dec 2026 (six answers, intake.py LOG)", song="Strangers Till the Chorus", number=70, lyric="songs/p80/lyric70.json",
    what_it_means="She came alone to a show she bought two tickets for. The right song comes on and a room of strangers becomes one voice; when the band cuts out, the crowd carries it, and the band comes back a step higher.",
    aim=dict(song="euphoric", by_section={"Bridge": "awe"}),
    metre="3/4", unit="sixteenth (a bar = 36 ticks, 12 to a quarter)",
    voice=dict(singer="a woman who came alone, then one voice among thousands", type="alto", range=dict(low=N(55), top=N(73))),
    form=form, key={"start": "G major", "turns": [{"at": {"section": "Chorus 4", "line": 1}, "to": "A major", "how": "a whole step up, after the silent bar"}],
                    "note": "design 5: G major; design 4: A major for the last chorus"},
    tempo=[{"from": "start", "quarter": 150}], dynamics=[{"section": s, "mark": m} for s, m in
        [("Intro", "mf"), ("Verse 1", "mf"), ("Pre-chorus 1", "f"), ("Chorus 1", "f"), ("Verse 2", "mf"), ("Pre-chorus 2", "f"), ("Chorus 2", "f"),
         ("Bridge", "p"), ("Chorus 3", "f"), ("Chorus 4", "ff"), ("Outro", "f")]],
    summit=dict(section="Chorus 4", line=1, word="strangers", pitch=N(73), once=True, why="design 4: the song's peak on 'stran-' in the last chorus, a whole step up (C#5 over A)"),
    aimed=aimed, players=players, parts_mode="song",
    rules_followed=dict(NINES_PARTS={"1": "drums, bass and pad the floor; synth pulse and piano the motion; crowd and strings the colours",
                                      "2": "stomps, claps and pad at the intro; synth and bass at V1; piano at PC1; crowd at C1; strings at C2 (the last new part)",
                                      "3": "each chorus fuller than its pre-chorus (the crowd, then strings)", "4": "strings in the choruses, out of the verses",
                                      "5": "the bridge strips to her voice, then the crowd joins; Chorus 3 the crowd and claps only; a silent bar; the last chorus everything, a step up",
                                      "6": "the end holds: the crowd and the band on 'anywhere'"},
                        departures="none (the bridge's claps from line 5 by 749.309b)"),
)
json.dump(design, open(os.path.join(HERE, "design.json"), "w"), indent=1)
print("design.json written:", len(form), "sections,", sum(len(f.get("chords_by_line", [])) * 2 + len(f.get("chords_by_bar", [])) for f in form), "bars")
