"""midi_to_record.py: a multi-track MIDI file as a print-chain record that degrade.py can damage (k8a, k8b, and any kind that
needs only parts, chords and sections), for the Lakh test of PART_MOTION (maintainer, 9 Dec 19:32).

    python3 midi_to_record.py <file.mid> <out.song.json> [--name NAME]

What the record holds, and where each thing comes from (nothing is invented that the file does not carry, except as stated):
  bar        12 ticks a quarter; the first time signature: 4/4 (48), 3/4 (36), 6/8 (36). Any other metre, or a change of
             metre, and the file is refused (degrade.py's kinds assume one bar length).
  melody     the voice, as `melody.notes`, no words: the track named melody, vocal, voice, lead, sing or tune if there is one;
             otherwise the non-drum track that is most nearly one note at a time (at least 85% of onsets alone) with the
             highest median pitch, sounding in at least a quarter of the bars. Refused if none qualifies.
  parts      every other track with notes, by its track name (or "track N"), events {on, dur, p, vel}; notes that start
             together in a track are one event. Channel 10 is drums: its name gets "drums" so degrade.py does not move it.
  form       marker or text events whose words name a section (verse, chorus, bridge, intro, outro, pre, refrain, solo),
             at bar lines; otherwise blocks of 8 bars ("Block 1" ...), kind unmarked. The first bar with any note starts
             bar 0 (a leading silence is cut whole bars only).
  chords     ESTIMATED, one a bar, from every non-drum note in the bar, weighted by length, the lowest notes counted
             twice: the best of the 24 major and minor triads by tones in against tones out. A bar with no pitched note
             repeats the bar before. These are not the file's chords (MIDI has none); a damage that moves parts to
             "each bar's chord root" (k8a, k8b) moves them to this estimate. The estimate is checked on our own records.
  source     file name, its md5, and every choice above, in `source`.
"""
import sys, os, json, re, hashlib, argparse, statistics, collections
import mido

TPQ = 12
SEC_WORDS = ("verse", "chorus", "bridge", "intro", "outro", "pre", "refrain", "solo", "hook", "break", "interlude", "coda")
MEL_WORDS = ("melody", "vocal", "voice", "lead", "sing", "tune")
PCN = ["C", "Db", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]


def read_midi(path):
    mf = mido.MidiFile(path); q = mf.ticks_per_beat
    tracks, sigs, marks = [], [], []
    for ti, tr in enumerate(mf.tracks):
        t, name, on, notes = 0, None, {}, []
        for m in tr:
            t += m.time
            if m.type == "track_name" and name is None: name = m.name.strip()
            elif m.type == "time_signature": sigs.append((t, m.numerator, m.denominator))
            elif m.type in ("marker", "text", "cue_marker") and getattr(m, "text", "").strip(): marks.append((t, m.text.strip()))
            elif m.type == "note_on" and m.velocity > 0: on.setdefault((m.channel, m.note), []).append((t, m.velocity))
            elif m.type in ("note_off", "note_on"):
                st = on.get((m.channel, m.note))
                if st:
                    t0, v = st.pop(0); notes.append(dict(on=t0, off=t, midi=m.note, vel=v, ch=m.channel))
        if notes: tracks.append(dict(i=ti, name=name or f"track {ti}", notes=notes))
    return q, tracks, sigs, marks


def to_ticks(x, q):
    return int(round(x * TPQ / q))


def chord_of(weights):
    best, bs = None, -1e9
    for r in range(12):
        for qual, iv in (("", (0, 4, 7)), ("m", (0, 3, 7))):
            tones = {(r + i) % 12 for i in iv}
            sc = sum(w for pc, w in weights.items() if pc in tones) - 0.5 * sum(w for pc, w in weights.items() if pc not in tones)
            sc += 0.15 * weights.get(r, 0)                      # the root sounding breaks ties between relative triads
            if sc > bs: bs, best = sc, PCN[r] + qual
    return best


