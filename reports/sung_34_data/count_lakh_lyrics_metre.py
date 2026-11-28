"""Count Lakh MIDI files (or any folder of MIDI files, e.g. MetaMIDI) that carry the words syllable by syllable, by metre.
sung_34_data research, 28 Nov 2026. Counts only: nothing about any song's notes or words is measured or written to the repo.

For each .mid/.kar file:
- lyric events: MIDI "lyrics" meta-events (FF 05), and separately "text" meta-events (FF 01), which some karaoke files use instead;
- a file is "karaoke-style" when it has 100 or more lyric (or, failing that, text) events whose median length is 6 characters
  or fewer (syllables or short words, not whole lines);
- metre: each time signature's share of the file's length in ticks; the file is "in" a metre when one signature covers 80% or more
  (else "mixed"); a file with no time-signature event is "none (4/4 by default)". 6/8, 12/8, 6/4 and 9/8 are kept apart.

Optional joins (counts only):
  --yu PATH     a clone of github.com/yy1lab/Lyrics-Conditioned-Neural-Melody-Generation: its lmd-full_MIDI_dataset/Syllable_Parsing
                file names are Lakh MD5s (7,597 in that folder, counted 28 Nov 2026), so the Yu et al. songs can be counted by metre;
  --matched F   Lakh's match_scores.json, to count files matched to the Million Song Dataset (LMD-matched).
  --list DIR    also writes, outside the repo, the MD5s of karaoke-style files in 3/4, 6/8, 12/8 and 6/4 (one text file per metre).

Get Lakh: lmd_full.tar.gz from colinraffel.com/projects/lmd (CC BY 4.0), or the mirror huggingface.co/datasets/AghaTizi/lakh_lmd_full
(1,768,163,879 bytes; Lakh names each file by its MD5, so --check-md5 confirms a mirror file by file).
Usage:  pip install mido
        python3 -I count_lakh_lyrics_metre.py /path/to/lmd_full [--yu PATH] [--matched FILE] [--list DIR] [--check-md5]
Writes lakh_lyrics_metre_counts.json next to this script."""
import os, sys, json, glob, hashlib, statistics, collections
from multiprocessing import Pool

KEEP = ["4/4", "2/4", "2/2", "3/4", "6/8", "12/8", "6/4", "9/8", "3/8", "3/2"]


def one(path, check_md5=False):
    import mido
    r = {"md5": os.path.splitext(os.path.basename(path))[0]}
    if check_md5:
        r["md5_ok"] = hashlib.md5(open(path, "rb").read()).hexdigest() == r["md5"]
    try:
        mf = mido.MidiFile(path, clip=True)
    except Exception:
        r["error"] = True
        return r
    lyr, txt, ts = [], [], []
    end = 0
    for tr in mf.tracks:
        t = 0
        for m in tr:
            t += m.time
            if m.type == "lyrics":
                lyr.append(m.text)
            elif m.type == "text":
                txt.append(m.text)
            elif m.type == "time_signature":
                ts.append((t, f"{m.numerator}/{m.denominator}"))
        end = max(end, t)
    r["n_lyrics"], r["n_text"] = len(lyr), len(txt)
    ev = lyr if len(lyr) >= 100 else (txt if len(txt) >= 100 else [])
    short = [len(x.strip(" \r\n/\\")) for x in ev if x.strip(" \r\n/\\")]
    r["karaoke"] = bool(short) and len(short) >= 100 and statistics.median(short) <= 6
    r["karaoke_source"] = "lyrics" if ev is lyr and ev else ("text" if ev else None)
    if not ts:
        r["metre"] = "none (4/4 by default)"; r["first_ts"] = None
    else:
        ts.sort()
        r["first_ts"] = ts[0][1]
        span = collections.Counter()
        for (t0, s), nxt in zip(ts, ts[1:] + [(max(end, ts[-1][0]), None)]):
            span[s] += max(0, nxt[0] - t0)
        tot = sum(span.values())
        top, k = span.most_common(1)[0] if tot else (ts[0][1], 1)
        r["metre"] = top if (tot == 0 or k / tot >= 0.8) else "mixed"
    return r


def table(rows):
    c = collections.Counter(r.get("metre") for r in rows)
    return {m: c.get(m, 0) for m in KEEP} | {k: v for k, v in c.items() if k not in KEEP}


if __name__ == "__main__":
    a = sys.argv[1:]
    root = a[0]
    opt = lambda k: a[a.index(k) + 1] if k in a else None
    check = "--check-md5" in a
    files = [p for p in glob.glob(os.path.join(root, "**", "*"), recursive=True) if p.lower().endswith((".mid", ".midi", ".kar"))]
    print(len(files), "MIDI files")
    with Pool() as pool:
        rows = pool.starmap(one, [(p, check) for p in files], chunksize=200)
    ok = [r for r in rows if not r.get("error")]
    with_lyr = [r for r in ok if r["n_lyrics"] > 0]
    kar = [r for r in ok if r["karaoke"]]
    out = {
        "what": "Counts of MIDI files with words attached by metre (COUNTED by this script). Metre = time signature covering 80%+ "
                "of the file's ticks; karaoke-style = 100+ lyric (or text) events with median length 6 characters or fewer.",
        "root": os.path.abspath(root), "files": len(files), "parse_errors": len(rows) - len(ok),
        "files_with_any_lyrics_event": len(with_lyr),
        "karaoke_style_files": len(kar),
        "karaoke_style_from_text_events": sum(1 for r in kar if r["karaoke_source"] == "text"),
        "all_files_by_metre": table(ok),
        "with_any_lyrics_by_metre": table(with_lyr),
        "karaoke_style_by_metre": table(kar),
        "karaoke_style_by_first_time_signature": dict(collections.Counter(r["first_ts"] or "none" for r in kar).most_common(15)),
    }
    if check:
        out["md5_mismatches"] = sum(1 for r in rows if r.get("md5_ok") is False)
    if opt("--yu"):
        yu = {os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(opt("--yu"), "lmd-full_MIDI_dataset", "Syllable_Parsing", "*"))}
        found = [r for r in ok if r["md5"] in yu]
        out["yu_syllable_parsing_files"] = len(yu); out["yu_found_in_root"] = len(found)
        out["yu_by_metre"] = table(found)
    if opt("--matched"):
        ms = json.load(open(opt("--matched")))
        md = {m for v in ms.values() for m in v}
        out["karaoke_style_in_lmd_matched_by_metre"] = table([r for r in kar if r["md5"] in md])
    if opt("--list"):
        os.makedirs(opt("--list"), exist_ok=True)
        for m in ["3/4", "6/8", "12/8", "6/4"]:
            with open(os.path.join(opt("--list"), f"karaoke_{m.replace('/', '-')}.txt"), "w") as f:
                f.write("\n".join(sorted(r["md5"] for r in kar if r["metre"] == m)) + "\n")
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lakh_lyrics_metre_counts.json"), "w"), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "what"}, indent=1))
