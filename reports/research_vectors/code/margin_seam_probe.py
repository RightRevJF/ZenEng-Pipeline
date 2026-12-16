# Why transposing Gardener V3 Refrain 2 moved MARGIN (judging research 10:28 ask). Run: python3 -I margin_seam_probe.py ORIGINAL.json COPY.json.gz
import gzip, json, sys, importlib.util
spec = importlib.util.spec_from_file_location("mq", "/home/claude/rv/reports/research_vectors/code/margin_quantity.py")
mq = importlib.util.module_from_spec(spec); spec.loader.exec_module(mq); m2r = mq.m2r
o = json.load(open(sys.argv[1])); c = json.load(gzip.open(sys.argv[2]))
no, bpb, bpm, _ = mq.notes_from_record(o); nc, _, _, _ = mq.notes_from_record(c)
print("notes", len(no), len(nc), "pitch diffs", sum(a[2] != b[2] for a, b in zip(no, nc)), "time diffs", sum(a[:2] != b[:2] for a, b in zip(no, nc)))
ch = [(a, b) for a, b in zip(no, nc) if a != b]; print("changed span beats", ch[0][0][0], ch[-1][0][0], "shift", {b[2]-a[2] for a,b in ch})
# changed notes' section
so = {(n["on"]/12): n["sec"] for n in o["melody"]["notes"]}
print("secs changed", sorted({so[a[0]] for a, b in ch}))
for name, P in m2r.m1.SETS.items():
    for b in (2, 4, 8):
        ro = [m2r._carry_phase(no, bpb, bpm, P, 7, False, ph, b) for ph in range(b)]
        rc = [m2r._carry_phase(nc, bpb, bpm, P, 7, False, ph, b) for ph in range(b)]
        print(name, b, "orig", [round(r[0], 4) for r in ro], "copy", [round(r[0], 4) for r in rc], "types", [max(r[1]) + 1 for r in ro], [max(r[1]) + 1 for r in rc])
