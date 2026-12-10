"""cocopops_to_record.py: a CoCoPops Billboard song (.hum or .varms.hum, Humdrum) as a print-chain record with words, stresses,
lines, sections and chords, so degrade.py can damage it (maintainer, 10 Dec 02:40: T1's kinds on CoCoPops, a test with words
away from home). CoCoPops is CC BY-NC 4.0: records and copies stay outside the repository.

    python3 cocopops_to_record.py <file.hum> <out.song.json>

What the record holds, and where each thing comes from:
  bar        12 ticks a quarter; the kern spine's metre: 4/4 (48), 3/4 (36), 6/8 (36), 2/4 read as 4/4 bars only if the whole song is
             2/4 (refused otherwise). A metre change inside the song refuses it. Onsets that do not fall on the 12-a-quarter grid
             (32nds, odd tuplets) are rounded to the nearest tick and counted in `source.rounded`.
  melody     the kern spine's notes where the lead instrument (the **leadinstrument spine, read as a running state) is a voice;
             tied notes joined ([ _ ]); grace notes (q) dropped. Each note: on, dur, midi, sec, line, text (the **silbe syllable as
             written, '-' marking a word that goes on; '_' a melisma, written as no text), word_start, stress.
  stress     from CMUdict for the whole word: when the word's syllables as sung match CMUdict's count, each gets CMUdict's stress
             (1 is stressed; 2 is stressed in a word of three or more syllables); a one-syllable word is stressed unless it is a function
             word; any other word gets None on every syllable (`source.unstressed_words` counts them).
  lines      as judging research's J6 reads a line's end: a word whose last syllable carries a rhyme letter (**rhyme) or ends in
             punctuation (. , ; : ? !); the next sung syllable starts a new line. Numbered within each section from 0.
  form       the **kern spine's *>Label> marks ("Verse", "Chorus" ...), at bar lines; a label repeated is numbered ("Verse (2)").
             Kinds: chorus for Chorus, verse for Verse, and the label itself for the rest.
  chords     the **harte spine, a bar at a time ("A D" when the bar holds two), Harte qualities named as degrade.py reads them
             (maj '', min 'm', 7, min7 'm7', maj7, hdim7 'm7b5', dim, aug, sus2, sus4, maj6 '6'; inversions dropped). A bar with no
             new chord holds the last; N is N.C.
  key        the first key token (*A:, *c#:), with every later key token as a turn (`key.turns`, bar → key), which run_cocopops.py
             passes to degrade.py.
"""
import sys, os, re, json, hashlib, collections
from fractions import Fraction as F

NPC = {"c": 0, "d": 2, "e": 4, "f": 5, "g": 7, "a": 9, "b": 11}
FUNC = set("""a an the and but or nor so if then than of to in on at by for with from up down out off over into onto upon as like is am are was were be been
being i i'm i'll i've i'd you you're you'll you've you'd he he's she she's it it's we we're they they're me him her us them my your his its our their
mine yours this that these those there here what who whom whose which when where why how do does did don't doesn't didn't have has had will would can
can't could shall should may might must won't wouldn't couldn't shouldn't ain't isn't aren't wasn't weren't not no just all some any each every one
oh ooh ah aah yeah ya yeh la na da whoa woah hey uh mm hmm ha o wo wah doo dum ba ay""".split())
QUAL = [("hdim7", "m7b5"), ("dim7", "dim7"), ("dim", "dim"), ("aug", "aug"), ("minmaj7", "m"), ("min7", "m7"), ("min6", "m6"), ("min9", "m7"),
        ("min", "m"), ("maj7", "maj7"), ("maj6", "6"), ("maj9", "maj7"), ("maj", ""), ("sus2", "sus2"), ("sus4", "sus4"), ("13", "7"), ("11", "7"),
        ("9", "7"), ("7", "7"), ("6", "6"), ("5", "5"), ("1", "")]
_CMU = None


def cmu():
    global _CMU
    if _CMU is None:
        import cmudict
        _CMU = cmudict.dict()
    return _CMU


def recip(tok):
    t = tok.lstrip("[({&")
    m = re.match(r"(\d+)(%(\d+))?(\.*)", t)
    if not m: return None
    n = int(m.group(1))
    base = F(8) if n == 0 else F(4, n)
    if m.group(3): base = F(4 * int(m.group(3)), n)
    tot, add = base, base
    for _ in range(len(m.group(4))): add /= 2; tot += add
    return tot


def kpitch(tok):
    m = re.search(r"([a-gA-G]+)([#-]*)", tok)
    if not m: return None
    L, a = m.group(1), m.group(2)
    octv = 3 + len(L) if L[0].islower() else 4 - len(L)
    return 12 * (octv + 1) + NPC[L[0].lower()] + a.count("#") - a.count("-")


