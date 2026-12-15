"""S1's candidates (test songs, 15 Dec 2026): which held, spent records could make the rung 'the song ends on its bridge'.
Reads only each record's form, key, and each bridge's last sung note and last chord. Never opens songs
65, 67, 69, 70, 72, 73, 74, 75, 77, 78, 79; leaves out the hold-outs 49 and 59.
A bridge qualifies when its last sung note is not the tonic and its last chord is not I (or i).
Also printed: whether the song's last section is a chorus (so the swap ending on the bridge is a real change)."""
import json, glob, os, re
NOTE = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)
FORBID = {65, 67, 69, 70, 72, 73, 74, 75, 77, 78, 79}; HOLD = {49, 59}
def pc(k): return (NOTE[k[0]] + k[1:].count("#") - k[1:].count("b")) % 12
rows = []
for f in sorted(glob.glob("songs/p*/lyric*.song.json")):
    if re.search(r"\.(v\d+|nochant|hand|derived|v45_with_958)\.", f) or "_d." in f: continue
    s = int(re.search(r"p(\d+)", f).group(1)) - 10
    if s in FORBID or s in HOLD: continue
    r = json.load(open(f)); form = r.get("form") or []
    kinds = [(x[0], x[1]) for x in form]
    br = [n for n, k in kinds if k == "bridge"]
    if not br: rows.append((s, f, "no bridge", "", "", "")); continue
    ton = r["key"].get("tonic_midi", 0) % 12
    notes = r["melody"]["notes"] if isinstance(r["melody"], dict) else r["melody"]
    for b in br:
        ns = [n for n in notes if n.get("sec") == b and n.get("dur", 0) > 0]
        last = max(ns, key=lambda n: n["on"]) if ns else None
        rom = (r.get("roman") or {}).get(b) or []
        lastch = rom[-1].split()[-1] if rom else "?"
        note_ok = last is not None and last["midi"] % 12 != ton
        chord_ok = lastch not in ("I", "i")
        ends = kinds[-1]
        lastsung = [k for n_, k in kinds if k not in ("intro", "outro", "solo")][-1]
        rows.append((s, f, b, f"last note {'off' if note_ok else 'ON'} tonic", f"last chord {lastch}", f"song's last sung section: {lastsung}; qualifies: {note_ok and chord_ok and lastsung=='chorus'}"))
for x in rows: print(" | ".join(str(v) for v in x))
