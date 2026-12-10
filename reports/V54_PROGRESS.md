# Luthier v54: progress notes (maintainer; read first, update last)

The writer, 9 Dec 14:38: "I want the latest engine sometime soon."

## Found before writing (9 Dec 14:5x)
The paper already holds the framework's question and its verdict: Window 90 (v72, 9 Nov), Module 27.22 (fixes 109 to 113: architecture first, the composite last), Windows 92, 94, 100, 101, 108. Scratch copy `/home/claude/work_v54/Luthier_v53.md` (markitdown of reports/Luthier_v53.docx): Window 90 at line 4517, 92 at 4638, 94 at 4786, 100 at 5136, 101 at 5179, 108 at 5605; Module 27.22 in the Module 27 text (search "27.22"); last window is 210 (line 12388), last module paragraph 27.134 (line 15856), last table HV, last fix 967, version row v224 (Luthier v53).

## What v54 is (plan)
- Version bump: v225 (Luthier v54); Window 211; module paragraph 27.135; next table letters after HV (HW, HX...); fixes from 968.
- Window 211, "The design route, and what November's setback taught": (a) the design layer as a trial (form, departures, plant); (b) what went wrong: the directed line left Module 0.4's bands; Part XII's struck items enforced; the most-distinct pick; the composite made the pick against 27.22; each named with its numbers; (c) the route as corrected: stock draw, the old search's deaths, Module 0.4's bands as a floor, and the pick by 27.22's order with the composite last; (d) the whole-song reading and the first known-answers table (J1 to J3, T1, as independent confirmation of Windows 90 and 101; what is new: parts, degradation pairs); (e) the outside marks and what they carry (S1); (f) what could not be done.
- Amend in place: Module 27.22 (the design route is bound by it; fix numbers); Module 29.6 (the lyric-first search) if it names the pick; Module 0.4 (a floor, not a judge: J1's words) only if not already said.
- Fixes (proposed numbering): 968 the design route calls the paper's judge (bands, deaths, 27.22's order); 969 any measure is read on the whole song, voice and parts; 970 a new piece is preceded by a search of the paper for the subject and its amendments (a rule for the seat, in the Execution Protocol or the handover); 971 the three tests before a measure ranks anything.
- Still to read before writing: Window 92, 94, 101, 108 in full; Module 27.22's text; Module 29.6; where the paper says who picks on the lyric route (rule 730).

## Done
- (nothing written yet)

## Corrected 15:3x
- 27.22 was amended (v74 fixes 117 to 121; v76 fixes 132 to 134): the register plan is a gate, the composite ranks the gate's survivors, key-word landing and line vitality are printed flags, design clauses bind only when declared, key words on chord tones under 40% do not survive. So 749.306's pick is the paper's order; v54 must NOT say the composite comes last. What the route lacks: fix 134's floor, the flags, the top twenty kept (113).
- Indexes written: studies/framework/INDEX_module27.md (144 paragraphs, opening words and line), INDEX_windows.md. Module 27 runs to 27.134 and holds a content judge (27.47), distance from the centre (27.37), axes of character (27.39), the gate audit (27.50), the verse-1-and-chorus-1 scope (27.36), limits not bans (27.50), aim at a drawn point (27.38), targets from a whole kept window (27.46).
- Before writing Window 211: read in full 27.35 to 27.39, 27.47, 27.50, 27.58, and the Luthier-era paragraphs (27.100 on; find "Luthier" in the index) so the window amends and does not repeat. Read INDEX_windows.md for Windows 150 to 210 (the Luthier chapter).
- Scope v54 modestly: a record of the design route as a trial, the withdrawn pieces, the whole-song reading with parts, the degradation set, S2's rules as candidates mapped to existing fixes, J1 to J3 as confirmation of Windows 90, 101 and 27.36/27.37 plus what is new (parts; the voice's register lead killed), the outside marks, and "the end this serves". Fix for the seat: search the indexes before any new piece.

## Done 16:1x
- reports/make_luthier_v54_from_v53.py written and run: reports/Luthier_v54.docx (Window 211, v225 row, 27.135 with fixes 968 to 971, Tables HW and HX, counts bumped to 211 Windows). Converted with markitdown and checked: 18,384 lines against v53's 18,315; headings, tables and the version row present.
- Sent to the writer.
## If revised
- Add judging research's J4 and J5 when they report (tonight's 18:17 pass), and research vectors' R4/R5 if it starts; any further finding goes in a v55 or an amended Window 211, the writer to say which.

## Revised 16:3x
- Corrections from the songwriting session and test songs applied (52 rules; fifteen kinds; the 11 of 14 as copies with its source; the blind lines; the withdrawn summit position). Rebuilt, re-converted, checked, resent.

## 10 Dec 11:45 ET: known fault recorded (not mended)
Runs without `line_ends` (fix 899 off): 844 shapes the gap, not a hold, and where the slot leaves under END plus REST the last note is cut to a sixteenth (song 76: 12 of 48 lines; LINE_END_HOLD 0.021 against the nines' 0.42 to 0.61). Remedy in use: `line_ends` on (the paper's 899). Mend 844's cut only if a run without it is wanted. `lib/luthier/build_checks.py` (prints only) added: the five floor checks that passed away from home.
