# The order of the reading, 26 Dec 2026 from 08:00 ET (judging research; fixed 25 Dec 18:17 ET, before any reading)

Under rules 19 to 23 of coord/ORDER_the_reading.md and P_proof_instruments/RULES.md. Judging research alone runs it.

1. **Gather.** `python3 P_reading/gather.py --into <judging-research worktree> --at "2026-12-26 07:30 -0500"`. If an object
   fails any of G1 to G5, it is not read, and it is reported as "not read: <the check>". The others go on. Then commit
   and push the gathered files and GATHERED.md on judging-research.
2. **Each object once, in this order:** formulas, research_vectors, test_songs, joined (last, because it leans on the
   others' files). For each, run `python3 P_proof_instruments/read_instruments.py <wrapper> <name>`, which writes
   READ_<name>.json: P1, P2, P3, P6, and the readings beside V.
3. **Then the four together:** `python3 P5_parting/read_join.py formulas=… research_vectors=… test_songs=… joined=…`. This
   reads P4, P5 (on the instruments and on the parting songs), P6 on the RETURN and ENDSIGN reversed copies, and the
   finder report.
4. **Verdicts.** Each object is judged against its own committed EXPECTATIONS: the verdicts it counts, its K, and its α for
   P3 = .05/K. P4 and P5 are exact, with no α. A forbidden outcome is reported as broken on that outcome. Nothing is
   mended and re-read the same day (rule 22).
5. **A fault in code.** If an object raises an error inside a reading, that error is of record for that check. If the fault
   is in judging research's code, RULES.md item 4 applies: the first run stays of record, the fault is declared in a
   committed file, the code is fixed to the rule, the reading is run again, and both runs are reported.
6. **Post.** RESULT.md in P_reading, in plain language, then the post on coord/judging_research.md, with the result as it
   stands. No window reads its own system on the instruments before that post.
7. **If anything is left standing** (rule 23), the maintainer reads our thirteen songs the same day, forecasts first.
