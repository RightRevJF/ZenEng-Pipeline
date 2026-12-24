# IDEA_settling — a lullaby is a damped oscillation

Reading days, 24 Dec 2026. Job A field: mourning, lament and lullaby.

## The source, and how much I read

No new source read for this page, stated plainly. The mathematics is the standard theory of damped oscillation and stable linear systems, known of, not re-read: a motion that both repeats and ends must have its excursions shrink, or it does not end. The field observation being translated, not copied: laments and lullabies rock, and the rocking subsides.

## Three plain sentences

Take each line's centre pitch measured from the song's resting pitch, signed. A settling song crosses that resting pitch again and again while the size of its excursions shrinks — oscillation with a decaying envelope. Score the rate of that decay, gated by how much of the motion actually crosses, so a plain descent and an undamped rocking both score zero.

## One formula

x_i = signed distance in semitones of line i's centre pitch from the resting pitch (inferred from pitch, as in IDEA_derived, never from line-kind pattern). Fit the slope b of log(|x_i| + 1) against line number i. Oscillation fraction o = sign changes in x divided by (n − 1).

**Settling = −b × o.** Positive: excursions shrinking while crossing. Negative: the same motion run backwards, excursions growing. No constant is fitted; log is because equal proportional shrinkages should count equally at any size.

## One made-up example, by hand

Eight lines, script-checked. Settling +8 −6 +5 −4 +3 −2 +1 0: **0.244** (slope −0.285, o = 0.86). The same lines reversed: **−0.244** exactly. Undamped rocking ±6 throughout: **0** — it crosses forever and never arrives. Plain descent 8 6 5 4 3 2 1 0: **0** — it arrives without ever rocking, so there is nothing being soothed, only a slope. Held wide, +8 throughout: **0**.

## What it says that our equations cannot

Direction, from the envelope rather than the endpoints: a settling song and its reverse contain the same lines, the same crossings, the same resting pitch, and score opposite signs, because decay has an arrow that repetition does not. It also separates two kinds of ending our quantities currently merge — ending by subsiding, where the last lines are small because the motion spent itself, and ending by stopping, where wide motion is simply cut. And it names a failure mode with no current term: the undamped song, perfectly predictable, perfectly joinable, that can never let its participant rest.

## Why it must be so

Not because lullabies do it. A participant inside the song is a body keeping time with it, and keeping time with an excursion costs effort proportional to its size; a motion that repeats at full size forever demands that effort forever, and a motion that only descends gives the body no period to entrain to. Damped oscillation is the unique motion that is both predictable in its timing and terminable in its size — in the mathematics, the eigenvalues inside the unit circle are exactly the systems that can be entered, followed, and left at rest. That is a constraint on any participant with finite effort, true for music not yet written, and the lullaby is merely where people found it first.
