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

## Run 2 (started 03:25 ET on judging-research 9135e279): 478 of 480 records read; two killed for memory
- **What happened.** Two workers were stopped by the sandbox for lack of memory, once at about 04:07 and once at about 04:20. The sandbox stops the program outright, so Python cannot catch this as a MemoryError, and `guarded` never saw it.
- **Which records.** The two records missing from the progress file are **G_0_046 and G_0_103**. I do not know which object passed the limit on each, so **both objects are marked "not read" on both records.** That is 2 of 120 G_0 records, under the 10% rule.
- **How the run was finished.** At 04:22 the pool waited for ever on the two lost records, and I stopped it. I added the two "not read" entries to the progress file by hand, under fix 1 above (a reading that passes the memory limit is not read). Then I ran `read_b1.py` again. It reads no record a second time: every other record is taken from the progress file as run 2 wrote it, and the script only adds up.
- **Nothing was seen before this.** No score, d′ or verdict was looked at before the totals were made.
- **Run 2 is of record.**

## The totals of run 2, made twice (04:25 and 04:27 ET)
- **The first totals (04:25, on 2248e941) marked the knee "counted".** That is a fault in my code. RULES_B1.md section 4 drops a generator's row when over 10% of its records are uncertified. The knee is read on G_R, and G_R has 41 of 120 records uncertified. So by the rule the knee is not counted.
- **The fix.** The code now takes the knee's counted flag from G_R's row. Nothing else changed.
- **The totals were made again from the same progress file.** No record was read again.
- **Both are reported.** Every number is the same in both. Only the knee's "counted" flag differs.
- The first totals are kept as `READ_B1_first_totals.txt`.
