"""749.281: V (different sung bar rhythms / bars holding a sung note) and how much of verse 2 is verse 1 again.
Usage: read_281_variety.py record.song.json [...]"""
import json, sys
def read(p):
    j = json.load(open(p)); bar = j["bar"]
    notes = [v for v in j["melody"].values() if isinstance(v, list) and v and isinstance(v[0], dict) and "midi" in v[0]][0]
    def sig(b, pitch):
        return tuple((x["on"] - b * bar, x["dur"], x["midi"] if pitch else 0) for x in notes if b * bar <= x["on"] < (b + 1) * bar)
    t = 0; first = {}; again = {}
    for name, kind, nb in j["form"]:
        if kind in ("verse", "chorus"):
            if kind not in first: first[kind] = (t, nb)
            elif kind not in again:
                s0, n0 = first[kind]; k = min(nb, n0)
                again[kind] = [sum(sig(t + i, 1) == sig(s0 + i, 1) and sig(t + i, 1) != () for i in range(k)), k]
        t += nb
    sung = [b for b in range(t) if sig(b, 0)]
    pit = [x["midi"] for x in notes]
    return {"metre": j["metre"], "sung_bars": len(sung), "V": round(len(set(sig(b, 0) for b in sung)) / len(sung), 3),
            "notes_a_sung_bar": round(len(notes) / len(sung), 2), "range": max(pit) - min(pit),
            "verse2_same": again.get("verse"), "chorus2_same": again.get("chorus")}
if __name__ == "__main__":
    for p in sys.argv[1:]:
        try: print(p.split("/")[-2] + "/" + p.split("/")[-1], json.dumps(read(p)))
        except Exception as e: print(p, "FAILED", repr(e))
