# Test songs, 25 Dec: formulas' fifth change (a figure moved along the scale, read_lines.py --moves, 07:04) joined into my
# likeness rule (likeness_check.py) as an agreement check. Made-up tunes only; nothing run on any song record.
# A line may be paid as a stored line moved by s steps (s != 0, every note inside the 26-step range), then changed in k places
# when more notes are the same than changed. Which line: log2(stored lines + 1). Which move: log2(2*(RANGE-1)) (every place it
# could go is one more thing known, as formulas has it). Each changed place: log2(len) for where, plus the new note's cost.
import io, contextlib, math
with contextlib.redirect_stdout(io.StringIO()):
    import unit_learner_check as u
import likeness_check as L
A=ord('a')
def shift(line,s):
    y=[ord(c)-A+s for c in line]
    return None if min(y)<0 or max(y)>=u.RANGE else ''.join(chr(A+v) for v in y)
def move_cost(line,E,lines_seen):
    best=None; seen=set(lines_seen)
    for src in seen:
        if len(src)!=len(line): continue
        for s in range(-(u.RANGE-1),u.RANGE):
            if s==0: continue
            m=shift(src,s)
            if m is None: continue
            diff=[i for i in range(len(line)) if line[i]!=m[i]]
            if len(diff) >= len(line)-len(diff): continue
            c=math.log2(len(seen)+1)+math.log2(2*(u.RANGE-1))+sum(math.log2(len(line))+L.note_cost(line[i],E) for i in diff)
            best=c if best is None or c<best else best
    return best
def run(lines,moves=True):
    E=set(); C=set(); prev=[]; tot=0.0; per=[]
    for x in lines:
        opts=[u.cost_log(x,E,C)]
        b=L.like_cost(x,E,prev)
        if b is not None: opts.append(b)
        if moves:
            m=move_cost(x,E,prev)
            if m is not None: opts.append(m)
        c=min(opts); per.append(round(c,1)); tot+=c; u.learn(x,prev,E,C); prev.append(x)
    return round(tot,1), per
SONGS=[('my song','abcd abce fgfg fgfh abcd abci fgfg fgfd'),
       ('difference first','dabc eabc gfgf hfgf dabc iabc gfgf dfgf'),
       ('loop','abcd '*8),
       ('a made-up sequence','cdec defd efge fgaf cdec defd efge fgac')]
if __name__=='__main__':
    for n,s in SONGS:
        a=run(s.split(),False); b=run(s.split(),True)
        print('%-20s likeness %6.1f  with moves %6.1f  ' % (n,a[0],b[0]), b[1])
