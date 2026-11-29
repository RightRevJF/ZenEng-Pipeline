"""Song 32's design priced in the Departure Cost Framework's terms (Luthier v53 Windows 19.5 to 19.10, 11.21; DESIGN_FORM `departures`).
Adds or replaces the `departures` key of design.json and changes nothing else. Songwriting session, 29 Nov 2026, at the maintainer's 14:27, 14:43, 15:23, 15:26 and 16:07 asks.
The type is PROPOSED: the intake of 8 Nov logged the register (narrative, Q10 B) and the harmonic arc (minor while she weeps, major on 'Mary'), never a Table A type."""
import json
P = "design.json"
D = json.load(open(P))
BREAK = ("19.6 s3: the passaggio for most female voices is A4 to B4; the concert soprano row (11.2, sixth amendment, fixes 14 and 63: C4 to A5, B-flat 5 once) "
         "states no break of its own, so 19.6's is the only one the paper gives (provisional until research vector H4 reports the paper's latest word)")
D["departures"] = {
 "status": "proposed by the songwriting session, 29 Nov; the type and the architecture are the writer's to confirm (song 32 is closed as a test of capability; this is the worked case for 749.303)",
 "type": {"primary": "Lament", "secondary": "Testimony / Gospel", "architecture": "transfer", "transition": {"section": "The Name", "line": 4, "word": "Mary"}, "proposed": True,
          "why": "the intake's arc is minor while she weeps and major from 'Mary': 19.9 s5's transfer architecture, where the budget does not split but transfers at the turn. Before it, non-resolution that accumulates (Lament); after it, the journey that began hesitant arrives certain (Testimony's arc, 19.7's displaced-then-downbeat).",
          "alternative": "Narrative alone (8 total, 4 a moment, no discount), the register the writer chose and the type the maintainer's counter assumed. Priced that way the same entries sum to 14 against 8: the reading below is the one under which the paper's budgets hold."},
 "budget": {"before": {"type": "Lament", "total": 6, "per_moment": 2, "schema_discount": "1 DU off Aeolian moves (i, bVII, bVI, V): 19.10"},
            "after": {"type": "Testimony / Gospel", "total": 7, "per_moment": 3, "schema_discount": "1 DU off arrangement for the ascending dynamic arch: 19.10"},
            "transition": "19.9 s5: the transition moment typically carries the song's highest spend and is budgeted as a 2 to 3 DU event before the reset",
            "source": "Window 19.9 s3 and s5; Window 19.10"},
 "familiar": {"profile": "fix 80 corpus profile", "class": "Types N and L read against the ballad band (0.4)", "bands": "middle half on every feature not chosen"},
 "chosen": [
  {"id": "D1", "dimension": "melodic", "what": "the title cell crosses the break to D5 on every refrain statement", "at": {"section": "Refrain 1", "line": 1},
   "also": ["Refrain 2 line 1", "Refrain 3 line 1"], "price": 2, "row": "19.9 s2 melodic 2: passaggio crossing at the hook (" + BREAK + ")", "discount": 0,
   "entries": ["title_cell", "form[Refrain *].range"], "why": "the title is sung at the refrain's top (fix 94); the voice reaches as she asks where he is"},
  {"id": "D2", "dimension": "arrangement", "what": "the band stops for one bar; she sings 'said my name' alone", "at": {"section": "The Name", "line": 3, "bar_of_line": 2},
   "price": 2, "row": "19.8: breaking the type's dynamic arc at a structural moment, 1 to 2 (a full stop)", "discount": 0, "entries": ["silences[0]", "aimed[2]"],
   "why": "the world stops before it changes: the name heard over nothing"},
  {"id": "D3", "dimension": "harmonic", "what": "D minor turns to D major on 'Mary'", "at": {"section": "The Name", "line": 4, "word": "Mary"},
   "price": 2, "row": "19.9 s2 harmonic 2: parallel-minor lift (19.5: 2 DU)", "discount": 0,
   "entries": ["key.turns[0]"], "why": "the name is the sunrise; the schema discount ends here because Lament's schema is non-resolution (19.10: the boundary)"},
  {"id": "D4", "dimension": "melodic", "what": "'Mary' lands on F-sharp 5, the song's first F-sharp", "at": {"section": "The Name", "line": 4, "word": "Mary"},
   "price": 3, "row": "19.9 s2 melodic 3: a peak well above the passaggio (" + BREAK + ")", "discount": 0, "entries": ["aimed[3]"],
   "why": "she knows him: the voice opens as the key does"},
  {"id": "D5", "dimension": "arrangement", "what": "voice, piano and cello stop for a bar after 'gardener'; the strings alone hold A; then 'and he WAS'", "at": {"section": "Refrain 3", "line": 5, "bar_of_line": 3},
   "price": 2, "row": "19.8: breaking the arc at a structural moment, 1 to 2", "discount": 0, "entries": ["silences[2]", "dynamics (Refrain 3 line 5 change)"],
   "why": "the turn of meaning: the gardener was right, said after a held breath"},
  {"id": "D6", "dimension": "melodic", "what": "the summit, A5 on 'earth', once", "at": {"section": "Refrain 3", "line": 3, "word": "earth"},
   "price": 3, "row": "19.9 s2 melodic 3: a peak well above the passaggio", "discount": 0, "entries": ["summit"],
   "why": "his hands in the earth again: the gardener, the one top note"}],
 "not_priced": [
  {"entry": "silences[1]: the voice rests a bar after 'Mary' while the band holds D major", "why": "no row of 19.5 to 19.8 prices a sung rest inside a line with the band sounding; listed so the counter does not price it by guess"},
  {"entry": "the refrains' chords (Dm Bb Gm F Bb C Gm A)", "why": "Aeolian schema moves: 0 after Lament's discount (19.10)"},
  {"entry": "aimed A4 on 'dawn' and 'gone', C-sharp 5 on 'name' (Verse 4)", "why": "19.9 s2 prices the degree of the HOOK note only; these are not the hook"},
  {"entry": "tempo: broadening at Refrain 3, slower coda", "why": "the rubato budget (9.7), not Departure Units"}],
 "profile_departures": [], "grid_breaks": [],
 "plant": {"kind": "motif", "seed": "title_cell.seeds (each verse's first line opens on the cell and turns away)", "pays": {"section": "Refrain 3", "line": 1}, "row": "11.21"},
 "hook_moment": {"at": {"section": "The Name", "line": 4, "word": "Mary"}, "target": "the song's highest spend",
                 "row": "19.9 s5 (transfer: the transition carries the highest spend) and s4's practical test",
                 "title_hook": {"section": "Refrain 1", "line": 1, "spend": 2}},
 "spent": {"by_draft": {"before": {"total": 4, "of": 6, "most_at_one_moment": 2}, "transition": 5, "after": {"total": 5, "of": 7, "most_at_one_moment": 3}},
           "note": "D1 is counted once before and once after the transition (its Refrain 3 statement). The engine writes this block from the build."},
 "flags": [
  "'Mary' spends 5 (D3 harmonic 2 + D4 melodic 3) where 19.9 s5 budgets the transition at 2 to 3 and the Tradeoff Rule asks 0 to 1 beside a 2: by the paper's count it is over. It is the song's one designed excess, isolated in time by D2 before it and the voice's rest after it. The writer's choice: keep it as the one deliberate excess, or land 'Mary' on D5 or E5 (a crossing, 2: the moment then spends 4)",
  "D1 and D4 and D6 turn on where the break is put for a trained soprano: provisional until H4",
  "whether a restated departure (the title cell's crossing in three refrains) counts against the total once or at each statement is not stated in 19.9; counted here once per side of the transition"]}
NOTE = ("provisional: the paper prices a peak at or just above the break at 2 (19.6 s3, l.1283) and gives no figure for 'well above'; "
        "3 here is the songwriting session's reading, not the paper's (research vector 57, H4; the maintainer 16:28)")
for e in D["departures"]["chosen"]:
    if e["dimension"] == "melodic" and e["price"] == 3: e["provisional"] = NOTE
json.dump(D, open(P, "w"), indent=1, ensure_ascii=False)
print("ok")
