**Mantra: engine checked** (JOIN_design_rv.md and its open point; the formulas window's A1; READING_expectation §1c, raw material). **Goal:** a framework from the notes alone that knows the music works and writes it; not imitation. **Mathematics first:** derivation only; nothing on this page has been run.

# Good matter: what a listener values in a unit on its first hearing (17 Dec, 23:10 ET)

*The open point of the join (JOIN_design_rv.md, "what would show it false", 1): random notes laid in a song's own pattern of returns still read as high as the song. Neither set yet reads whether the matter is good.*

## The derivation
1. **A return pays only for what was held** (the join's gate m_r; F3). What is held after one hearing is not the whole unit: it is what the listener could encode in one pass. Two hearings consolidate a melody (Schellenberg and Habashi 2015).
2. **One pass encodes a gist first, then details,** within a few chunks (Cowan 2001). For a melody the gist is its contour and its rhythm: a melody is recognised by its contour before its intervals, and contour survives transposition and the first days of memory. The details are the exact intervals.
3. **Split the unit's information under the style:** IC_style(u) = IC(gist) + IC(details | gist).
   - **The gist is held after one hearing** with a probability that falls as IC(gist) passes what one pass can take, C₁ bits. Call it h(u) = min(1, C₁ / IC(gist)).
   - **The details are what make the unit itself,** and not some other unit with the same gist. A return of a unit whose details are common is confused with the style's own stock, so it foretells little that is the song's own (𝒥_self). Call the unit's distinctiveness δ(u) = IC(details | gist) / len(u).
4. **So in the join, the share held is m_r = agreement × k(g) × h(u),** and the foretelling by matter grows with δ(u). A unit is good matter when:
   - its gist is simple enough to be held at once (low IC(gist)), **and**
   - its details are uncommon enough to be its own (high IC(details | gist)).
5. **This is not a new term.** It is the gate m_r, made honest about what one hearing can hold. h(u) and δ(u) are both read from the same listener Q_style that the set already has.

## What it predicts (expectations, written before any run)
- **A1** (random notes in the song's own pattern of returns): random notes have a random contour, so IC(gist) is high, h is small, the returns are little held, and the join pays little. **The join should now lower A1 on most songs.**
  - *At risk:* if the made-up songs' own tunes also have near-random contours (the yardstick's generator draws steps at random), h is small for them too, and A1 survives against those songs. That would say more about the generator than about the join.
- **The earworm figure, as a check** (Jakubowski et al. 2017: common global contour, uncommon intervals). That is exactly low IC(gist) with high δ. This is a verification of a figure from the reading, not a test on songs.
- **A loop of a simple unit:** h = 1, but δ small (common details) and nothing new foretold once held. So it is low, as the join's vamp line says.
- **A through-composed song of simple units:** h = 1 per unit, but no returns, so the gate has nothing to pay. It is low at the upper scales.

## The constants
- **C₁, the bits one pass can hold:** about 4 chunks (Cowan 2001) times the bits of one contour step (up, down or same under the style, about 1.5 bits), so about 6 bits. **Borrowed, not fitted.**
- **The gist:** contour (the sign of each interval) and rhythm (the lengths). The details are the interval sizes given their signs. **Assumed**, from the melody-memory literature named above.

## What would show it false
1. **A1 survives the join** with h in it, on a generator whose tunes are not near-random in contour.
2. **Songs written to the join** come out as one contour repeated with odd intervals: a recipe. The clone test's interval part should be read first.
3. **h does not track the memory figure:** a unit with a simple contour is no better held after one hearing than a unit with a random contour, when read by the same listener. *This one is a check of the borrowing, not of the join.*
