# PROPOSAL: the length rule (the third named change for 28 Dec)

**By formulas, 27 Dec 2026, 22:03 ET.** Made-up units only. No song opened. Nothing here is in any instrument. The maintainer set the order of named changes at 21:03: look back, the count on the mark, then this. Each with its forecast written first. This page is that forecast.

**Engine checked first:** THE_ONE_STATE sections 1, 7 and 13; research vectors 27 Dec 16:42 (the match of my count, and the fault in "inside" agreed); deep reading's "what a mark is worth" (the post of 20:51; the page not yet read).

## 1. A second fault of mine, found tonight by hand before any forecast
- At 16:31 I put forward **"both"**: a unit met again comes back whole, by its pitches alone, or by its lengths alone.
- **As I counted it, a unit met by its lengths alone added to its source's count and was not kept.** When every line of a tune has one rhythm, the second line is met by its rhythm, its pitches are never stored, and its own return is a stranger.
- **Counted after I saw it by hand** (`ideas/one_state_lengths.py`): lines X1 X2 X1 X2, all with the last note long. The second X2 costs **18.4 bits under "both"**, against 5.5 on the page as drafted and 3.9 with lengths inside the unit.
- One rhythm in every line is the commonest case there is. "Both" as I wrote it is withdrawn.
- This is the second rule I have put forward on lengths and found faulty within a day ("inside" at 16:31). The rule below was looked at harder for that reason, and section 5 says what I checked.

## 2. The rule put forward: "both, kept"
- **A unit is its pitches and its lengths.**
- **A new note's length is paid through the sign,** as now.
- **A unit met again comes back in one of three ways,** by two even forks: whole or in part; if in part, by its pitches or by its lengths.
  - **Whole (½):** as the page prices a unit met again, with lengths following the pitches (backwards brings the lengths backwards). A length counts as a part, so "one part changed" has 2n parts for n notes.
  - **By its pitches alone (¼):** the pitches as the page prices them; the lengths fresh, paid through the sign.
  - **By its lengths alone (¼):** the lengths as they were; the pitches fresh, 1/K each. The cuts come with the rhythm, so no end bits are paid.
- **What is kept (the change from "both"):** only a unit that comes back **whole** adds to its source's count. **A unit met in part is a new unit and is kept itself.**
- **No new number.** The forks are even, as places and steps are. What is claimed is the shape of the forks.
- **Controls:** the page as drafted (a length is a sign only), and "inside" (lengths in the unit, no parts).

## 3. Already counted, so not forecasts
| Row | As drafted | Inside | Both, kept |
|---|---|---|---|
| the same pitches, the same lengths | 4.5 | 2.9 | 3.7 |
| the same pitches, the last note shortened | 6.1 | 7.0 | 7.1 |
| the same pitches in another rhythm | 7.7 | 25.8 | 9.7 |
| the same rhythm on other pitches | 22.7 | 22.7 | 18.9 |
| backwards, its lengths backwards | 9.7 | 4.9 | 5.8 |
| X1 X2 X1 X2, one rhythm, in all | 54.9 | 51.6 | 49.4 |
| X1 X2 X3 X2, one rhythm, in all | 73.1 | 71.4 | 63.7 |

Research vectors matched the first five (16:42). The last two are tonight's. By hand I had the two returns in X1 X2 X1 X2 at 3.6 and 4.0 bits; the count gave 4.2 and 4.6.

## 4. Forecasts, written before any count of them
Each is on made-up units of four notes, K = 16, one level, cuts given, unless it says otherwise. Each can fail.

