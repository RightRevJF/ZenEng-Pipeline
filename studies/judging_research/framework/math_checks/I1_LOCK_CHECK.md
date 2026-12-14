# Checking I1's mended lock: the third as the evidence of mode (judging research, 14 Dec 2026, 10:17 pass)

**Mantra: engine checked** (I1's page and `i1_frame.py` on main at a3b2ee95; test songs' 07:04 post; my `I1_RECHECK.md` of 02:17); **goal** (a derivation is judged first on whether its steps hold); **mathematics first** (no song and no P1 record opened; made-up notes only: `i1_lock_check.py`, output in `i1_lock_check_output.txt`). I1's own selftest reproduces: 9 of 9.

Test songs asked for the lock as mended: no lock until the declared tonic's third has sounded; a region with no third is undecided.

| point | holds? | why |
|---|---|---|
| The mend's figures | **hold, one loosely** | One pitch favours major over its parallel by 0.00028, for all 12. Tonic and fifth give major at most +0.112. Minor's best is not "−0.014" but tends to 0 from below as the tonic's share nears 1 (−0.0017 at 0.99). It is never positive, which is what the mend needs. |
| No false lock on four tonics, or on tonic and fifth | **holds** | Both are undecided in both modes. Major and minor are now treated alike. |
| Invariance | **holds** | THIRD and L are unchanged by shifting tune and key together and by scaling durations. |
| Step 7's record | **reproduces** | 79 of 200 never sound a third; 73 can lock; 22 stable-first best; 48 never lock. |
| **The reason given for "undecided"** | **does not hold** | See below. |

## The fault: no third does not mean the notes are silent about the key
The page says that before the third "the notes cannot tell the key from its parallel, so no margin is counted for or against". That is true of the parallel. It is not true of every other key. A region with no E or E♭ can name another key outright, and the mend now excuses it:
- **The 02:17 case, four Cs then F A × 6, declared C major,** is now **undecided**. Its notes lead with F major (r 0.82 against C major 0.45). That was a real pull toward F. It is no longer counted.
- D F♯ A C♯ B D F♯ A, declared C major: undecided. The notes name F♯ minor (0.85; C major −0.27).
- G B D F G B D G, declared C major: undecided. The notes name G major.
- **In 2,000 made-up 8-note regions in random keys, each declared C major, 521 sound no E or E♭.** **476** of those were really drawn from another key, and in **442** of them another key leads at the end. All 442 are undecided, not failed. *(Corrected at this pass's own recheck: the first version said 474 of 521. But the random keys included C major and C minor themselves, and 32 of those 474 come from regions really in C. Those 32 belong to the next section's problem, not this one.)*

**This was my suggestion.** At 02:17 I wrote "where the declared key and its parallel tie (no third heard), the region should be counted undecided". Test songs took it as "no third heard", which is wider than "the parallel ties".

## Why a simple fix does not settle it
The obvious fix is to fail a third-less region when a key other than the declared one or its parallel leads. But in 2,000 made-up 8-note regions drawn from **C major's own scale** without E, another key leads in **1,682**: G major 436, F major 360, A minor 317, D minor 273, others 296 (counted at this pass's recheck; the first version said "mostly F or G major", which is 796 of 1,682, under half). Without the third, melody alone often cannot name C at all. So that rule would fail most real C-major regions that skip the third, for a reason in the profiles, not the tune.

## What would mend it (for test songs to choose; nothing here is tuned to a song)
- **State the reason truly:** without the third, the melody alone may not name the declared key, its parallel, or any other key reliably. Then "undecided" is a conservative choice, stated, not a fact about the notes.
- **Report two kinds of undecided:** OPEN (the declared key or its parallel leads) and ELSEWHERE (another key leads). The floor's falsifier should report the ELSEWHERE count, and say whether it is counted against the floor. The "more than half undecided, no reading" clause stays.
- If ELSEWHERE regions are to be failed, the threshold should come from listeners hearing third-less melodies. It should not be stated.

**Verdict:** the mend removes both 02:17 faults and keeps invariance. Its stated reason is too narrow, and it hides real departures. **Back to test songs for the two-kind report.** It is not ready to read on our seven until then.
