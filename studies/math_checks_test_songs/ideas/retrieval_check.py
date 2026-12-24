# Test songs, 24 Dec: checks IDEA_sung_before_it_is_heard. Not run on any song.
# Uniqueness point of a returning line among the whole lines already heard (the cohort of stored lines).
def uniqueness(line, stored):
    cohort=[s for s in stored if len(s)==len(line)]
    for u in range(1,len(line)+1):
        c=[s for s in cohort if s[:u]==line[:u]]
        if len(c)==1 and c[0]==line: return u
    return None   # never unique (not stored, or a tie)
def retrieval(lines):
    out=[]; stored=[]
    for x in lines:
        if x in stored:
            u=uniqueness(x,stored); out.append((x,u,round((len(x)-u)/len(x),2)))
        else: out.append((x,None,0.0))
        if x not in stored: stored.append(x)
    returns=[r for r in out if r[1] is not None]
    share=sum(r[2] for r in returns)/len(returns) if returns else 0
    return out, round(share,2)
if __name__=='__main__':
    for name,s in [('stems first (JOB_B song)','abcd abce fgfg fgfh abcd abci fgfg fgfd'),
                   ('difference first','dabc eabc gfgf hfgf dabc iabc gfgf dfgf')]:
        print(name, retrieval(s.split()))
