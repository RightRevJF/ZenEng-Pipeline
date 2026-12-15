"""I4 on B3 (CoCoPops arousal): the adapter, built by test songs at the maintainer's 07:05 ask, for judging research's
bench to run. Draft rule: PREDICTION_draft.md beside this file (judging research commits the rule of record on its
branch before any rating is read).

    python3 i4_b3.py <path to J6's run.py> --dry     coverage and power from notes only; no rating is read

What it does, per CoCoPops song (J6's parse, words_and_stress and features, unchanged):
  notes    every sung note: midi, dur, onset (`on`, in quarter notes), line (J6's: a new line after a rest of a beat or
           more), section (J6's `inst`, the labelled section), word (J6's joined word) and start (the word's first
           syllable)
  title    the song's title words (J6's `title`, the !!!OTL line), punctuation and case ignored
  I4       i4_lead.song_lead on those notes: the arrivals (the first title onset of each section), and for each arrival
           after the first, lead in beats (I4's law, as mended 22:31 and held by judging research's 02:29 reading)
  bar value  at the bar of each arrival after the first: its lead in beats. Bars without such an arrival are not read.
"""
import os, sys, glob, json, math, random, collections, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import i4_lead as I4                                                             # noqa: E402

DATA = "/home/claude/corp/CoCoPops/Billboard/Data"


def load_j6(path):
    jr = os.path.dirname(os.path.dirname(os.path.dirname(path)))                 # studies/judging_research
    sys.path.insert(0, os.path.join(jr, "run12", "experiments"))
    spec = importlib.util.spec_from_file_location("j6run", path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def i4_notes(S):
    out = []
    for n in S["notes"]:
        w = n.get("word") or ""
        out.append({"midi": n["midi"], "dur": n["dur"], "onset": n["on"], "line": n["line"],
                    "section": n["inst"], "word": w if w else None, "start": bool(w) and n.get("wpos", 1) == 0,
                    "bar": n["bar"]})
    return out


def bar_values(S):
    notes = i4_notes(S)
    title = [t for t in S["title"].replace("-", " ").split() if t]
    r = I4.song_lead(notes, title)
    vals = {}
    for x in r["per"]:
        vals[notes[x["onset"]]["bar"]] = x["lead_beats"]
    return vals, r


def main():
    if "--dry" not in sys.argv:
        raise SystemExit("this adapter runs --dry only; the rated run is judging research's, under its guard")
    J6 = load_j6(sys.argv[1])
    rng = random.Random(20261215)
    rows = songs_read = songs = arrivals = 0
    zero = pos = 0
    listing = []
    for f in sorted(glob.glob(os.path.join(DATA, "*.varms.hum"))):
        S = J6.parse(f, rng)
        if len(S["notes"]) < 2:
            continue
        J6.words_and_stress(S); J6.features(S)
        songs += 1
        vals, r = bar_values(S)
        okv = {b: v for b, v in vals.items() if S["bars"][b]["ok"]}
        arrivals += len(r["arrivals"])
        if len(okv) >= 2:
            songs_read += 1; rows += len(okv)
            zero += sum(v == 0 for v in okv.values()); pos += sum(v > 0 for v in okv.values())
        listing.append(dict(song=S["name"], title=S["title"], onsets=len(r["onsets"]), arrivals=len(r["arrivals"]), read_bars=len(okv)))
    se = math.sqrt(3 / rows) if rows else float("inf")
    from scipy import stats
    power = float(stats.norm.cdf(0.05 / se - stats.norm.ppf(1 - 0.05))) if rows else 0.0
    res = dict(songs=songs, songs_with_2_or_more_read_bars=songs_read, rows=rows, arrivals=arrivals,
               lead_zero=zero, lead_positive=pos, se_approx=round(se, 3), power_at_0_05_alpha_05=round(power, 3),
               rows_needed_for_power_0_2=math.ceil(3 / (0.05 / (stats.norm.ppf(0.95) + stats.norm.ppf(0.2))) ** 2))
    json.dump(res, open(os.path.join(HERE, "dry.json"), "w"), indent=1)
    print(json.dumps(res))


if __name__ == "__main__":
    main()
