"""Candidates for S2 and Z (test songs, 15 Dec 2026). Rules written here before the script ran.
Reads held, spent records only; never songs 65, 67, 69, 70, 72, 73, 74, 75, 77, 78, 79; leaves out hold-outs 49, 59;
and leaves out 71 (in build again on the design route since 17:20 today).
S2 (a section's lines scrambled): a sung section of 4 or more lines whose pitch sequences are all different,
  so any reordering changes the tune. Reported per song: such sections, by name.
Z (two faults together against apart): two lines of one verse that occurs once, neither the verse's last line,
  each with at least one stressed syllable and a last note, with the same note count, and whose pitch sequences
  return elsewhere in the song the same number of times (equal weight under F3, near returns counted alike).
  Reported per song: the number of such pairs, and the first one."""
import json, glob, re, collections
FORBID = {65, 67, 69, 70, 71, 72, 73, 74, 75, 77, 78, 79}; HOLD = {49, 59}
for f in sorted(glob.glob("songs/p*/lyric*.song.json")):
    if re.search(r"\.(v\d+|nochant|hand|derived|v45_with_958)\.", f) or "_d." in f: continue
    s = int(re.search(r"p(\d+)", f).group(1)) - 10
    if s in FORBID or s in HOLD: continue
    r = json.load(open(f)); kinds = {x[0]: x[1] for x in r.get("form") or []}
    notes = r["melody"]["notes"] if isinstance(r["melody"], dict) else r["melody"]
    lines = collections.defaultdict(list)
    for n in notes:
        if n.get("dur", 0) > 0 and n.get("sec") is not None: lines[(n["sec"], n.get("line", 0))].append(n)
    for k in lines: lines[k].sort(key=lambda n: n["on"])
    seq = {k: tuple(n["midi"] for n in v) for k, v in lines.items()}
    count = collections.Counter(seq.values())
    secs = collections.defaultdict(list)
    for (sec, i) in sorted(lines, key=lambda k: (lines[k][0]["on"])): secs[sec].append(i)
    s2 = [sec for sec, ls in secs.items() if len(ls) >= 4 and len({seq[(sec, i)] for i in ls}) == len(ls)]
    zp = []
    for sec, ls in secs.items():
        if kinds.get(sec) != "verse": continue
        body = ls[:-1]
        for a in range(len(body)):
            for b in range(a + 1, len(body)):
                A, B = (sec, body[a]), (sec, body[b])
                if len(lines[A]) != len(lines[B]): continue
                if not any(n.get("stress") for n in lines[A]) or not any(n.get("stress") for n in lines[B]): continue
                if count[seq[A]] != count[seq[B]]: continue
                zp.append((sec, body[a] + 1, body[b] + 1))
    print(f"song {s}: S2 sections {s2 if s2 else 'none'}; Z pairs {len(zp)}" + (f", first {zp[0][0]} lines {zp[0][1]} and {zp[0][2]}" if zp else ""))
