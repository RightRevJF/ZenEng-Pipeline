# Checking I3: "The vowel must fit the pitch" (judging research, 14 Dec 2026, 02:17 pass)

**Mantra: engine checked** (I3 and `i3_vowel.py` on main at 4389c039, selftest 6 of 6 reproduces; Friedrichs, Maurer, Rosen and Dellwo 2017, "Vowel recognition at fundamental frequencies up to 1 kHz reveals point vowels as acoustic landmarks", JASA, accepted manuscript at discovery-pp.ucl.ac.uk/1571133; P1's records on luthier-v8-stage1 at 2f79ee73, keys and fields only, no reading); **goal** (a derivation is judged first on whether its steps hold); **mathematics first** (made-up lines only: `i3_check.py`, output in `i3_check_output.txt`).

| step | holds? | why |
|---|---|---|
| 1. headroom: if F0 > F1, no harmonic carries F1 | **the physics holds; the inference to "lost" does not** | Below. |
| 2. the cost falls on exposed notes | **holds as a definition** (axiom 5), as the page says | - |
| 3. EXPECT, the chance level | **faulted** | It pools stressed and unstressed vowels. Below. |
| 4. the law (AVOID; the kept side has more headroom) | **follows only if 1 and 3 hold**; its P1 falsifier needs a mend | Below. |
| "predicts Window 39's null" | **too strong** | I3 is consistent with the null only if few of the 1,286 karaoke tracks climb past their vowels' limits. It predicts a rise in open vowels on the top third **in the songs that do climb** (most female leads above A4 for /i/). That is a sharper test than "predicts the null", but Window 39 did not split songs this way. |

## Step 1: the vowels I3 protects stay recognisable above their F1
The step is exact about F1: above it, no harmonic sits on the resonance. But axiom 2 says a vowel is known by F1 **and F2**, and F2 is still sampled. So whether the vowel is lost is a question for listeners, not a consequence of the axioms.

Listeners have been asked. Friedrichs et al. (2017) tested vowel identification at F0 from 220 to 1,046 Hz. **The point vowels /i a u/ stayed identifiable up to almost 1 kHz**, far above their F1. Mid vowels (/e ø o/) fell to chance, and /y ɛ/ declined. These were vowels produced at those pitches by three women, heard alone, not words in a pop line.

So step 1 marks exactly the wrong vowels. **I3's violations are mostly /i/ and /u/** (lowest F1), and those are the two that listeners still recognised. If a pitch–vowel cost exists, it is better sought in the mid vowels and with identification data, not at H = 0.

## Step 3: the chance level mixes vowel choice with stress
- EXPECT draws from **all** the song's sung vowels, stressed or not. Exposed notes (highest, longest) carry stressed syllables, as good prosody requires. So EXPECT compares stressed vowels on peaks with a pool that is mostly unstressed.
- And every unstressed AH (schwa) is given Hillenbrand's /ʌ/, the vowel of "cup", F1 621 Hz for men. Real schwa's F1 is lower than that, and the code adds a large block of "open" vowels to the pool that could never stand on a peak.
- **Made-up example** (tenor, three lines ending on "free / me / see" on G4 to G#4): the same stressed words on the same notes read AVOID −0.667 with no unstressed syllables, and **−0.833** with three schwas a line. Nothing about the vowel–pitch fit changed.
- **Mend:** draw the chance level from stressed syllables only (P1's records carry a `stress` flag per note), and drop the AH0-as-/ʌ/ mapping.

## The P1 falsifier: a pitch-only pair reads "lower is kept"
Falsifier 1 counts pairs that differ "in an exposed syllable's pitch or vowel". Where only the pitch moved, H moves by exactly the interval, whatever the vowel. For example, the same word "free" a tone lower gains 2 semitones of headroom. So those pairs test "the writer kept the lower note", which the page itself rules out for B2 probes ("raising a note lowers H by construction"). **Mend:** count only pairs where the vowel on the exposed note differs, or compare each side's H to its own chance level at the same pitch.

## What P1 can carry (fields only; nothing read)
- P1's 18 records carry words on every note (`text`) and a `stress` flag, so I3's words are present.
- **They carry no voice type.** I3 needs men's or women's F1, so the voice must come from each songbook, as the tempos did.
- Their pitches run from A2 (45) to B♭5 (82). Whether a record's midi is the sounding pitch or a written octave must be settled per song before any H is read.

## Verdict on I3's steps
- **Step 1's physics holds, but the inference that the vowel is lost does not**, and listener data contradict it for /i/ and /u/, the vowels it mostly flags.
- **Step 3's chance level is confounded with stress.**
- **The P1 falsifier would count pitch-only pairs as wins for headroom.**
- I3 goes back to test songs. **I3 on P1 waits** for the mend and for each P1 song's voice type. No reading was taken.
