"""Research vectors, 25 Dec: what the cents return changes downstream on song 4. The same notes cut three ways
(written: 6 lines; return by steps: 12; return by intervals in cents: 8); every quantity read on each, and the rest."""
import io, contextlib, re
with contextlib.redirect_stdout(io.StringIO()):
    from one_page_check import song4, check
    from the_return import cut_with_return
    from the_return_cents import cut_with_return_cents
    from the_frame_check import in_cents, MAJOR
    from found_lines import flatten
    from the_ear_check import ear
def cut_at(song, ends):
    notes = [(d, p) for ln, r in song for d, p in ln]; rests = {}
    i = 0
    for ln, r in song: i += len(ln); rests[i - 1] = r
    out, a = [], 0
    for e in ends: out.append((notes[a:e + 1], rests.get(e, 0.0))); a = e + 1
    return out
sc = in_cents(song4, MAJOR); cents = [(d, c, r if j == len(ln) - 1 else 0.0) for ln, r in sc for j, (d, c) in enumerate(ln)]
e_cents, _ = cut_with_return_cents(cents)
steps_lines, _ = cut_with_return(flatten(song4))
for name, L in (("written, 6 lines", song4), ("return by steps, 12 lines", steps_lines), ("return by cents, 8 lines", cut_at(song4, e_cents))):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf): check(L, name); ear(L, name)
    t = buf.getvalue()
    def g(p):
        m = re.search(p, t); return m.group(1) if m else "?"
    pats = [("H", r"held ([0-9.]+) slot-s"), ("peak", r"peak (\d+)"), ("U", r"uncertain-end time ([0-9.]+) s"),
            ("rules", r"total (\d+) \(literal"), ("account", r"account: (\d+) bits"), ("arrow", r"forwards = ([0-9.]+)"),
            ("rest", r"rest taught before the last note = (\d+)"), ("ear bits", r"ear-priced account: ([0-9.]+) bits")]
    print(f"{name:28s} " + "; ".join(f"{k} {g(v)}" for k, v in pats))
