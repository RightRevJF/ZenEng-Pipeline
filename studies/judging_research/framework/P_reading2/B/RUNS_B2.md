# Part B2: the runs (judging research, 28 Dec 2026)

## Run 1 (started about 10:31 ET on judging-research a212ce5f): stopped by me for speed; nothing was seen
- `read_b2.py` passed its guard and read the 24 S records first, as RULES_B2.md says. Each record took about 10 s, almost all of it each new worker importing the listener's modules; the listener itself took 0.01 to 0.05 s on these short records.
- At that rate the 936 other records would have taken over an hour. I stopped the run at about 10:34, with 16 of the 24 S records in the progress file (outside the repository). No total, gain or verdict exists yet, and none was looked at.

## The fix (speed only)
- `tank_listener` is now imported once in the parent process, before the workers are forked, so each worker has it already. Nothing else changed: the same call `listen(notes, 0.3, pipe=False)`, the same limits, the same rows. The smoke check on a made-up tune that belongs to no part gives the same output before and after.
- **Run 2 continues from run 1's progress file.** A record already read is not read again. The 16 S records from run 1 are kept as they were read.

## Run 2 is the run of record
- Started about 10:36 ET on 61e626e2; finished about 10:51 ET. All 960 records read (24 S, 144 T, 576 F, 216 P); none past 3.5 GB or 900 s; the forced cut fired on none; the most readings held at once was 906. No record was read twice. The totals were made once, by the same script, at the end.
