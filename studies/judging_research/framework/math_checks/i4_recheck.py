"""Judging research, 15 Dec 2026 02:17 pass: second reading of I4 as mended (18:44) and re-based (22:31).
Made-up songs only. Imports test songs' i4_lead.py read-only from a worktree of origin/main."""
import sys
sys.path.insert(0, "/home/claude/mainro/studies/invariance")
import i4_lead as L

L.selftest()
title = ["hold", "on", "to", "me"]
V1 = ([60, 62, 64, 65, 67, 65, 64, 62], [1, 1, 1, 1, 2, 1, 1, 2], None)
V1b = ([60, 59, 57, 59, 60, 64, 62, 60], [2, 1, 1, 1, 1, 1, 1, 2], None)   # a different last verse line
V2 = ([60, 64, 67, 69, 67, 65, 64, 67], [1, 1, 2, 1, 1, 1, 1, 2], None)     # the setup line, kept verbatim
HW = ["la", "la", "hold", "on", "to", "me"]
Hk = ([69, 71, 72, 71, 69, 67], [1, 1, 2, 1, 1, 2], HW)

def per(lines, sections=None):
    s = L._song(lines, title)
    if sections:
        for n in s:
            n["section"] = sections[n["line"]]
    r = L.song_lead(s, title)
    return [(x["lead"], x["lead_beats"], x["approach"]) for x in r["per"]]

print("A2. a change BEFORE the approach (the verse line before the setup) moves the reading")
print("   verse line kept   :", per([V1, V2, Hk, V1, V2, Hk]))
print("   verse line changed:", per([V1, V2, Hk, V1b, V2, Hk]))

print("E2. no 'section' on the notes: the fallback to 'line' brings fault E back")
Hk1 = ([69, 71, 72, 71, 69, 67], [1, 1, 2, 1, 1, 2], HW)
Hk2 = ([72, 71, 69, 67, 69, 67], [1, 1, 2, 1, 1, 2], HW)   # the chorus's second line, the title again
lines = [V1, V2, Hk1, Hk2, V1, V2, Hk1, Hk2]
print("   sections given (verse,verse,ch,ch,...):", per(lines, [0, 0, 1, 1, 2, 2, 3, 3]))
print("   sections absent (fallback to line)    :", per(lines))

print("R. rests: without an 'onset' key, onsets are summed durations, so a rest in the approach is not counted")
s = L._song([V1, V2, Hk, V1, V2, Hk], title)
on, t = [], 0.0
for i, n in enumerate(s):
    if i == len(s) - 6 - 4:   # a two-beat rest four notes before the return's title line... inside the known stretch
        t += 2
    on.append(t); t += n["dur"]
r1 = L.song_lead(s, title)["per"][0]["lead_beats"]
s2 = [dict(n, onset=o) for n, o in zip(s, on)]
r2 = L.song_lead(s2, title)["per"][0]["lead_beats"]
print("   lead_beats summed durations:", r1, " with the record's onsets (a 2-beat rest):", r2)
