import sys, os, json
sys.path.insert(0, '/home/claude/zeneng-pipeline/lib/luthier'); import design_spec as D
d, num, des = sys.argv[1], sys.argv[2], sys.argv[3]
H = '/home/claude/zeneng-pipeline/songs/' + d
L = json.load(open(f'{H}/lyric{num}.json')); DS = json.load(open(f'{H}/{des}'))
rec = D.run(L, DS, 1000, judge=True, keep=True)
pool = rec.pop('pool', None)
json.dump(dict(song=num, bar=rec['bar'], form=rec.get('form'), notes=rec['melody']['notes'], survivors=rec['melody'].get('survivors'), pool=pool), open(f'/home/claude/work_cmp/picks/s{num}.json', 'w'), default=float)
print(num, 'survivors', rec['melody'].get('survivors'), 'pool', len(pool or []))
