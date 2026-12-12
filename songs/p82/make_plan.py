"""make_plan.py: song 72's arrangement plan in players' words: the writer's design 6 (intake.py LOG, 12 Dec 18:35). No engine terms.
    python3 make_plan.py <record> plan.json"""
import sys, json
R = json.load(open(sys.argv[1])); E = {"pp": 0.45, "p": 0.55, "mp": 0.65, "mf": 0.75, "f": 0.85, "ff": 0.95}
dyn = {d["section"]: E[d["mark"]] for d in R["dynamics"]}
RF = "the dirty riff"; BG = "big chords on every beat"; BS = "doubling the riff"; DR = "the lurch: kick on 1, snare on 3"
OR = "holding the chords, the preacher"; OR_B = "building through the bridge"; RG = "chords on 1 and 3"
P = {"Intro": [["electric guitar", RF + ", alone"]],
     "Verse 1": [["electric guitar", RF], ["bass", BS], ["drums", DR]], "Chorus 1": [["electric guitar", BG], ["bass", BS], ["drums", DR], ["organ", OR]],
     "Verse 2": [["electric guitar", RF], ["bass", BS], ["drums", DR]], "Chorus 2": [["electric guitar", BG], ["bass", BS], ["drums", DR], ["organ", OR]],
     "Verse 3": [["electric guitar", RF], ["drums", DR]],
     "Bridge": [["electric guitar", RF], ["bass", BS], ["drums", DR], ["organ", OR_B], ["rhythm guitar", RG]],
     "Chorus 3": [["electric guitar", BG], ["bass", BS], ["drums", DR], ["organ", OR], ["rhythm guitar", RG]],
     "Outro": [["electric guitar", RF + ", alone"]]}
secs = []; t = 0
for name, kind, bars in R["form"]:
    secs.append(dict(section=name, kind={"refrain": "chorus", "instrumental": "intro" if name == "Intro" else "outro"}.get(kind, kind), bars=[t + 1, t + bars], energy=dyn.get(name, 0.7), players=P[name])); t += bars
json.dump(dict(title=R["title"], genre="rock", sections=secs, stop=None), open(sys.argv[2], "w"), indent=1)
print(len(secs), "sections")
