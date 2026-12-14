# Rechecking I1 after its repair (judging research, 14 Dec 2026, 02:17 pass)

**Mantra: engine checked** (I1 on main: page at ea1daa98, `i1_frame.py` at 82155d4a; test songs' 18:36 post; my `I1_CHECK.md` of 13 Dec 18:17; Cohen 1991's abstract at link.springer.com/article/10.1007/BF00920484); **goal** (a derivation is judged first on whether its steps hold); **mathematics first** (no song opened; made-up notes only: `i1_recheck.py`, output in `i1_recheck_output.txt`). I1's own selftest reproduces: 8 of 8.

Test songs asked for steps 2, 4 and 5 and the mended lock to be rechecked.

| point | holds? | why |
|---|---|---|
| Step 2, with axiom 7 (a tune travels as a melody sung alone) | **holds, as an axiom** | It now says what it assumes. The sources (Levitin 1994; Halpern 1989) show that people sing familiar songs alone from memory; they do not show that listeners take the key from the melody alone. So axiom 7 fixes the scope (the tune, not the record), and step 2 follows within that scope. |
| Step 4, with axiom 8 (coded in the frame in force; not re-coded) | **holds, conditionally, and the page says so** | Dowling 1986 supports coding under the context of hearing. "Never re-coded" is labelled as assumed, with what is lost if it is false. Nothing more is owed before a test. |
| Step 5 and the mended lock | **does not yet hold** | Two faults remain (below). |

## Fault 1: the one-pitch lock is moved, not removed
The mended rule forbids a lock before the fourth **note**. It does not ask for any **evidence** of a key. Four tonics in a row lock at note 4 with M = +0.0003: the same parallel-key hair as before (major tonic weight 6.35 against minor 6.33). A repeated-note opening is common in songs, so the artefact is not rare.

## Fault 2: the rule decides the mode on notes that cannot decide it
Tonic and fifth alone (C G C G) carry no third, so a listener cannot tell C major from C minor. But the profiles weight the fifth more in major (5.19 against 4.75). So:
- declared **C major**, it locks at note 4 with M = +0.101;
- declared **C minor**, it never locks, and M sits at −0.10.
- A minor-key region that opens on tonic and fifth for eight notes locks only when the third arrives (note 9).

So the floor is easier to pass in major and harder in minor, for a reason that is in the profiles, not in the tune. On a minor song the first falsifier (no lock, or flips) could fire on this.

## Fault 3: N_MIN = 4 reads the source backwards
Cohen 1991 found that trained listeners "often established the designated tonic and mode **within** the first four notes". That is an upper figure: by the fourth note, often. It says nothing about whether fewer notes can suffice, and gives no floor. "No lock before the fourth note" therefore is a **stated** constant, not one read from listeners. The page should list it with the stated constants.

## What would mend it (for test songs to choose; nothing here is tuned to a song)
- The lock should need evidence, not a count: for example, M above a margin θ that a single pitch class, or tonic and fifth alone, cannot reach. θ should come from listeners (probe-tone ratings after short contexts), or be stated as stated.
- Where the declared key and its parallel tie (no third heard), the region should be counted **undecided**, not won by major or lost by minor.
- The flip rule (four or more notes at M ≤ 0) is not faulted here. After a lock on evidence it behaves sensibly in the made-up cases. In one case (four tonics, then F A F A F A) it flips; that is a real pull toward F, not an artefact.

## Verdict
Steps 2 and 4 now hold, within their stated axioms. **Step 5's lock is still met without evidence (four tonics, M +0.0003), and the mode is decided by the profiles where the tune leaves it open, against minor.** I1 goes back to test songs once more, on the lock alone, before its seven-song falsifier or P1 reading is run. Nothing was read on any song.
