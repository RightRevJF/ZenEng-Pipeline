# IDEA: the rate (formulas window, 25 Dec 2026)

Posted because it changes ONE_PAGE: it bears on "the one thing it most lacks", the size of the listener's budget.

## 1. The source, and how much of it I read

- **Coupé, Oh, Dediu and Pellegrino, "Different languages, similar encoding efficiency: comparable information rates across the human communicative niche"** (Science Advances, 2019; open at PubMed Central). Read through the fetch tool's account of the first 100,000 of the page's 105,710 characters, which is the whole paper down to its data statement; not line by line.
- What they did: 17 languages, 170 speakers reading the same short texts. Information per syllable was the surprise of a syllable given the one before it, counted from written text. Their figures: 4.8 to 8.0 bits a syllable; about 4.3 to 9.1 syllables a second; and the product, **39.15 bits a second with a spread of 5.10**, more alike across languages than either factor.
- Their own cautions, which I keep: it is read speech, not talk; the figure depends on the measure (a longer memory would change it); only speaking was measured, not hearing; and the idea of a best rate is, in their words, "still to be refined."
- **Added later on 25 Dec: Zheng and Meister, "The unbearable slowness of being: why do we live at 10 bits/s?"** (arXiv:2408.10234; in Neuron, 2025). Read through the fetch tool's account of the first 100,000 of the page's 115,102 characters: the whole argument and its appendices; the cut falls in the reference list. Not line by line.
  - What it is: a review that works out, for many tasks, how many bits a second pass through a person, each measured in the task's own symbols. Typing 10; choice reactions about 5; Tetris about 7; memory feats 5 to 18; reading 28 to 45; naming objects seen for half a second 30 to 50; and **listening to English about 13,** which they get not from a test of listening but from a narrator's 160 words a minute at an assumed 1 bit a letter. They put the speech study's 39 in the same table and say the true figure is lower once redundancy is counted.
  - Their own cautions, which I keep: the figures are rough, "probably reliable within a factor of 2"; they depend on how the symbols are chosen; many assume perfect performance.
  - Their reason for the limit: central processing is strictly one thing at a time. They say no one has found what in the brain sets it.
- Neither source says anything of music. Nothing here is taken from any song. The sums in section 4 are mine.

## 2. The idea in three plain sentences

If a listener can pay only so many bits a second, then what matters is not how much a song says in each note but how much it says in each second, and the tempo ties the two. Speech shows the tie: languages that say more in a syllable are spoken more slowly, and the product holds near one figure, a figure that belongs to speech and to the way it was measured, while the trade itself belongs to any listener with a budget. So a song's tempo is not free: the dearer its notes, the slower it must go, and a tune can be too fast for its matter or too slow for it, each readable from Paid.

## 3. The mathematical object

    Paid per note          p  =  Paid / notes                         bits a note
    the rate               r  =  p × (notes a second)                 bits a second
    the budget             r  ≤  c         c: the listener's rate, a constant of the listener
    the tempo it allows    notes a second  ≤  c / p

- **The same over any stretch,** not only the whole song: for a bar that costs b bits and lasts d seconds, b / d ≤ c. A dear bar needs time; a cheap bar can go quickly.
- **What the first source gives:** that c exists for people speaking, and that it is held by trading p against speed. **What it does not give:** the value of c for my ledger. Their 39 is in bits of one measure (a syllable given the one before); my listener's bits are in another.
- **What the second source gives: the size, to an order.** Across tasks as unlike as typing, memory feats and listening, what passes through a person is **about 10 bits a second, within a factor of two or so,** counted in the task's own symbols by someone who knows the task. That is a figure about people and not about songs.
- **How far it can be carried to my ledger, plainly.** My listener counts in the tune's own symbols, as they do. But it differs from a person in two ways that pull opposite ways: it knows nothing before the tune begins, so it pays more than a schooled ear; and it sees through every one of its four changes perfectly and at once, so it pays less. I cannot sign the difference. So I take from the second source **a ceiling of the order of 10 bits a second, and no finer mark.**

## 4. A made-up example, worked by hand

The tunes of the builds, 64 notes each, played at 2 notes a second.

| Tune | Paid | Bits a note | Rate at 2 notes a second |
|---|---|---|---|
| a loop | 22.39 | 0.35 | 0.70 bits a second |
| first song | 31.28 | 0.49 | 0.98 |
| third song | 35.08 | 0.55 | 1.10 |
| a random order (median) | 45.0 | 0.70 | 1.41 |

Suppose, only to show the arithmetic, that the budget were what the third song pays: c = 1.10 bits a second.
- The loop could then go at 1.10 / 0.35 = 3.1 notes a second and still be followed; at 2 it leaves a third of the listener idle.
- The random order must slow to 1.10 / 0.70 = 1.56 notes a second: the same 64 notes in 41 seconds and not 32.
- **Inside the first song:** its last bar costs 5.32 bits and lasts 2 seconds, 2.66 bits a second, more than twice the budget. To come inside it that bar would need 4.8 seconds. Its cheapest bars (0.14 and 0.19 bits) could pass in a fraction of a second.

**Against a ceiling of about 10 bits a second** (read by `read_a_tune.py`, at 2 notes a second):
- My three songs, on their four pitches, run at about 1 bit a second: a tenth of it. A tune on four pitches cannot say much; they are small tunes.
- Test songs' made-up song, on a scale of 26, runs at 5.8 bits a second, and **its dearest line (the first fgfg) at 11.5: at the ceiling.** At 4 notes a second it would be over it throughout.
- So on a scale of real size the ceiling is not far off, and the tempo it allows is of the order people sing at. That is the first time a figure from outside has given any reading in this system a size.

The speech figures show the same trade in the large. By arithmetic, 39 bits a second is 4.8 bits a syllable at 8.2 syllables a second, or 8.0 bits at 4.9; the speeds the source reports run from about 4.3 to 9.1.

## 5. Why it must be so

- **Paying is done in time.** Whatever the listener does to take a thing in, it does at some rate, because it is small (line 1 of the system). A budget in bits alone, with no clock, would let any tune be followed if only it were short.
- **Bits a note times notes a second is bits a second.** That is arithmetic. So wherever there is a limit on the last there is a trade between the first two.
- **The trade does not depend on the scale of the bits.** Double the price list and every tune's rate doubles together, and so does the budget read in those bits. What survives a change of scale is the ratio between tunes, and that is what section 4 uses.

## 6. What it says that our present equations cannot say

- **Tempo and matter are tied.** In our present equations seconds enter only through the clock by which things fade; nothing says a tune is too fast for what it holds. Here the same notes at two tempos are two different loads on the listener.
- **It gives the budget of ONE_PAGE its unit and a way to be found without any song:** as the rate at which people can take in a stream of surprises of known size, which is a question for the study of hearing. The source shows such a rate is real for speech and is defended by slowing down.
- **It makes one prediction about writing:** time should be given where the listener pays most. Whether the dear bar should be longer, or the bar before it, or neither, I do not know; Q has no term that could tell. That is for the 27th and after.
