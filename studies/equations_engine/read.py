import sys, json, random, copy
sys.path.insert(0, '/home/claude/zeneng-pipeline/studies/equations_engine'); sys.path.insert(0, '/home/claude/zeneng-pipeline/studies/yardstick'); sys.path.insert(0, '/home/claude/wt_formulas/reports/formulas/code')
import adapter as A, path_test as PT, importlib
MOD = sys.argv[2] if len(sys.argv) > 2 else 'equations_join'
EJ = importlib.import_module(MOD)
EIGHTHS = len(sys.argv) > 1 and sys.argv[1] == 'eighths'
MODE = len(sys.argv) > 3 and sys.argv[3] == 'mode'
KEYS = len(sys.argv) > 4 and sys.argv[4] == 'keys'
_so = A.song_of; A.song_of = lambda r: _so(r, eighths=EIGHTHS, mode=MODE, keys=KEYS)
SONGS = {65: 'p75/lyric65.design5', 67: 'p77/lyric67.design7', 69: 'p79/lyric69.design2', 70: 'p80/lyric70.design2', 71: 'p81/lyric71.design1', 72: 'p82/lyric72.design1', 73: 'p83/lyric73.design2', 74: 'p84/lyric74.design2', 75: 'p85/lyric75.design2', 76: 'p86/lyric76.design2', 77: 'p87/lyric77.design2', 78: 'p88/lyric78.design2', 79: 'p89/lyric79.design3'}
out = {}
for s, f in SONGS.items():
    rec = json.load(open(f'/home/claude/zeneng-pipeline/songs/{f}.song.json'))
    if 'key' not in rec: rec['key'] = {'key': 'A', 'tonic_midi': 69, 'mode': 'major', 'turns': []}      # song 67's record on file predates the key field; A major by its design.json and its parts record (said in LEDGER's addendum, before the reading went on)
    pk = json.load(open(f'/home/claude/work_cmp/picks/s{s}.json'))
    def with_notes(nn):
        r = copy.deepcopy(rec); r['melody']['notes'] = [dict(m, on=a[0], dur=a[1], midi=a[2]) for m, a in zip(pk['notes'], nn)]; return r
    pick = with_notes([[n['on'], n['dur'], n['midi']] for n in pk['notes']])
    song, info = A.song_of(pick); q = EJ.P(song)
    rm = getattr(getattr(EJ, 'E', None), 'read_mode', None); info['mode'] = str(info['mode']) + ('/read:' + str(rm(song) or 'major') if rm and getattr(EJ.E, 'READ_MODE', 0) else '')
    dm = [EJ.P(PT.damage(song, random.Random(500 + k))) for k in range(5)]
    back = EJ.P(PT.backwards(song)); tr = EJ.P(PT.transpose(song, 2))
    rng = random.Random(900 + s); idx = rng.sample(range(len(pk['pool'])), 20)
    sv = [EJ.P(A.song_of(with_notes(pk['pool'][i]['notes']))[0]) for i in idx]
    out[s] = dict(mode=info['mode'], metre=info['metre'], off=info['chord_roots_off_the_major_scale'], Q=q, damage=dm, back=back, transposed=tr, survivors=sv)
    print(s, info['mode'], info['metre'], 'Q %.4f' % q, 'damage lower on %d/5' % sum(d < q for d in dm), 'backwards %s' % ('lower' if back < q else 'HIGHER'), 'transposed diff %.1e' % abs(tr - q), 'pick percentile among 20 own builds %.0f' % (100 * sum(v < q for v in sv) / 20), 'own builds sd %.4f' % (__import__('statistics').pstdev(sv)), flush=True)
json.dump(out, open('/home/claude/zeneng-pipeline/studies/equations_engine/' + ('RESULT' + ('' if MOD == 'equations_join' else '_' + MOD.replace('equations_join_', '')) + ('_eighths' if EIGHTHS else '') + ('_mode' if MODE else '') + ('_keys' if KEYS else '') + '.json'), 'w'), indent=1)
import statistics as st
qs = [o['Q'] for o in out.values()]
print('R1 songs with damage lower on a majority:', sum(sum(d < o['Q'] for d in o['damage']) >= 3 for o in out.values()), 'of 13')
print('R2 backwards lower:', sum(o['back'] < o['Q'] for o in out.values()), 'of 13')
print('R3 transposition exact:', sum(abs(o['transposed'] - o['Q']) <= 1e-9 * (1 + abs(o['Q'])) for o in out.values()), 'of 13')
print('R4 mean percentile of picks among own builds: %.0f; sd of Q across the 13 picks %.4f; mean sd within a song %.4f' % (st.mean(100 * sum(v < o['Q'] for v in o['survivors']) / 20 for o in out.values()), st.pstdev(qs), st.mean(st.pstdev(o['survivors']) for o in out.values())))
