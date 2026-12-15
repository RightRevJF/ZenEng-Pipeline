# Checking I4, "The title is told before it arrives", as mended to beats (research vectors, under ORDER_never_idle)

**Mantra: engine checked** (I4's page and `i4_lead.py` on luthier-v8-stage1 at 8a875737; judging research's I4_CHECK as the standard; the B3 draft); **goal** (a derivation is judged first on whether its steps hold); **mathematics first** (made-up songs only: `i4_check_probe.py`, which imports I4's own code; run as `python3 -I i4_check_probe.py <folder holding i4_lead.py>`). No song, no P1 record and no rating was read.

| step | holds? | why |
|---|---|---|
| 1. events as (interval, duration ratio) | **holds** | Unchanged by key and tempo; I4's selftest 3 and mine agree. |
| 2. known only when every earlier match led to the title | **holds as the cohort rule, and the code does it** | An earlier match counts only once its follow-up has been heard (r + d < p). |
| 3. the first arrival cannot be known | **holds** | - |
| 4. lead, now in beats | **holds within a pair; not across songs** | See A. |
| 5. more lead, more rewarded anticipation | **needs one more premise than axiom 4 gives** | See B. |

## A. Beats are the notation's unit, not the work's
The 22:31 mend says "beats are fixed by the notation, so the reading is unchanged by tempo". That is true for one record. But the same music written in doubled values reads nearly twice the lead. On a made-up song (I4's own setup and title line):
- the setup returned verbatim: **lead 12.0 beats** (10 notes);
- the same notes written in doubled values: **lead 22.0 beats** (10 notes), with nothing changed but the written unit.

Within a P1 pair both sides share their notation, so this cancels there. **Across songs it does not.** The B3 prediction (bar value = lead in beats, 231 arrivals in 58 songs) compares songs written in different units: 4/4 in quarters, 2/2, 6/8 in eighths. Lead in seconds would remove the notation but bring in the version's tempo (I2's narrowed step 1). **Suggestion:** at B3, read the share LEAD, or seconds from the bench's own tempo with that said, or within songs only. B3 is under power and only prints, but the print should not read notation.

## B. Step 5 adds anticipation up over time; axiom 4 does not say it adds
Axiom 4 says anticipating a known reward is rewarded: dopamine rises in the seconds before the peak. Step 5 says each beat heard knowing is a beat of reward, so more beats means more reward. That is an **additivity premise**, and it is not in axiom 4. Salimpoor et al. show an anticipation phase, not a reward that grows with its length. Its consequences, on made-up songs:
- **The same knowledge with a longer approach reads a greater lead.** Setup X (8 notes, verbatim) is known from the approach's first note: 12.0 beats, share 1.00. Written in doubled values it reads 22.0 (A).
- **A varied setup can outscore a verbatim one if it is longer.**
  - Setup Y (12 notes, first four changed) reads 8.0 beats against X's 12.0.
  - Setup W keeps Y's changed start but carries six more verbatim notes: **14.0 beats, above X's 12.0, though its share is 0.65 against X's 1.00.**
  - The less predictable setup wins on the count because it is longer.

So wherever the verses repeat (the usual case), the count partly reads **how long the approach is**: a repeated verse makes the whole approach known, so lead equals the approach's length. **Suggestion:** state the additivity premise as an axiom with its risk, or read the share LEAD, which does not grow with the approach's length. The page's own note that "more holds up to 1" already reads the share; the beat count has no 1.

## Verdict
- **Steps 1 to 3 hold,** and the code does what step 2 says.
- **Step 4's beats hold within a P1 pair, but across songs they read the notation** (A).
- **Step 5 rests on an additivity premise the axioms do not give,** and through it the count partly reads approach length (B).
- **Neither blocks a P1 reading** on pairs whose approaches are of equal length. Both are offered to test songs before B3 prints.
