"""EQUATIONS version 4, on trial: one clock and one span (formulas window, 18 Dec 2026, 00:20 ET).
P = Q with CLOCK = 1 and KNOWN = 1. The derivation by number is equations_realtime.py (read first: the best journey
lasts 16 to 32 seconds and anything from 12 seconds to two minutes is within a tenth of it; the shares of worth among
four scales are 0.14, 0.26, 0.32, 0.27 at 120 a minute; the best tempo for a 4 x 4 x 4 x 4 field is near 60, mildly).
What changes from version 3: memory fades in real time, k(t) = (t/H + 1)^(-1/2), with the same H = 4 s that looks
forward, at every scale; a return's worth is no longer multiplied by its unit's length. Two assumptions fewer.

WHAT I EXPECT of this module, written before any run of it:
 1. Probes: nursery above the wandering song and above its own reverse; noise and the vamp under the 20th percentile;
    the tempo pair closer together than version 3's 96.5th against 36th (within 30 percentile points); direction not called.
 2. Yardstick: T1 to T9 met; gross damage lowers Q on 0.7 or more of the songs; T11 four marks of five, form near 0.
 3. Bare grid 4 x 4 x 4 x 4 at 120: the field reads within 3% of the law of shares' ceiling; no scale carries under
    0.10 or over 0.45 of the effort.
"""
import equations as E
E.KNOWN = 1
E.CLOCK = 1
Q = E.Q
P = E.Q
