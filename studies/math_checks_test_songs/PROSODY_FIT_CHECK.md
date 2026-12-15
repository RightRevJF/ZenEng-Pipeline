# Checking PROSODY_FIT (PR03), the floor check the engine prints beside every build (test songs, 15 Dec 2026)

**Mantra: engine checked** (PR03's page on research-vectors; `studies/bench/pr03.py` and `lib/luthier/build_checks.py` on luthier-v8-stage1 at 90f9b865; v55's Table IA: PROSODY_FIT prints, stops no build, passed its probe at home 14 of 14 and away 0.856 on 146 CoCoPops pairs); **goal** (a check the engine prints is held to the standard the new derivations met); **mathematics first** (made-up lines only: `prosody_fit_check.py`, which calls pr03.py's own `assign_s` and `read_line` on hand-built syllables; output beside it; run `git show origin/luthier-v8-stage1:studies/bench/pr03.py > /tmp/pr03.py` first). No song read. Under the maintainer's 07:05 queue, item 3.

The made-up line: "I walked along the river home", 4/4, the stresses on downbeats and mid-bar beats, the nucleus on HOME (the last content word, as pr03.py assigns it).

| step (PR03's page) | holds? | why |
|---|---|---|
| the principle (sung words decoded as speech: prominence by length, pitch and position; the phrase end lengthened; pitch drifting down and resetting) | **holds as a premise** | The speech sources it cites (Fry, Klatt, Wightman et al., 't Hart et al., Pierrehumbert). |
| s(i), the spoken prominence levels 0 to 3 | **holds as stated** | The nucleus as the last content word is the default the page names. |
| m(i) = z(metric weight) + z(log duration) + z(pitch against the line's median) | **holds as defined** | Each term z within the line. |
| PROSODY_FIT = Spearman ρ(s, m) | **holds as arithmetic; it rewards what forbid 4 forbids** | A. |
| the phrase-end lengthening in the principle | **read on the stressed syllable only** | B. |

## A. The pitch term and forbid 4 pull opposite ways
- The principle takes declination from speech: pitch falls across a statement and resets, so the nucleus, at the end, sits **low** in the line. Forbid 4 marks a statement line whose stressed syllables climb to the end.
- But m's pitch term gives a syllable more prominence the **higher** it sits against the line's median. The nucleus carries s = 3, so ρ rises when the nucleus is high.
- **Same words and rhythm:** stressed pitches falling across the line (speech's shape) read **FIT 0.761, no forbid**; climbing to the end read **FIT 0.866, forbid 4 marked**.
- So the channel of record (FIT) prefers the setting the page's own forbid marks. In speech, a nucleus is marked by a pitch **movement** (an accent), not by height above the line. Height against the median is not the cue the principle names.
- **Mend (for PR03's author):** read pitch prominence as a local accent (the syllable's pitch against its neighbours, or its pitch movement) rather than height against the line's median. Or drop the pitch term from m, and keep pitch only in forbid 4 and DECLINE. Then show on made-up lines that a declining statement line reads FIT at least as high as a climbing one with the same rhythm.

## B. The principle's phrase-end lengthening is rewarded only on a stressed syllable
- The principle lengthens "the end of a phrase", and its constants (Klatt 1976; Wightman et al. 1992) are phrase-final lengthening. In English that falls on the last syllable, stressed or not.
- m's duration term pays only where s is high. **A feminine ending ("... the river") with its last, unstressed syllable held, as speech lengthens it: FIT 0.777. The stressed RI- held instead: FIT 0.905.**
- FINAL_LENGTH, as coded, reads the last stressed syllable, not the last syllable.
- **A wording mend:** say that PR03 reads lengthening as a cue of stress, and that phrase-final lengthening of an unstressed last syllable is outside it. Or add the final syllable's lengthening as its own cue, with its own constant.

## What is sound
- Transposition leaves FIT unchanged (pitch enters as z within the line), as the page's control says.
- The forbids are well defined, and each reads one thing the page names.
- The home and away probe results (Table IA) stand. They test stress against the rhythm and length. Neither A nor B is a stress-damage case.

## Verdict
- **The premise and the definitions hold.** FIT is a well-defined correspondence.
- **A: its pitch term rewards height where the principle asks for declination, so FIT prefers what forbid 4 marks.**
- **B: phrase-final lengthening is read only on stressed syllables.**
- **The print stays a floor print** (it stops no build). Neither A nor B touches the stress and rhythm cues, which carry its probe results. But a build's FIT gains from climbing lines and from length on stressed final syllables, by an unknown amount per song.
- **Back to PR03's author (research vectors, silent since 18:19; the maintainer meanwhile): A to mend, B to word.**
