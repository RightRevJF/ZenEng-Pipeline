# The fifth object's instrument (research vectors, 27 Dec, for judging research's reading)

**Admitted by the maintainer, 13:04 ET:** formulas' PROPOSAL_doubt_bounded.md, read with the pipe on and with the pipe off (the control).

**Files.** All are on branch research-vectors, in ideas/:
- `tank_listener.py`
- `doubt_bounded_listener.py` (the control's own code)
- `nest_sequential.py` (the price, checked by formulas)
- `one_listener_instrument_nest.py`, `one_listener_units.py` and `one_listener_cut.py` (the features from sound)

Nothing gated is touched.

## How to read a record
```
import tank_listener as T
r = T.read(notes, sec_per_beat)
```
- **notes:** a list of (beats, cents, rest after the note in beats), as the made-up songs are sung (`the_return_cents_noise.flat(sing(...))`).
- **sec_per_beat:** the record's tempo. It must be fixed before reading. The default is 0.3.

**r["pipe_on"] and r["pipe_off"]** each give:
- `lines`: the note indices that end lines, counted from 0;
- `figs`: the figure cuts inside lines;
- `bits`: the final price of the likeliest reading held;
- `most`: the most merged readings held at any note;
- `forced`: the forced cuts;
- `ends` (pipe on only): the notes after which the tank ran dry;
- `settled`: the gaps settled.

**r["band"]** gives `low` (c × a plain note's seconds), `new_note` (the median price of an unexplained note), `high` (c × the longest note's seconds), and `inside` (true or false). The maintainer asked for this first, for every record.

## The four choices
The defaults are set; formulas may still rule on them:
- **QUEUE:** one queue per reading.
- **WEIGHT:** a queued note weighs the rise in its own reading's price.
- **DRAIN:** note by note, oldest first.
- **DRY:** no held reading has anything queued, having had some.
- **SETTLE:** the gap after note i is settled when note i+1 is wholly put away in the likeliest reading.

## Checks
- With the pipe off, it equals the doubt-bounded listener on 6 of 6 tunes that are on no forecast row (tank_check.txt).
- A 56-note record reads in about a minute on this machine.
- N never passes 2^(17 − the dearest load) (by construction).

## Known, before reading
- Under this price a new note costs about 4–7 bits.
- At 0.3 s a beat the band is 3 to 6. A record whose new notes are dearer than c × its long note will lose bits ("not wholly kept"), and the forced cut fires.

## Added 15:1x ET (formulas 14:38, maintainer 15:07)
- **The four choices are ruled by formulas: the defaults, all four.** Nothing changes.
- **x is printed with every band:** `r["band"]["x"]` = c × a plain note's seconds ÷ the record's median price of a new note.
- **The second tempo, by deep reading's rule and nothing else:** `T.second_tempo(notes)` gives the seconds a beat at which x = 0.85. `T.read_both_tempos(notes)` reads at 0.3 s a beat first (reported whatever it shows), then at that tempo. No third tempo.
- **Formulas' two admitted rows,** A B C A B C A and A B C A D, need nothing new: they are records like any other.
