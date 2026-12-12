"""T2 (the small fixed core): readers that hand over the versions of one tune, grouped.

Order: coord/ORDER_theory_track.md (maintainer, 12 Dec 2026). Test songs builds what T2
needs; research vectors derives the principle and writes the kill rule BEFORE any reading.
So this file only reads and groups. It computes no conservation, no alignment and no
statistic of pitch or rhythm. `check()` tests structure only (lengths, order, counts).

Sources (named in DATA.md; nothing here is committed to the repository):
  mtc(path)        Meertens Tune Collections feature sequences (Zenodo 3551003,
                   CC BY-NC-SA 3.0), MTC-FS-INST-2.0 or MTC-ANN-2.0.1. Held outside the
                   repository at /home/claude/corp/mtc.
  bach_chorales()  The Riemenschneider chorales in music21's corpus (public domain): the
                   soprano of every setting, grouped by the chorale's title.

A version is a dict: id, family, type, year, meter, notes. A note is a dict:
  midi, onset (quarters from the first note), dur (quarters), beat_strength,
  phrase (index), degree (scale degree, MTC only), syllable, stressed (MTC only).

Use:
  python3 -I studies/t2_core/versions.py check /home/claude/corp/mtc
"""
import gzip
import json
import os
import re
import sys
from fractions import Fraction

MTC_FILES = {
    "fs": "MTC-FS-INST-2.0_sequences-1.1.jsonl.gz",
    "ann": "MTC-ANN-2.0.1_sequences-1.1.jsonl.gz",
}
MTC_MD5 = {
    "fs": "2c5ef01870e9e202df392fed5b34b061",
    "ann": "1a15615a4f7222702276565a0253e329",
}


def _frac(s):
    if s is None:
        return None
    if isinstance(s, (int, float)):
        return float(s)
    return float(Fraction(str(s)))


def _get(f, key, i):
    """A feature that an instrumental tune (no words) or a free-metre tune may lack."""
    v = f.get(key)
    return v[i] if v is not None and i < len(v) else None


def _mtc_version(d):
    f = d["features"]
    n = len(f["midipitch"])
    if f["beatinsong"][0] is not None:
        b0 = _frac(f["beatinsong"][0])
        onsets = [_frac(x) - b0 for x in f["beatinsong"]]
    else:
        # free metre: beatinsong is empty, so onsets come from ticks, scaled to quarters
        # by the first pair of notes with no rest between them
        on = f["onsettick"]
        tpq = None
        for i in range(n - 1):
            if f["restduration_frac"][i] is None and f["duration"][i] > 0 and on[i + 1] > on[i]:
                tpq = (on[i + 1] - on[i]) / f["duration"][i]
                break
        tpq = tpq or 1.0
        onsets = [(t - on[0]) / tpq for t in on]
    notes = []
    for i in range(n):
        notes.append({
            "midi": f["midipitch"][i],
            "onset": onsets[i],
            "dur": f["duration"][i],
            "beat_strength": _get(f, "beatstrength", i),
            "phrase": _get(f, "phrase_ix", i),
            "degree": _get(f, "scaledegree", i),
            "syllable": _get(f, "lyrics", i),
            "stressed": _get(f, "wordstress", i),
        })
    return {
        "id": d["id"], "family": d.get("tunefamily") or None, "type": d.get("type"),
        "year": d.get("year"), "meter": _get(f, "timesignature", 0), "free_meter": d.get("freemeter"),
        "notes": notes,
    }


def mtc(path, which="fs", min_versions=2, kind=None):
    """{family: [version, ...]} for labelled families with at least min_versions members.
    kind: None (all), 'vocal' or 'instrumental' (a family keeps only members of that kind)."""
    fams = {}
    with gzip.open(os.path.join(path, MTC_FILES[which]), "rt") as fh:
        for line in fh:
            d = json.loads(line)
            fam = d.get("tunefamily")
            if not fam:
                continue
            if kind and d.get("type") != kind:
                continue
            fams.setdefault(fam, []).append(d)
    return {k: [_mtc_version(d) for d in v] for k, v in fams.items() if len(v) >= min_versions}


def _title_key(t):
    return re.sub(r"[^a-zäöüß ]", "", t.lower()).strip()


def bach_chorales(min_settings=2):
    """{title: [version, ...]}: the soprano of each Riemenschneider setting whose title
    recurs at least min_settings times. A title can name a text set to more than one
    melody; research vectors decides whether to split those (DATA.md)."""
    from music21 import corpus
    from music21.corpus import chorales
    cl = chorales.ChoraleListRKBWV()
    groups = {}
    for rk, v in cl.byRiemenschneider.items():
        groups.setdefault(_title_key(v["title"]), []).append((rk, v))
    out = {}
    for title, members in groups.items():
        if len(members) < min_settings:
            continue
        vs = []
        for rk, v in members:
            try:
                s = corpus.parse("bach/bwv" + str(v["bwv"]))
            except Exception:
                continue
            sop = s.parts[0].flatten().notes
            t0 = float(sop[0].offset) if len(sop) else 0.0
            notes = []
            for nt in sop:
                p = nt.pitches[-1]
                notes.append({
                    "midi": p.midi, "onset": float(nt.offset) - t0, "dur": float(nt.quarterLength),
                    "beat_strength": nt.beatStrength, "phrase": None, "degree": None,
                    "syllable": (nt.lyric or ""), "stressed": None,
                })
            ts = s.recurse().getElementsByClass("TimeSignature")
            vs.append({"id": "rk%03d_bwv%s" % (rk, v["bwv"]), "family": title, "type": "chorale",
                       "year": None, "meter": ts[0].ratioString if len(ts) else None,
                       "free_meter": False, "notes": notes})
        if len(vs) >= min_settings:
            out[title] = vs
    return out


def check(path):
    """Structure only: every version has notes; onsets never go back; durations are positive;
    counts of families and versions. Prints no figure of pitch or rhythm."""
    import hashlib
    for which in ("ann", "fs"):
        fp = os.path.join(path, MTC_FILES[which])
        md5 = hashlib.md5(open(fp, "rb").read()).hexdigest()
        print(which, "md5", md5, "OK" if md5 == MTC_MD5[which] else "MISMATCH")
        fams = mtc(path, which)
        nv = sum(len(v) for v in fams.values())
        bad = 0
        for vs in fams.values():
            for v in vs:
                on = [n["onset"] for n in v["notes"]]
                if not on or any(b < a for a, b in zip(on, on[1:])) or any(n["dur"] <= 0 for n in v["notes"]):
                    bad += 1
        sizes = [len(v) for v in fams.values()]
        print(which, "families of 2+", len(fams), "versions", nv, "of 5+", sum(s >= 5 for s in sizes),
              "of 10+", sum(s >= 10 for s in sizes), "structure faults", bad)
        for kind in ("vocal", "instrumental"):
            k = mtc(path, which, kind=kind)
            print("   ", kind, "families of 2+", len(k), "versions", sum(len(v) for v in k.values()))
    ch = bach_chorales()
    nv = sum(len(v) for v in ch.values())
    bad = sum(1 for vs in ch.values() for v in vs if not v["notes"])
    print("bach titles of 2+", len(ch), "settings", nv, "of 5+", sum(len(v) >= 5 for v in ch.values()),
          "empty sopranos", bad)


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "check":
        check(sys.argv[2])
    else:
        print(__doc__)
