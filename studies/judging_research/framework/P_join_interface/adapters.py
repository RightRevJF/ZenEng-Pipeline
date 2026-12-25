"""The one door into the proof instruments for every listener (judging research, 25 Dec 2026).
WRITTEN 25 DEC. RUNS ON NO WINDOW'S SYSTEM. Its self-test prints only what it hands over, for one instrument song.

Every system read on the instruments is handed the same sound, through this file and nothing else:
    sound(song)       -> [([(length_s, cents), ...], rest_after_s), ...]   one entry per told line (research vectors'
                         pipeline.py shape). Cents are absolute (MIDI x 100). Nothing else in the record is passed.
    stream(song)      -> [(onset_s, length_s, cents), ...]                  the same notes with no line ends at all
    lines_told(song)  -> [n_notes_in_line, ...]                             only for readings that tell line ends
    semitone_string(song, told) -> "p:len ..."  formulas' read_lines / research vectors' listen.py string, pitch as
                         MIDI - 54 (so 1 = G3, the lowest note on any instrument, the same for every song: no note of the
                         song itself is made the anchor), length in beats
Never passed: key, chords, section kinds, beats-per-bar, meta, the song's id. Tempo reaches a system only as seconds.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
INSTR = os.path.join(HERE, "..", "P_proof_instruments", "instruments.json")

def _lines(song): return [ln for sec in song["sections"] for ln in sec["lines"]]

def sound(song):
    q = 60.0 / song["tempo_bpm"]; out = []
    for ln in _lines(song):
        notes, rest = [], 0.0
        for i, (d, p) in enumerate(ln):
            if p is None:
                # a silence may stand only at the end of a line (no instrument builds any other); refused elsewhere
                assert all(x is None for _, x in ln[i:]), "a silence inside or at the head of a line: refused"
                rest += d * q
            else: notes.append((d * q, 100 * p))
        out.append((notes, rest))
    return out

def stream(song):
    t, out = 0.0, []
    for notes, rest in sound(song):
        for d, c in notes: out.append((round(t, 6), d, c)); t += d
        t += rest
    return out

def lines_told(song): return [len(n) for n, _ in sound(song)]

def semitone_string(song, told=True):
    q = 60.0 / song["tempo_bpm"]; lo = 5500
    tok = lambda d, c: f"{int(round((c - lo) / 100)) + 1}" + ("" if abs(d / q - 1) < 1e-9 else f":{d / q:g}")
    parts = [" ".join(tok(d, c) for d, c in n) + (f" ~{r / q:g}" if r else "") for n, r in sound(song)]
    return (" | " if told else " ").join(parts)

if __name__ == "__main__":
    I = json.load(open(INSTR)); s = I["P2_crossed"][0]
    print("song handed over (its id is not passed):", s["id"])
    print("sound, line 1:", sound(s)[0]); print("stream, first 3 notes:", stream(s)[:3])
    print("lines told:", lines_told(s)); print("string, told:", semitone_string(s, True))
    print("string, not told:", semitone_string(s, False))
    n = sum(len(v) for k, v in I.items() if k.startswith(("P1_m", "P2", "P3_c", "P6")))
    print("songs on the instruments to hand over:", n)
