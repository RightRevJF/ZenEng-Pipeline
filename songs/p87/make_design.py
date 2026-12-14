"""make_design.py: writes songs/p87/design.json, song 77 "Carry What You Can", from the writer's six design answers (14 Dec 2026, 12:52 to 12:53 ET, intake.py LOG)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
N = lambda m: dict(midi=m, name=["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"][m % 12] + str(m // 12 - 1))
R = lambda lo, cap: dict(low=N(lo), cap=N(cap))

# design 5: A minor; the song ends lifted, on C major. 6/8; two bars a line, one chord a bar.
VERSE = [["Am", "C"], ["G", "Am"], ["Am", "C"], ["G", "Em"], ["F", "C"], ["G", "Am"], ["F", "C"], ["Em", "Am"]]
CHORUS = [["Am", "F"], ["C", "G"], ["Am", "F"], ["G", "Am"]]          # 'Car-' A4 over A minor, its root
CHORUS3 = [["Am", "F"], ["C", "G"], ["Am", "F"], ["G", "C"]]          # design 4 and 5: the last 'own' C5 over C major
VR, CR = R(57, 64), R(62, 67)   # design 2: verses A3 to E4 close to speech; the chorus about D4 to A4, its cap G4 under the 'Car-' pin so the cry stands alone

form = [dict(section="Intro", kind="instrumental", scale="A minor", chords_by_bar=["Am", "Am"])]
for i in (1, 2, 3):
    form.append(dict(section=f"Verse {i}", kind="verse", scale="A minor", lines=8, chords_by_line=VERSE, range=VR))
    form.append(dict(section=f"Chorus {i}", kind="chorus", scale="A minor", lines=4, chords_by_line=CHORUS3 if i == 3 else CHORUS, range=CR))
form.append(dict(section="Outro", kind="instrumental", scale="A minor", chords_by_bar=["C", "C"]))

car = lambda line: dict(section="Chorus 1", line=line, word="carry", lands=N(69), over="Am", where="the line's first stress",
                        why="design 1: the hook peaks on 'Car-', a cry at the top, 'what you can' falling away; design 2 and 5: A4, the home note an octave up")
aimed = [car(1), car(3)]   # the hook lines; Choruses 2 and 3 sing them to Chorus 1's tune

ALL = [f["section"] for f in form]
FROM_C1 = ALL[ALL.index("Chorus 1"):ALL.index("Outro")]
players = [   # design 6 (A), NINES_PARTS.md's entry ladder
    dict(name="acoustic guitar", jobs=[
        dict(job="chord_on_beats", sections=ALL[:-1], options=dict(beats=[0, 1, 2, 3, 4, 5], low=48, n=4),
             note="design 3 and 6: strummed, rolling in six, every eighth (build 2; build 1 struck four of the six), from the first bar; alone in Verse 1"),
        dict(job="chord_on_beats", sections=["Outro"], options=dict(beats=[0], low=48, n=4),
             note="design 6: one chord held under her last 'own'")]),
    dict(name="drums", jobs=[
        dict(job="drums", sections=FROM_C1, options=dict(genre="folk", kit={s: ["kick"] for s in FROM_C1},
                                                         level={"Chorus 1": 0.6, "Verse 2": 0.55, "Chorus 2": 0.7, "Verse 3": 0.55, "Chorus 3": 0.8}, kick_on=[0, 3]),
             note="design 3 and 6: a low drum on both big beats (749.315) from Chorus 1, staying to the end of the last chorus")]),
    dict(name="bass", jobs=[
        dict(job="root_held", sections=ALL[ALL.index("Verse 2"):], options=dict(register=[33, 45]), note="design 6: the bass from Verse 2, holding through the last chord")]),
    dict(name="fiddle", jobs=[
        dict(job="answer", sections=["Chorus 2"], options=dict(n=2, displace=12, after_lead=True),
             note="design 6: the fiddle answers her lines in Chorus 2, after her note has ended (749.314)")]),
    dict(name="women singing", jobs=[
        dict(job="sing", sections=["Chorus 3"], options=dict(source=dict(section="Chorus 3", lines=[1, 3]), displace=0),
             note="design 6: a few women of the night shift sing 'carry what you can' with her, on her notes")]),
]

design = dict(
    design_version=1, status="approved by the writer, 14 Dec 2026 (six answers, intake.py LOG)", song="Carry What You Can", number=77, lyric="songs/p87/lyric77.json",
    what_it_means="A woman from the night shift tells of the spring the river took the mill. The owner came at daybreak and carried out his ledgers; the night shift carried each other, and seven drowned. The last chorus turns: he carried out his books; we carried out our own.",
    aim=dict(song="urgent, then grieving, then defiant", by_section={"Chorus 3": "the turn, sung out"}),
    metre="6/8", unit="sixteenth (a bar = 36 ticks, 6 to an eighth)",
    voice=dict(singer="a woman from the night shift, telling it plainly", type="alto", range=dict(low=N(57), top=N(72))),
    form=form, key={"start": "A minor", "turns": [], "note": "design 5: A minor, the last chord C major"},
    tempo=[{"from": "start", "quarter": 99}], dynamics=[{"section": s, "mark": m} for s, m in
        [("Intro", "mp"), ("Verse 1", "mp"), ("Chorus 1", "mf"), ("Verse 2", "mf"), ("Chorus 2", "f"), ("Verse 3", "mp"), ("Chorus 3", "f"), ("Outro", "mf")]],
    summit=dict(section="Chorus 3", line=4, word="own", pitch=N(72), once=True, why="design 4: the one peak on 'own' in 'we carried out our own', C5, held; the song ends there"),
    aimed=aimed, fresh=[], players=players, parts_mode="song",
    rules_followed=dict(NINES_PARTS={"1": "the strummed guitar the bed; drum and bass the floor; fiddle and the women the colours",
                                      "2": "guitar from bar 1; drum at C1; bass at V2; fiddle at C2; the women at C3",
                                      "3": "each chorus fuller than its verse (the drum, the fiddle, the women)", "4": "the fiddle in Chorus 2 only",
                                      "5": "Verse 3 drops to mp for the owner's verse before the last chorus turns", "6": "the end holds one chord under 'own'"},
                        departures="the song ends on C major, lifted, not on its home chord"),
)
json.dump(design, open(os.path.join(HERE, "design.json"), "w"), indent=1)
print("design.json written:", len(form), "sections,", sum(len(f.get("chords_by_line", [])) * 2 + len(f.get("chords_by_bar", [])) for f in form), "bars")
