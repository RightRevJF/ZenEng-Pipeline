"""arrow_read.py (the maintainer, 23 Dec 2026): formulas' arrow candidate on the engine's thirteen, once, for ORDER_the_debate.
Expectation in LEDGER.md, committed before this ran."""
import sys, json, copy
sys.path.insert(0, '/home/claude/zeneng-pipeline/studies/equations_engine'); sys.path.insert(0, '/home/claude/zeneng-pipeline/studies/yardstick'); sys.path.insert(0, '/home/claude/wt_formulas/reports/formulas/code')
import adapter as A, path_test as PT, equations_arrow as AR
SONGS = {65: 'p75/lyric65.design5', 67: 'p77/lyric67.design7', 69: 'p79/lyric69.design2', 70: 'p80/lyric70.design2', 71: 'p81/lyric71.design1', 72: 'p82/lyric72.design1', 73: 'p83/lyric73.design2', 74: 'p84/lyric74.design2', 75: 'p85/lyric75.design2', 76: 'p86/lyric76.design2', 77: 'p87/lyric77.design2', 78: 'p88/lyric78.design2', 79: 'p89/lyric79.design3'}
pos = 0; rows = []
for s, f in SONGS.items():
    rec = json.load(open(f'/home/claude/zeneng-pipeline/songs/{f}.song.json'))
    if 'key' not in rec: rec['key'] = {'key': 'A', 'tonic_midi': 69, 'mode': 'major', 'turns': []}
    pk = json.load(open(f'/home/claude/work_cmp/picks/s{s}.json'))
    r = copy.deepcopy(rec); r['melody']['notes'] = [dict(m, on=n['on'], dur=n['dur'], midi=n['midi']) for m, n in zip(pk['notes'], pk['notes'])]
    song, info = A.song_of(r, eighths=True, mode=True, keys=True)
    a = AR.A(song); ab = AR.A(PT.backwards(song)); q = AR.Q(song); qb = AR.Q(PT.backwards(song))
    lt = AR.line_terms(song); lines = lt[0] if isinstance(lt, tuple) else lt
    share = sum(1 for x in lines if x[0] > x[1]) / max(1, len(lines))
    pos += a > 0; rows.append((s, a, ab, q, qb, share))
    print('%d  A %+.3f  A(backwards) %+.3f  Q %s backwards  lines ending nearer home %.2f' % (s, a, ab, 'LOWER' if qb < q else 'HIGHER', share))
print('A positive on %d of 13' % pos)
wrongQ = [r for r in rows if r[4] >= r[3]]; print('of the %d songs Q reads higher backwards, A positive on %d' % (len(wrongQ), sum(r[1] > 0 for r in wrongQ)))
