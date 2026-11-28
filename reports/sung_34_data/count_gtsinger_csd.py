"""Time signatures of two small singing sets with scores (sung_34_data research, 28 Nov 2026). Counts only; no audio is fetched.

GTSinger (huggingface.co/datasets/GTSinger/GTSinger, CC BY-NC-SA 4.0): English song folders, and the time signatures written in
the first three MusicXML phrase files of each song's first technique group (MusicXML files are small and not in LFS).
CSD, Children's Song Dataset (zenodo.org/records/4916302, CC BY-NC-SA 4.0): CSD/english/metadata.json, read out of the 1.85 GB
zip by HTTP range requests, so the audio inside is never downloaded.
Run: python3 -I count_gtsinger_csd.py   (writes gtsinger_csd_counts.json next to this script)"""
import io, os, re, json, zipfile, collections, urllib.request, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
TREE = "https://huggingface.co/api/datasets/GTSinger/GTSinger/tree/main/"
RAW = "https://huggingface.co/datasets/GTSinger/GTSinger/raw/main/"
CSD = "https://zenodo.org/api/records/4916302/files/CSD.zip/content"


def ls(p):
    return json.load(urllib.request.urlopen(TREE + urllib.parse.quote(p)))


def gtsinger():
    songs = {}
    for s in ls("English"):
        for t in ls(s["path"]):
            if t["type"] == "directory":
                for g in ls(t["path"]):
                    if g["type"] == "directory":
                        songs.setdefault(g["path"].split("/")[-1], []).append(g["path"])
    per = {}
    for name, paths in sorted(songs.items()):
        ts = collections.Counter()
        groups = [g for g in ls(paths[0]) if g["type"] == "directory"]
        files = [f["path"] for f in ls(groups[0]["path"]) if f["path"].endswith(".musicxml")] if groups else []
        for f in files[:3]:
            x = urllib.request.urlopen(RAW + urllib.parse.quote(f)).read().decode("utf8", "ignore")
            for b, t in re.findall(r"<beats>(\d+)</beats>\s*<beat-type>(\d+)</beat-type>", x):
                ts[f"{b}/{t}"] += 1
        per[name] = max(ts, key=ts.get) if ts else "none"
    return {"song_folders": len(per), "by_written_metre": dict(collections.Counter(per.values()))}


class Ranged(io.RawIOBase):
    def __init__(s, url):
        s.url, s.pos = url, 0
        s.size = int(urllib.request.urlopen(urllib.request.Request(url, method="HEAD")).headers["Content-Length"])
    def seekable(s): return True
    def readable(s): return True
    def tell(s): return s.pos
    def seek(s, o, w=0):
        s.pos = o if w == 0 else (s.pos + o if w == 1 else s.size + o); return s.pos
    def readinto(s, b):
        if s.pos >= s.size or not len(b): return 0
        end = min(s.pos + len(b), s.size) - 1
        d = urllib.request.urlopen(urllib.request.Request(s.url, headers={"Range": f"bytes={s.pos}-{end}"})).read()
        b[:len(d)] = d; s.pos += len(d); return len(d)


def csd():
    z = zipfile.ZipFile(io.BufferedReader(Ranged(CSD), 1 << 16))
    meta = json.loads(z.read("CSD/english/metadata.json"))
    names = {v["songname"]: v["time_signature"] for v in meta.values()}
    return {"recordings": len(meta), "song_names": len(names), "by_metre": dict(collections.Counter(names.values()))}


if __name__ == "__main__":
    out = {"what": "COUNTED 28 Nov 2026 from the sources' own files; see docstring.", "gtsinger_english": gtsinger(), "csd_english": csd()}
    json.dump(out, open(os.path.join(HERE, "gtsinger_csd_counts.json"), "w"), indent=1)
    print(json.dumps(out, indent=1))
