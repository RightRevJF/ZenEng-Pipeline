# IDEA_holonomy — the turn a return carries

Seed 5 (holonomy), taken first and out of order: it prices two holes with one quantity. Muse window, 18 Dec 2026.

## 1. The source

Differential geometry. Parallel transport (Levi-Civita, 1917) carries a vector along a curve with no turning relative to the surface. Around a closed loop on a curved surface the vector comes back rotated — its **holonomy** — by an amount set by the curvature the loop encloses: on a sphere of radius *r*, the turn is enclosed area / *r*² (Gauss–Bonnet); in general the turn is the integral of curvature over any surface the loop bounds (Ambrose–Singer, 1953). Physics found the same object independently: Berry (1984, "Quantal phase factors accompanying adiabatic changes", *Proc. R. Soc. A* 392, 45–57) showed a quantum state carried slowly around a closed loop of parameters returns with a phase set only by the loop's geometry, not by how long the trip took; Simon (1984) showed that phase is holonomy.

Read honestly: I read a full exposition of parallel transport and holonomy this session (Unseel, "Parallel Transport and the Failure to Return Home"), and excerpts of Berry-phase expositions and of Robbins's review "Topological phase effects" (arXiv:1008.5331). Berry 1984, Simon 1984 and Ambrose–Singer 1953 I know of; I have not read them in full.

Nearest music prior art (checked this session, read statuses in brackets): Rings, *Tonality and Transformation* (2011) [via reviews/excerpts] — the **pivot interval**: same pitch classes, changed scale-degree hearing, as a measurable interval. Lerdahl, *Tonal Pitch Space* (2001) [via secondary papers] — the same chord in different regions has nonzero distance, priced as tension. Tymoczko (2009) [abstract, introduction and transportability section read] — intervals are not always transportable point to point; chord space is curved. Callender, Quinn and Tymoczko, *Science* 320 (2008) [abstract and supplement excerpts] — literally parallel-transport progressions to compare them. Comma pumps [excerpts] — a just-tuned I–IV–ii–V–I returns 80/81 low: literal holonomy, in tuning, killed by equal temperament. No pricing law for varied return was found.

## 2. The idea in three plain sentences

A listener carries a sense of where home is, and updates it by the smallest change the notes allow. Take the song away and bring it back to the very same chord, and that sense can come back turned: the same notes, heard in a different key. The size of the turn is set by what the journey enclosed, not by how long it took — so a long lazy absence that retraces itself turns nothing, and a return that comes back changed is worth its turn.

## 3. The mathematical object

Work on the harmony stream first; the tune folds in the same way later.

- A **sonority** is a set of pitch classes. A **hearing** of it is a key: a tonic pitch class and a mode (major or natural minor; the joined set already carries mode).
- The listener's state is the current key *K*. **Transport rule** (the connection): hold *K* while each new sonority is diatonic in *K* (all its pitch classes in *K*'s scale). When one is not, move *K* to the nearest key, by circle-of-fifths distance of tonics, in which it is diatonic. Ties: same mode first, then a tonic among the sonority's pitch classes, then major.
- A **loop** is a departure that returns to the sonority it left. Its **holonomy** *H* is the signed fifths-distance between the key carried back and the key started in. *H* is an integer; *H* = 0 is coming home the same, *H* ≠ 0 is coming home turned.
- Because key shifts form an abelian group (the integers), three things are theorems, not hopes: *H* adds when loops are joined; a retraced path cancels exactly; and *H* depends only on which elementary cycles of the chord graph the loop encloses — the discrete Gauss–Bonnet — **not on the loop's length or duration**. Time away cannot buy turn. Only enclosed curvature can, where the curvature of an elementary cycle is its *H*, computable once from the rule.
- **Pricing:** a homecoming gains a term in |*H*| when the turn is then resolved — home re-confirmed by what follows. An unresolved turn is a debt, not a gain. This adds one constant (price per fifth of resolved turn); where it comes from is for the mathematics windows to derive or fit. I flag it rather than hide it.

## 4. Which hole it fills

