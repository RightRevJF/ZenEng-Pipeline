"""record_tools.py: shared helpers for the printing tools (engrave_song.py, write_songbook.py, nashville_chart.py).

transpose_record(R, n): a copy of a song record moved by n semitones (the tune, every pitched part, the key, the marks'
key changes and the chord names; drums untouched), so a voice edition's score, songbook and chart all read one record.
"""
import json, re
_SH = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
def _pc(r): return (_SH[r[0]] + {"b": -1, "#": 1, "": 0}[r[1:]]) % 12
_KEYS_MAJ = ["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"]
_KEYS_MIN = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "G#", "A", "Bb", "B"]
def transpose_record(R, n, extra_parts=None):
    """Move a whole record by n semitones in memory: the tune, every pitched part, the key and the chord names."""
    if not n: return R
    R = json.loads(json.dumps(R))
    kn = R["key"]["key"]; mi = kn.endswith("m") and len(kn) > 1; kr = kn[:-1] if mi else kn
    nk = (_KEYS_MIN if mi else _KEYS_MAJ)[(_pc(kr) + n) % 12]
    R["key"]["key"] = nk + ("m" if mi else "")
    flats = nk in {"F", "Bb", "Eb", "Ab", "Db", "Gb"} or (mi and nk in {"D", "G", "C", "F", "Bb", "Eb"})
    names = ["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"] if flats else \
            ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "G#", "A", "Bb", "B"]
    def mv(tok):
        if tok.upper().replace(".", "") in ("NC", "N/C"): return tok
        def root(r): return names[(_pc(r) + n) % 12]
        m = re.match(r"^([A-G][b#]?)(.*?)(?:/([A-G][b#]?))?$", tok)
        return root(m.group(1)) + m.group(2) + ("/" + root(m.group(3)) if m.group(3) else "")
    R["chords"] = {k: [" ".join(mv(t) for t in c.split()) for c in v] for k, v in R["chords"].items()}
    for nt in R["melody"]["notes"]: nt["midi"] += n
    for km in R.get("marks", {}).get("key", []):
        mi2 = km["key"].endswith("m") and len(km["key"]) > 1; r2 = km["key"][:-1] if mi2 else km["key"]
        km["key"] = (_KEYS_MIN if mi2 else _KEYS_MAJ)[(_pc(r2) + n) % 12] + ("m" if mi2 else "")
    for k, evs in list(R["parts"].items()) + list((extra_parts or {}).items()):
        if k == "drums": continue
        for e in evs: e["p"] = [p + n for p in e["p"]]
    return R
