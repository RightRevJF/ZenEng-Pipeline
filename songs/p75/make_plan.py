"""make_plan.py: song 65's arrangement plan for the songbook and the Nashville chart, in players' words. It is the writer's design 6
(intake.py LOG, 12 Dec 08:18) as the record plays it (design.json players). No engine terms: the songbook is for musicians.
    python3 make_plan.py <record> plan.json"""
import sys, json
R = json.load(open(sys.argv[1])); E = {"pp": 0.45, "p": 0.55, "mp": 0.65, "mf": 0.75, "f": 0.85, "ff": 0.95}
dyn = {d["section"]: E[d["mark"]] for d in R["dynamics"]}
D = "four on the floor: kick on every beat, claps or snare on 2 and 4, hats on the eighths (open on the 'and')"
D_LOW = "down low: keep the kick, everything else soft"; D_FILL = " (a fill into the chorus)"
BS = "octave bounce in eighths: root, octave, root, octave"
GT = "chopped chords on the off-beats, short and bright"
EP = "electric piano chords on beat 1 and the 'and' of 2 and of 3"; EP_TAG = "electric piano, held chords, alone with the voice"
BV_C = "answer each line: 'all things'"; BV_B = "answer each line: 'hold on' (stack in, one voice a line if you have three)"; BV_T = "one last 'all things'"
ST = "strings, sustained chords"; ST_SW = "strings swell back in, a little more each bar"
P = {
 "Intro": [["drums", D], ["bass", BS]],
 "Verse 1": [["drums", D], ["bass", BS], ["guitar", GT]],
 "Pre-chorus 1": [["drums", D + D_FILL], ["bass", BS], ["guitar", GT], ["electric piano", EP]],
 "Chorus 1": [["drums", D], ["bass", BS], ["guitar", GT], ["electric piano", EP], ["backing singers", BV_C]],
 "Verse 2": [["drums", D], ["bass", BS], ["guitar", GT], ["electric piano", EP]],
 "Pre-chorus 2": [["drums", D + D_FILL], ["bass", BS], ["guitar", GT], ["electric piano", EP]],
 "Chorus 2": [["drums", D], ["bass", BS], ["guitar", GT], ["electric piano", EP], ["backing singers", BV_C], ["strings", ST]],
 "Bridge": [["drums", D_LOW + D_FILL], ["bass", BS], ["backing singers", BV_B], ["strings", ST_SW]],
 "Chorus 3": [["drums", D], ["bass", BS], ["guitar", GT], ["electric piano", EP], ["backing singers", BV_C], ["strings", ST]],
 "Tag": [["electric piano", EP_TAG], ["backing singers", BV_T]],
 "Outro": [["electric piano", EP_TAG]],
}
secs = []; t = 0
for name, kind, bars in R["form"]:
    secs.append(dict(section=name, kind={"refrain": "chorus", "pre": "pre-chorus", "instrumental": "intro" if name == "Intro" else "outro"}.get(kind, kind), bars=[t + 1, t + bars], energy=dyn.get(name, 0.7), players=P[name])); t += bars
json.dump(dict(title=R["title"], genre="disco", sections=secs, stop=None), open(sys.argv[2], "w"), indent=1)
print(len(secs), "sections")
