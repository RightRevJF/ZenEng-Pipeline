"""make_plan.py: song 74's arrangement plan in players' words: the writer's design 6 (intake.py LOG, 13 Dec 07:31). No engine terms.
    python3 make_plan.py <record> plan.json"""
import sys, json
R = json.load(open(sys.argv[1])); E = {"pp": 0.45, "p": 0.55, "mp": 0.65, "mf": 0.75, "f": 0.85, "ff": 0.95}
dyn = {d["section"]: E[d["mark"]] for d in R["dynamics"]}
GT = "picking the six eighths, gently"; CE = "holding the low note under each chord"; CE_B = "swelling slowly through the whole bridge"
PI = "chords on 1 and 4, soft"; FI = "answering his lines, an octave up, once he has finished each one"
P = {"Intro": [["acoustic guitar", GT + ", alone"]],
     "Verse 1": [["acoustic guitar", GT + ", alone with the voice"]],
     "Chorus 1": [["acoustic guitar", GT], ["cello", CE]],
     "Verse 2": [["acoustic guitar", GT], ["piano", PI]],
     "Chorus 2": [["acoustic guitar", GT], ["cello", CE], ["piano", PI], ["fiddle", FI]],
     "Bridge": [["acoustic guitar", GT], ["cello", CE_B]],
     "Chorus 3": [["acoustic guitar", GT + ", quieter"], ["cello", CE]],
     "Outro": [["acoustic guitar", GT + ", alone to the end"]]}
secs = []; t = 0
for name, kind, bars in R["form"]:
    secs.append(dict(section=name, kind={"refrain": "chorus", "instrumental": "intro" if name == "Intro" else "outro"}.get(kind, kind), bars=[t + 1, t + bars], energy=dyn.get(name, 0.7), players=P[name])); t += bars
json.dump(dict(title=R["title"], genre="folk", sections=secs, stop=None), open(sys.argv[2], "w"), indent=1)
print(len(secs), "sections")
