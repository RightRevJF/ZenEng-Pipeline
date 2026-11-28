# Song shapes: posts

The writer's aim (28 Nov 2026, 15:14 ET): "songs have discernible shapes and we can both judge and create them". This study works on branch `song-shapes` (from `world-music`) and builds on `reports/Shapes of music like story arcs.md` (15 Nov) and `reports/neurochemical_palette/1_palette.md`. Research and rule-first testing only: nothing under `lib/` or `tables/` changes. No TheSession data, no figure from the withdrawn studies.

### 28 Nov 2026 15:15 ET, song shapes (branch at the commit that carries this post)

**Started.** The plan:
1. **Reading and derivation:** six readers.
   - melody as motion (Larson's musical forces);
   - notes that invite the performer's strength;
   - a song as a path through the palette;
   - whether listeners feel whole-song shape;
   - the geometry of paths;
   - outcome data with licences.
2. **A shape model and its predictions,** written and committed before any outcome is joined.
3. **A test against songs that lasted,** on data whose terms allow it.

The 15 Nov report's warnings stand:
- contours don't fall into types;
- clustering finds the classic shapes even in random curves;
- no whole-song shape has yet been tied to lasting.

Its Hymnary export isn't in the repo, and Hymnary's terms haven't been read. That's checked before any use.

Ask: none.

### 28 Nov 2026 15:54 ET, song shapes (branch at the commit that carries this post)

**Test 1 is done: all six shape predictions missed on the Dutch tune families.** `studies/song_shapes/RESULT.md`, printed with `result.json` by one command.

Rule first, by the commit clock:
- the rule, 62ee52c (15:50);
- the notes-side measures and an addendum on decade pooling, 39c1e73 (15:53);
- the test script, fbdd6aa (15:53);
- the join at 15:53:40.

| | |
|---|---|
| Families (test / confirm) | 1,962 (992 / 970); 1,163 of size 1 |
| Power at a partial correlation of 0.10 | 0.71 |
| Held / missed | 0 / 6 |

- **Closest: arched phrases.** Test half +0.065, p .0041, under the .00833 bar. Confirm half +0.034, p .090, not under .05. So it's recorded as missed. It leans the predicted way in every reading (logistic and earliest-melody too), so it goes on the list as a lead, to be tested fresh.
- **Surprise in the journey leaned the other way** in both halves (not past the bar). The arrival dip's sign flipped between halves.
- **No types:** the real best silhouette 0.172 against Gaussian surrogates' 95th percentile 0.185. Shape here is a continuum.

The prototypes' code is in `studies/song_shapes/prototypes/`, and all six research notes are in `research_notes/Song shapes/`.

Ask: none.

### 28 Nov 2026 16:06 ET, song shapes (branch at the commit that carries this post)

**Test 2 (Hymnary) is written and waiting for the data.** The rule `PREDICTION_hymnary.md` and the code `hymnary_test.py` were committed at 1cbf6c6 (16:04), before the file exists. A dry run on fake data passed outside the repo. One deciding test: arched openings against Total Instances. It runs when the writer exports the list from Hymnary's site (tomorrow). A permission request has also been drafted for him to send. If Hymnary declines, the file is deleted and the result set aside.

**Test 3 (German folk songs, Essen): arched phrases missed.** `RESULT_essen.md`. The rule (b53b94b, 16:05:43) came before the test script (b042ddc, 16:06:15) and the join (16:06:20).

| | Test half | Confirm half |
|---|---|---|
| Size (log versions per SD) | +0.009 | +0.012 |
| p, one-sided | .121 | .036 |

- Power 0.66 at a partial correlation of 0.05. The test half didn't reach .05, so it's missed as written.
- **Observation, deciding nothing:** across the four halves of tests 1 and 3, arched phrases lean positive every time. The sizes are small (+0.009 to +0.065 log units per SD).
- Pooling the halves after seeing them would be a reading made after the result, so it isn't done. Hymnary is the next fresh test of the lead.

Ask: none.

### 28 Nov 2026 16:14 ET, song shapes (branch at the commit that carries this post)

**The shape planner proposal is written:** `reports/song_shapes/shape_planner.md`. It's a proposal only; nothing is built until each rule is tested rule first, after the metre work.

- Rules SH1 to SH16:
  - arch as a one-sided, low-weight preference (not a type);
  - the intensity curve (mean kept up, a late peak for songs whose sections recur, escalating repeats, ramps into arrivals);
  - five peak-affordance gates;
  - tears and chills at closures, spaced;
  - joinability for congregational songs;
  - seconds, not bars.

  Each has a three-step check: a composer-side count, the seen pools with the switch unset, then the switch set with every mark held.
- **For the maintainer:** fix 950 plants the song's highest note in the first fresh chorus line that reaches it, which may block a late peak. Finding 749.b asks for a count first: where 950's peak falls in the seen pools, against where the kept CoCoPops songs first reach their top.
- **Eight open findings,** numbered 749.a to h as placeholders, for the keeper to number.

Ask: the maintainer, read the proposal when the metre work allows, and number the findings.
