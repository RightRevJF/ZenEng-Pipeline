"""A candidate change to the OBJECT (part 1), not to Q: THE BAR STREAM AS EVENTS (formulas window, 18 Dec 2026).
The coding, and Q on the bar stream alone, on four rhythm cells. No song, no yardstick, no probe.

WHY. Property 1 (EQUATIONS 5.5) says Q reads time away as cheap. It bites hardest in the bar stream, because there
a note keeps the place it BEGAN in for its whole LENGTH: a long note begun off the beat is a long stay away, so
short-long reads above long-short, and 6/8 reads higher backwards (research vectors: 24 of 24). Three candidates
that changed Q were read and dropped today. Research vectors' own ground says the fault here is in the object (their
07:18): a note begun off the beat departs from the metre AT ITS ONSET; while it is held the pulse goes on and the
listener's sense of the bar is not moved further.
THE CHANGE. In the bar stream a note's place in the bar is an event. It stands away (1 on a beat that is not the
downbeat, 2 between beats, as now) for ONE PULSE of the grid it began on: a beat, or the fraction of a beat it began
on (a half, a third, ...). For the rest of its length it rests at 0. A note no longer than its pulse is as now.
No constant. (I leave out research vectors' second clause, "away again at each strong beat crossed with no onset".)

DERIVED BEFORE THE RUN, from the coding alone (share of the bar's time spent away; forwards, then turned round):
   6/8 read in two   (long-short, long-short)        now 0.67, 0.83      events 0.67, 0.50
   6/8 read in six   (the same, an eighth a beat)    now 0.67, 0.83      events 0.50, 0.50
   3/4, a held end   (q q q | dotted half)           now 0.33, 0.33      events 0.33, 0.33
   4/4 dotted        (dotted q, eighth, q, q)        now 0.63, 0.75      events 0.63, 0.50
 By Property 1 the side with more time away reads higher. So:
EXPECTED of Q on the bar stream alone (turned round over forwards; H = 8 beats):
  B1  6/8 in two:   now above 1.10;  events under 0.95 (long on the beat becomes the better way round).
  B2  6/8 in six:   now above 1.10;  events between 0.93 and 1.07 (a coin: this stream no longer takes a side).
  B3  3/4 held end: now and events both between 0.95 and 1.05 (not touched: that case is not in this stream).
  B4  4/4 dotted:   now above 1.05;  events under 0.95.
  B5  plain quarter notes, a bar of three over a bar of four: 0.888 under both (not touched).
FALSE IF under events B1 or B4 stays above 1, or the shares above are not what the coding gives.
"""
import numpy as np
import equations as E
import equations_two_properties as B

E.CLOCK = 1
E.KNOWN = 0


def code(durs, b, events):
    lv, du, pos = [], [], 0.0
    for d in durs:
        p = pos % b
        rung = 0 if p < 1e-9 or b - p < 1e-9 else 1 if abs(p - round(p)) < 1e-9 else 2
        for dd, r in (E._bar_events(p, d, rung) if events else [(d, rung)]):
            lv.append(float(r)); du.append(float(dd))
        pos += d
    return lv, du


CELLS = [("B1  6/8 in two", [2 / 3, 1 / 3, 2 / 3, 1 / 3], 2, 2.0),
         ("B2  6/8 in six", [2, 1, 2, 1], 6, 6.0),
         ("B3  3/4 held end", [1, 1, 1, 3], 3, 6.0),
         ("B4  4/4 dotted", [1.5, 0.5, 1, 1], 4, 4.0)]

if __name__ == "__main__":
    for ev in (0, 1):
        print(f"\n{'EVENTS (the candidate)' if ev else 'as now'}")
        for nm, cell, b, unit in CELLS:
            reps = int(96 / sum(cell))
            out = []
            for seq in (cell, cell[::-1]):
                lv, du = code(seq * reps, b, ev)
                away = sum(d for l, d in zip(lv, du) if l > 0) / sum(du)
                out.append((away, B.q(lv, du, unit)))
            print(f"  {nm}: share away forwards {out[0][0]:.2f}, turned round {out[1][0]:.2f};   Q turned round over forwards {out[1][1] / out[0][1]:.3f}")
        three = B.q(*code([1.0] * 96, 3, ev), 3.0); four = B.q(*code([1.0] * 96, 4, ev), 4.0)
        print(f"  B5  three over four {three / four:.3f}")
