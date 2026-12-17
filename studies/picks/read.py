import sys, json, random, time, math
sys.path.insert(0, 'code'); import identity_own_bound as I
SONGS = [65, 67, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79]
def lines_of(keys, notes):
    out, cur, last = [], [], None
    for k, n in zip(keys, notes):
        if k != last and cur: out.append(cur); cur = []
        cur.append((n[0] / 12.0, n[1] / 12.0, n[2])); last = k
    if cur: out.append(cur)
    return out
D = {}
for s in SONGS:
    r = json.load(open(f's{s}.json')); keys = [(n['sec'], n['line']) for n in r['notes']]
    pk = [[n['on'], n['dur'], n['midi']] for n in r['notes']]
    idx = [i for i, c in enumerate(r['pool']) if [x[2] for x in c['notes']] == [x[2] for x in pk]]
    same = [i for i in idx if r['pool'][i]['notes'] == pk]
    D[s] = dict(keys=keys, pick=pk, pool=r['pool'], pick_in_pool=idx, pick_exact=same)
    print(s, 'pool', len(r['pool']), 'pick found in pool by pitch', len(idx), 'exact', len(same), flush=True)
if len(sys.argv) > 1 and sys.argv[1] == 'check':
    a = lines_of(D[72]['keys'], D[72]['pick']); b = lines_of(D[65]['keys'], D[65]['pick'])
    t = time.time(); print('apart both', I.apart(a, b), time.time() - t); t = time.time(); print('pitch', I.in_stream('pitch', I.apart, a, b), 'rhythm', I.in_stream('rhythm', I.apart, a, b), time.time() - t)
    print('self', I.apart(a, a)); sys.exit()
from math import comb
L = {s: lines_of(D[s]['keys'], D[s]['pick']) for s in SONGS}
def surv(s, rng):
    ex = set(D[s]['pick_exact']); i = rng.choice([k for k in range(len(D[s]['pool'])) if k not in ex]); return lines_of(D[s]['keys'], D[s]['pool'][i]['notes'])
def dist(X, stream):
    f = (lambda a, b: I.apart(a, b)) if stream == 'both' else (lambda a, b: I.in_stream(stream, I.apart, a, b))
    return {(i, j): f(X[i], X[j]) for a, i in enumerate(SONGS) for j in SONGS[a + 1:]}
def sign_p(k, n): return sum(comb(n, x) for x in range(k, n + 1)) / 2 ** n
out = {}
for st in ('both', 'pitch', 'rhythm'):
    dP = dist(L, st); res = []
    for draw in range(20):
        rng = random.Random(1000 + draw); S = {s: surv(s, rng) for s in SONGS}; dS = dist(S, st)
        m = {i: sum(dS[tuple(sorted((i, j)))] - dP[tuple(sorted((i, j)))] for j in SONGS if j != i) / (len(SONGS) - 1) for i in SONGS}
        pos = sum(1 for v in m.values() if v > 0); nz = sum(1 for v in m.values() if v != 0)
        res.append(dict(share_pairs=sum(1 for k in dP if dP[k] < dS[k]) / len(dP), songs_pos=pos, n=nz, p=sign_p(pos, nz), mean_dS=sum(dS.values()) / len(dS)))
    out[st] = dict(mean_dP=sum(dP.values()) / len(dP), draws=res)
    sup = sum(1 for r in res if r['p'] < 0.05 / 3)
    print(st, 'mean dP %.4f' % out[st]['mean_dP'], 'mean dS over draws %.4f' % (sum(r['mean_dS'] for r in res) / 20), 'share of pairs dP<dS, mean %.3f' % (sum(r['share_pairs'] for r in res) / 20), 'songs with m>0 per draw', [r['songs_pos'] for r in res], 'draws supported', sup, 'of 20', flush=True)
# beside: within one song, two of its own survivors; and pick against own survivors
rng = random.Random(7)
for st in ('both', 'pitch', 'rhythm'):
    f = (lambda a, b: I.apart(a, b)) if st == 'both' else (lambda a, b: I.in_stream(st, I.apart, a, b))
    w = []; pw = []
    for s in SONGS:
        a = [surv(s, rng) for _ in range(12)]
        w.append(sum(f(a[k], a[k + 1]) for k in range(0, 12, 2)) / 6); pw.append(sum(f(L[s], a[k]) for k in range(6)) / 6)
    print(st, 'within a song, two own survivors: mean %.4f (min %.4f max %.4f); pick against own survivors %.4f' % (sum(w) / 13, min(w), max(w), sum(pw) / 13))
json.dump(out, open('RESULT.json', 'w'), indent=1)
