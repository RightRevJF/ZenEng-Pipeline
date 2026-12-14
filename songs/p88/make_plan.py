"""make_plan.py: song 78's arrangement plan in players' words: the writer's design 6 (A), 14 Dec 18:31. No engine terms.
    python3 make_plan.py <record> plan.json"""
import sys, json
R = json.load(open(sys.argv[1])); E = {"pp": 0.45, "p": 0.55, "mp": 0.65, "mf": 0.75, "f": 0.85, "ff": 0.95}
dyn = {d["section"]: E[d["mark"]] for d in R["dynamics"]}
GT = "strummed, every eighth, a dance in six"; FI = "answering his lines, an octave up, once he has finished each one"; BA = "holding the low note under each chord"; DR = "a stomping foot on both big beats"
P = {"Intro": [["acoustic guitar", GT]],
     "Verse 1": [["acoustic guitar", GT + ", alone with the voice"]],
     "Chorus 1": [["acoustic guitar", GT], ["fiddle", FI + ", coming in"]],
     "Verse 2": [["acoustic guitar", GT], ["bass", BA + ", coming in"], ["drums", DR + ", coming in"]],
     "Chorus 2": [["acoustic guitar", GT], ["fiddle", FI], ["bass", BA], ["drums", DR]],
     "Verse 3": [["acoustic guitar", GT], ["bass", BA], ["drums", DR]],
     "Chorus 3": [["acoustic guitar", GT], ["fiddle", FI], ["bass", BA], ["drums", DR], ["neighbours singing", "the whole room singing the last chorus with him"]],
     "Outro": [["fiddle", "the last dance phrase, alone"]]}
secs = []; t = 0
for name, kind, bars in R["form"]:
    secs.append(dict(section=name, kind={"instrumental": "intro" if name == "Intro" else "outro"}.get(kind, kind), bars=[t + 1, t + bars], energy=dyn.get(name, 0.7), players=P[name])); t += bars
json.dump(dict(title=R["title"], genre="folk", sections=secs, stop=None), open(sys.argv[2], "w"), indent=1)
print(len(secs), "sections")
