"""Print a V4 build line by line: syllable (* stressed), pitch, onset in the line / length in eighths; then each line's span and moves."""
import pickle, sys
sys.path.insert(0, "/home/claude/zeneng-pipeline/songs/p32/v4")
import melody_v4 as V
M = V.M
NM = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]
def nm(p): return NM[p % 12] + str(p // 12 - 1)
def show(c, only=None):
    print(c.get("fp"), {k: round(float(v), 3) for k, v in c["meas"].items()})
    for s in M.SINGS:
        if only and s not in only: continue
        print("==", s, c["plans"].get(s, ""))
        for ln in M.SECS[s]:
            ns = [n for n in c[s] if n[4] == ln["idx"]]
            ps = [n[2] for n in ns]; mv = [b - a for a, b in zip(ps, ps[1:])]
            b0 = M.BARS.index(M.bar_of(ln["at"])) + 1
            tag = "D" if (s, ln["idx"]) in V.DESIGNED else " "
            print(f" {tag}b{b0:2d} {ln['line'][:34]:34s} " + " ".join(f"{n[3][0][:6]}{'*' if n[3][2] else ''}:{nm(n[2])}@{n[0]-ln['at']}/{n[1]}" for n in ns)
                  + f"   [span {max(ps)-min(ps)}, pitches {len(set(ps))}, moves {mv}]")
if __name__ == "__main__":
    R = pickle.load(open(sys.argv[1] if len(sys.argv) > 1 and sys.argv[1].endswith(".pkl") else "/home/claude/p32/v4/melody_result_v4.pkl", "rb"))
    c = R["alive"][int(sys.argv[-1])] if not sys.argv[-1].endswith(".pkl") and len(sys.argv) > 1 else R["alive"][0]
    show(c)
