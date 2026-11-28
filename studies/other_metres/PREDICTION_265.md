# 749.265, the planner's flags describe a plan the song does not use: the form and marks, before any code or run

28 November 2026, 13:45 ET. On the list (`songs/p68/fixlist_v54.md`), ordered 13:07 ET. The flag "a slot of N bars, past the kept two-bar windows: set by weighted placement (760)" is written from the planner's first proposal (song_from_lyric.py line 162). Where 749.226's plan (LUTHIER_PLAN_3_4, LUTHIER_PLAN_6_8) then sets the slots, the flag stays as first written.

**The form (inside the plan's own switch; no new switch, and nothing where the plan is unset):** where 749.226's plan stands for the song's metre, the first proposal's 760 flags are dropped once the slots are final, and one is written for each line whose final slot is past two bars, giving the final slot. Only the record's flags change: no slot, no note.

**Marks:**
1. Unset, songs 54, 55, 52 and song 53's Essen arm byte for byte.
2. Song 55's words in pop 3/4 (the package, seed 13, a seen seed): every 760 flag names a line whose slot in the record is past two bars and gives that slot; every line with a slot past two bars has one; the record is otherwise equal to the run before the change, notes included.
3. The same on a 6/8 trial lyric under song 69's package (song 52's words, as in the engine checks): as mark 2.
The list's own check is on song 68's run copy, which I do not run: that one is the songwriting session's. Room files after.

## What I expect
All met.
