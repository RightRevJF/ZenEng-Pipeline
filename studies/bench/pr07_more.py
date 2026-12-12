"""pr07_more.py: PR07's reported readings (pr07/PREDICTION.md, "Reported by pr07_more.py"; decides nothing).

    python3 pr07_more.py [--dry]

The synco control on the songs it was made for; DRIFT; SLIPS a minute of sung time; TACTUS; the B2 pairs at alpha 0.3;
songwriting's warned case, song 60's verses. Same guard as bench2.py; --dry prints coverage only (no copy is scored against its song)."""
import os, sys, json, gzip, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); JR = os.path.join(os.path.dirname(HERE), "judging_research")
sys.path[:0] = [HERE, os.path.join(JR, "run12", "experiments")]
import common12 as C12
import pr07 as P
from pr01 import bpm_of
REF = os.environ.get("ZENENG_REF", "/home/claude/lv8"); PIN = "803a4bb6"
DRY = "--dry" in sys.argv
head = subprocess.run(["git", "-C", REF, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
if not head.startswith(PIN): raise SystemExit(f"REFUSED: {REF} is at {head[:8]}, not {PIN}")
if not DRY:
    for p in ("BENCH.md", "bench2.py", "pr07.py", "pr07_more.py", "pr07/PREDICTION.md"):
        if not C12._pushed_clean(os.path.join(HERE, p)): raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed")
sys.path.insert(0, os.path.join(REF, "studies", "framework", "order_harmony")); import oh_measures as O
SONG60 = os.path.join(REF, "songs/p70/lyric60.song.json")


def load(path):
    return json.load(gzip.open(path)) if path.endswith(".gz") else json.load(open(path))


def rec_of(path):
    rec = load(path); key = turns = None
    if "lead" not in rec and "key" not in rec:
        key, turns = ("Dm", {55: "D"}) if ("gardener" in path or "fourteenth" in path) else ("C", None)
    return rec, O.Rec(rec, key, turns)


def secs(rec, ticks):
    return ticks / 12.0 * 60.0 / bpm_of(rec)


def summary(path, alpha=P.ALPHA):
    rec, R = rec_of(path); A = P.analyse(rec, R, alpha=alpha)
    sung = sum(b - a for a, b in A["spans"]); mins = secs(rec, sung) / 60.0
    out = dict(sung_minutes=round(mins, 3), tactus_s=round(secs(rec, R.beat(R.bars[0][0])), 3))
    for ch in P.CHANNELS:
        S = A["streams"][ch]; c = P.song_cost(A, ch)
        out[ch] = dict(slips=c, per_minute=round(c / mins, 3) if mins else None,
                       drift=None if S["drift"] is None else round(S["drift"], 3), onsets=S["n_onsets"])
    return out, rec, R, A


def main():
    pr = json.load(open(os.path.join(REF, "studies/framework/probes/MANIFEST.json")))
    t1 = json.load(open(os.path.join(REF, "studies/framework/degraded/MANIFEST.json")))
    ours = {}
    for e in t1:
        if not e["song"].startswith("real"): ours.setdefault(e["song"], e["source"].replace("luthier-v8-stage1:", ""))
    def f(song, probe):
        e = next((e for e in pr if e["song"] == song and e["probe"] == probe and e["strength"] == 1 and e["made"] and e["file"]), None)
        return None if e is None else os.path.join(REF, e["file"])
    res = dict(dry=DRY, pin=PIN, songs={})
    for s, src in ours.items():
        row = {}
        for nm, path in (("original", os.path.join(REF, src)), ("P07_line_late", f(s, "P07_line_late")),
                         ("P05_tempo_ctrl", f(s, "P05_tempo_ctrl")), ("P07_synco_ctrl", f(s, "P07_synco_ctrl"))):
            if path is None: row[nm] = None; continue
            row[nm] = summary(path)[0] if not DRY else "made"
            if nm in ("original", "P07_line_late") and not DRY:
                row[nm + " alpha 0.3"] = {ch: summary(path, 0.3)[0][ch]["slips"] for ch in P.CHANNELS}
        res["songs"][s] = row
    if not DRY:
        cmp = {}
        for ch in P.CHANNELS:
            sy = {s: (r["original"][ch]["slips"], r["P07_synco_ctrl"][ch]["slips"]) for s, r in res["songs"].items() if r.get("P07_synco_ctrl")}
            a3 = {s: (r["original alpha 0.3"][ch], r["P07_line_late alpha 0.3"][ch]) for s, r in res["songs"].items()}
            cmp[ch] = dict(synco_ctrl=dict(pairs=sy, moved=sum(1 for a, b in sy.values() if a != b), n=len(sy)),
                           alpha03_line_late=dict(pairs=a3, right=sum(1 for a, b in a3.values() if b > a), ties=sum(1 for a, b in a3.values() if b == a)),
                           rate_per_minute={s: r["original"][ch]["per_minute"] for s, r in res["songs"].items()})
        res["compare"] = cmp
    # songwriting's warned case: song 60's verses
    out, rec, R, A = summary(SONG60) if not DRY else (None, *rec_of(SONG60), None)
    if DRY:
        res["song60"] = dict(sections=[s for s, _ in R.sections()])
    else:
        verses = [(sec, ns) for sec, ns in R.sections() if R.kind(sec) == "verse"]
        vsp = [(min(n["on"] for n in ns), max(n["on"] + n["dur"] for n in ns)) for sec, ns in verses]
        vt = sum(b - a for a, b in vsp); allt = sum(b - a for a, b in A["spans"])
        s60 = dict(whole=out, verses=[v for v, _ in verses])
        for ch in P.CHANNELS:
            first = A["streams"][ch]["sung_slips"]; inv = sum(1 for x in first if P.in_spans(x["t"], vsp))
            vm = secs(rec, vt) / 60.0; rm = secs(rec, allt - vt) / 60.0
            s60[ch] = dict(verse_slips=inv, verse_minutes=round(vm, 3), verse_per_minute=round(inv / vm, 3) if vm else None,
                           rest_slips=len(first) - inv, rest_per_minute=round((len(first) - inv) / rm, 3) if rm else None)
        res["song60"] = s60
    json.dump(res, open(os.path.join(HERE, "pr07", "more_dry.json" if DRY else "more.json"), "w"), indent=1, default=float)
    print(json.dumps({k: res[k] for k in ("compare", "song60") if k in res}, default=float)[:5000])


if __name__ == "__main__":
    main()