Holes 3 and 2, with one quantity. *Variation never pays:* a return with *H* ≠ 0 is measurably changed even when its notes are identical to the departure's, and the pricing term pays it. *Time away is cheap:* a lazy absence, however long, that never forces the key out — or retraces itself — returns with *H* = 0 and earns nothing; duration alone buys no turn. The present set cannot already do this: Q prices homecomings by goings away, and its listener's memory fades but does not rotate, so identical return notes are identical homecomings, and two journeys with the same distance-and-duration profile are the same journey to Q even if one encloses curvature and the other does not.

## 5. What it predicts on a made-up song

Three tiny songs, same start and end sonority, worked by hand under the rule.

- **A: C – F – G – C.** Every chord diatonic in C; key never moves. *H* = 0.
- **B: C – F – B♭ – C, then G – C to confirm.** B♭ is not diatonic in C; the nearest key holding it is F (one fifth flatward; G minor ties on distance and loses on mode). The returning C is diatonic in F, heard as V: the homecoming is turned, *H* = −1. The confirming G is not diatonic in F (it needs B natural), so the key is forced back to C and the final C is I again: turn resolved and banked.
- **Lazy: C – Am – F – G** repeated for a minute, then C. Key never forced out. *H* = 0, however long it lasts.

Q sees B's B♭ as farther matter than anything in A, and the same homecoming chord; on worth of homecomings for effort of goings away, A is at least B's equal. Holonomy says the opposite once B's turn is resolved: B's homecoming is worth more, by the price of one fifth of turn. And it makes a second, sharper claim: B stopped at the turned C, with no confirming bar, should sound unfinished where A sounds finished — same final notes, different hearing.

## 6. How it would be shown false

Build made-up pairs matched on Q's terms — same lengths, same distance profiles — differing only in *H*. If resolved-turn returns are not worth more, by the project's own tests and the writer's judgment of the printed score, the pricing law is false. If *H* under this rule disagrees systematically with the heard key on the engine's own songs, the transport rule is wrong. If every nonzero-*H* loop is already priced differently by Q for other reasons, the object adds nothing and should be dropped.

## 7. My own doubt

In the standard discrete models holonomy is forced to vanish: Lewin's GIS and the neo-Riemannian PLR group act simply transitively, so a loop returns its object with the identity label, and equal temperament kills the comma pump. So the curvature here comes from my transport rule, not from the notes alone — and the rule over-fires: B♭ in C is usually heard as a borrowed ♭VII, not as a move to F, so the eager rule will report turns no listener hears. Rings already has the label shift and Lerdahl already prices it as distance; what is new here is only the loop accumulation, the area law, and the pricing — and the retraced-zero half is true by construction, not a discovery about songs. The version where curvature is real rather than stipulated is probably the belief version: a listener whose key-belief fades — the project's own fading memory — updates in an order-dependent way, and there the turn is forced by the notes and the forgetting together. That version is unbuilt, and this page is the discrete sketch of it.

## Addition, 19 Dec: the belief version, and a turn inside one key

The maintainer's push stands: as written, H is silent on the eleven of thirteen engine songs that never change key. The research-vectors window has since computed H from its own evidence-weighing key listener (reports/research_vectors/muse_answers/HOLONOMY_read.md, branch research-vectors): my example B comes home unturned, a real stay in F's region turns the return and the next G–C resolves it. So belief over keys is already built there, and the over-firing my part 7 feared is cured by evidence-weighing. What is still missing is a carried state richer than the key, so the turn can bite in a song that never leaves its key. Of the maintainer's three candidates I take the resting note: expectation of the next line needs a model of lines before it can be hand-worked, and bar weight belongs to the rhythm stream the joined set has just set aside. The resting note is a hearing, not a label — the same notes heard against a shifted centre — which is where hole 3 lives in one-key songs.

**The object.** Key and mode stay given, as in the joined set. The listener carries weights *w* over the scale degrees: how much each degree is currently the tune's resting place. Each line ending adds evidence to its final degree; between lines the weights fade. In symbols, per line: *w* ← λ*w* + *e*, where *e* is 1 on the line-final degree and 0 elsewhere, and λ in (0,1) is the fading per line. Belief shares are *s* = *w*/Σ*w*. The **turn** of a loop — a section returning with the same material — is the shift in belief between its first hearing and its return, measured for hand work as the change in the home degree's share, and in general as the total variation distance between the two share vectors. Two constants are flagged, not derived: λ, and the evidence weight of a line ending (here 1; duration and metrical weight are obvious refinements). The qualitative claims below hold for any λ in (0,1); the over-firing threshold — one odd line ending must not turn the state, a stay must — sets λ's scale, long memory against a line, as research-vectors' 1/64 a half-beat does for key.

