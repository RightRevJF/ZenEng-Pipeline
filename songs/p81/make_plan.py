"""make_plan.py: song 71's arrangement plan in players' words: design 6 (the writer's A, 15 Dec 2026 19:23 ET). No engine terms.
    python3 make_plan.py <record> plan.json"""
import sys, json
R = json.load(open(sys.argv[1])); E = {"pp": 0.45, "p": 0.55, "mp": 0.65, "mf": 0.75, "f": 0.85, "ff": 0.95}
dyn = {d["section"]: E[d["mark"]] for d in R["dynamics"]}
GT = "fingerpicking all six eighths"; DR = "a heartbeat on the two big beats of every bar"; FI = "skipping around his lines, answering once he has finished each one"
BA = "holding the low note under each chord"; WH = "answering high, an octave above the fiddle, once he has finished each line"
P = {"Intro": [["acoustic guitar", GT], ["frame drum", DR]],
     "Verse 1": [["acoustic guitar", GT], ["frame drum", DR]],
     "Chorus 1": [["acoustic guitar", GT], ["frame drum", DR], ["fiddle", FI + " (enters)"]],
     "Verse 2": [["acoustic guitar", GT], ["frame drum", DR], ["fiddle", FI], ["upright bass", BA + " (enters)"]],
     "Chorus 2": [["acoustic guitar", GT], ["frame drum", DR], ["fiddle", FI], ["upright bass", BA], ["tin whistle", WH + " (enters; choruses only)"]],
     "Verse 3": [["acoustic guitar", GT], ["frame drum", DR], ["fiddle", FI], ["upright bass", BA]],
     "Bridge": [["frame drum", DR + ", alone with the voice for the first four lines"], ["acoustic guitar", GT + ", back in at 'so sing it ragged'"], ["upright bass", BA + ", back in at 'so sing it ragged'"]],
     "Chorus 3": [["acoustic guitar", GT], ["frame drum", DR], ["fiddle", FI], ["upright bass", BA], ["tin whistle", WH]],
     "Outro": [["frame drum", "everyone stops on 'perfect'; the drum beats twice alone, then silence"]]}
secs = []; t = 0
for name, kind, bars in R["form"]:
    secs.append(dict(section=name, kind={"instrumental": "intro" if name == "Intro" else "outro"}.get(kind, kind), bars=[t + 1, t + bars], energy=dyn.get(name, 0.7), players=P[name])); t += bars
json.dump(dict(title=R["title"], genre="folk", sections=secs, stop=None), open(sys.argv[2], "w"), indent=1)
print(len(secs), "sections")
