"""Research vectors' listener as one command: my side of SUMMARY_for_the_27th step 1 (one instrument).
A tune is written as formulas' read_lines.py writes it, so the same string goes to both:
    python3 listen.py "6 7 5:2 | 5 6 4:2 | 4 5 3:2 | 4 3 ~2 | 7 8 6:2 | 5 6 4:2 | 4 5 3:2 | 3 2 ~2"
Each note is pitch[:length in beats] (length 1 if left off); "~r" is a silence of r beats after the note before it.
By default the "|" line ends are IGNORED: the listener finds its own ends (long note, silence, return). With --told it
takes them as given. --bpm sets the tempo (default 120). Made-up tunes only; not to be pointed at a song until the
order of the 27th says so. Every reading printed is one of ONE_PAGE's quantities."""
import argparse, io, contextlib, re
from one_page_check import check
from the_return import cut_with_return
from the_ear_check import ear
def parse(s):
    lines, cur, stream = [], [], []
    for tok in s.replace("|", " | ").split():
        if tok == "|":
            if cur: lines.append([cur, 0.0]); cur = []
        elif tok.startswith("~"):
            r = float(tok[1:])
            if cur: lines.append([cur, r]); cur = []
            elif lines: lines[-1][1] += r
            if stream: stream[-1] = (stream[-1][0], stream[-1][1], stream[-1][2] + r)
        else:
            p, _, d = tok.partition(":"); n = (float(d) if d else 1.0, int(p)); cur.append(n); stream.append((n[0], n[1], 0.0))
    if cur: lines.append([cur, 0.0])
    return [(l, r) for l, r in lines], stream
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("tune"); ap.add_argument("--told", action="store_true"); ap.add_argument("--bpm", type=float, default=120.0)
    a = ap.parse_args(); told, stream = parse(a.tune)
    lines, why = (told, ["told"]) if a.told else cut_with_return(stream)
    print(f"LINES        {len(lines)} ({'told' if a.told else 'found: ' + ', '.join(sorted(set(why)))}): " + " | ".join(" ".join(str(p) for d, p in l) for l, r in lines))
    check(lines, "the tune", a.bpm); ear(lines, "the tune")
