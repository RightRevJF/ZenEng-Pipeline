"""lpd_to_midi.py (J4-k8, PREDICTION.md): LPD cleansed (unmerged) .npz files to MIDI, outside the repository, in run_lakh_k8.py's order.
    python3 lpd_to_midi.py <extracted lpd_cleansed dir> <out dir> <start> <count>
Orders every npz stem by md5('<stem>.mid') (run_lakh_k8.py's order on a flat folder) and writes files start .. start+count-1 of that order:
pypianoroll's to_pretty_midi with the first tempo, track names, programs and drum flags kept, and a 4/4 time signature at time 0."""
import os, sys, hashlib
import pypianoroll, pretty_midi
src, out, start, count = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
fs = [os.path.join(d, f) for d, _, ff in os.walk(src) for f in ff if f.endswith(".npz")]
fs.sort(key=lambda p: hashlib.md5((os.path.basename(p)[:-4] + ".mid").encode()).hexdigest())
os.makedirs(out, exist_ok=True)
for p in fs[start:start + count]:
    mt = pypianoroll.load(p)
    pm = mt.to_pretty_midi(default_tempo=float(mt.tempo[0]))
    pm.time_signature_changes = [pretty_midi.TimeSignature(4, 4, 0.0)]
    pm.write(os.path.join(out, os.path.basename(p)[:-4] + ".mid"))
print(len(fs), "npz in all; wrote", len(fs[start:start + count]))
