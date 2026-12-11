"""make_plan.py: song 67's arrangement plan for the songbook and the Nashville chart, in players' words. It is the writer's design 6
(intake.py LOG, 13:30), as the record plays it (design.json players; parts.json drums). No engine terms: the songbook is for musicians.
    python3 make_plan.py lyric67.design6.song.json plan.json"""
import sys, json
R = json.load(open(sys.argv[1])); E = {"pp": 0.45, "p": 0.55, "mp": 0.65, "mf": 0.75, "f": 0.85}
dyn = {d["section"]: E[d["mark"]] for d in R["dynamics"]}
G_PICK = "picked quarter notes through each chord (root, fifth, octave, tenth), lots of reverb: the bed"
G_STRUM = "strummed, a little more each chorus"; G_FULL = "strummed on every eighth: the fullest the guitar gets"
PAD = "a faint synth pad holding the chord, under everything"
B_HELD = "held roots, a whole note or half note at a time"; B_LOW = "held roots, down in the low octave"
P_ANS = "soft chords on beats 1 and 3, under the voice's held line ends"; P_CH = "soft chords on the beats"
S_PAD = "soft sustained chords, choruses only"; S_LAST = "sustained, the last thing heard"
D_IN = "brushes or soft sticks: kick, snare, eighth-note hats"; D_LIGHT = "back in, lighter: snare softer"; D_FULL = "the fullest groove of the song"
P = {
 "Intro": [["guitar", G_PICK], ["pad", PAD]],
 "Verse 1": [["guitar", G_PICK], ["pad", PAD]],
 "Chorus 1": [["guitar", G_STRUM], ["pad", PAD], ["bass", B_HELD], ["drums", D_IN]],
 "Verse 2": [["guitar", G_PICK], ["pad", PAD], ["bass", B_HELD], ["piano", P_ANS], ["drums", D_IN]],
 "Chorus 2": [["guitar", G_STRUM], ["pad", PAD], ["bass", B_HELD], ["piano", P_CH], ["strings", S_PAD], ["drums", D_IN]],
 "Bridge": [["pad", PAD], ["piano", P_CH]],
 "Verse 3": [["guitar", G_PICK], ["pad", PAD], ["bass", B_HELD], ["piano", P_ANS], ["drums", D_LIGHT]],
 "Chorus 3": [["guitar", G_FULL], ["pad", PAD], ["bass", B_HELD], ["piano", P_CH], ["strings", S_PAD], ["drums", D_FULL]],
 "Tag": [["guitar", G_PICK], ["pad", PAD], ["bass", B_LOW], ["strings", S_LAST]],
 "Outro": [["guitar", G_PICK], ["pad", PAD], ["bass", B_LOW], ["strings", S_LAST]],
}
have = {k for k, v in R["parts"].items() if v} | {"drums"}
secs = []; t = 0
for name, kind, bars in R["form"]:
    pl = [p for p in P[name] if p[0] in have]
    secs.append(dict(section=name, kind={"refrain": "chorus", "instrumental": "intro" if name == "Intro" else "outro"}.get(kind, kind), bars=[t + 1, t + bars], energy=dyn.get(name, 0.6), players=pl)); t += bars
json.dump(dict(title=R["title"], genre="ballad", sections=secs, stop=None), open(sys.argv[2], "w"), indent=1)
print(len(secs), "sections")
