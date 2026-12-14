# Song 78, build 1: what is predicted, written 14 Dec 2026, before the build

**Mantra.**
- **Engine checked:** stage1 bf26ef54a:
  - the design route with 749.307 to 749.319;
  - `line_ends: "hold"` (749.319);
  - fresh lines for pins on sung-again lines (749.316, 749.318);
  - kick_on (749.315);
  - `sing` on a singing part (749.311a);
  - after_lead (749.314);
  - the `figure` job's steps are root, fifth, tenth and octave only (parts.py 53; the smoke's first try named "third" and stopped).
- **Goal:** the writer's six answers met by the engine's own route.
- **Mathematics first:** predictions before the build. A 40-build smoke ran for feasibility only: 39 lived.

**The design's musts**
1. "Dance" (Verse 3, line 8) on 64 (E4), the one highest note.
2. "Wake" on 62 (D4) in lines 1 and 3 of every chorus. No other chorus note above 59.
3. The last "room" (Chorus 3, line 4) on 50 (D3).
4. Verses 47–55, except Verse 3's line 8, which climbs to the peak. Choruses 50–59 plus "wake".
5. The fiddle:
   - answers in Choruses 1–3: 24 notes, none under his voice, each one of his last notes + 12;
   - one dance phrase alone in the Outro.
6. The neighbours sing all of Chorus 3 on his notes.
7. The bass and the foot from Verse 2 to the end of Chorus 3, the foot on both big beats.
8. No line's last note shorter than a quarter.
9. Every part reads back SAME in print.

**The checks**
- PROSODY_FIT ≥ 0.40.
- STRESS_BEAT ≥ 0.65.
- LINE_END_HOLD ≥ 0.80.
- FELT_LIFT: each chorus +3 or more. The last chorus is not judged on order: research vectors 18:09, a design whose summit is elsewhere.
- Survivors 900–990.
- nines: rules 1, 2 and 3 pass; 4–6 are read against research vectors' 18:09 answer.
