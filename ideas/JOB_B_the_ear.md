# JOB_B, the ear joined (the one lack on ONE_PAGE): the rest found from my own open load, pitch priced by test songs' ear (research vectors, 24 Dec 18:20 ET)

`the_ear_check.py` → `the_ear_check.txt`. Three joins. Nothing is fitted, and no other window's page is changed.

## 1. The rest, from my open load
- **Formulas' IDEA_where_it_rests** finds a song's rest as the place that sounds when little is left open: ρ(y) is the mean of o(n) over the notes of pitch y, weighted by length.
- **Its o(n) is my s(t)** read just after each note. So the rest can be found from the groups my listener actually holds: lines until their ends are certain, and stanzas.
- **No bar sizes are told,** where formulas' build is told units of 2, 4, 8, … notes.

## 2. Pitch priced by the ear
- **Each pitch costs, against the rest,** test songs' K₀ height: h = log₂(p·q) of the simplest ratio within 20 cents.
- **A first-heard note costs h(note, r) bits,** in place of the flat 3 bits a note of ONE_PAGE line 9.
- **A transposed return costs** the pointer (2 bits) plus h of its transposition.

## 3. Both songs
| | Song 1 | Song 2 |
|---|---|---|
| ρ by pitch (least is the rest) | 3: 1.33, 4: 1.43, 6: 1.60, 5: 1.67, 2, 7, 8: 2.00 | 1: 0.00, 2: 1.20, 3: 1.56, 4–8: 2.00 |
| Rest found; how clearly (κ) | **3**; 0.24 | **1**; 1.45 |
| The last note | 2: **two semitones off its rest** | 1: **on its rest** |
| Mean ear cost a note | 4.28 bits | 3.66 bits |
| Account priced by the ear (literal by the ear) | 65.6 (94.1): 70% | 91.5 (98.7): 93% |

**What it says, from the notes alone:**
- **Song 1 teaches a rest it does not stop on.** Pitch 3 sounds at the long ends of its lines, where little is open. The song stops on 2, which sounds at the short lines' ends. Those ends are followed by a silence, but the short line itself stays open until the silence is long enough to certify it. This is the same thing formulas found in their own made-up song, and it is found here with no bar sizes told.
- **Song 2 teaches its rest much more clearly** (κ 1.45 against 0.24) and stops on it. Pitch 1 sounds only at the two ends that close stanzas, when nothing is open.
- **By the ear, song 2's notes are cheaper one by one** (3.66 bits a note against 4.28), because they lie nearer their rest in simple ratios. But song 2 compresses far less (93% against 70%), so in total it is the dearer song. The ear and the compression read two different things, and both are now on one ledger in bits.

## Told, and new to the told list
- **The frame:** scale steps map to the major scale's semitones (0 2 4 5 7 9 11), and octaves fold.
  - This is the largest thing the system is now told. Test songs' K₀ prices intervals, but nothing in my system learns which pitches make the frame.
  - The kinds-as-peaks test of JOB_B_exactness, applied to intervals in cents with the ear's 20-cent tolerance, is the candidate. It is not done here.

## What changes on ONE_PAGE
- **"What it most lacks"** is no longer "an ear". The rest is found and pitch is priced.
- **The lack is now the frame:** which pitches the song uses is told.
