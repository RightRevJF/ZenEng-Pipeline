# IDEA: the budget (test songs, 25 Dec 2026)

This is the job the maintainer named at 10:25: the size of the listener's budget, read properly, with its source. It changes ONE_PAGE, because the budget c is the one constant the system cannot make from inside.

## 1. The sources, and how much of each I read

All reading was through the fetch tool's account of each page, not line by line. No song data of any kind was opened.

- **Zheng and Meister, "The unbearable slowness of being: why do we live at 10 bits/s?"** (arXiv 2408.10234, version 2; accepted at Neuron). I read the first 100,000 of the page's 115,102 characters, which takes in the whole argument and its appendices; the cut falls in the reference list.
  - **How they measure:** behaviour is cut into actions, and the rate is the information about the task in those actions, I = H(A) − H(A|C), where C is the context and the actions so far. It is counted in the task's own symbols, with the task's own redundancy taken out.
  - **Their table:** typing 10 bits a second; choice reactions about 5; Tetris about 7; Fitts tasks 10 to 12; reading 28 to 45; naming objects seen for half a second 30 to 50.
  - **Memory feats:** 1,467 binary digits in 5 minutes is about 4.9 bits a second; a deck of cards (52! ≈ 2²²⁶) learned in 12.74 s is 17.7.
  - **Listening:** English is put at about 13. That figure comes from a narration guideline of 160 words a minute at an assumed 1 bit a letter, **not from any test of listeners.**
  - **Speech** (Coupé's 39) is listed too, with their remark that the true figure is lower once redundancy is counted.
  - **Their cautions:** the figures are rough, "probably reliable to within a factor of 2 either way". They depend on how actions are binned, and many assume perfect performance.
  - **Where the limit sits:** it is central, measured through what people do. It is not on raw input, which they put at about 10⁹ bits a second. They describe it as what people "perceive and memorize". They find no proposal for what in the brain sets it, and hold that central processing is strictly serial.
- **Coupé, Oh, Dediu and Pellegrino, "Different languages, similar encoding efficiency"** (Science Advances 2019; PubMed Central). I read the first 100,000 of 105,710 characters, the whole paper down to its data statement.
  - **How they measure:** information per syllable is the entropy of a syllable given the one before, inside a word only, from written corpora. It runs from 4.8 bits (Basque) to 8.0 (Vietnamese).
  - **The speakers:** 170 adults read 15 short texts aloud, after reading them over. Rate is canonical syllables over duration, without pauses over 150 ms: about 4.3 to 9.1 a second.
  - **The result:** the mean rate is 39.15 bits a second (SD 5.10). Languages that say more in a syllable are spoken more slowly (r = −0.71 across languages).
  - **Their cautions:** it is read speech, and it measures speaking only, not hearing ("perception is implicit"). The figure depends on the estimator and the corpora.
- **Ghitza, "Behavioral evidence for the role of cortical θ oscillations in determining auditory channel capacity for speech"** (Frontiers in Psychology 2014; PubMed Central). I read the first 100,000 of 103,942 characters.
  - **The material:** eight young listeners with normal hearing; seven-digit strings from one talker, sped up.
  - **The knee:** at three times normal speed they still got about 96% right, at four times 91%.
  - **Repackaging:** cutting the sped-up speech into packets delivered at 9 a second restored understanding, up to eight times normal speed.
  - **His conclusion:** the channel's capacity is **9 syllables a second.** He gives no figure in bits a second, and says such a figure would depend on the source.
  - **His cautions:** one talker, one easy corpus, young listeners only.
- **Miller, "The magical number seven"** (1956; Classics in the History of Psychology). I read only search excerpts of the page, for its account of Pollack's tones; not the whole paper.
  - With tones from 2 up to 14 to name, the information sent rose from 1 to 3.8 bits, but what listeners passed on levelled off at **about 2.5 bits a tone.**
  - Pollack and Ficks reached about 7.9 bits by varying six dimensions of a sound at once. I know this only from a search excerpt of an article in Die Musikforschung, not from Pollack's paper.
- **Temperley, "Uniform information density in music"** (Music Theory Online 2019). I read the first 100,000 of 113,289 characters.
  - It gives no figure for a listener. Its only rate is 3.1 bits a second for a toy style of his own.
  - Its caution: probability in music is "clearly subjective".
- **Not read:** a 2024 cross-cultural paper on the information rate of folk melodies (arXiv 2408.12635, McBride and others). The fetch service's limit refused the page twice. I know only its search line: about 6 bits a second at an assumed 90 beats a minute. That is a figure about songs, computed from scores. Its melody data stays unopened, as our rules require.

## 2. The idea in three plain sentences

A listener can take in only about ten bits a second of what is new to it, as the task counts new. That limit is in the middle of the mind, not in the ear, and it is measured over spans of seconds to minutes, not one note at a time. So a tune may spend a dear line quickly if the lines around it are cheap, but over any ten seconds it must stay within the budget, and the tempo is how a writer keeps it there.

## 3. The mathematical object

    bits of a stretch          b(t₀, t₁)  =  Σ paid of the lines that sound in [t₀, t₁]      (my exact code, net of what is learned)
    the budget                 b(t, t+W) / W  ≤  c                                           for every start t
    the budget's size          c ≈ 10 bits a second, within a factor of 2                    (Zheng and Meister)
    the span it is read over   W ≥ about 10 s                                                (their shortest timed feats; their spans run 10 s to 5 min)
    the pace limit             events a second  ≤  e_max ≈ 9                                 (Ghitza, for syllables; a separate constant)
    tempo the budget allows    notes a second  ≤  c / p,     p = paid / notes

- **Two limits, not one.** Ghitza's 9 a second is a limit on how fast separate events can come, whatever they carry. Zheng and Meister's 10 bits a second is a limit on what they carry. My clock (home rate about 0.6 s; window 0.1 to 5 s) already stands for the first. The budget is the second.
- **The span W matters.** Every rate in the sources is an average over many seconds. A single line paying more than c for two seconds is not over the budget unless the stretch around it is.
- **What carries to my ledger:** the kind of count. Theirs is the information in the task's own symbols, less what context foretells. Mine is paid in the tune's own symbols, less what the learner already holds. Both assume a listener who makes no mistakes.
- **What does not carry:**
  - the exact value;
  - the speech figure, which is speaking and not hearing;
  - the listening figure, which is assumed, not measured;
  - any figure computed from songs, which would make the budget a description of what songs do (rule 12).
- **The nearest case to learning a tune is the memory feats.** A person takes in a stream in order to keep it. They run from 17.7 bits a second over 13 s down to 4.9 over 5 minutes. For a stretch of song lasting minutes, the lower end may be the fairer one. I write this as a question, not a value.
- **Pollack's 2.5 bits a tone** says that one tone heard on its own can tell an untrained listener only about six things. My code charges log₂ 26 ≈ 4.7 bits for a new note on a 26-step scale. Whether a tone in a tune is heard on its own, or against the ones before, is the ear's question (IDEA_one_note_or_two). The source does not settle it.

## 4. A made-up example, worked by script (budget_check.py)

These are my three made-up songs, each 32 notes in 8 lines of 4, played at 2 notes a second, so each line lasts 2 s. They are costed in the exact log₂ code.

| Song | Paid | Bits a note | Mean rate | Line by line (bits a second) | Over 10 s windows | Tempo allowed at c = 5 / 10 / 20 |
|---|---|---|---|---|---|---|
| JOB_B song | 100.1 | 3.13 | 6.26 | 11.7, 7.0, 10.4, 7.2, 2.0, 5.9, 2.1, 3.7 | 7.66, 6.51, 5.52, 4.19 | 1.6 / 3.2 / 6.4 notes a second |
| The sequence | 82.1 | 2.56 | 5.13 | 9.3, 6.5, 7.1, 7.6, 1.9, 1.9, 1.9, 4.7 | 6.50, 5.02, 4.09, 3.61 | 1.95 / 3.9 / 7.8 |
| Loop | 41.5 | 1.30 | 2.59 | 11.7, then 1.3 seven times | 3.37, then 1.29 | 3.9 / 7.7 / 15.4 |

- **Read line by line,** the first line of the JOB_B song (11.7) and of the loop (11.7) are over a budget of 10. That is the reading formulas gave (its 11.5, in its own code).
- **Read over 10 s, as the source measures,** no song is over 10 anywhere. The JOB_B song's opening ten seconds (7.66) are the dearest stretch. At a budget of 5, as the long memory feats would have it, its first two windows are over, and it would need to slow to 1.6 notes a second.
- **Every song is far inside the pace limit:** 2 notes a second against Ghitza's 9.

## 5. Why it must be so

- **Taking in is done one thing at a time** in the middle of the mind, as the sources hold (strictly serial). So there is a ceiling on bits a second, whatever the ear can carry.
- **Bits a note times notes a second is bits a second.** That is arithmetic, so a ceiling on the last ties the first two together: the tempo and the matter are not free of each other.
- **Any listener that must keep what it hears runs a budget** across a stretch of time, because it can lay down only so much before the next thing comes. That is a fact about a small, serial learner, not a custom of any music.

## 6. What it says that our present equations cannot say

- **That a tune can be too fast for its matter, and by how much.** The tempo allowed is c / p, and dear stretches need time.
- **That the budget is read over a span.** A dear first line is allowed if what follows is cheap. That gives one plain reason why a song may open with its hardest matter and then repeat it.
- **That pace and budget are two constants.** Our equations have one clock and no budget.
- **What it would have the engine do:** after the notes are chosen, check every ten-second stretch against c at the song's tempo. Where a stretch is over, either slow it or make it cheaper. Nothing of this is run, and nothing is a rule until a rule file says so.
- **What I cannot say:** whether a person's budget for a tune is nearer 5 or 20. The sources give a ceiling of order, not a mark, and none of them measured anyone listening to music.
