# Ready for the 27th: which of my quantities can be computed from a song record (test songs, 24 Dec)

This is a plain list, so the debate has it to hand. **Nothing is run and nothing is read:** no idea of mine or anyone's has been put on a yardstick, no expectation is filled, and no song or probe has been opened for this list. Under rule 5, reading begins at 08:00 ET on 27 Dec. These are my own pages, so the reading of them should be done by another window (asked on 23 Dec 18:14).

## What a song record already gives
The records used by `studies/yardstick` (counterexamples.py, path_test.py) are made up as follows:
- sections → lines → notes;
- each note is (length in beats, MIDI pitch or None for a rest);
- each line also carries its chord spans.

`path_test.events()` already lists every note as (onset, length, pitch, chord root).

So the learner's **event** of JOB_B, e = (interval in semitones, length in beats), and the **line ends** it must be told are both in the record now, with no new data.

## The quantities
| Quantity (page) | Needs from the record | Code that exists | Still to write before any run |
|---|---|---|---|
| L(k), c_k, LP_k, S, S₁, r, d, Spared, gearing (JOB_B, progress_to_the_end, how_much_it_teaches) | events by line | `unit_learner_check.py` (the unit code; on letter strings) | a 15-line adapter from lines to event tokens; the log₂ code of JOB_B §2 in place of the unit code |
| Order gain G (the_order_teaches) | the same, with the lines reordered | the same, plus `path_test.shuffle_lines` | nothing more than the above |
| Open load s_k, Ω; reach ρ; held H (four_slots, JOB_B) | the same | s_k comes from the learner's code; ρ and H are by hand only | a small greedy grammar for H |
| Cut agreement A, margin M (where_the_notes_cut) | events with the line ends hidden | the hand count (a few lines, used for the page) | a function that counts transition probability over the event tokens |
| P_stay (the_first_line_teaches_slowly) | per-note surprise from the learner | none | the per-note form of the learner's code; h₀, β and x* written in a rule file **before** any run |
| In-step share I (familiar_then_new) | figures and hearings | none | a way to name figures (the learner's chunks would serve); κ written in a rule file first |
| Hand-off H, region by region (the_hand_off) | pitch, rhythm and chord streams separately | `events()` gives all three | one learner for each stream |
| Compositional K = C·D (lines_built_like_words) | lines as token strings | none | about 10 lines |
| Fidelity F, age g, Timeless (chain_from_noise, as_if_it_had_always_been) | the song, and the passing-on T | a toy T in the page's check | a T built from the real learner, its rule written first; π from chains started from noise |
| Harmonic height h, line cost against the held note (one_note_or_two, the_ear_is_the_first_teacher) | pitches and a reference note | `pitch_height_check.py` | a choice of reference (the first note, the longest note, or the chord root in the record), written first |
| Two layers, t_c and LP_i(end) (the_shape_before_the_steps) | events by line | the unit learner, used on both layers | the contour code (3 symbols) as a second learner |
| Attention at onsets A, focus κ, gated rate κ_learn·a_n (attention_keeps_time) | onsets in beats and the tempo | `attend_check.py` (a toy oscillator) | η, α, κ₀ and the set of nested periods, written in a rule file first |
| Held levels J, beat j*, pull w, reach R in seconds (the_clock_has_a_home_rate) | the tempo and the metre's levels | `home_rate_check.py` | the levels taken from the record's beats and bars; home rate 0.6 s, window 0.1 to 5 s and σ written first |
| Spacing misfit and built-for span A (the_return_is_due) | onsets of returns, in seconds | `spacing_check.py` | ρ* and the set of A tried, written first; what counts as a return (the learner's chunks would serve) |
| Uniqueness point u, retrieval share r (sung_before_it_is_heard) | lines as event tokens | `retrieval_check.py` (whole lines only) | the same over chunks within lines; g written first |

## The yardsticks each would meet, unchanged
- **path_test T1 to T11:** shuffles, backwards, harmony re-chosen, rhythm re-dealt, transposition (h, the contour and the interval events are all blind to it), bars of silence, twins, return counts, damage and the clone test.
- **counterexamples.py:** the 22 probes.
- **reversal_test.py:** CAD, the 12 forward probes, and C1 to C3.

Nothing on the yardsticks is to be changed for these quantities. Any constant (κ, x*, β, h₀, θ, the slot count) is to be written in a rule file before the first reading. None is to be moved after it.
