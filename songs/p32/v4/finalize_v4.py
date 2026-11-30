"""The read-through of V4 (as finalize_p32.py was the original's): every searched line is read, and a line that sits wrong is replaced
by a variant that still passes the original's evaluate, chosen by the composite among those that read right. Each rule comes with its
reason; each line changed is logged.

What 'sits wrong' means here (written before the read, from HOW_SONG_32_WAS_MADE.md section 3 and the rater's words on V3, 'square
and repetitive'):
  R1. A line spans at least a fourth (5 semitones), or a third in a line of five syllables or fewer. Reason: a sung line that stays
      inside a third is recitation, and the original's own edit 1 found the search's flat line wrong even though it passed (the
      account's rule (c), 'no line whose pitches stay within a tone', made one size stricter for a song whose verses are narrow by design).
  R2. No two pitches alternate three times running (x y x y). Reason: a see-saw is the sound of a search that cannot choose; no line
      of the original's designed ones does it.
  R3. No pitch is sung three times in a row except in a feminine tail (21.7a) or a designed line. Reason: the account's rule (c) and
      finding 102 (the walked lines sagged).
  R4. A line's top note falls on a stressed syllable (the original's rule: no unstressed syllable on a line's peak unless designed).
  R5. In a refrain, only the title's GAR and the plea's WHERE reach the title's top note (D5). Reason: the title must own the refrain's
      top (fix 94's title test); a third line touching it makes the title one D5 among several. The original's edit 1 gave the top to
      WHERE alone, the stressed question word.
  R6. A line's last stressed syllable lands on a beat, even if it takes an eighth from the next line's pickup. Reason: the original's
      edit 2 (TREES moved onto the second beat; the song-25 rule outranks the next line's pickup length). Applied after R1 to R5, to
      every searched line whose last stress the search left an eighth before a beat: that syllable moves onto the beat, the note
      before it is held an eighth longer, and the next line's pickup is shortened by an eighth if they would touch.
A line that breaks none of these is kept as the search left it. A line that breaks one is replaced by the variant, taken from the
same pool of survivors (the other builds' notes for that line) or the songwriting session's own designed candidates, that breaks
none, joins its neighbours, and leaves the whole song passing evaluate; among those, the composite's highest."""
import pickle, sys, json
sys.path.insert(0, "/home/claude/zeneng-pipeline/songs/p32/v4")
import melody_v4 as V
M = V.M
R = pickle.load(open("/home/claude/p32/v4/melody_result_v4.pkl", "rb"))
base = R["alive"][0]
c = {k: (list(v) if isinstance(v, list) else v) for k, v in base.items()}
S = M.SECS
OWN = {("Refrain 1", 1): [V.R_L2], ("Refrain 1", 2): [V.R_L3]}                    # the session's designed candidates, offered beside the pool
TIES = {("Refrain 1", 1): [("Refrain 2", 1, False), ("Refrain 3", 1, True)], ("Refrain 1", 2): [("Refrain 2", 2, False)]}   # lines sung again by construction

def rel(cc, sec, i): ln = S[sec][i]; return [(n[0] - ln["at"], n[1], n[2]) for n in cc[sec] if n[4] == i]
def setline(cc, sec, i, cell):
    ln = S[sec][i]; ns = [n for n in cc[sec] if n[4] == i]; assert len(cell) == len(ln["syl"])
    cc[sec] = sorted([n for n in cc[sec] if n[4] != i] + [(ln["at"] + o, d, p, x, i) for (o, d, p), x in zip(cell, ln["syl"])], key=lambda n: n[0])
def faults(sec, i, cell):
    syl = S[sec][i]["syl"]; ps = [p for _, _, p in cell]; f = []
    span = max(ps) - min(ps)
    if span < (5 if len(ps) > 5 else 3): f.append(f"R1 span {span}")
    if any(ps[k] == ps[k + 2] and ps[k + 1] == ps[k + 3] and ps[k] != ps[k + 1] for k in range(len(ps) - 3)): f.append("R2 see-saw")
    tail = M.fem_tail(syl)
    for k in range(len(ps) - 2):
        if ps[k] == ps[k + 1] == ps[k + 2] and k + 2 < len(ps) - tail: f.append("R3 three alike"); break
    top = max(ps)
    if not any(syl[k][2] for k in range(len(ps)) if ps[k] == top): f.append("R4 weak peak")
    if sec.startswith("Refrain") and max(ps) >= 74: f.append("R5 the title's top")
    return f
def whole_ok(cc):
    allw = sorted([n for s in M.SINGS for n in cc[s]], key=lambda n: n[0])
    for a, b in zip(allw, allw[1:]):
        if b[0] <= a[0] or a[0] + a[1] > b[0]: return False
    return True