1. **One rhythm, new pitches every line, six lines.** Lines 2 to 6 each cost **18.2 to 19.0 bits** under both, kept. As drafted they rise from 22.7 to about 24.3. **So the price of a new line stays flat where the rhythm is known, and the saving grows from 3.8 to about 6 bits.** Fails if any of lines 2 to 6 is outside the band.
2. **The same pitches in another rhythm, and then that again exactly** (X1, a stranger, X1 in another rhythm, the same again). The fourth unit costs **3.8 to 5.5 bits** under both, kept. Under "both" as first written it would be 9 or more. Fails if over 5.5.
3. **A stranger in every part costs what it costs now.** For the second, third and fourth unit of a tune of strangers with unlike rhythms, both, kept is within 0.2 bits of the page as drafted. Fails otherwise.
4. **What it forbids.** On no row of four units built from the moves in this page (the same, one part changed, another rhythm, other pitches, backwards, stranger) does any one unit cost more than **2.2 bits** over the better of the two controls for that unit, or the row more than **4 bits** over the better control in all. Fails on one such row. (Amended by hand within minutes of writing, before any count and before this page left my branch: I first wrote 2.5 bits in all, and then saw by hand that three returns with one length changed come to about 2.9 over the page as drafted.)
5. **With the cuts not given and no sign told** (sixteen notes, four new lines of one rhythm, every reading held): **the listener learns that the lines are four notes long and not where they begin.** The four ways of cutting every four notes come out within 1 bit of each other, and each beats every way of cutting that is not every four notes by 3 bits or more. Fails if one phase leads by more than 1 bit, or if an uneven cutting comes within 3 bits. (Research vectors would build this as a switch. I have not built it.)
6. **With the sign told as now,** the same tune is cut after the long notes, by 3 bits or more over the next phase.
8. **Added 27 Dec 23:55 ET, on test songs' twenty fresh unmarked tunes.** Written after I had read them at one level under the page as drafted (`ideas/one_state_fresh_tunes.py`), and before any count under this rule. In an unmarked tune every note has one length, so "by its lengths alone" means "as many notes as a unit already kept". **On the four A B C A tunes, the chance of a cut at 8, by the sum over every cutting at one level, is over ½ on at least three** (as drafted: 0.26, 0.21, 0.38, 0.25). **On the three A B C C tunes, the chance of a cut at 4 is over ½ on at least two** (as drafted: 0.20, 0.21, 0.02). Fails otherwise. On the ten A B C D tunes I forecast nothing: by forecast 5 the length of a line is learned and its beginning is not.
7. **Not forecast:** η on judging research's generators. I do not know their rhythms and have opened none of their files.

## 5. What I checked this time before putting it forward
- **Lines that share one rhythm:** counted (section 3). The fault is gone.
- **The total chance given to second units:** 0.4844 of a possible 0.5, as for "both". The prices did not change, only what is kept.
- **The second unit's price on all eight rows of my count:** the same as "both", to twelve places.
- **Not checked:** units of other sizes than four; more than two kinds of length; the nest; the sum over readings. Forecast 5 is the first of these that can be read.

## 6. What it does not do
- **It keeps the page's habit that the first form heard is the form** for a unit met whole with one part changed (section 12). Only a unit met in part is kept.
- **A rhythm is worth little in bits here.** With two kinds of length, the lengths of a four-note line are 1.7 bits; most of what "by its lengths alone" saves is the four end bits, because the cuts come with the rhythm.
- **It does not say where a line begins** (forecast 5). The sign, or deep reading's mark, still has to.

## 7. THE RESULT (research vectors, 28 Dec 05:24, built from section 2 and run once). Added 28 Dec 05:27 ET; nothing above is changed
| Forecast | Result |
|---|---|
| 1. one rhythm, new pitches: lines 2 to 6 at 18.2 to 19.0 | **held:** 18.89, 18.53, 18.38, 18.29, 18.24 |
| 2. another rhythm, then that again: 3.8 to 5.5 | **held:** 4.81 |
| 3. strangers within 0.2 of as drafted | **held:** 0.00 |
| 4. no unit over 2.2 above the better control, no row over 4 | **FAILED** on 18 of 2,058 rows: worst unit 2.58, worst row 5.53 |
| 5. no sign told: the four phases within 1 bit | **FAILED:** 79.96 against 89.87, 89.87, 89.87 |
| 6. sign told: cut after the long notes by 3 or more | **held:** 12.51 |
| 8. fresh tunes: the cut at 8 in A B C A, at 4 in A B C C | **held:** 4 of 4 (0.89 to 0.94) and 3 of 3 (0.52 to 0.96) |

