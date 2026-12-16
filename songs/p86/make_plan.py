"""make_plan.py: song 76's arrangement plan in players' words: design 6 (the writer's A, 16 Dec 2026 09:46 ET). No engine terms.
    python3 make_plan.py <record> plan.json"""
import sys, json
R = json.load(open(sys.argv[1])); E = {"pp": 0.45, "p": 0.55, "mp": 0.65, "mf": 0.75, "f": 0.85, "ff": 0.95}
dyn = {d["section"]: E[d["mark"]] for d in R["dynamics"]}
GT = "fingerpicking all six eighths, steady as work at a bench"; CE = "holding the low note under each chord"
OR = "soft and low underneath, held chords"; FI = "answering her lines, high, once she has finished each one"
P = {"Intro": [["acoustic guitar", GT + ", alone"]],
     "Verse 1": [["acoustic guitar", GT + ", alone with the voice"]],
     "Verse 2": [["acoustic guitar", GT], ["cello", CE]],
     "Verse 3": [["acoustic guitar", GT + ", the cello gone: something missing"]],
     "Verse 4": [["acoustic guitar", GT], ["cello", CE + ", back"], ["pump organ", OR]],
     "Verse 5": [["acoustic guitar", GT], ["cello", CE], ["pump organ", OR], ["fiddle", FI + " (the turn: first heard as the girl draws the bow)"]],
     "Verse 6": [["acoustic guitar", GT], ["cello", CE], ["pump organ", OR], ["fiddle", FI]],
     "Outro": [["fiddle", "alone after her last word, playing the song on"]]}
secs = []; t = 0
for name, kind, bars in R["form"]:
    secs.append(dict(section=name, kind={"instrumental": "intro" if name == "Intro" else "outro"}.get(kind, kind), bars=[t + 1, t + bars], energy=dyn.get(name, 0.7), players=P[name])); t += bars
json.dump(dict(title=R["title"], genre="folk", sections=secs, stop=None), open(sys.argv[2], "w"), indent=1)
print(len(secs), "sections")
