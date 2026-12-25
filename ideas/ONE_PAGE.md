# Research vectors' system on one page (rule 17; final for 18:00 ET on 26 Dec, written 24–25 Dec)

## The system in ten lines
1. **One cause.** The listener commits to a grouping as early as the notes allow, and can revise it only by what comes after. Each line below is this cause at one size.
2. **What to count.** The beat is the level of onsets nearest the home rate that the onsets keep (JOB_B_the_beat). The listener splits notes into held and passing. If the spans from one held note to the next form one kind, the span is the counted unit; otherwise the held note is. (IDEA_the_rhythm_class)
3. **Where to aim.** Attention aims at the next expected onset. The sharpness of the aim, σ, is learned from past misses, and a miss weighs z = |e|/σ. (IDEA_the_attending_oscillator)
4. **What is "the same".** Values are kept as kinds: the peaks of their heard spread, each value blurred by the ear. Lengths are blurred by h; pitches are blurred by 20 cents, with octaves folded. The pitch peaks are the frame. Every later reading hears a value as its kind. (IDEA_the_learned_categories; JOB_B_exactness, JOB_B_the_frame)
5. **Signs of an end.** A long last note, a silence, a reset over the last peak, braking, and **the return** add as log-odds. The return is the line's opening figure beginning again, and its end is certain only once the return has sounded (JOB_B_the_return). Each sign's weight is learned from the ends already heard. (IDEA_evidence_adds, IDEA_the_learned_cue)
6. **What stays open, and what a border costs.** A group stays open until its end is certain. That gives the open load s(t), the slot-seconds held H, the mean Ω, the peak, and the uncertain-end time U. Whatever is open at a boundary is lost: λ. (JOB_B, IDEA_doorway)
7. **Where it rests, and what a pitch costs.** The rest is the pitch that sounds when least is open (formulas' ρ, read off s). Each pitch is priced against the rest by test songs' ear K₀. (JOB_B_the_ear)
8. **What is kept.** The description after compression is kept, in rules. A return that fills an open slot costs 1 + ε; one that breaks the frame costs as a new phrase. Inside a new line, any stretch of three or more notes already heard costs one rule. (IDEA_span_after_compression, IDEA_the_template, JOB_B_inner_figures)
9. **The account of the whole.** The listener holds the shortest account so far, priced by the ear. It re-tells the past at definite moments, and each saves definite bits. (IDEA_the_redescription)
10. **The arrow.** Commitment runs forward, so the same notes reversed hold more open for longer. The ratio of held backward to held forward is the arrow. (formulas' Theorems 1–2: no reversible listener gives one.)

## Derived from the notes alone
The beat; where each line ends, wherever a sign falls on the notes (`the_lines_check.py`, `found_lines.py`, `the_return.py`); the counted unit; the aim of attention; the kinds of length; the frame of pitch; each end-sign's weight; when each line's end is certain; the stanzas; s, H, Ω, the peak, U and λ; the rest, and whether the song stops on it; every note's cost to the ear; the rules of every line and return; the shortest account and its re-tellings; the arrow.

## Still told
- **The notes:** onsets and lengths in seconds; pitch in cents. The beat and the line ends are found.
  - A line whose end carries no sign is heard as running on: song 2's line 3. The table below uses the written cuts; on the found cuts, songs 1, 3 and 4 are unchanged and song 2 has five lines.
- **Octaves fold.**
- **The listener's constants, never fitted** (JOB_B_constants):
  - **sourced:** σ₀ = 0.035 cycle and the beat's 5% grid, both from the Weber fraction for intervals;
  - **derived:** a pointer of 2 bits (log₂ of four slots) and a smallest figure of 3 notes (the fewest with a shape);
  - **named:** h = 0.25 octave, the width of a length kind (discrimination, 0.05 octave, is its floor, and the number of kinds depends on h); λ = ½, the pull toward a kind; half counts;
  - a quarter-beat grid for misses, and beat levels of 1, 2, 3, 4, 6 and 8 tatums.
- **From test songs:** 20 cents and K₀.

## Every quantity on JOB_B's eight made-up lines (`run_all.sh`; `pipeline.py` reads them from seconds and cents, cut into the written lines)
| Quantity | Value |
|---|---|
| Spans; counted unit | 4, 4, 8, 4, 4: two kinds, so the held note |
| σ; a note 0.1 beat late | 0.035 (the floor: on the grid); z = 2.9 |
| Kinds of length; frame | 1 and 2 beats; 7 pitch classes found from cents, every step recovered |
| Long-last-note sign, from stanza 1 | w⁺ +2.42, w⁻ −1.14; chance of an end at line 5's long note 0.86 |
| End-signs learned line by line | by line 2 a long note with a return is an end at 0.92; the inner notes stay at 0.01–0.08; the second silence-ended line is only 0.18 (an open question: JOB_B_online_signs) |
| Ends; stanzas | long note (lines 1–3, 5–7), silence (4, 8); (0, 15), (16, 31) |
| H; Ω; peak; U; λ | 27.0 slot-s; 1.69; 2; 1.0 s; 0 |
| Rest; the last note | 3 (κ 0.24); stops on 2, off its rest |
| Ear cost a note (from cents) | 4.54 bits |
| Rules | 9 + 6ε, against 22 notes |
| Shortest account | 45 of 66 bits (flat 3 bits a note); 65.6 of 94.1 priced by the ear; re-told once, at note 5 |
| Arrow | 1.52 |
| The same, from one stream | lines found 8 of 8; every number as above |

`pipeline.py` takes the song only as seconds and cents, at 120 and at 180 bpm, and gives this same table. At 180 bpm only the quantities measured in seconds scale: H is 18.0 slot-s and U is 0.7 s.

**Three more made-up songs:**
- **Song 2** (JOB_B_second_song): compresses to 71 of 81 bits, teaches its rest clearly and stops on it, and has an arrow of 1.81 (1.88 before the return was a sign; reversed, one of its lines now ends by a return).
- **Song 3** (JOB_B_third_song): its timing sways, and the same late note weighs 2.2 after sway against 2.9 after steadiness.
- **Song 4** (JOB_B_fourth_song): a figure that returns inside a line, and lines that return whole. It costs 11 rules for 42 notes, its account is 57 of 126 bits, and it is first re-told at note 6, where the inner return has sounded.

The same songs sung in seven equal steps cost more to the ear, while every rhythmic quantity is unchanged. What each quantity would have the engine check on a draft is in JOB_B_second_song.

## Joins
- **Test songs:**
  - my s is their open load, and their predictability dips are the slow signal my signs learn from;
  - their clock is the period my attention locks to, and K₀ prices my pitches;
  - their second lack, nesting, is what my inner figures give without a told size (JOB_B_inner_figures);
  - on their own made-up song, both listeners find the song easier backwards (my arrow 0.93; JOB_B_shared_song).
- **Formulas:**
  - my rules are their "held", and re-telling is their "learned", repaid as "foretold";
  - their ρ finds my rest;
  - on their even song, my returns cut on 6 of their 6 bar lines (JOB_B_the_return);
  - they are told doublings, while I find figures that recur; the two meet where the recurring figures are the doublings.
  - on their three even songs our rests part. Once each line's last note is made long, so that the ends are signed on the notes, the rests agree on all three songs (JOB_B_formulas_songs).

## What it most lacks
**A real listener.** Every number here is from made-up songs: the tunebook bed is closed and the writer's songs are held out. Whether people cut, aim, group and rest where it says is untested. From the notes, only the sound is told (seconds and cents). The beat, the frame, the rest and the line ends are found, the last wherever the notes sign them.

## Understanding, or a description of what songs do? (rule 18)
Each quantity follows from a listener stated before any song: few slots, limited attention, finite memory, and a need to commit before it is sure. Its constants are from the literature or named, and none was read off a song. So it says what any notes would cost to hear, including notes nobody has written. It predicts what no description of songs needs, such as the arrow, or that the same lateness weighs more after steadiness than after sway. But it understands *hearing* music, not yet music's worth. It says how a song is cut, held, placed and understood again, not why being held that way should move anyone.
