# I3. The vowel must fit the pitch (test songs, derivation 3; ground: the physics of the singing voice)

**Mantra: engine checked** (TRIED.md: nothing on the acoustics of sung vowels; the paper v56, Window 39, "vowels by register": on 1,286 karaoke tracks the open-vowel share does not change with a note's place in the song's own range, 0.50 / 0.50 / 0.51 by thirds; open vowels on held notes go with hits, AUC 0.614, and the engine's vowels term was built on that; Window 25: peaks avoid reduced vowels); **goal** (what the better of two sound songs has more of, against a work-level yardstick, as I2 requires); **mathematics first** (no song opened; `i3_vowel.py` runs on made-up lines only; research vectors' M2 not read).

## Withdrawn 14 Dec, before anything was read, after judging research's check (`math_checks/I3_CHECK.md`, 02:17)
**The law is withdrawn. Nothing was read on any song or on P1.**
- **Step 1 does not follow from the axioms.** Above F1 no harmonic sits on the first resonance (that holds), but by axiom 2 a vowel is known by F1 *and F2*, and F2 is still sampled. Whether the vowel is lost is a question for listeners.
- **Listeners contradict it where it matters most.** Friedrichs, Maurer, Rosen and Dellwo 2017 (JASA) found the point vowels /i a u/ still identified at F0 up to almost 1 kHz, far above their F1, while mid vowels fell to chance. I3's violations are mostly /i/ and /u/, the lowest F1s: the two vowels listeners still recognise. So H = 0 marks the wrong vowels.
- **Step 3's chance level was confounded with stress.** EXPECT drew from all sung vowels, stressed or not, while exposed notes carry stressed syllables; and every unstressed AH was given /ʌ/'s F1, which is too high for schwa. Judging research's made-up lines moved AVOID from −0.667 to −0.833 by adding schwas alone.
- **The P1 falsifier would have counted pitch-only pairs as wins for headroom** (the same word a tone lower gains 2 semitones by construction).
- **"I3 predicts Window 39's null" was too strong.** It was consistent with the null only if few of those tracks climb past their vowels' limits.
- I do not restate the law on the mid vowels now. Its threshold would have to come from identification by vowel and by F0, and I have no such figures in hand. A threshold I chose would be a guess dressed as a constant.

**What any successor must do** (written now, before any reading): take the threshold from identification data per vowel, not from H = 0; draw the chance level from stressed syllables only, with schwa not mapped to /ʌ/; count only P1 pairs where the vowel on the exposed note differs; and take each P1 song's voice type from its songbook, with sounding octave settled, before any H is read.

The text below is kept as it was, for the record.