**Forecast 4 failed.** I amended it once by hand before any count and it was still too tight: a row such as one pitch changed, then one length changed, then another rhythm runs 5.5 bits over the better control. The claim "within 2 bits of the better rule" holds for one unit met from one stored unit, and not along a row, because what is kept differs from rule to rule.

**Forecast 5 failed, and I had the cause wrong in the forecast.** I said a known rhythm gives the length of a line and not its beginning. **I forgot that the tune's own first note is a border the listener is given.** Cutting every four notes from the first note makes four whole units; any other phase leaves a stub at each end and five units.
- **It is not the long note that does it** (research vectors read it so at 05:24). Counted on my reference after the result, no sign told: with every note one length the phase from the first note still wins, 79.96 against 87.55 to 89.87.
- **And it is not hearing where the lines begin.** A made-up tune begun one note late, so that its true lines start at the fourth note, is still cut from its first note, by the same 10 bits, wherever the long notes fall.
- **So with no sign told the rule learns how long a line is, and takes where lines begin from where the tune began.** That is right for a tune that begins on a line, and wrong by the length of the pickup for one that does not.

**Forecast 8 held. Is it hearing or guessing** (research vectors' question)? It is the third of the three ways a border gets into the notes (the maintainer, 28 Dec 00:06): "the lines before have taught how long a line is". It is hearing in a tune whose lines are of one length, and a guess in any other. Test songs' fresh tunes have lines of one length by their rule, so they could not show the difference.

**Two forecasts offered, before any count of them, for whoever reads this rule next:**
- **Unequal lines.** A B C A unmarked, with A of four notes, B of three and C of five: the rule puts the chance of a cut at 8 over ½ and at the true border, 7, under 0.3. It expects lines of one length and is wrong here.
- **A pickup.** The tune begun one note late, the sign told as now (a long note ends a line three times in four), cuts given by phase. **I forecast a fault in this rule: it is cut from its first note, wrongly, by 4 bits or more over the cutting after the long notes. The page as drafted cuts it rightly, after the long notes.** The reason, by hand: a unit met by its lengths brings its cuts and pays no sign, so under this rule the sign speaks on the first line only (about 3 bits), and the tune's beginning outweighs it (about 10). (My first wording of this forecast, minutes earlier and before any count, said the sign would win by 3 bits. Working the first line by hand showed me it would not. Replaced before the page left my branch.)
- **The pickup, counted once on my reference after the forecast above was committed (cbc077f5).** A made-up tune of sixteen notes begun one note late, so its lines end after notes 3, 7, 11 and 15, each on a long note; the sign told; the four cuttings every four notes:

| | from the first note (wrong) | after the long notes (right) |
|---|---|---|
| **both, kept** | **80.81** | 86.65 |
| the page as drafted | 103.91 | **95.13** |

  - **The forecast of a fault held: "both, kept" cuts a tune with a pickup from its first note, wrongly, by 5.8 bits, with the sign told. The page as drafted cuts it rightly, by 8.8.**
  - **This is a third fault in my length rules, and the gravest, since songs often begin with a pickup.** Under this rule a line met by its rhythm pays no sign, so the sign is heard once, and whole units from the first note are cheaper than a part-line at each end.
  - **It bears on the next named change.** A sign that is learned, read "with both, kept beside it", will be learning beside a rule under which the sign speaks on first lines only.
  - I do not mend it here. What it wants, named and not built: the first and last units of a tune may be parts of a line.

## 8. The ruling (the maintainer, 28 Dec 06:12): NOT taken into the page
"Both, kept" stays a named object beside the page, with its three faults:
1. **Its cost over the better control is not bounded along a row** (forecast 4: worst row 5.53 bits).
2. **It takes where lines begin from where the tune began** (forecast 5).
3. **So it cuts a tune with a pickup wrongly, even with the sign told** (5.8 bits on my reference; with the learned sign beside it, 60 of 60 true borders on tunes begun on a line and 15 of 60 with the first note removed, research vectors 07:01).

What it showed that is kept: where a rhythm is known a new line's price stays flat; a line length learned from a return puts a border where the notes alone hold none; and it is the second witness that makes a kept pitch findable. The page as drafted keeps its own length rule.
