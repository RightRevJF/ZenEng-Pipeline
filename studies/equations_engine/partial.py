import sys, json, copy
sys.path.insert(0, '/home/claude/zeneng-pipeline/studies/equations_engine'); sys.path.insert(0, '/home/claude/zeneng-pipeline/studies/yardstick'); sys.path.insert(0, '/home/claude/wt_formulas/reports/formulas/code')
import adapter as A, path_test as PT, equations_join_nobar as EJ
SONGS = {65: 'p75/lyric65.design5', 67: 'p77/lyric67.design7', 69: 'p79/lyric69.design2', 70: 'p80/lyric70.design2', 71: 'p81/lyric71.design1', 72: 'p82/lyric72.design1', 73: 'p83/lyric73.design2', 74: 'p84/lyric74.design2', 75: 'p85/lyric75.design2', 76: 'p86/lyric76.design2', 77: 'p87/lyric77.design2', 78: 'p88/lyric78.design2', 79: 'p89/lyric79.design3'}
def S(s): t = copy.deepcopy(s); t['sections'] = t['sections'][::-1]; return t
def L(s):
    t = copy.deepcopy(s)
    for x in t['sections']: x['lines'] = x['lines'][::-1]; x['chords'] = x['chords'][::-1]
    return t
def N(s):
    t = copy.deepcopy(s)
    for x in t['sections']: x['lines'] = [l[::-1] for l in x['lines']]; x['chords'] = [c[::-1] for c in x['chords']]
    return t
out = {}; cnt = dict(S=0, L=0, N=0, F=0, B=0)
for s, f in SONGS.items():
    rec = json.load(open(f'/home/claude/zeneng-pipeline/songs/{f}.song.json'))
    if 'key' not in rec: rec['key'] = {'key': 'A', 'tonic_midi': 69, 'mode': 'major', 'turns': []}
    pk = json.load(open(f'/home/claude/work_cmp/picks/s{s}.json')); rec['melody']['notes'] = pk['notes']
    song, info = A.song_of(rec, eighths=True, mode=True); q = EJ.P(song)
    r = dict(S=EJ.P(S(song)) / q, L=EJ.P(L(song)) / q, N=EJ.P(N(song)) / q, F=EJ.P(S(L(N(song)))) / q, B=EJ.P(PT.backwards(song)) / q); out[s] = r
    for k in cnt: cnt[k] += r[k] > 1
    print(s, info['mode'], ' '.join('%s %.3f%s' % (k, v, '^' if v > 1 else ' ') for k, v in r.items()), flush=True)
print('higher (ratio above 1) of 13:', cnt)
six = (70, 72, 75, 76, 77, 79); print('of the six, higher under S or L:', sum(out[s]['S'] > 1 or out[s]['L'] > 1 for s in six), '; under N:', sum(out[s]['N'] > 1 for s in six))
json.dump(out, open('/home/claude/zeneng-pipeline/studies/equations_engine/PARTIAL.json', 'w'), indent=1)
