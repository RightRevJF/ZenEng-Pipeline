"""Judging research, 27 Dec 18:17 pass: the pattern records of the second reading, part A (RULES.md). Each letter is a
4-note made-up line from research vectors' closure_from_sound.LINES (the lines of the certified closure count), sung by
the_return_cents_noise.sing(render(pat, marked), 0, 1) and flat(), exactly as that count sang them. 'm' = each line ends
on a two-beat note; 'u' = every note one beat. No rest after the last note. Writes records.json (notes as (beats, cents,
rest)) with a sha256 per record. Building reads no measure."""
import io, contextlib, sys, json, hashlib
RV = "/home/claude/rv/ideas"; sys.path.insert(0, "/tmp/fref"); sys.path.insert(0, RV)
with contextlib.redirect_stdout(io.StringIO()):
    from the_return_cents_noise import sing, flat
    from closure_from_sound import render
RECS = [("ABCA", "m"), ("ABCB", "m"), ("ABCC", "m"), ("ABCD", "m"), ("AAAA", "m"), ("ABCDA", "m"), ("ABCDEA", "m"),
        ("ABCDEFA", "m"), ("ABCABCA", "m"), ("ABCAD", "m"), ("ABCA", "u")]
def build():
    out = {}
    for pat, mk in RECS:
        nts = [list(map(float, x)) for x in flat(sing(render(pat, mk == "m"), 0, 1))]
        assert len(nts) == 4 * len(pat)
        s = json.dumps(nts); out[f"{pat}_{mk}"] = dict(pattern=pat, marked=mk == "m", notes=nts, sha256=hashlib.sha256(s.encode()).hexdigest())
    return out
if __name__ == "__main__":
    r = build(); json.dump(r, open("records.json", "w"), indent=0)
    for k, v in r.items(): print(k, len(v["notes"]), "notes", v["sha256"][:16])
