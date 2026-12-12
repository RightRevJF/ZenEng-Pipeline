"""make_plan.py: song 70's arrangement plan for the songbook and the Nashville chart, in players' words: the writer's design 6
(intake.py LOG, 12 Dec 13:44). No engine terms: the songbook is for musicians.
    python3 make_plan.py <record> plan.json"""
import sys, json
R = json.load(open(sys.argv[1])); E = {"pp": 0.45, "p": 0.55, "mp": 0.65, "mf": 0.75, "f": 0.85, "ff": 0.95}
dyn = {d["section"]: E[d["mark"]] for d in R["dynamics"]}
SC = "stomp on 1, claps on 2 and 3"; D = SC + ", hats on the eighths"; D_FILL = " (a fill into the chorus)"
PAD = "a synth pad holding the chord"; SY = "a pulsing synth in eighths"; BS = "a root on every beat"; PN = "piano chords on every beat"
CR = "the crowd sings the chorus with her, an octave below, and 'oh-oh' after each line"; CR_B = "the crowd joins her from 'then the voice behind me starts'"
ST = "sustained chords"
P = {
 "Intro": [["drums", SC + ", alone"], ["synth pad", PAD]],
 "Verse 1": [["drums", D], ["synth pad", PAD], ["synth", SY], ["bass", BS]],
 "Pre-chorus 1": [["drums", D + D_FILL], ["synth pad", PAD], ["synth", SY], ["bass", BS], ["piano", PN]],
 "Chorus 1": [["drums", D], ["synth pad", PAD], ["synth", SY], ["bass", BS], ["piano", PN], ["crowd singers", CR]],
 "Verse 2": [["drums", D], ["synth pad", PAD], ["synth", SY], ["bass", BS], ["piano", PN]],
 "Pre-chorus 2": [["drums", D + D_FILL], ["synth pad", PAD], ["synth", SY], ["bass", BS], ["piano", PN]],
 "Chorus 2": [["drums", D], ["synth pad", PAD], ["synth", SY], ["bass", BS], ["piano", PN], ["crowd singers", CR], ["strings", ST]],
 "Bridge": [["drums", SC + ", from 'then the voice behind me starts'"], ["crowd singers", CR_B + "; before that the band is out and she sings alone"]],
 "Chorus 3": [["drums", SC + " only"], ["crowd singers", CR]],
 "Break": [],
 "Chorus 4": [["drums", D], ["synth pad", PAD], ["synth", SY], ["bass", BS], ["piano", PN], ["crowd singers", CR], ["strings", ST]],
 "Outro": [["drums", D], ["synth pad", PAD], ["bass", BS], ["strings", ST]],
}
secs = []; t = 0
for name, kind, bars in R["form"]:
    secs.append(dict(section=name, kind={"refrain": "chorus", "pre": "pre-chorus", "instrumental": "intro" if name == "Intro" else ("break" if name == "Break" else "outro")}.get(kind, kind),
                     bars=[t + 1, t + bars], energy=dyn.get(name, 0.7), players=P[name])); t += bars
json.dump(dict(title=R["title"], genre="pop", sections=secs, stop=None), open(sys.argv[2], "w"), indent=1)
print(len(secs), "sections")
