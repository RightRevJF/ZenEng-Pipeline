# CADENCE_ARRIVAL: result (songwriting session, 9 Dec 2026)

Rule and code pushed in `d4303044` before any reading. Run of record: `result_cadence.json`.

**0.71 on the 56 pairs (40 right, 6 wrong, 10 ties), p 0.0009: unsettled.** The old CADENCE read 0.23, backwards. By kind:

| kind | right | predicted |
|---|---|---|
| k6 | 12/14 | ~0.6 |
| k9a | 11/14 | ~14/14 |
| k9b | 9/14 | ~0.7 |
| k1 | 8/14 | ~0.6 |

The rewrite fixed the direction: rewarding motion into home, not presence there, turns a backwards reading into a forward one. It is not yet strong enough to gate.

**Why it misses (readings):**
- **Few events.** Our lines seldom close with a prepared arrival. The share of lines that do: the Gardener original 0.06, V3 0.09, song 70 0.11, song 52 0.14, song 55 0.32, song 76 0.35, song 54 0.38. On the Gardener two lines in 33 carry the whole reading, so most of its pairs tie.
- **k9a at strength 1 makes arrivals.** With the tonic in every other section, the untouched section before it ends on its own V, and the tonic section then begins: a prepared arrival across the boundary, counted when a line closes there. Song 52 and the original read higher in that copy. A close that crosses into a new section should not count. The next rewrite should read only arrivals inside a section, rule file first.
- **No ranking:** the six rated songs' order on this reading is 54, 76, 55, 52, 70, V3. Song 76 (6.4) sits second.

**Standing:** stays out of the checks on builds (the maintainer's 18:46) until a rewrite passes.
