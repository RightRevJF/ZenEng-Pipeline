import json, statistics as st
SONGS = {65: 'p75/lyric65.design5', 67: 'p77/lyric67.design7', 69: 'p79/lyric69.design2', 70: 'p80/lyric70.design2', 71: 'p81/lyric71.design1', 72: 'p82/lyric72.design1', 73: 'p83/lyric73.design2', 74: 'p84/lyric74.design2', 75: 'p85/lyric75.design2', 76: 'p86/lyric76.design2', 77: 'p87/lyric77.design2', 78: 'p88/lyric78.design2', 79: 'p89/lyric79.design3'}
SIX = (70, 72, 75, 76, 77, 79); out = {}
for s in SONGS:
    pk = json.load(open(f'/home/claude/work_cmp/picks/s{s}.json')); lines = {}
    for n in pk['notes']: lines.setdefault((n['sec'], n['line']), []).append(n)
    sh = []
    for ns in lines.values():
        ns.sort(key=lambda n: n['on']); a = ns[0]['on']; b = ns[-1]['on'] + ns[-1]['dur']
        if len(ns) < 2 or b <= a: continue
        top = max(n['midi'] for n in ns); sh.append((next(n['on'] for n in ns if n['midi'] == top) - a) / (b - a))
    out[s] = st.mean(sh); print(s, 'six  ' if s in SIX else 'seven', '%.3f' % out[s], len(sh), 'lines')
med = st.median(out.values()); six = [out[s] for s in SIX]; sev = [v for s, v in out.items() if s not in SIX]
print('mean of the six %.3f; of the seven %.3f; difference %.3f; median of thirteen %.3f; of the six above the median: %d' % (st.mean(six), st.mean(sev), st.mean(six) - st.mean(sev), med, sum(v > med for v in six)))
json.dump(out, open('/home/claude/zeneng-pipeline/studies/equations_engine/PEAKS.json', 'w'), indent=1)
