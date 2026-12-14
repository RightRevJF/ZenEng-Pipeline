"""make_plan.py: song 75's arrangement plan in players' words: the writer's design 6 (A), 14 Dec 14:42. No engine terms.
    python3 make_plan.py <record> plan.json"""
import sys, json
R = json.load(open(sys.argv[1])); E = {"pp": 0.45, "p": 0.55, "mp": 0.65, "mf": 0.75, "f": 0.85, "ff": 0.95}
dyn = {d["section"]: E[d["mark"]] for d in R["dynamics"]}
GT = "picking the six eighths, flowing"; CE = "holding the low note under each chord"; CE5 = "swelling slowly under the rise to 'name'"; PI = "chords on 1 and 4, soft"
P = {"Intro": [["acoustic guitar", GT + ", alone"]],
     "Verse 1": [["acoustic guitar", GT + ", alone with the voice"]],
     "Verse 2": [["acoustic guitar", GT + ", alone with the voice"]],
     "Verse 3": [["acoustic guitar", GT + ", a whole step up"], ["cello", CE + ", coming in"]],
     "Verse 4": [["acoustic guitar", GT], ["cello", CE], ["piano", PI + ", coming in"]],
     "Turn": [["acoustic guitar", GT + ", alone with the voice, quiet"]],
     "Verse 5": [["acoustic guitar", GT + ", a whole step up again"], ["cello", CE5], ["piano", PI]],
     "Outro": [["acoustic guitar", GT + ", alone to the end"]]}
secs = []; t = 0
for name, kind, bars in R["form"]:
    secs.append(dict(section=name, kind={"instrumental": "intro" if name == "Intro" else "outro"}.get(kind, kind), bars=[t + 1, t + bars], energy=dyn.get(name, 0.7), players=P[name])); t += bars
json.dump(dict(title=R["title"], genre="folk", sections=secs, stop=None), open(sys.argv[2], "w"), indent=1)
print(len(secs), "sections")
