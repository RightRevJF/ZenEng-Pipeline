"""make_plan.py: song 69's arrangement plan in players' words: the writer's design 6 (intake.py LOG, 12 Dec 16:59). No engine terms.
    python3 make_plan.py <record> plan.json"""
import sys, json
R = json.load(open(sys.argv[1])); E = {"pp": 0.45, "p": 0.55, "mp": 0.65, "mf": 0.75, "f": 0.85, "ff": 0.95}
dyn = {d["section"]: E[d["mark"]] for d in R["dynamics"]}
GT = "fingerpicked eighths, one-two-three four-five-six"; HM = "answer his lines with his last notes, an octave up"
BS = "upright bass, held roots"; KK = "a soft kick"; ST = "strummed on the big beats"; MEN = "the men from the line sing with him, his notes"
P = {"Intro": [["acoustic guitar", GT]], "Verse 1": [["acoustic guitar", GT]], "Chorus 1": [["acoustic guitar", GT], ["harmonica", HM]],
     "Verse 2": [["acoustic guitar", GT], ["upright bass", BS], ["drums", KK]],
     "Chorus 2": [["acoustic guitar", GT], ["harmonica", HM], ["upright bass", BS], ["drums", KK], ["strummed guitar", ST]],
     "Verse 3": [["acoustic guitar", GT], ["upright bass", BS]],
     "Bridge": [["acoustic guitar", GT], ["upright bass", BS], ["drums", KK + ", building"], ["strummed guitar", ST]],
     "Final chorus": [["acoustic guitar", GT], ["upright bass", BS], ["drums", KK], ["strummed guitar", ST], ["men singing", MEN]],
     "Outro": [["acoustic guitar", GT + ", alone"]]}
secs = []; t = 0
for name, kind, bars in R["form"]:
    secs.append(dict(section=name, kind={"refrain": "chorus", "instrumental": "intro" if name == "Intro" else "outro"}.get(kind, kind), bars=[t + 1, t + bars], energy=dyn.get(name, 0.7), players=P[name])); t += bars
json.dump(dict(title=R["title"], genre="folk", sections=secs, stop=None), open(sys.argv[2], "w"), indent=1)
print(len(secs), "sections")
