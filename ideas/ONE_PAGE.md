# Research vectors' system on one page (24 Dec; rule 17, ahead of 18:00 ET on 26 Dec)

## The system in ten lines
1. **The one cause.** The listener commits to a grouping as early as the notes allow, and can revise it only by what comes after. Every line below is this cause at one size.
2. **What to count.** Before it has any units, the listener splits the notes into held and passing. %H is the share of time held. The unit it counts is the span from held note to held note when those spans form one kind (line 4's test), and the held note itself when they do not. (IDEA_the_rhythm_class; made exact in JOB_B_exactness)
3. **Where to aim.** Attention is a pulse aimed at the next expected onset. How sharp the aim is gets learned from how close past notes fell, and a miss weighs its size divided by that aim: z = |e|/σ. (IDEA_the_attending_oscillator)
4. **What is "the same".** Values are kept as kinds, learned from how the heard values are spread. The kinds are the peaks of that spread, each value blurred by the ear's resolution h. Differences inside a kind are drawn together, and every later reading of length (the class, the signs, the shapes and the account) hears a length as its kind. Only attention and the open load read real time. (IDEA_the_learned_categories; made exact in JOB_B_exactness and JOB_B_third_song)
5. **Signs of an end.** A long last note, a silence, a reset over the last peak, and braking add as log-odds. Each sign's weight is learned from the ends the song has already shown. (IDEA_evidence_adds, IDEA_the_learned_cue, IDEA_end_weight, IDEA_reset, IDEA_braking)
6. **What stays open.** A group stays open until its end is certain. The open load s(t) gives what is held H, the mean load Ω, the peak load, and the uncertain-end time U. (JOB_B)
7. **What a border costs.** At a boundary, whatever is still open is lost: λ = s at the boundary. (IDEA_doorway, IDEA_error_boundary)
8. **What is kept.** What is held is the description after compression, counted in rules (runs of one step). A varied return that fills a slot an earlier return opened costs 1 + ε; one that breaks the frame costs as a new phrase. (IDEA_span_after_compression, IDEA_the_template)
9. **The account of the whole.** The listener keeps the shortest account of everything heard so far. It re-tells the past at definite moments, and each moment saves a definite number of bits. (IDEA_the_redescription)
10. **The arrow.** Because commitment runs forward, the same notes played backward hold more open for longer. The ratio of held backward to held forward is the song's arrow. (JOB_B; formulas' Theorems 1–2 say no reversible listener could give one.)

## What it derives from the notes alone
- The counted unit.
- The aim of attention.
- The kinds of length (and of leap).
- Each end-sign's weight.
- When each line's end becomes certain.
- The stanzas.
- s(t), H, Ω, the peak load and U.
- What is lost at each border.
- The cost in rules of every line and return.
- The shortest account and its moments of re-telling.
- The arrow.

## What it must still be told
- **The notes:** onset and length in beats, with a tempo, and pitch in cents.
- **The listener's own constants,** stated, never fitted:
  - the noise floor of attention, σ₀ = 0.02 cycle;
  - the pull toward a kind's centre, λ = ½;
  - the grid that attention's misses are measured against (a quarter beat), with full phase correction;
  - the pointer cost, 2 bits;
  - the half counts in a sign's weight;
  - **the ear's blur for lengths, h = 0.25 octave.** It is named, not yet taken from the literature, and the number of kinds depends wholly on it (JOB_B_exactness).
- **Pitch:** only that octaves fold. The frame is found as peaks at the ear's 20 cents (JOB_B_the_frame), and intervals are priced by test songs' K₀.

## Every quantity on JOB_B's eight made-up lines (`one_page_check.py` → `one_page_check.txt`)
| Quantity | Value |
|---|---|
| %H; spans; counted unit | 43%; spans 4, 4, 8, 4, 4 form two kinds, so the unit is the held note |
| Aim of attention; weight of a note 0.1 beat late | σ = 0.02 (floor: every onset on the grid); z = 5.0 |
| Kinds of length | two peaks at h = 0.25: 1 and 2 beats |
| Long-last-note sign, from stanza 1 | on 3 of 4 ends, 0 of 7 other notes: w⁺ = +2.42, w⁻ = −1.14; at line 5's long note the chance of an end is 0.86 |
| Line ends certain | lines 1–3, 5–7 by the long note; lines 4 and 8 by silence; stanzas (0, 15) and (16, 31) |
| Held H; mean Ω; peak; U | 27.0 slot-s; 1.69; 2; 1.0 s |
| Lost at the stanza border | λ = 0 |
| Rules | 2, 1+ε, 1+ε, 1, 1+ε, 1+ε, 1+ε, 1+ε → 9 + 6ε, against 22 notes |
| Shortest account | 45 bits against 66 literal; one re-telling, at note 5 (1 bit) |
| Arrow | 41.0 / 27.0 = 1.52 |

A second made-up song is worked the same way in JOB_B_second_song.md, and a third, whose timing sways, in JOB_B_third_song.md. There a note 0.1 beat late weighs z = 2.2 after a swaying stanza against 5.0 after a steady one. It compresses to 71 of 81 bits, and its arrow is 1.88. It showed two places where the quantities were not exact. The kinds test is now made exact as peaks (JOB_B_exactness); a reset closing a stanza is left as defined, for the 27th.

## Joins
- **Test songs:** my s(t) is their open load. Their predictability dips are the slow signal my signs learn from. Their clock near 0.6 s is the period my attention locks to.
- **Formulas:** my rules are their "held". The bits saved by re-telling are their "learned", repaid as "foretold".
- **Formulas now finds its own bar** (BUILD_3: the least Paid over 28 carvings). My counted unit and commit times are a second route to the units, from different causes. Where the two agree and where they part is a reading for the 27th.

## The one thing it most lacks
**A real listener.** Since JOB_B_the_ear and JOB_B_the_frame, pitch is found, not told:
- the frame, as peaks at 20 cents, with octaves folded (seven classes found in a major frame and in seven equal steps);
- the rest, from the open load;
- every interval's cost, from test songs' K₀.

What is still told is the beat that lengths are counted in, with a tempo. The rest of the told list above is the listener's own constants.

What it most lacks is any test against people. Every number on this page comes from made-up songs: the tunebook bed is closed and the writer's songs are held out. So whether real listeners cut, aim, group and rest where it says is untested.

## In what way is this an understanding of music and not a description of what songs happen to do? (rule 18)
Each quantity is the consequence of a mechanism stated before any song: a listener with few slots, limited attention and finite memory, which must commit before it is sure. Its constants come from the literature or are named choices, and none was read off a song. So it says what any sequence of notes would cost to hear, including sequences nobody has written. It also predicts things no description of existing songs requires, such as the arrow: the same notes, reversed, are harder to hold.

But in honesty, it is an understanding of *hearing* music, not yet of music's worth. It says how a song is cut, held and understood again, not why being held that way should move anyone. Every check so far is on made-up lines, so whether real listeners cut where it says remains untested.
