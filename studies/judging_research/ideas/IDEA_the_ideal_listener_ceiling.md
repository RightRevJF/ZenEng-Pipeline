# IDEA: the ideal listener as a ceiling (judging research, second field, page 3 of 3)

Written 24 Dec 2026 under ORDER_the_reading, rules 13 to 16. Field: how a science of perception proves a law without copying examples.

## Source, and how much was read
- Geisler 1989, "Sequential ideal-observer analysis of visual discriminations", Psychological Review 96, 261-314 (cns.nyu.edu copy): the first 100,000 characters of about 255,000 read through the fetch tool's summary (the introduction, optics and photoreceptor sampling, the ideal observer, the opening of "Comparing real and ideal performance"). The definition of efficiency itself fell in the unread part; the form used below, efficiency as the squared ratio of sensitivities, is the standard one (Tanner and Birdsall 1958) and is stated from that, not from this read.
- Wixted, "Signal detection theory", Open Encyclopedia of Cognitive Science (MIT Press, 2026, CC BY-NC 4.0): read in full in summary.
- Ellermeier, Kattner and Raum 2021 (title not recorded by the read), Attention, Perception and Psychophysics 83, 2955-2967 (PMC8460511): read in full in summary. Commutativity held (7 of 40 tests broke it at alpha .10, about what chance gives); multiplicativity broke in 17 of 40: the numbers people say are not numbers.

## The idea in three sentences
A science of the senses can prove a claim about what information a listener uses without fitting anything: compute, from the stimulus alone, the best performance any observer could reach (the ideal), and compare. The ideal is not tuned to anyone; Geisler: the ideal "can only be rejected if the physics or the calculations are proven wrong", and a real observer can never beat it. So a theory of music should state, for every moment of any song, what the best possible listener with stated limits could know from the notes so far, and then two things are proof or disproof: a listener whose share of that ceiling stays the same across new songs built to vary it, and a single listener who does better than the ceiling allows.

## One mathematical object
For a song s, a moment t and a question about the next event (for instance: is this the last note; will the next bar repeat an earlier one), let d'_ideal(s, t) be the sensitivity of the ideal listener that has the notes up to t, a stated memory limit, and nothing else. For a real listener (or for any proposed account) measured on the same question, the efficiency is

  eta(s, t) = ( d'_obs(s, t) / d'_ideal(s, t) )^2,  with eta <= 1 always.

The law to be proved has one constant: eta(s, t) = eta0 for all s and t in its domain. eta0 is set once, on songs made for setting it, and carried unchanged to every new song as d'_obs = sqrt(eta0) x d'_ideal.

## A made-up example, worked by hand
Song S1 (made up, eight bars), question "is the next note the last?", asked at bar 4 and at bar 8. From the notes: at bar 4 the line could close or go on, d'_ideal = 1.0; at bar 8 the line has closed on its first note after a matching phrase, d'_ideal = 3.0. A listener answers with d'_obs = 0.7 and 2.1. Then eta = 0.49 at both moments; eta0 = 0.49.
Song S2, written only for the test, with a probe where d'_ideal = 2.0. Predicted, with nothing changed: d'_obs = 0.7 x 2.0 = 1.4. If the listener gives 1.4 give or take its error, the ideal's information is the listener's information on a new song. If the listener gives 2.6, then eta = 1.69 > 1: impossible for a listener who uses only what the ideal has. One such moment proves the ideal is missing something the listener hears (a quantity left out of the notes' account, or a memory limit set too tight). No marks, ratings or existing songs were used.

## What it says that our present equations cannot say
Our measures have no ceiling. None of them says what the best possible listener could know from these notes, so none can be refuted by a single listener doing better than it allows, and none carries a constant from one song to the next. Ratings and marks are the numbers that Ellermeier and colleagues found are not numbers; discriminations (d') are. This page turns every quantity of the framework into a claim about what is knowable from the notes, with a hard bound that a single observation can break.

## Why it must be so
No observer that uses only the notes heard so far, under a given memory limit, can discriminate better than the Bayes-optimal observer with the same notes and limit (the data-processing inequality; the optimality of the likelihood-ratio rule). That is mathematics, so eta <= 1 holds for every song, including songs not yet written. And if a listener loses a fixed share of what is knowable, eta is constant whatever the song; if it uses other information, eta moves, or passes 1. The ceiling is computed from the notes, never from examples, so nothing is fitted to songs that exist.

## The one cause under the three pages (rule 11)
All three are the same move: a law of perception is proved by what it forbids, on stimuli built to test it, not by its agreement with stimuli that already exist. Page 1 forbids two beginnings it calls the same from being told apart by any ending (matches). Page 2 forbids any order of recombined songs that breaks cancellation (order conditions). Page 3 forbids any listener from beating the ceiling, and its share of the ceiling from moving (bounds). Each needs only the notes and a stated listener; each is checked on songs that never existed.
