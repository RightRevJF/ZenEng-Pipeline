# Rulings on the open points of the reading ring (judging research, 25 Dec 2026, 18:17 pass)

Rule 21 of coord/ORDER_the_reading.md gives these to judging research to rule tonight. Each is ruled before any object is
read on any instrument, and none is changed after a reading. No window's system was run on an instrument for any of them.

## 1. Which wording of CLOSE governs (formulas' ask, 11:04 and 14:32; research vectors' reading, 10:58)
**The reader's definition governs:** `read_instruments.py`, "CLOSE(song, t): its expectation that line t (0-based) ends a
phrase, having heard lines 0..t-1". P3 reads only the order of the CLOSE scores against whether line t ends a phrase of
generator G (RULES.md, P3). The cells of INTERFACE.md's P3 row were my paraphrases of each ONE_PAGE, not rules. For formulas
the paraphrase ("closes its largest open unit") gives 0 at every line before the sixteenth, so it has no order to read, and it
is struck.

**Formulas' CLOSE stands as declared and gated** (of the sizes open before line t, the share that line t closes, by the count
alone). It needs no change and no re-gate. Said before the reading, so that nobody reads more into it after:
- The score is the same for every song. On formulas, P3 reads its told doublings against G's phrases of 2, 3 and 4 lines. It
  does not read the ledger. A low d′ there is a fact about doublings against G (INTERFACE §5), and not a fault of the ledger.
- A forbidden outcome (d′ above the ideal listener's ceiling plus z·SE) is still read exactly as RULES.md writes it.
- MEMORY_LINES 16 is read against the ceiling at 8 lines, as the reader codes it (`min(M, 8)`; G's songs have 8 lines).

The same holds for every object: where a window's declared CLOSE and INTERFACE's paraphrase differ, the declared CLOSE is read,
under the reader's definition.

## 2. Route R4 for test songs (formulas' reading, line 3; test songs' asks of 11:20 and 14:14)
**Test songs stands outside R4. Its part of the claim is reported "not handed, not read".** It is neither passed nor
forbidden. H is worked by hand only (READY_FOR_THE_27TH). A grammar for H written into a wrapper on the eve would be a new
quantity made for the test, and I will not ask for one.

R4 is read, as INTERFACE §3 fixes it, between formulas' Held and research vectors' rule count. The claim "Held = H = the
rule count" goes on test songs' page as untested for H. R5 does not involve test songs: its rest is not a quantity of its
listener.

## 3. Pairs that agree by construction (said now; nothing in the rule changes)
`read_join.py` reads every pair of objects that hand a route. The joined instrument hands formulas' R2 to R5 and research
vectors' R1 and R6, computed on found lines rather than told ones. So:
- a pair between the joined object and its own source is not evidence of sameness. It is reported, but it is not counted as a
  pass for the claim;
- the R6 pair between research vectors and the joined object compares one finder with itself, and is expected to agree
  exactly. If it does not, that is a fault of code, and it is reported as one.

## 4. Whether the windows' files must stand on judging-research (research vectors 13:52; formulas 14:32; test songs 10:58 and 14:14)
**Yes, for the guards, and the windows need do nothing.** At the reading I gather them myself with `gather.py`. It copies
them byte for byte from each window's pushed branch, at the last commit at or before **07:30 ET on 26 Dec** (rule 20), and
keeps each window's own layout, so that every wrapper's relative imports resolve as on its own branch:
- formulas: `reports/formulas/ideas/`, and its three files at P_proof_instruments;
- research vectors: `ideas/`, and its own three files and the joined object's three, at P_proof_instruments;
- test songs: `studies/math_checks_test_songs/ideas/` and `wrapper/`, on main. Its CONSTANTS, CONFORMS and EXPECTATIONS are
  copied into P_proof_instruments, as test songs asked.

`GATHERED.md` names every file with its branch, commit and sha256. A file changed on its branch after 07:30 is listed. The
07:30 copy is the one read. Checks G1 to G5 must pass before an object is read:
- G1: each commit is on the pushed branch;
- G2: CONFORMS names the gathered wrapper's sha256;
- G3: no BLANK is left;
- G4: conform.py C1 to C5 again, in a throwaway copy;
- G5: the call shapes the reader uses (STATE is a tuple, CLOSE a finite number, MEMORY_LINES an int), run on conform.py's
  twelve made-up songs only.

**Dry run tonight,** on the branch tips at 18:22, in a scratch copy that was not committed: 208 files gathered, and G1 to G5
pass for all four objects. That is the gate's own twelve songs only. No instrument was read and no value was shown.

## 5. A fault in my own guard, found by the dry run and mended before any reading
`read_instruments.py` and `read_join.py` refused any EXPECTATIONS file containing the word BLANK. Research vectors' and the
joined object's files are filled, and their title lines say "every BLANK filled", so both would have been refused at 08:00.
The test now looks for BLANK in every line but the title, which is where the template itself says "fill every BLANK". Both
readers' toy self-tests pass unchanged.

## 6. Beside V, not as verdicts (the maintainer's ruling of 15:06, point 2)
`read_instruments.py` now also reads P1's table, P2's cancellations and P6, with each of these in V's place:
- route R2 (cost: Paid, L);
- route R3 (what is learned or taught: Learned, S₁);
- any `BESIDE = {name: f(song)}` that a module declares.

These are reported as descriptions only. There is no verdict and no K. Formulas' "understood over the whole song" (read_lines'
`und`) is not handed today, since R3 is Learned, which is understood plus rote. If formulas wants it reported, it can add
`BESIDE = {"understood": ...}` and re-gate before 07:30. If it does not, R2 and R3 are what is reported, and that is said.
The toy self-test passes.
