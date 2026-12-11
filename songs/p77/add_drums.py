"""add_drums.py: song 67's drums, as the design says they are added "at the record step" (make_design.py: the parts writer has no drum job).
The pattern is the engine's own 827 (lib/luthier/band.py drum_bar: the genre's commonest kept kick and snare bars, eighth-note hats; fills at the
kept rate on the bar before a chorus). Where they play is the writer's design 6 (intake.py LOG, 13:30): in at Chorus 1, through Verse 2 and
Chorus 2, out for the bridge, back lighter in Verse 3, fullest in the final chorus, out for the tag and outro. Loudness follows the design's
dynamics. Writes parts.json for engrave_song.py --parts.
    python3 add_drums.py <lib/luthier dir> lyric67.design6.song.json parts.json"""
import sys, json
sys.path.insert(0, sys.argv[1]); import band as B
R = json.load(open(sys.argv[2])); BAR = R["bar"]; BEATS = R["beats"]
kick, snare, hats, src = B.drum_bar("4/4", "pop", BAR, BEATS)
PLAY = {"Chorus 1": 1.0, "Verse 2": 1.0, "Chorus 2": 1.0, "Verse 3": 0.6, "Chorus 3": 1.0}      # design 6; Verse 3 "lighter"
DYN = {"pp": 0.2, "p": 0.35, "mp": 0.5, "mf": 0.65, "f": 0.8}; dyn = {d["section"]: DYN[d["mark"]] for d in R["dynamics"]}
t, starts = 0, []
for name, kind, bars in R["form"]: starts.append((name, kind, t, bars)); t += bars
NB = t; want = max(1, int(round(B.LPD["pop"]["drums"]["fill_rate"][1] * NB)))
before_chorus = [s[2] - 1 for s in starts if s[1] == "refrain" and starts[[x[0] for x in starts].index(s[0]) - 1][0] in PLAY]
fills = set(before_chorus[:: max(1, len(before_chorus) // want)][:want])
ev = []
for name, kind, b0, bars in starts:
    if name not in PLAY: continue
    lv = dyn.get(name, 0.5) * PLAY[name]; vel = int(50 + 50 * lv)
    for bi in range(b0, b0 + bars):
        t0 = bi * BAR
        if bi in fills:
            half = BAR // 2
            for x in kick + snare + hats:
                if x < half: ev.append(dict(on=t0 + x, dur=3, p=[B.DR["kick"] if x in kick else B.DR["snare"] if x in snare else B.DR["hat"]], vel=vel))
            for j, x in enumerate(range(half, BAR, 6)): ev.append(dict(on=t0 + x, dur=3, p=[B.DR[["snare", "tom_hi", "tom_mid", "tom_lo"][min(3, j)]]], vel=vel + j))
            continue
        for x in kick: ev.append(dict(on=t0 + x, dur=3, p=[B.DR["kick"]], vel=vel))
        for x in snare: ev.append(dict(on=t0 + x, dur=3, p=[B.DR["snare"]], vel=vel - (12 if PLAY[name] < 1 else 0)))
        for x in hats: ev.append(dict(on=t0 + x, dur=3, p=[B.DR["hat"]], vel=vel - 26 + (6 if x in BEATS else 0)))
order = ["guitar", "piano", "pad", "strings", "bass", "drums"]
json.dump(dict(parts={"drums": sorted(ev, key=lambda e: (e["on"], e["p"][0]))},
               part_info={"drums": dict(name="Drums", short="Dr.", staff="drums", note="Brushes or soft sticks. In at the first chorus; out for the bridge; back lighter in verse 3; fullest in the last chorus; out for the tag and outro.")},
               order=order, source=src), open(sys.argv[3], "w"), indent=0)
print(len(ev), "drum hits; fills before bars", sorted(b + 1 for b in fills), "|", src)
