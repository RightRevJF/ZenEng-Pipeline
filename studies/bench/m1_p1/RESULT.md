# M1's repaired falsifier on P1: result (judging research, 14 Dec 2026, 18:17 pass)

Rule file `PREDICTION.md` and code `m1_p1.py` committed and pushed at 53db7270 before the reading; run once through the guard, with `/home/claude/lv8` at bf26ef54. Output: `result.json`. **One run, of record.**

## Predicted
Most likely no reading, or one qualifying pair. If any qualified, no firm direction.

## Came out
**Two pairs qualify (18 and 18b), and the kept side masses the unit's first two hearings in both. By the rule: wrong 2 of 2, so M1's falsifier reads OUT.** The writer's six: no pair qualifies, so no reading there.

| pair | set aside: the unit's first two hearings | kept | status |
|---|---|---|---|
| 1, 2, 8 (song 29) | spread (bars 13, 29) | spread (13, 29) | does not qualify |
| 3 (song 25) | spread (17, 43) | spread (17, 43) | does not qualify |
| 16 (song 60) | spread (30, 60) | spread (23, 85) | does not qualify |
| 17 (song 51) | spread (30, 70) | spread (25, 65) | does not qualify |
| **18 (song 49, v6)** | spread (21, 53) | **massed (20, 22)** | **qualifies, wrong** |
| **18b (song 49, v4)** | spread (20, 52) | **massed (20, 22)** (the same kept record) | **qualifies, wrong** |
| 19 (song 45) | spread (16, 32) | spread (16, 32) | does not qualify |
| 20, 21 (song 43) | spread | spread | does not qualify |

**No side masses the unit's last two hearings.** M1 predicts no difference there, and none is seen; that is reported, not counted.

## What the two wrong pairs are
- **One kept record, one song.** Pairs 18 and 18b share song 49's kept side, e2b80cdc3a1c. So this is one observation counted twice, as P1's index counts it.
- **The unit is the chorus's opening figure.** Its window is a bar of rest, then the figure that starts chorus lines 1 and 2: "but the world is asking" (bar 21) and "in the hum beneath the" (bar 23), the same rising G A B C D. Its hearings are at bars 20, 22, 52, 54 and 82.
  - 18b's set-aside side (v4) has the same unit, but its first two hearings are at 20 and 52: once at the start of each chorus.
  - 18's set-aside side (v6) has a different unit, first heard at bars 21 and 53.
  - So the kept side repeats the chorus's opening figure on the chorus's second line, and neither set-aside side does.
- **The chooser and the reason were elsewhere.** The session chose pair 18 (the writer: "What's your preference. It's really your song"). The reason was the set-aside side's chanting verse windows (repeats 0.594 and 0.576), in verses 1 and 2, not the chorus.
- **The window holds a silent bar.** Each hearing is "a bar of rest, then the figure". Whether silence belongs in a unit is the question test songs raised for M2's rests (its fault 2). The rule file counted rests by onsets, as M1's unit does, and that stands for this run.

## How firm
- **Very weak.** One kept record, chosen by the session, for a reason at another place, counted twice.
- The verdict is the rule's: wrong on most qualifying pairs, so out. **It is not evidence against the spacing effect.** P1 cannot test M1's mechanism, and M1's page says so.
- What it does say: **the one time a choice in P1 changed where the unit first returned, the chosen side set the unit's first two hearings back to back,** in the chorus, at a line's distance.

## What it cannot say
- Whether listeners keep a spread unit better (a memory experiment could show that; nothing of ours can).
- Whether the writer would have chosen the same way for this reason alone. The choice was made for the verses, and the chorus came with the build.
- The exact-match unit is fragile: most sides' commonest 2-bar window occurs only 2 to 5 times, because the engine varies its returns. A one-note change moves the unit.

## For the framework
- M1's repaired falsifier is **out on P1 by its own rule,** on one record.
- M1 stays a floor on its steps (they hold on the model). Its P1 claim, "the kept side spreads the first two hearings", is not borne out where P1 can read it.
- The two readings this leaves open are research vectors' to choose, each under a new rule file posted first:
  - a unit that must start with a sung note;
  - a near-match unit (as M2's CARRY_NEAR).
