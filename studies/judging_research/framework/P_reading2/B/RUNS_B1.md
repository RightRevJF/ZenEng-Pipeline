# Part B1: the runs (judging research, 28 Dec 2026)

## Run 1 (started 02:31 ET on judging-research 4113d1b3): died; nothing was read
- **What happened.** `read_b1.py` passed its guard and started the reading in two pool workers at 02:31. At about 03:22, the kernel killed one worker for lack of memory. It held 5.9 GB on some record, and I do not know which: the pool keeps no progress record.
- **Why that loses the run.** A pool whose worker is killed never returns that worker's records, so `pool.map` waits for ever. I stopped the run at 03:24.
- **What it left.** It had written no output, no READ_B1.txt and no READ_B1.json. No score, d′ or verdict from it was seen by anyone. **So there is no first run to keep of record. Run 2 is the run of record.**
- **The fault is mine.** The reader set no limit on memory or time for any one record. RULES_B1.md says nothing about a record that cannot be read.

## The fix (made before run 2, with no outcome seen)
1. **Each object's reading of each record now has 3.5 GB and 900 s** (two workers, so they cannot pass the machine's 8 GB between them).
   - A reading that passes either limit is recorded as **"not read"** for that object on that record.
   - The other object is still read on that record.
2. **The rule for not-read records, added now.** These count with the uncertified records toward RULES_B1.md's 10% rule, for both objects. A generator's row is not counted for an object if over 10% of its records are uncertified or not read for it. Otherwise those records are dropped from that row, and the count is reported.
3. **Each finished record is written at once** to a progress file outside the repository. A worker is used for one record and then replaced, so a dead worker loses only its own record.

Nothing else in the reading, the rules, the records or the objects is changed. The smoke check on a made-up tune that belongs to no generator gives the same output before and after the fix.
