import sys, json, re
sys.path.insert(0, '/home/claude/zeneng-pipeline/studies/equations_engine'); sys.path.insert(0, '/home/claude/wt_formulas/reports/formulas/code')
import adapter as A
from equations_explain import explain
F = {73: 'p83/lyric73.design2', 75: 'p85/lyric75.design2', 76: 'p86/lyric76.design2', 79: 'p89/lyric79.design3'}
for s in F:
    rec = json.load(open(f'/home/claude/zeneng-pipeline/songs/{F[s]}.song.json')); rec['melody']['notes'] = json.load(open(f'/home/claude/work_cmp/picks/s{s}.json'))['notes']
    song = A.song_of(rec, eighths=True, mode=True, keys=True)[0]; txt = explain(song); print('=====', s); print(txt)
    hl = [(int(a), int(b)) for a, b in re.findall(r"highest: line (\d+) of (\d+)", txt)]; kinds = [x.get('kind') for x in song['sections']]
    v = [(a, b) for (a, b), k in zip(hl, kinds) if k == 'V']
    print('SUMMARY', s, 'verses:', v, 'second half in', sum(a > b / 2 for a, b in v), 'of', len(v), flush=True)
