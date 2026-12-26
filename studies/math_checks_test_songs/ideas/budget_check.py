# Test songs, 25 Dec: IDEA_the_budget, worked on my made-up songs only. Exact log2 code (JOB_B §6). Nothing run on any song record.
# Bits a line, bits a second line by line, and over a sliding window of W seconds, at a told tempo; and the tempo each budget allows.
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import unit_learner_check as u
SONGS=[('JOB_B song','abcd abce fgfg fgfh abcd abci fgfg fgfd'),('the sequence','cdec defd efge fgaf cdec defd efge fgac'),('loop','abcd '*8)]
def read(s, notes_per_s=2.0, W=10.0, budgets=(5,10,20)):
    lines=s.split(); costs,_=u.run_log(lines); n=sum(len(x) for x in lines); P=sum(costs)
    d=[len(x)/notes_per_s for x in lines]; per_line=[c/t for c,t in zip(costs,d)]
    k=max(1,int(round(W/d[0])))                      # lines in a window (all lines equal here)
    win=[sum(costs[i:i+k])/sum(d[i:i+k]) for i in range(len(lines)-k+1)]
    p=P/n
    return dict(paid=round(P,1), bits_a_note=round(p,2), mean_rate=round(P/sum(d),2),
                line_rates=[round(x,1) for x in per_line], window_rates=[round(x,2) for x in win],
                tempo_allowed={c:round(c/p,2) for c in budgets})
if __name__=='__main__':
    for name,s in SONGS: print(name, read(s))