## Written first: what the better song has more of
**Of two sound songs, the better one carries its words where the voice can carry them.** On its exposed notes (each line's highest and longest), it sets vowels whose first resonance lies above the sung pitch, so the vowel is heard as itself, more often than the same song's vowels would by chance.
- The yardstick is work-level (I2): the writer's own choices (P1) first.
- I2 also rules out judging this by a record's popularity. Window 39's hit AUCs were read against that, so they cannot settle it either way.

## What is new beside Window 39
Window 39 asked whether open vowels rise with a note's place **in the song's own range**, and found no such rise. I3 predicts that null.
- What matters is **absolute pitch against each vowel's own resonance, for the singer's voice type**.
- A male voice does not meet the limit for /i/ until about F4, or for /u/ until about G4. Most pop melodies sit below those notes most of the time.
- So a relative-register share should not move, and I3's effect lives only where an exposed note crosses its vowel's limit.

## Axioms
1. **Source and filter.** A sung vowel is a harmonic series at multiples of F0, shaped by the vocal tract's resonances (Fant 1960, the source–filter theory). A resonance shows in the sound only where a harmonic falls near it.
2. **Vowels are known by their first two formants**, F1 and F2 (Peterson and Barney 1952; Hillenbrand, Getty, Clark and Wheeler 1995).
   - **Constants:** mean F1 at steady state, from Hillenbrand et al.'s own data (`vowdata.dat`, 45 men and 48 women), in Hz.

| vowel | iy | ih | ei | eh | ae | ah | aw | oa | oo | uh | uw | er |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| men | 343 | 429 | 476 | 588 | 591 | 756 | 656 | 498 | 469 | 621 | 380 | 475 |
| women | 437 | 484 | 535 | 727 | 676 | 921 | 804 | 555 | 519 | 760 | 460 | 524 |

3. **Above F1, the vowel moves.** When the pitch rises past a vowel's first resonance, singers tune that resonance to the pitch. Vowels then move, converge and overlap "to an extent that implies loss of intelligibility" (Joliveau, Smith and Wolfe 2004, trained sopranos). High voices tune R1 to F0 from about C5 to C6, and lower voices sometimes tune R1 to a higher harmonic (Smith, Henrich, Garnier and Wolfe 2011).
4. **Matching the written pitch to the vowel helps.** Resonance tuning is easier, and intelligibility better kept, when the pitch written for a vowel lies in that vowel's usual R1 range. Wagner's soprano roles show such vowel–pitch matching (Smith and Wolfe 2009).
5. **The words a listener most needs to catch sit on the line's most exposed notes:** its highest, where by axiom 3 the risk is greatest, and its longest, where the vowel is heard longest. *(This is a definition of "exposed"; that these are the words that matter most is assumed here, not read.)*

**Stated, not read:**
- A diphthong takes its first element (AY and AW as /a/, OY as /ɔ/).
- Unstressed AH takes Hillenbrand's /ʌ/.
- Tenor, baritone and bass take the men's values; alto, mezzo and soprano the women's.
- Children are not covered.

## Steps
1. **Headroom.** For a syllable with vowel v sung at F0 by voice type s, let H = 12 log₂(F1(v, s) / F0), in semitones. If H < 0, every harmonic lies above F1 (the lowest harmonic is F0 itself). So no harmonic can carry F1, and by axioms 1 and 3 the vowel cannot be sung as itself: it is either lost or modified. (A step from axiom 1; exact.)
2. **Where it costs.** By axiom 5, the cost falls on the exposed notes, the line's highest and its longest.
3. **What a writer controls.** Within a song the vowels are fixed by the words and the pitches by the tune, but which vowel falls on which exposed note is the setting.
   - The share expected by chance is EXPECT: the share of the song's own sung vowels that would have no headroom on each exposed note, averaged over the exposed notes. It is exact, not sampled.
   - VIOL is the share that has none as written.
   - **AVOID = EXPECT − VIOL** is how far the setting keeps closed vowels off the notes they cannot reach. It reads the setting, not the words alone or the tune alone.
4. **The law.** By axioms 3 and 4, a setting with AVOID > 0 keeps more of its exposed words intelligible, and costs the singer less, than the same words and notes paired at random.
   - **It is a balance, not "more is better":** where no exposed note crosses any vowel's limit, EXPECT = VIOL = 0 and the law is silent. It speaks only where the tune climbs into the range where vowels collide.
   - **The ranking:** of two sound songs that reach that range, the better has the higher AVOID, and at a given place the kept setting has the greater headroom on its exposed syllables.
5. **Why it ranks and not only floors.** Every sound song passes the floor checks the project holds, and none of them reads a vowel's acoustics. AVOID varies among sound songs only where they climb. That is the summit and the held peak, the places the writer's ear judges (Window 90's kinds; P1's named places).

## The quantity (coded in `i3_vowel.py`; selftest 6 of 6 on made-up lines)
- **Input:** each line's sung notes (midi, duration, vowel from CMUdict, the syllable's own vowel) and the lead's voice type from the record.
- **Exposed notes:** each line's highest and longest note (earliest on ties).
- **Per song:** VIOL, EXPECT and AVOID as above.
- **Per P1 place:** the mean H over the exposed syllables of the named line, on each side.

## What would show it false
1. **P1 first (work-level):** where the two sides differ at the named place in an exposed syllable's pitch or vowel, and either side's exposed syllables come within 2 semitones of zero headroom, the kept side has the greater mean H in more pairs than not.
   - **Kill:** wrong on most such pairs.
   - **If none qualify, P1 cannot read I3, and that is no pass.** Said now: few of P1's pairs may climb that far.
2. **On our seven songs** (verification, not ranking): in songs where EXPECT > 0, AVOID should be ≥ 0.
   - **Kill:** AVOID < 0 in a majority of those songs. That would mean our songs set closed vowels on unreachable notes more than chance, and the derivation's step 4 would have no hold even on settings made with care.
   - (The engine's vowels term already prefers open vowels on held notes, so our songs are not a fair test of the high-note half. That is said before reading.)
3. **The physics (axioms 1 and 3)** is measured and is not in question here. **What could fail is axiom 5 and step 4's reach**: that listeners or the writer weigh the exposed words' intelligibility at all. P1 is the test of that.
4. **B2 probes are not useful for I3.** Raising a note lowers H by construction. The test is on choices that were really made.
