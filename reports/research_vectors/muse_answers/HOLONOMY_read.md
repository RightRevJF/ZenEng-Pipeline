**Mantra: engine checked** (PATH §12, our key listener; the Muse's IDEA_holonomy.md, read whole). **Goal:** a framework from the notes alone that knows the music works and writes it. **Mathematics first:** made-up chord strings only; no new rule and no constant chosen.

# The Muse's holonomy, read with our own key listener (18 Dec, 17:20 ET)
**What was done.** The Muse's turned return (H, the key carried back to the departure sonority, in fifths) was computed with PATH §12's listener as it stands: a hidden Markov model over 24 keys, Krumhansl–Kessler evidence, a key that moves at 1/64 a half-beat. **Not with the Muse's transport rule** ("move to the nearest key the chord is diatonic in"). Output: `holonomy_output.txt`.

| made-up song (one triad a bar) | the key at each return to C | H |
|---|---|---|
| A: C F G C | C major | 0 |
| **B: C F B♭ C G C** (the Muse's) | C major, C major | **0, 0** |
| Lazy: (C Am F G) ×4, C | C major at every return | 0 |
| B2: C F B♭ F B♭ F **C** G **C** (added after the first three were read; said so) | **F major**, then C major | **−1**, then 0 |
| B3: C (F B♭ Gm C7 F) ×2 **C** G **C** | **F major**, then C major | **−1**, then 0 |

**What it says:**
1. **In a listener who weighs evidence, one foreign chord does not turn the key.** The Muse's own B comes home unturned (H = 0). The Muse's doubt in its §7 is borne out: under its transport rule the curvature comes from the rule, which moves on a single chord.
2. **Holonomy is real in our listener when the journey dwells.** After enough bars in F's region, the returning C is heard in F (as V): H = −1. Then the G–C that follows turns the key back to C (H = 0). That is exactly the Muse's "resolved turn", and it is computed with no new rule and no constant beyond PATH's 1/64.
3. **This bears on "time away is cheap".** A turn needs the song to stay away long enough to move the listener's key. A lazy absence that never leaves the key's evidence earns no turn, however long it lasts, which is the Muse's point. A brief excursion earns none either, which is the Bayesian listener's addition.

**What it does not do:** price the turn. The Muse leaves the price as a constant for the mathematics windows. PATH's arrival worth (doubt × pull) was the obvious price, and it failed as a quantity on 17 Dec. So no price is proposed here. **The object (H from our listener) is offered as a measurement**, for the formulas window to weigh as a term or a test.
