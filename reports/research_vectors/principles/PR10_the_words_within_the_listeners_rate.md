**Mantra: engine checked (`coord/THEORY_information_in_time.md`, law 1 as a sum struck; Module 11.23's load index, syllables a beat; Window 69 intelligibility; song 45's rushed line in the theory's table); goal (a per-stream ceiling on the words, from the rate at which listeners take in language, so a crammed line can be known from the notes and words); mathematics first (this page).**

# PR10. Sung words must not arrive faster than listeners take in language

## The principle
Across 17 languages, speakers trade syllable rate against information per syllable so that language carries about **39 bits a second**, whatever the language (Coupé et al. 2019): a fast language packs fewer bits into each syllable, a slow one more. That rate is a property of the listener's decoding, not of any song. Sung words must be decoded by the same listener, with music competing for attention, so **the words' own rate must stay under it**. This is a ceiling for one stream, the words; it is not a sum over streams (the maintainer struck that form).

## Formula
For each sung line:
- **Bits of each word:** −log2 P(word | the previous word), P from English word frequencies mixed equally with the song so far (so a line sung again carries few bits), as in V1's word stream.
- **WORD_RATE(line)** = the line's total word bits ÷ its sung duration in seconds (first onset to last note's end).
- **OVER_RATE** = the share of lines with WORD_RATE above R.

## Constants, from the listener
- **R = 39 bits a second** (Coupé et al. 2019: 17 languages, 15 texts each, 10 speakers a language; information densities from 5 to 8 bits a syllable). Coupé's bits come from syllable statistics, ours from word statistics, so the two are not the same unit; that difference is stated, and **R is used as a ceiling, not a target**.
- No floor is claimed: speech gives none, and a slow, plain line is not a fault of this law.

## What it forbids
1. A line whose new words come faster than 39 bits a second (a crammed line of fresh, rare words in quick notes).
It permits fast lines of familiar or repeated words, and any amount of slowness.

## What the paper holds, and what is new
11.23 counts syllables a beat as load, without asking how much each word carries; Window 69 measures intelligibility. **New:** the words' information rate in bits a second against a listener constant measured across languages.

## Prediction (written now)
- **B2:** sing one line at twice the speed (every duration halved, words unchanged): WORD_RATE doubles, and OVER_RATE rises on any song with a line above 19.5 bits a second at the original speed. **Control:** the same line 10% slower: OVER_RATE never rises.
- **B1:** song 45's rushed key line is in the theory's own table, so it is reported, not credited.
