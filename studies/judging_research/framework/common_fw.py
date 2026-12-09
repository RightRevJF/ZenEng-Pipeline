"""The framework's common whole-record reader (judging research, 9 Dec 2026; J1 to J3).

read(path_or_dict) -> Song: the sung lead notes as dicts (on, dur, midi, sec, line) in ticks (12 to a quarter), the sung sections in
order with a kind (verse, chorus, bridge, other), the bar in ticks, the calibration tonic (a minor key read as its relative major,
as song 32's script read D minor as F), the harmony voices and the parts as given. Takes the engine's .song.json, or a production
song_record (a dict or a pickle) from a song's build script. Reads notes only; no outcome."""
import json, pickle, re, collections

LV8 = "/home/claude/lv8"          # a read-only worktree of origin/luthier-v8-stage1
PCS = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)


def _pc(name):
    m = re.match(r"([A-G])([#b]?)", name.strip())
    p = PCS[m.group(1)] + (1 if m.group(2) == "#" else -1 if m.group(2) == "b" else 0)
    return p % 12


def kind_of(name):
    n = name.lower()
    if "chorus" in n or "refrain" in n: return "chorus"
    if "verse" in n: return "verse"
    if "bridge" in n: return "bridge"
    if "pre" in n: return "pre"
    if "tag" in n or "coda" in n or "outro" in n: return "tag"
    return "other"


class Song:
    def __init__(self, name, notes, bar, tonic, parts=None, harmony=None, form=None, chords=None, meta=None):
        self.name, self.bar, self.tonic = name, bar, tonic
        self.notes = sorted([n for n in notes if n["dur"] > 0], key=lambda n: (n["on"], n["midi"]))
        self.parts = parts or {}; self.harmony = harmony or []; self.form = form or []; self.chords = chords or {}; self.meta = meta or {}
        order = []
        for n in self.notes:
            if n["sec"] not in order: order.append(n["sec"])
        self.sections = [(s, kind_of(s)) for s in order]

    def sec_notes(self, sec):
        return [n for n in self.notes if n["sec"] == sec]

    def lines(self):
        """Sung lines in song order: list of ((sec, line), [notes])."""
        d = collections.OrderedDict()
        for n in self.notes: d.setdefault((n["sec"], n["line"]), []).append(n)
        return list(d.items())

    def onp(self, ns):
        return [(n["on"], n["dur"], n["midi"]) for n in ns]


def read(src, name=None, tonic=None):
    r = src
    if isinstance(src, str):
        r = pickle.load(open(src, "rb")) if src.endswith(".pkl") else json.load(open(src))
        name = name or src
    if "lead" in r:                                   # a production song_record
        notes = [dict(on=n["on"], dur=n["dur"], midi=n["midi"], sec=n["sec"], line=n.get("line", 0)) for n in r["lead"]]
        if tonic is None:
            k = r["bars"][0].get("key", "C major"); pc = _pc(k)
            tonic = (pc + 3) % 12 if "minor" in k else pc
        bar = r["bars"][0].get("len", 36) if r.get("bars") else 36
        harm = [dict(on=n["on"], dur=n["dur"], midi=n["midi"], sec=n.get("sec")) for n in r.get("harm_hi", []) + r.get("harm_lo", [])]
        return Song(name or r.get("title"), notes, bar, tonic, parts=r.get("parts"), harmony=harm, form=r.get("plan"), chords=r.get("chords2"),
                    meta=dict(title=r.get("title"), edition=r.get("edition")))
    m = r["melody"]
    notes = [dict(on=n["on"], dur=n["dur"], midi=n["midi"], sec=n["sec"], line=n.get("line", 0)) for n in m["notes"]]
    if tonic is None:
        if "key" in r: tonic = r["key"]["tonic_midi"] % 12
        else: raise ValueError("no key in record; give tonic")
    return Song(name or r.get("title"), notes, r.get("bar", 36), tonic, parts=r.get("parts"), form=r.get("form"), chords=r.get("chords"),
                meta=dict(title=r.get("title"), metre=r.get("metre")))
