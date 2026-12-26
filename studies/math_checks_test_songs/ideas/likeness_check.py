# Test songs, 25 Dec: formulas' BUILD_5 likeness rule read into my exact code as an agreement check. Made-up tunes only.
# A line may also be paid as "a stored line, changed in k places" when more notes are the same than changed:
# log2(stored lines + 1) for which line, then per changed place log2(len) for where plus the new note's cost. The cheaper way is paid.
import io, contextlib, math
with contextlib.redirect_stdout(io.StringIO()):
    import unit_learner_check as u
def note_cost(e,E): return math.log2(len(E)+1) + (0 if e in E else math.log2(u.RANGE))
def like_cost(line, E, lines_seen):
    best=None
    for s in set(lines_seen):
        if len(s)!=len(line): continue
        diff=[i for i in range(len(line)) if line[i]!=s[i]]
        if len(diff) >= len(line)-len(diff): continue          # more the same than changed
        c=math.log2(len(set(lines_seen))+1) + sum(math.log2(len(line))+note_cost(line[i],E) for i in diff)
        best=c if best is None or c<best else best
    return best
def run(lines):
    E=set(); C=set(); prev=[]; tot=0.0; per=[]
    for x in lines:
        a=u.cost_log(x,E,C); b=like_cost(x,E,prev); c=min(a,b) if b is not None else a
        per.append(round(c,1)); tot+=c; u.learn(x,prev,E,C); prev.append(x)
    return round(tot,1), per
if __name__=='__main__':
    for n,s in [('my song','abcd abce fgfg fgfh abcd abci fgfg fgfd'),('difference first','dabc eabc gfgf hfgf dabc iabc gfgf dfgf'),('loop','abcd '*8)]:
        print(n, run(s.split()))
