"""make_plan.py: song 77's arrangement plan in players' words: the writer's design 6 (A), 14 Dec 12:53. No engine terms.
    python3 make_plan.py <record> plan.json"""
import sys, json
R = json.load(open(sys.argv[1])); E = {"pp": 0.45, "p": 0.55, "mp": 0.65, "mf": 0.75, "f": 0.85, "ff": 0.95}
dyn = {d["section"]: E[d["mark"]] for d in R["dynamics"]}
GT = "strummed, rolling in six"; DR = "a low drum on both big beats"; BA = "holding the low note under each chord"
FI = "answering her lines, an octave up, once she has finished each one"; WO = "singing 'carry what you can' with her, on her notes"
P = {"Intro": [["acoustic guitar", GT]],
     "Verse 1": [["acoustic guitar", GT + ", alone with the voice"]],
     "Chorus 1": [["acoustic guitar", GT], ["drums", DR + ", coming in"]],
     "Verse 2": [["acoustic guitar", GT], ["drums", DR], ["bass", BA + ", coming in"]],
     "Chorus 2": [["acoustic guitar", GT], ["drums", DR], ["bass", BA], ["fiddle", FI]],
     "Verse 3": [["acoustic guitar", GT], ["drums", DR + ", softer"], ["bass", BA]],
     "Chorus 3": [["acoustic guitar", GT], ["drums", DR], ["bass", BA], ["women singing", WO]],
     "Outro": [["acoustic guitar", "one chord, held under her last 'own'"], ["bass", "holding the C under her"]]}
secs = []; t = 0
for name, kind, bars in R["form"]:
    secs.append(dict(section=name, kind={"instrumental": "intro" if name == "Intro" else "outro"}.get(kind, kind), bars=[t + 1, t + bars], energy=dyn.get(name, 0.7), players=P[name])); t += bars
json.dump(dict(title=R["title"], genre="folk", sections=secs, stop=None), open(sys.argv[2], "w"), indent=1)
print(len(secs), "sections")