**Hand-worked loop, one key throughout.** All notes in C major; only degrees 1̂ and 6̂ receive line endings, so only they are tracked. λ = ½ for arithmetic only; that value is not proposed. Verse lines end on C, C. Bridge lines end on A, A — relative-minor colour, no foreign note. The verse returns and its first line ends on C, identical to the opening.

- After C, C: *w* = (1.5, 0). Share of 6̂: 0.
- After A, A: *w* = (0.375, 1.5). Share of 6̂: 0.80.
- Return line ends on C: *w* = (1.1875, 0.75). Share of 6̂: about 0.39.

The same C ending that opened the song with 6̂ holding nothing now lands with 6̂ holding about two-fifths of resting belief. That is a turned return inside one key, from the notes alone. Further C endings fade the turn back toward 0: resolution, as before.

**Null and lazy cases.** Verse lines ending on C repeated any number of times: share of 6̂ stays 0; length buys nothing. A bridge of A endings lengthened without limit: share of 6̂ rises toward 1 and stops; the turn saturates at the memory span and duration beyond it buys nothing more. One A ending inside a C verse moves the share by an amount set by λ; with λ near 1 it is a touch, not a turn — the threshold the constant must meet.

**What survives of the three theorems.** Turn adds: approximately, for small turns. A retrace cancels: **no** — exact cancellation dies with forgetting, because the return leg is fresher than the outward leg; that is the price of curing the over-firing. Length buys nothing: survives as saturation — the turn is bounded and set by the route and the memory span, not by duration. I state the loss plainly: the discrete version's clean area law does not survive into the belief version; what survives is route-dependence with a bound.

**Pricing.** Still unpriced, and offered as a measurement. PATH's arrival worth (doubt × pull) failed as a quantity on 17 Dec and I do not re-propose it. Whether a turned resting belief is worth more, rather than merely different, is the same open question as before, now askable inside one key.

**Doubt.** Resting-note drift is known territory in modal and chant theory (finalis, reciting tone); what would be new is only the loop quantity and its saturation law, and the renaming risk is real. Line-ending evidence is a choice — bass note, duration and metrical weight could each claim the evidence role, and the object does not yet say which. And λ has no origin yet: until it is derived from the joined set's own fading memory rather than chosen, the turn's size is a sketch, though its existence in one key is not.

**The turn under the set's own fade (added 19 Dec, at the maintainer's ask).** My λ need not be chosen: the joined set already fades memory by weight (t/H + 1)^(−1/2), H = 4 seconds, one clock (reports/formulas/EQUATIONS.md, branch formulas; the formulas window's NOTE_key_lift.md uses the same law to derive what a key lift is). Put that fade in place of λ: a line ending of age t seconds weighs (t/4 + 1)^(−1/2) in the resting-note belief. For the hand-worked loop with lines of 4 seconds, the five line endings at the return have ages 0, 4, 8, 12, 16 seconds and weights 1, 0.71, 0.58, 0.50, 0.45. The C endings (ages 0, 12, 16) weigh 1.95 together; the A endings (ages 4, 8) weigh 1.28; share of 6̂ at the return is 1.28/3.23, about **0.40** — the same two-fifths the λ = ½ sketch gave, now with no constant of mine. With lines of 2 seconds the share is 0.41: the power-law fade has no single span, so the turn is steady across song-like line lengths. On line-ending evidence being a choice: the maintainer is right that it is not arbitrary for songs with words — line ends are where the engine already places its long notes and its closes — and the natural evidence weight is that long note's duration, which the fade then weighs by age. What remains chosen is only that resting belief is fed at line ends rather than continuously; the tune stream's own dwell could feed it continuously under the same law, and that variant is the obvious next form.