def harte_name(h):
    if h in (".", ""): return None
    if h.startswith("N") or h.startswith("X"): return "N.C."
    root, _, q = h.partition(":")
    root = root[0].upper() + root[1:].replace("-", "b")
    q = re.sub(r"\(.*?\)", "", q.split("/")[0])
    if q == "": q = "maj"
    for k, v in QUAL:
        if q.startswith(k): return root + v
    return root


def key_name(tok):
    m = re.match(r"\*([A-Ga-g])([#-]*):", tok)
    if not m: return None
    L = m.group(1); acc = m.group(2).replace("-", "b")
    return L.upper() + acc + (" minor" if L.islower() else " major")


def stresses(word, nsyl):
    w = re.sub(r"[^a-z']", "", word.lower()).strip("'")
    if not w: return [None] * nsyl
    if nsyl == 1 and w not in cmu(): return [w not in FUNC]
    for pr in cmu().get(w, []):
        st = [int(p[-1]) for p in pr if p[-1].isdigit()]
        if len(st) == nsyl:
            if nsyl == 1: return [w not in FUNC]
            return [s == 1 or (s == 2 and nsyl >= 3) for s in st]
    return [None] * nsyl


def convert(path):
    rows = [l.split("\t") for l in open(path, errors="ignore").read().splitlines() if l and not l.startswith("!")]
    head = next(r for r in rows if r[0].startswith("**")); col = {h: i for i, h in enumerate(head)}
    K, S, H = col["**kern"], col.get("**silbe"), col.get("**harte")
    P, L, RH = col.get("**phrase"), col.get("**leadinstrument"), col.get("**rhyme")
    otl = [re.sub(r"^!!!OTL[^:]*:\s*", "", l).strip() for l in open(path, errors="ignore").read().splitlines() if l.startswith("!!!OTL")]
    title = otl[0] if otl else os.path.basename(path).split(".")[0]                  # the song's title (k7 finds its lines by it)
    metres, keys, labels, bars_at, events = [], [], [], [], []
    clock, lead, pend_tie = F(0), "", None
    notes, chords_at, newlines = [], [], []
    rounded = 0
    for r in rows[rows.index(head) + 1:]:
        if len(r) <= K: continue
        k = r[K]
        if k.startswith("*"):
            if re.match(r"\*M\d+/\d+", k): metres.append((clock, k[2:]))
            kn = key_name(k)
            if kn: keys.append((clock, kn))
            if k.startswith("*>Label>"): labels.append((clock, k.split(">")[-1].strip() or "Section"))
            continue
        if k.startswith("="): bars_at.append(clock); continue
        if H is not None and r[H] not in (".", ""):
            c = harte_name(r[H])
            if c: chords_at.append((clock, c))
        if L is not None and r[L] not in (".", "", "_"): lead = r[L].lower()
        if P is not None and "newline" in r[P]: newlines.append(clock)
        if k == ".": continue
        tok = k.split()[0]
        if "q" in tok: continue
        d = recip(tok)
        if d is None: continue
        if "r" in tok:
            clock += d; continue
        syl = r[S] if S is not None else "."
        p = kpitch(tok)
        if "_" in tok or "]" in tok:                                        # a tie goes on or ends: lengthen the note it belongs to
            if pend_tie is not None: pend_tie["dur"] += d
            if "]" in tok: pend_tie = None
            clock += d; continue
        rh = r[RH] if RH is not None and r[RH] not in (".", "") else ""
        n = dict(on=clock, dur=d, midi=p, syl=syl, rhyme=rh, sung="voice" in lead or "vocal" in lead or syl not in (".", ""))
        notes.append(n); pend_tie = n if "[" in tok else None
        clock += d
    end = clock
    ms = {m for _, m in metres}
    if len(ms) > 1: raise ValueError(f"the metre changes ({', '.join(sorted(ms))})")
    metre = ms.pop() if ms else "4/4"
    if metre not in ("4/4", "3/4", "6/8", "2/4"): raise ValueError(f"metre {metre} not handled")
    qbar = {"4/4": F(4), "3/4": F(3), "6/8": F(3), "2/4": F(2)}[metre]
    if metre == "2/4": metre, qbar = "4/4", F(4)                            # a whole song in 2/4 read in 4/4 bars
    # a pickup: the first bar line not on a bar's length shifts everything so that it falls on one
    first = next((b for b in bars_at if b > 0), None)
    pad = (qbar - first % qbar) % qbar if first is not None else F(0)
    def T(x):
        nonlocal rounded
        v = (x + pad) * 12
        if v.denominator != 1: rounded += 1
        return int(round(v))
    bar = int(qbar * 12); nb = -(-T(end) // bar)
    # sections
    secs = []
    for t, lab in labels:
        b = T(t) // bar
        if b >= nb: continue
        if secs and secs[-1][1] == b: secs[-1] = (lab, b); continue
        secs.append((lab, b))
    if not secs or secs[0][1] > 0: secs.insert(0, ("Start", 0))
    form, seen = [], collections.Counter()
    for i, (lab, b) in enumerate(secs):
        b1 = secs[i + 1][1] if i + 1 < len(secs) else nb
        if b1 <= b: continue
        seen[lab] += 1; nm = lab if seen[lab] == 1 else f"{lab} ({seen[lab]})"
        kd = "chorus" if lab.lower().startswith("chorus") else "verse" if lab.lower().startswith("verse") else lab.lower()
        form.append([nm, kd, b1 - b])
    starts = []; acc = 0
    for f in form: starts.append(acc); acc += f[2]
    def sec_of(tk):
        b = tk // bar; i = max(j for j, s in enumerate(starts) if s <= b) if b >= 0 else 0
        return form[i][0], starts[i]
    # chords a bar
    cb = [[] for _ in range(nb)]; cur = "N.C."; ci = 0; ca = sorted((T(t), c) for t, c in chords_at)
    for b in range(nb):
        while ci < len(ca) and ca[ci][0] < (b + 1) * bar:
            if ca[ci][0] <= b * bar and cb[b]: cb[b] = []
            cur = ca[ci][1]; cb[b].append(cur); ci += 1
        if not cb[b]: cb[b] = [cur]
    chords = {}
    for f, s in zip(form, starts): chords[f[0]] = [" ".join(dict.fromkeys(cb[b])) if len(cb[b]) > 1 else cb[b][0] for b in range(s, s + f[2])]
    # the voice: sung notes, words, stresses, lines
    nl = sorted(T(t) for t in newlines)
    out = []
    for n in notes:
        if not n["sung"]: continue
        on = T(n["on"]); off = T(n["on"] + n["dur"])
        out.append(dict(on=on, dur=max(1, off - on), midi=n["midi"], syl=n["syl"], rhyme=n["rhyme"]))
    out = [n for i, n in enumerate(out) if not (i + 1 < len(out) and out[i + 1]["on"] == n["on"])]
    for a, z in zip(out, out[1:]): a["dur"] = max(1, min(a["dur"], z["on"] - a["on"]))
    words, cur_w = [], []
    for n in out:
        s = n.pop("syl"); txt = "" if s in (".", "_", "") else s
        n["text"] = txt
        if txt:
            if not txt.startswith("-") or not cur_w:
                if cur_w: words.append(cur_w)
                cur_w = []
            cur_w.append(n)
            if not txt.rstrip(".,?!;:'\"").endswith("-"): words.append(cur_w); cur_w = []
    if cur_w: words.append(cur_w)
    unst = 0
    for w in words:
        last = w[-1]; last["lineend"] = bool(last.pop("rhyme", "")) or bool(re.search(r"[.,;:?!]\W*$", last["text"]))
        word = "".join(x["text"].strip("-") for x in w)
        st = stresses(word, len(w))
        if st[0] is None: unst += 1
        for i, (x, s) in enumerate(zip(w, st)): x["word_start"] = i == 0; x["stress"] = s
    line, prev_sec, ended = 0, None, False
    for n in out:
        n.pop("rhyme", None); n.setdefault("stress", None); n.setdefault("word_start", False)
        sec, s0 = sec_of(n["on"]); n["sec"] = sec
        if sec != prev_sec: line = 0
        elif ended and n["text"]: line += 1
        if n["text"] or sec != prev_sec: ended = False
        n["line"] = line; prev_sec = sec
        if n.pop("lineend", False): ended = True
    # lines numbered from 0 within each section
    by = collections.defaultdict(list)
    for n in out: by[n["sec"]].append(n)
    for sec, ns in by.items():
        m = {v: i for i, v in enumerate(sorted({n["line"] for n in ns}))}
        for n in ns: n["line"] = m[n["line"]]
    if not out: raise ValueError("no sung notes")
    k0 = keys[0][1] if keys else None
    if k0 is None: raise ValueError("no key token")
    turns = {}
    for t, kn in keys[1:]:
        b = T(t) // bar
        if kn != (list(turns.values())[-1] if turns else k0): turns[str(b)] = kn
    md5 = hashlib.md5(open(path, "rb").read()).hexdigest()
    return dict(title=title, metre=metre, bar=bar, melody=dict(notes=out), form=form, chords=chords,
                key=dict(key=k0, turns=turns),
                source=dict(file=os.path.basename(path), md5=md5, licence="CoCoPops, CC BY-NC 4.0", rounded=rounded,
                            unstressed_words=unst, words=len(words), pickup_quarters=float(pad)))


if __name__ == "__main__":
    R = convert(sys.argv[1]); json.dump(R, open(sys.argv[2], "w"))
    print(sys.argv[2], R["metre"], len(R["melody"]["notes"]), "sung notes;", len(R["form"]), "sections;", R["source"])
