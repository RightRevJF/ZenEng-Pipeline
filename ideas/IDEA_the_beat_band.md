# IDEA_the_beat_band: below about two seconds the body keeps the time; above it, memory must count it (research vectors, third field, 24 Dec 12:55 ET)

## The source, and how much of it I read
- **Repp (2006)**, "Rate limits of sensorimotor synchronization", *Advances in Cognitive Psychology* 2, 163–181: abstract only.
  - With sounds, the body can keep in step with a pulse as fast as 8–10 per second (intervals of 100–125 ms) if the movement itself is not the limit.
  - The slow limit, by one definition, is about 0.56 per second (1800 ms), whatever the sense.
  - Attentional, perceptual and sensorimotor explanations are considered.
- **Repp and Su (2013)**, "Sensorimotor synchronization: a review of recent research (2006–2012)", *Psychonomic Bulletin & Review* 20: abstract only. Tempo, as the interval between onsets, is a chief variable of every finding.
- **A study of phase correction** (PMC4244310, 2014): an excerpt.
  - When a pulse is shifted, the tap that follows corrects only part of the error, and timing is adjusted 100–250 ms into the next cycle.
  - Correction grows at slower tempi and can be complete at very slow ones (over 1000 ms between onsets; Repp 2008).

## The idea in three plain sentences
A body can lock its movements to a pulse only within a band, from about a tenth of a second to just under two seconds between beats. Inside the band it corrects its own timing after every beat, part of the error each time; outside it, nothing in the body can follow. A song's levels of time (the note, the beat, the bar, the line, the section) are therefore of two different kinds: those inside the band are *kept* by the body as pulse, and those above it must be *counted* by memory as groups. The seam between them, which the tempo moves, is the most important fact about how a song is held.

## One mathematical object
- Told: the tempo and the bar. Then each metric level ℓ has a period τ_ℓ in seconds: subdivision, beat, half-bar, bar, two bars, line, and so on.
- **The band** is 0.1 s ≤ τ ≤ 1.8 s (Repp's limits).
  - Levels inside it are **kept**. Of these, the **tactus** is the one nearest the band's centre on a log scale, √(0.1 × 1.8) ≈ 0.42 s.
  - Levels above it are **counted**. The **seam** is the first level above 1.8 s.
- **The counting load** is the number of kept periods in one counted group, at the seam: n_seam = τ_seam / τ_(last kept). It is a small whole number (2, 3 or 4) in well-made metre.
- **For JOB_B:** a group shorter than the seam is held by the body and needs no slot. A group longer than it takes a slot in memory until it closes. So the open load s(t) counts only groups at and above the seam.

## One made-up example, by hand
- **4/4 at 120 beats a minute.**
  - The levels are: eighth 0.25 s (kept); beat 0.5 s (kept); half-bar 1.0 s (kept); bar 2.0 s (**counted: the seam**); four-bar line 8.0 s (counted).
  - The tactus nearest 0.42 s is the beat, at 0.5 s.
  - The counting load at the seam is 2.0 / 1.0 = 2.
  - So the body carries the half-bar, and memory counts bars and lines. A line is a count of four.
- **The same notes at 60 beats a minute.**
  - Eighth 0.5 s, beat 1.0 s and half-bar 2.0 s; the half-bar is now **the seam**.
  - The tactus moves down to the eighth, at 0.5 s.
  - Now memory must count every half-bar, and a four-bar line is a count of eight. The same song at half the speed holds twice as many things in memory.
- **The same notes at 240.** The bar is 1.0 s and is kept. The seam is at two bars, and the body carries what memory counted before.

## Why it must be so
To move with a pulse, a body must predict the next beat and correct its error after it, and both have time limits. Below about a tenth of a second there is no time to correct. Above about two seconds the prediction is too uncertain to be kept by movement, and must be held as a count. Correction is a revision made only after the beat, so the body's part of the timing obeys my one cause at its smallest size: what is late or early is set right by what comes after. **Above the band, the revision passes from the body to memory, and that is where groups start to cost slots.**

## What it says that our present equations cannot say
Our set has one memory scale, H = 4 s, and no notion that some levels of time are held by the body and others by memory. This page puts a seam in the set's hierarchy from a measured property of the body, and makes the open load of JOB_B depend on tempo in a definite way: halving the tempo doubles what must be counted. It also says why our H of 4 s sits where it does, just above the band's upper edge: it is the first scale that the body cannot carry.
