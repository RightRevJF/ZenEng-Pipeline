"""THE ONE INSTRUMENT (the maintainer's job for research vectors, 25 Dec 10:25 ET): one command, told only SOUND, that
runs research vectors' finding of ends and hands them to formulas' ledger (read_lines.py, copied READ-ONLY from
origin/formulas), and prints both sets of readings side by side with every place they differ.

    python3 one_instrument.py "1037:0.5 1237:0.5 937:1 ..."        (a note is cents:seconds; "~s" is a silence of s seconds)
    python3 one_instrument.py --song 1 [--bpm 120]                  (one of research vectors' made-up songs, rendered as sound)

Told: only the sound (pitch in cents, durations in seconds). Found by research vectors' listener, in order: the beat
(the_beat_check), the lengths in beats, the frame of pitch classes (the_frame_check), the line ends (long note, silence,
return: the_return), then every ONE_PAGE quantity. Formulas' ledger is then given those found lines, lengths and
silences, with the frame's steps as pitches. Made-up tunes only; not to be pointed at a song before the order of the
27th says so. Research vectors' silence is offered to formulas' ledger as what research vectors' listener does with
each one (it ends a line, closes a stanza, and is weighed as an end-sign learned from the song); formulas' ledger itself
is not changed."""
import os, re, sys, io, argparse, subprocess, contextlib, statistics as st
R = os.path.dirname(os.path.abspath(__file__)); FM = "/tmp/rv_fm_instrument1"
def fetch_formulas():
    os.makedirs(FM, exist_ok=True)
    names = subprocess.run(["git", "-C", R, "ls-tree", "-r", "--full-tree", "--name-only", "origin/formulas", "reports/formulas/ideas/"],
                           capture_output=True, text=True, check=True).stdout.split()
    for f in names:
        if f.endswith(".py"):
            open(os.path.join(FM, os.path.basename(f)), "w").write(subprocess.run(["git", "-C", R, "show", f"origin/formulas:{f}"], capture_output=True, text=True, check=True).stdout)
from the_beat_check import find_beat
from the_frame_check import to_steps, in_cents, MAJOR, height_c
from the_return import cut_with_return
from one_page_check import check, song1, song2, song4
from online_signs import song5
from the_ear_check import ear
SONGS = {"1": song1, "2": song2, "4": song4, "5": song5}
def parse_sound(s):
    """'cents:seconds' notes and '~seconds' silences -> [([(seconds, cents)], silence_after)] as one stream (one line)"""
    notes, out = [], []
    for tok in s.split():
        if tok.startswith("~"):
            if notes: out.append((notes, float(tok[1:]))); notes = []
        else:
            c, _, d = tok.partition(":"); notes.append((float(d), float(c)))
    if notes: out.append((notes, 0.0))
    return out
def render(song, bpm):
    """a made-up song as sound: steps sung in a major frame (within +-12 cents), lengths in seconds at bpm"""
    q = 60 / bpm; sc = in_cents(song, MAJOR)
    toks = []
    for ln, r in sc:
        toks += [f"{c:.0f}:{d * q:g}" for d, c in ln]
        if r: toks.append(f"~{r * q:g}")
    return " ".join(toks)
