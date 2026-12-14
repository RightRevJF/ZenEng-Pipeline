"""Judging research, 14 Dec 2026 (18:17 pass): checking I4's steps (I4 and i4_lead.py on main at aa31351f).

Usage: python3 -I i4_check.py <path to i4_lead.py as committed on main>
Made-up songs only; no song and no P1 record is read.

 A. The ceiling. The code requires the knowing context to lie inside the approach (k <= q0 - a),
    which the page's step 2 does not say. So the earliest knowing note is a + K, and a verbatim
    return reads LEAD = 1 - K / (approach length), never "near 1" as step 5 says. Two verbatim
    songs that differ only in the setup line's length read different LEAD.
 B. Step 2 as the page words it (a context ending at q0, wherever it starts): the same songs.
 C. Step 4 against step 5. Step 5's argument ("each note heard with the title known is a note of
    rewarded anticipation") bears on the count lead(p); step 4's LEAD is a share of the approach.
    A longer setup can give more known notes and a lower share.
 D. One extra syllable. The setup line of the return carries one more syllable, sung as its first
    note split in two at the same pitch (a listener hears the same tune). The knowing context must
    then start after the split.
 E. The title sung twice in the first chorus: its second singing is read as a "return".
"""
import importlib.util
import sys

spec = importlib.util.spec_from_file_location("i4", sys.argv[1])
i4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(i4)
K = i4.K


def lead_page(notes, p, onsets, e=None):
    """Step 2 as worded on the page: a context of k >= K events ending at q0 (start unrestricted)."""
    e = e or i4.events(notes)
    a = i4.approach_start(notes, p)
    on = set(onsets)
    for q0 in range(a, p):
        d = p - q0
        for k in range(K, q0 + 1):
            ctx = e[q0 - k + 1:q0 + 1]
            past = [r for r in range(k, p - d) if e[r - k + 1:r + 1] == ctx]
            if past and all(r + d in on for r in past):
                return d, a
    return 0, a


def song_page(notes, title):
    on = i4.title_onsets(notes, title)
    e = i4.events(notes)
    per = []
    for p in on[1:]:
        d, a = lead_page(notes, p, on, e)
        per.append({"onset": p, "lead": d, "approach": p - a, "LEAD": d / (p - a)})
    return {"per": per, "LEAD": sum(x["LEAD"] for x in per) / len(per) if per else None}


S = i4._song
title = ["hold", "on", "to", "me"]
V1 = ([60, 62, 64, 65, 67, 65, 64, 62], [1, 1, 1, 1, 2, 1, 1, 2], None)
Hk = ([69, 71, 72, 71, 69, 67], [1, 1, 2, 1, 1, 2], ["la", "la", "hold", "on", "to", "me"])


def setup(n):
    """A setup line of n notes, no internal repeats of 3 events."""
    base = [60, 64, 67, 69, 67, 65, 64, 67, 72, 71, 69, 74, 72, 76, 74, 79]
    durs = [1, 1, 2, 1, 1, 1, 1, 2, 1, 2, 1, 1, 2, 1, 1, 2]
    return (base[:n], durs[:n], None)


def fmt(r):
    return ", ".join(f"lead {x['lead']} of {x['approach']} (LEAD {x['LEAD']:.3f})" for x in r["per"])


print("A. verbatim returns (V1, setup, title, V1, setup, title), code as committed")
for n in (4, 6, 8, 12, 16):
    song = S([V1, setup(n), Hk, V1, setup(n), Hk], title)
    r = i4.song_lead(song, title)
    print(f"   setup of {n:2d} notes: {fmt(r)}; ceiling 1 - K/approach = {1 - K / r['per'][0]['approach']:.3f}")

print("B. the same songs, step 2 as the page words it (context may start before the approach)")
for n in (4, 8, 16):
    song = S([V1, setup(n), Hk, V1, setup(n), Hk], title)
    print(f"   setup of {n:2d} notes: {fmt(song_page(song, title))}")

print("C. share against count (code as committed)")
X = S([V1, setup(8), Hk, V1, setup(8), Hk], title)
long1 = setup(14)
long2 = ([55, 57, 59, 50] + long1[0][4:], [2, 1, 1, 2] + long1[1][4:], None)   # first 4 notes varied
Y = S([V1, long1, Hk, V1, long2, Hk], title)
rx, ry = i4.song_lead(X, title), i4.song_lead(Y, title)
print(f"   X (8-note setup, verbatim): {fmt(rx)}")
print(f"   Y (14-note setup, last 10 verbatim): {fmt(ry)}")
print(f"   Y has {'more' if ry['per'][0]['lead'] > rx['per'][0]['lead'] else 'not more'} notes heard with the title known; "
      f"LEAD ranks {'X' if rx['LEAD'] > ry['LEAD'] else 'Y'} first")

print("D. one extra syllable in the return's setup line (its first note split in two, same pitch)")
s8 = setup(8)
split = ([s8[0][0], s8[0][0]] + s8[0][1:], [0.5, 0.5] + s8[1][1:], None)
for name, ret in (("verbatim", s8), ("first note split", split)):
    song = S([V1, s8, Hk, V1, ret, Hk], title)
    print(f"   {name:17s}: code {fmt(i4.song_lead(song, title))}; page {fmt(song_page(song, title))}")
split_mid = (s8[0][:4] + [s8[0][4]] + s8[0][4:], s8[1][:4] + [0.5, 0.5] + s8[1][5:], None)
song = S([V1, s8, Hk, V1, split_mid, Hk], title)
print(f"   fifth note split : code {fmt(i4.song_lead(song, title))}; page {fmt(song_page(song, title))}")

print("E. title sung twice in each chorus (chorus = Hk, Hk)")
song = S([V1, setup(8), Hk, Hk, V1, setup(8), Hk, Hk], title)
r = i4.song_lead(song, title)
print(f"   onsets {r['onsets']}; per return: {fmt(r)}; song LEAD {r['LEAD']:.3f}")
song1 = S([V1, setup(8), Hk, V1, setup(8), Hk], title)
print(f"   the same song with the title once a chorus: song LEAD {i4.song_lead(song1, title)['LEAD']:.3f}")