def convert(path, name=None):
    q, tracks, sigs, marks = read_midi(path)
    sig = sorted(sigs)[:1]
    num, den = (sig[0][1], sig[0][2]) if sig else (4, 4)
    metre = f"{num}/{den}"
    if metre not in ("4/4", "3/4", "6/8"): raise ValueError(f"metre {metre} not handled")
    if len({(n, d) for _, n, d in sigs}) > 1: raise ValueError("the metre changes inside the file")
    bar = {"4/4": 48, "3/4": 36, "6/8": 36}[metre]
    for tr in tracks:
        tr["drums"] = all(n["ch"] == 9 for n in tr["notes"])
        for n in tr["notes"]: n["on"], n["dur"] = to_ticks(n["on"], q), max(1, to_ticks(n["off"] - n["on"], q))
    pitched = [tr for tr in tracks if not tr["drums"]]
    if not pitched: raise ValueError("no pitched track")
    t0 = min(n["on"] for tr in tracks for n in tr["notes"]); t0 -= t0 % bar
    for tr in tracks:
        for n in tr["notes"]: n["on"] -= t0
    end = max(n["on"] + n["dur"] for tr in tracks for n in tr["notes"]); nb = -(-end // bar)

    def mono(tr):
        c = collections.Counter(n["on"] for n in tr["notes"]); return sum(1 for v in c.values() if v == 1) / len(c)
    def cover(tr):
        return len({n["on"] // bar for n in tr["notes"]}) / nb
    named = [tr for tr in pitched if any(w in tr["name"].lower() for w in MEL_WORDS) and mono(tr) >= 0.85]
    cands = named or [tr for tr in pitched if mono(tr) >= 0.85 and cover(tr) >= 0.25]
    if not cands: raise ValueError("no track that could be the voice")
    mel = max(cands, key=lambda tr: statistics.median(n["midi"] for n in tr["notes"]))
    why_mel = "named" if named else "most nearly monophonic, highest median pitch"

    # sections
    secs = []
    for t, txt in sorted(marks):
        w = txt.lower()
        if any(s in w for s in SEC_WORDS):
            b = max(0, round((to_ticks(t, q) - t0) / bar))
            if b < nb and (not secs or b > secs[-1][1]): secs.append((txt[:40], b))
    if secs and secs[0][1] > 0: secs.insert(0, ("Start", 0))
    if not secs: secs = [(f"Block {i // 8 + 1}", i) for i in range(0, nb, 8)]; why_sec = "blocks of 8 bars (no section markers)"
    else: why_sec = "the file's section markers"
    form = []
    for i, (nm, b) in enumerate(secs):
        b1 = secs[i + 1][1] if i + 1 < len(secs) else nb
        kd = next((k for k in ("chorus", "refrain", "verse", "bridge", "intro", "outro") if k in nm.lower()), "")
        nm2 = nm; k = 2
        while any(f[0] == nm2 for f in form): nm2 = f"{nm} ({k})"; k += 1
        form.append([nm2, kd, b1 - b])

    # chords, one a bar, estimated
    chords_bar, prev = [], "C"
    lowest = collections.defaultdict(lambda: 999)
    for tr in pitched:
        for n in tr["notes"]: lowest[n["on"] // bar] = min(lowest[n["on"] // bar], n["midi"])
    W = collections.defaultdict(lambda: collections.defaultdict(float))
    for tr in pitched:
        for n in tr["notes"]:
            a, z = n["on"], n["on"] + n["dur"]
            for b in range(a // bar, min(nb, (z - 1) // bar + 1)):
                ov = min(z, (b + 1) * bar) - max(a, b * bar)
                if ov > 0: W[b][n["midi"] % 12] += ov * (2 if n["midi"] <= lowest[b] + 4 else 1)
    for b in range(nb):
        prev = chord_of(W[b]) if W[b] else prev; chords_bar.append(prev)
    chords, b = {}, 0
    for nm, kd, n in form: chords[nm] = chords_bar[b:b + n]; b += n

    def sec_of(t):
        b, acc = t // bar, 0
        for nm, kd, n in form:
            if b < acc + n: return nm
            acc += n
        return form[-1][0]
    notes = [dict(on=n["on"], dur=n["dur"], midi=n["midi"], sec=sec_of(n["on"]), line=0) for n in sorted(mel["notes"], key=lambda n: n["on"])]
    # one note at a time in the voice: where two start together keep the higher; cut a note where the next begins
    notes = [n for i, n in enumerate(notes) if not (i + 1 < len(notes) and notes[i + 1]["on"] == n["on"])]
    for a, z in zip(notes, notes[1:]): a["dur"] = max(1, min(a["dur"], z["on"] - a["on"]))
    parts, used = {}, set()
    for tr in tracks:
        if tr is mel: continue
        nm = tr["name"] + (" (drums)" if tr["drums"] and "drum" not in tr["name"].lower() else "")
        while nm in used: nm += "'"
        used.add(nm)
        g = collections.defaultdict(list)
        for n in tr["notes"]: g[(n["on"], n["dur"])].append(n)
        parts[nm] = [dict(on=on, dur=d, p=sorted(x["midi"] for x in ns), vel=int(statistics.median(x["vel"] for x in ns)), sec=sec_of(on))
                     for (on, d), ns in sorted(g.items())]
    md5 = hashlib.md5(open(path, "rb").read()).hexdigest()
    return dict(title=name or os.path.basename(path), metre=metre, bar=bar, melody=dict(notes=notes), form=form, chords=chords,
                parts=parts, source=dict(file=os.path.basename(path), md5=md5, voice=f"{mel['name']} ({why_mel})", sections=why_sec,
                                         chords="estimated a bar from the notes (24 triads); not the file's", cut_bars=t0 // bar))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("mid"); ap.add_argument("out"); ap.add_argument("--name")
    a = ap.parse_args(); R = convert(a.mid, a.name); json.dump(R, open(a.out, "w"))
    print(a.out, R["metre"], len(R["melody"]["notes"]), "voice notes;", len(R["parts"]), "parts;", R["source"]["voice"])
