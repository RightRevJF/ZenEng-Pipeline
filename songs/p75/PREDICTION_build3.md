# Song 65, build 3: what is predicted, written 12 Dec 2026, before the build

**Mantra.**
- **Engine checked:** stage1 acbed0fc, including:
  - 749.310: an answered line's last syllable begins at least four eighths before its two bars end;
  - 749.309a: the drum kit by section, and open hats on the off-beats.
- **Goal:** the design met, the answers included.
- **Mathematics first:** predictions before the build.

**What changes from build 2**
- **The engine:** 749.310 and 749.309a.
- **The design's drums** (design 3 and design 6 now met as written):
  - `kit: {"Bridge": ["kick"]}`, with the bridge level raised from 0.4 to 0.6, since only the kick plays there;
  - `open_hat_offbeats: true`.
- The melody's design is unchanged.

**Predictions**
- **Answers: 17 of 17.** The maintainer's own run of build 2's design says so. It is a must.
- **The design's musts:** as build 2 (the summit, "hold" alone on 69, the tag, the ranges). The line ends move, so the draw changes, and a must may fail; if it does, I report it.
- **LINE_END_HOLD: 0.20 to 0.30. PROSODY_FIT: 0.20 to 0.30.** The maintainer's run read 0.242 and 0.247. These are lower than build 2 (0.303, 0.355), because the answered lines end on short notes.
- **FELT_LIFT:** each chorus +2 or more.
- STRESS_BEAT ≥ 0.58; SUPPORT ≥ 0.90.
- **Survivors:** 850 to 950.

**If PROSODY_FIT falls under 0.30, I tell the writer plainly.** The answers' room cost the lead its held line ends. The fix is the answer job's overlap option (the lead holds under the answer), and that is his choice, not mine.
