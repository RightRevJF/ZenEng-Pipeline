"""Count PDMX songs with words attached to notes, by metre (sung_34_data research, 28 Nov 2026).

Reads only. Uses the repo's own PDMX selection (studies/words/pdmx_words.py: has_lyrics, deduplicated, no licence conflict,
n_lyrics >= 30, categories popular / folk / hymns and sacred / other classical, with untagged scores split out of "other classical") and parser (studies/words/mxl_words.py: the
first part with 20 or more sung syllables, voice 1). For each score it records the time signature under each sung syllable
and calls a song "in" a metre when 80% or more of its syllables sit in that metre. English is score_words.english (85% of
words found in the CMU dictionary). Nothing about the songs' melodies or words is measured or written.

Data: PDMX.csv and mxl.tar.gz from zenodo.org/records/15571083 into /home/claude/data/pdmx (the docstring of pdmx_words.py).
Extract the selected files once with:  python3 studies/words/pdmx_words.py --extract
Run from the repo root:                python3 reports/sung_34_data/count_pdmx_metre.py
Writes reports/sung_34_data/pdmx_metre_counts.json (counts only)."""
import os, sys, json, collections
from multiprocessing import Pool
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "studies", "words"))
from pdmx_words import selection, D  # noqa: E402
WANT = ["4/4", "2/4", "2/2", "3/4", "6/8", "12/8", "6/4", "9/8", "3/8", "3/2"]


def words_of(notes):
    """Copied from studies/words/words_test.py (importing it needs the CoCoPops files)."""
    ws = []; cur = []
    for i, n in enumerate(notes):
        cur.append(i)
        if not n["syl"].endswith("-"):
            ws.append(cur); cur = []
    if cur: ws.append(cur)
    return ws


def english(notes):
    """Copied from studies/words/score_words.py: 20+ words, 85% of them in the CMU dictionary."""
    import re, pronouncing
    words = [w for w in ("".join(n["syl"].strip("-") for n in [notes[i] for i in w]) for w in words_of(notes))]
    words = [re.sub(r"[^a-z']", "", w.lower()) for w in words if re.search(r"[A-Za-z]", w)]
    if len(words) < 20: return False
    hit = sum(1 for w in words if pronouncing.phones_for_word(w.replace("'", "")) or pronouncing.phones_for_word(w))
    return hit / len(words) >= 0.85


def one(args):
    cat, path, lic = args
    from mxl_words import song_notes
    try:
        ns = song_notes(path)
    except Exception:
        return None
    if len(ns) < 20:
        return ("too_few_syllables", cat, None, None, lic, 0)
    m = collections.Counter(f"{n['meter'][0]}/{n['meter'][1]}" for n in ns)
    top, k = m.most_common(1)[0]
    metre = top if k / len(ns) >= 0.8 else "mixed"
    try:
        en = english(ns)
    except Exception:
        en = False
    return ("ok", cat, metre, en, lic, len(ns))


if __name__ == "__main__":
    d = selection()
    # "other classical" in pdmx_words.py also takes scores with no genre tag at all; those are split out here as "untagged".
    cats = [("untagged" if c == "other classical" and str(g) == "nan" else c) for c, g in zip(d.cat, d.genres)]
    jobs = [(c, os.path.join(D, "x", p.lstrip("./")), str(l)) for c, p, l in zip(cats, d.mxl, d.license)]
    have = [j for j in jobs if os.path.exists(j[1])]
    print(len(d), "selected;", len(have), "extracted")
    tab = collections.defaultdict(collections.Counter)      # (category, english) -> metre -> songs
    lic = collections.defaultdict(collections.Counter)      # metre (popular, English) -> licence -> songs
    syl = collections.defaultdict(int)                      # (category, english, metre) -> syllables
    other = collections.Counter()
    with Pool(2) as pool:
        for r in pool.imap_unordered(one, have, chunksize=20):
            if r is None:
                other["parse_error"] += 1; continue
            status, cat, metre, en, li, n = r
            if status != "ok":
                other[status] += 1; continue
            key = f"{cat} | {'English' if en else 'not English'}"
            tab[key][metre] += 1
            syl[f"{key} | {metre}"] += n
            if cat == "popular" and en:
                lic[metre][li] += 1
    out = {
        "what": "PDMX (Zenodo 15571083) scores with lyrics, deduplicated, no licence conflict, n_lyrics >= 30; metre = the time "
                "signature under 80% or more of the sung syllables of the first part with 20+ syllables; else 'mixed'. COUNTED.",
        "selected": int(len(d)), "extracted": len(have), "not_counted": dict(other),
        "songs_by_category_language_metre": {k: dict(v.most_common()) for k, v in sorted(tab.items())},
        "syllables_by_category_language_metre": dict(sorted(syl.items())),
        "popular_english_licence_by_metre": {m: dict(lic[m].most_common()) for m in WANT if m in lic},
    }
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "pdmx_metre_counts.json"), "w"), indent=1)
    for k, v in sorted(tab.items()):
        print(k, {m: v.get(m, 0) for m in WANT}, "mixed", v.get("mixed", 0), "total", sum(v.values()))