def apply(cc, sec, i, cell):
    setline(cc, sec, i, cell)
    for s2, i2, maj in TIES.get((sec, i), []): setline(cc, s2, i2, [(o, d, V.to_major(p) if maj else p) for o, d, p in cell])

log = []
for sec in M.SINGS:
    if sec == "Refrain 2": continue
    for ln in S[sec]:
        i = ln["idx"]
        if (sec, i) in V.DESIGNED: continue
        now = rel(c, sec, i); f = faults(sec, i, now)
        if not f: continue
        cands = [tuple(x) for x in OWN.get((sec, i), [])]
        for b in R["alive"]:                                                   # the pool, best build first
            t_ = tuple(rel(b, sec, i))
            if t_ not in cands: cands.append(t_)
        cands = [list(x) for x in cands if len(x) == len(ln["syl"]) and not faults(sec, i, list(x))]
        best = None; tried = 0
        for cell in cands:
            if tried >= 60: break                                              # the first sixty that read right, in the pool's order
            tried += 1
            t = {k: (list(v) if isinstance(v, list) else v) for k, v in c.items()}
            apply(t, sec, i, cell)
            if not whole_ok(t): continue
            cert, meas = V.evaluate(t)
            if cert: continue
            if best is None or meas["composite"] > best[0]: best = (meas["composite"], cell, cell in [list(x) for x in OWN.get((sec, i), [])])
        if best:
            apply(c, sec, i, best[1])
            log.append(dict(sec=sec, line=i + 1, words=ln["line"], was=now, faults=f, now=best[1], own=best[2], composite_after=round(best[0], 4)))
        else:
            log.append(dict(sec=sec, line=i + 1, words=ln["line"], was=now, faults=f, now=None, note="no passing variant reads right; kept"))
# R6: the last stress onto the beat (edit 2's rule)
ORIG_DESIGNED = M.DESIGNED
M.DESIGNED = V.DESIGNED
for sec, i in M.fin_count(c):
    ln = S[sec][i]; cell = rel(c, sec, i)
    k = max(j for j, x in enumerate(ln["syl"]) if x[2])
    if k != len(cell) - 1 or not M.strong_abs(ln["at"] + cell[k][0] + 1): log.append(dict(sec=sec, line=i + 1, words=ln["line"], was=cell, faults=["R6 offbeat end"], now=None, note="not a one-eighth move; kept")); continue
    t = {kk: (list(v) if isinstance(v, list) else v) for kk, v in c.items()}
    new = [list(x) for x in cell]; new[k][0] += 1; new[k - 1][1] += 1
    setline(t, sec, i, [tuple(x) for x in new])
    nxt = (sec, i + 1) if i + 1 < len(S[sec]) else (M.SINGS[M.SINGS.index(sec) + 1], 0)
    nc = rel(t, *nxt); end = ln["at"] + new[k][0] + new[k][1]; first_abs = S[nxt[0]][nxt[1]]["at"] + nc[0][0]
    if end > first_abs - 1:
        nc = [list(x) for x in nc]; nc[0][0] += 1; nc[0][1] = max(1, nc[0][1] - 1); setline(t, nxt[0], nxt[1], [tuple(x) for x in nc])
    cert, meas = V.evaluate(t)
    if cert is None and whole_ok(t):
        c = t; log.append(dict(sec=sec, line=i + 1, words=ln["line"], was=cell, faults=["R6 offbeat end"], now=[tuple(x) for x in new], own=False, composite_after=round(meas["composite"], 4)))
    else: log.append(dict(sec=sec, line=i + 1, words=ln["line"], was=cell, faults=["R6 offbeat end"], now=None, note=f"the move fails evaluate ({cert}); kept"))
M.DESIGNED = ORIG_DESIGNED
cert, meas = V.evaluate(c)
assert cert is None, cert
c["meas"] = meas; c["read_through"] = log; c["from"] = base["fp"]; c["fp"] = V.fingerprint(c)
c["search"] = dict(made=R["made"], tries=R["tries"], survivors=R["survivors"], order_fp=R["order_fp"], deaths=dict(R["deaths"]))
pickle.dump(c, open("/home/claude/p32/v4/melody_final_v4.pkl", "wb"))
NM = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]
nm = lambda p: NM[p % 12] + str(p // 12 - 1)
for e in log:
    print(f"{e['sec']} line {e['line']} ({e['words']}): {', '.join(e['faults'])}: " + " ".join(f"{nm(p)}@{o}" for o, _, p in e["was"]) + " -> "
          + (" ".join(f"{nm(p)}@{o}" for o, _, p in e["now"]) + (" (the session's own)" if e.get("own") else "") if e["now"] else e["note"]))
print("composite", round(base["meas"]["composite"], 3), "->", round(meas["composite"], 3), "fp", c["fp"], "from", c["from"])
