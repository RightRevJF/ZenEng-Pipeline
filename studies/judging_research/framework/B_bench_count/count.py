"""B bench count (judging research, 17 Dec 2026). Run once after COUNT_RULE.md and this file are committed and pushed.
Reads album maps outside the repo: $ALB/mumu/MuMu_dataset/{MuMu_dataset_multi-label.csv,amazon_metadata_MuMu.json}, $ALB/msdi.tsv.
Credit: Lakh/LPD (CC BY 4.0), Discogs-VI (CC BY-SA 4.0), MuMu and MSD-I (Oramas et al., MTG-UPF, Zenodo 7399400 and 1240485)."""
import os, re, csv, json, subprocess, collections, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, "..", "..", "..", ".."))
ALB = os.environ.get("ALB", "/home/claude/dl/alb")
COMP = re.compile(r"greatest|best of|hits|collection|anthology|essential|gold|definitive|ultimate|live|platinum|singles|very best|"
                  r"number ones|years|retrospective|story|classics|favorites|favourites|millennium|20th century|masters|the best|"
                  r"complete|box|works|sessions|remaster|deluxe|edition", re.I)

def guard():
    for f in ("COUNT_RULE.md", "count.py"):
        p = os.path.join(HERE, f)
        log = subprocess.run(["git", "-C", HERE, "log", "--oneline", "-1", "--", f], capture_output=True, text=True).stdout.strip()
        dirty = subprocess.run(["git", "-C", HERE, "status", "--porcelain", "--", f], capture_output=True, text=True).stdout.strip()
        pushed = subprocess.run(["git", "-C", HERE, "branch", "-r", "--contains", log.split()[0] if log else "HEAD"],
                                capture_output=True, text=True).stdout
        if not log or dirty or "origin/judging-research" not in pushed:
            sys.exit(f"{f} not committed, clean and pushed: count NOT run")

def main():
    guard()
    S = json.load(open(os.path.join(REPO, "studies/judging_research/data/lakh_songs_discogs_run07.json")))["songs"]
    side = {}
    for s in S:
        if s["y_foreign"] == 100: side[s["key"]] = "C"
        elif s["y"] == 0: side[s["key"]] = "N"
    tid2song = {t: s for s in S for t in s["tids"]}
    # MuMu
    meta = {m["amazon_id"]: m for m in json.load(open(os.path.join(ALB, "mumu/MuMu_dataset/amazon_metadata_MuMu.json")))}
    mu_alb = collections.defaultdict(set); mu_artists = collections.defaultdict(set); mu_title = {}
    with open(os.path.join(ALB, "mumu/MuMu_dataset/MuMu_dataset_multi-label.csv")) as f:
        for r in csv.DictReader(f):
            a = "mu:" + r["album_mbid"]; mu_artists[a].add(r["artist_mbid"])
            mu_title[a] = (meta.get(r["amazon_id"]) or {}).get("title", "")
            if r["MSD_track_id"] in tid2song: mu_alb[a].add(tid2song[r["MSD_track_id"]]["key"])
    # MSD-I
    mi_alb = collections.defaultdict(set)
    with open(os.path.join(ALB, "msdi.tsv")) as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if r["msd_track_id"] in tid2song: mi_alb["mi:" + r["album_index"]].add(tid2song[r["msd_track_id"]]["key"])
    by = {s["key"]: s for s in S}
    def clean_mu(a): return not COMP.search(mu_title.get(a, "")) and len(mu_artists[a]) == 1
    def count(albums, keep):
        out = {}
        for name, filt in (("all", lambda s1, s2: True), ("like", lambda s1, s2: s1["bb"] == s2["bb"]),
                           ("wide", lambda s1, s2: True)):
            used = set(); n_alb = n_dis = 0; arts = set()
            for a in sorted(albums):
                if not keep(a): continue
                ks = sorted(albums[a])
                # group by artist on the album
                g = collections.defaultdict(list)
                for k in ks: g[by[k]["key"].split("|")[0]].append(k)
                got_alb = False
                for art, kk in sorted(g.items()):
                    C = [k for k in kk if side.get(k) == "C" and (name != "wide" or (by[k]["n_foreign_sets"] or 0) >= 3)]
                    N = [k for k in kk if side.get(k) == "N"]
                    if any(filt(by[c], by[n]) for c in C for n in N): got_alb = True
                    for c in C:
                        if c in used: continue
                        for n in N:
                            if n in used or not filt(by[c], by[n]): continue
                            used |= {c, n}; n_dis += 1; arts.add(art); break
                n_alb += got_alb
            out[name] = dict(albums_with_pair=n_alb, disjoint_pairs=n_dis, artists=len(arts))
        return out
    res = dict(
        songs=len(S), covered=sum(v == "C" for v in side.values()), never=sum(v == "N" for v in side.values()),
        on_mumu_album=len(set().union(*mu_alb.values())) if mu_alb else 0,
        on_msdi_album=len(set().union(*mi_alb.values())) if mi_alb else 0,
        mumu_albums_touched=len(mu_alb), msdi_albums_touched=len(mi_alb),
        mumu_all=count(mu_alb, lambda a: True), mumu_clean=count(mu_alb, clean_mu),
        msdi_unchecked=count(mi_alb, lambda a: True),
        both_clean_or_msdi=count({**{a: v for a, v in mu_alb.items() if clean_mu(a)}, **mi_alb}, lambda a: True))
    json.dump(res, open(os.path.join(HERE, "count_out.json"), "w"), indent=1)
    print(json.dumps(res, indent=1))

if __name__ == "__main__":
    main()