def grab(fn, *a):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf): fn(*a)
    return buf.getvalue()
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("sound", nargs="?"); ap.add_argument("--song"); ap.add_argument("--bpm", type=float, default=120.0)
    a = ap.parse_args()
    sound = a.sound if a.sound else render(SONGS[a.song], a.bpm)
    secs = parse_sound(sound)
    # 1. the beat, from seconds
    (sc, P, k, fit), tat = find_beat(secs)
    beats = [([(round(d / P, 6), c) for d, c in ln], round(r / P, 6)) for ln, r in secs]
    # 2. the frame, from cents
    steps, cl = to_steps(beats)
    # 3. the line ends, from one stream
    stream = [(d, p, 0.0) for ln, r in steps for d, p in ln]
    i = 0
    for ln, r in steps:
        i += len(ln)
        if r: stream[i - 1] = (stream[i - 1][0], stream[i - 1][1], r)
    lines, why = cut_with_return(stream)
    tempo = 60 / P
    print(f"TOLD         sound only: {sum(len(l) for l, r in secs)} notes in cents and seconds")
    print(f"FOUND        beat {P:.3f} s ({tempo:.0f} bpm); {len(cl)} pitch classes; {len(lines)} lines, ended by {', '.join(sorted(set(why)))}")
    rv = grab(check, lines, "rv", tempo) + grab(ear, lines, "rv")
    # the ear priced from cents, not from a major mapping: each note against the rest's own sung pitch (test songs' K0)
    cents = [c for ln, r in beats for d, c in ln]; stp = [p for ln, r in lines for d, p in ln]
    rr = int(re.search(r"rest taught before the last note = (\d+)", rv).group(1))
    rc = st.mean(c for c, p in zip(cents, stp) if p == rr)
    hs = [height_c(abs(c - rc) % 1200) for c in cents]
    ear_c = sum(hs) / len(hs)
    # 4. hand the found lines to formulas' ledger
    fmt = lambda d: "%g" % d
    tune = " | ".join(" ".join(f"{p}" if d == 1 else f"{p}:{fmt(d)}" for d, p in ln) + (f" ~{fmt(r)}" if r else "") for ln, r in lines)
    span = max(p for ln, r in lines for d, p in ln) - min(p for ln, r in lines for d, p in ln) + 1
    fetch_formulas()
    fm = subprocess.run(["python3", "read_lines.py", tune, "--range", str(span), "--moves", "--bpm", f"{tempo:g}"], cwd=FM,
                        capture_output=True, text=True, timeout=900).stdout
    print(f"HANDED       to formulas' read_lines.py --moves: {tune}")
    # 5. side by side
    g = lambda pat, txt, n=1: (re.search(pat, txt).group(n) if re.search(pat, txt) else "?")
    my_bits = eval(g(r"bits per line (\[[^\]]*\])", rv)); fm_bits = [float(x) for x in g(r"by line: ([0-9. ]+)\n", fm + "\n").split()] if "by line:" in fm else []
    my_bps = eval(g(r"bits a second per line (\[[^\]]*\])", rv))
    fm_bps = [float(x) for x in g(r"THE BUDGET.*?by line: ([0-9. ]+);", fm).split()] if "THE BUDGET" in fm else []
    fm_paid_line = [float(x) for x in g(r"THE LEDGER.*?\n\s+by line: ([0-9. ]+)", fm).split()] if "THE LEDGER" in fm else []
    my_rest = g(r"rest taught before the last note = (\d+)", rv); my_stop = "on" if "the last note" in rv and re.search(r"rest taught before the last note = \d+ \(kappa [0-9.]+\); the last note \d+: on it", rv) else "off"
    fm_rest = g(r"taught before the last note: (\d+)", fm); fm_stop = "on" if "(on its rest)" in fm else "off"
    my_kinds = len(set(g(r"rules per line (\[[^\]]*\])", rv)))
    rows = [("the rest (taught before the last note)", my_rest, fm_rest),
            ("the tune stops on its rest", my_stop, fm_stop),
            ("bits a second over the tune (own bits)", g(r"whole song ([0-9.]+)", rv), g(r"THE BUDGET\s+([0-9.]+) bits a second", fm)),
            ("account / Paid, in each system's own bits", g(r"account: (\d+) bits", rv), g(r"Paid ([0-9.]+)", fm)),
            ("held / held at the end (own units)", g(r"held ([0-9.]+) slot-s", rv) + " slot-s", g(r"at the end ([0-9.]+) bits", fm) + " bits"),
            ("arrow / nest", "arrow " + g(r"forwards = ([0-9.]+)", rv), "nest " + g(r"THE NEST\s+(\d+) deep", fm) + " deep"),
            ("the ear, bits a note against the rest (from cents)", f"{ear_c:.2f}", "(not in its ledger)")]
    print("\nSIDE BY SIDE                                  research vectors     formulas")
    for name, x, y in rows:
        same = "" if name.startswith(("account", "held", "arrow", "bits a second", "the ear")) else ("   same" if x == y else "   DIFFER")
        print(f"  {name:44s} {x:20s} {y}{same}")
    print("  by line, bits a second, each over its own song's mean (the bits differ in scale; the ratios do not):")
    mx, my_ = (st.mean(my_bps) if my_bps else 1), (st.mean(fm_bps) if fm_bps else 1); nd = 0
    for j in range(len(lines)):
        x = my_bps[j] / mx if j < len(my_bps) else None; y = fm_bps[j] / my_ if j < len(fm_bps) else None
        flag = "" if x is None or y is None else ("   DIFFER (one dearer than the other by half again)" if max(x, y) > 1.5 * min(x, y) else "")
        nd += bool(flag)
        print(f"    line {j + 1:2d}: {x:6.2f}   {y:6.2f}{flag}" if x is not None and y is not None else f"    line {j + 1:2d}: {x}   {y}")
    print(f"  lines where the two differ in how dear they are: {nd} of {len(lines)}")
    print("\nSILENCE OFFERED to formulas' ledger (what research vectors' listener does with each; their ledger is unchanged):")
    for j, (ln, r) in enumerate(lines):
        if r: print(f"  after line {j + 1}: {r:g} beats; ends the line at once (open_load), closes a stanza, and is an end-sign whose weight the song teaches (online_signs)")
    print("\nFULL READINGS: research vectors\n" + "\n".join("  " + l for l in rv.splitlines() if not l.startswith(("  line", "########"))))
    print("FULL READINGS: formulas\n" + "\n".join("  " + l for l in fm.splitlines()))
if __name__ == "__main__":
    main()
