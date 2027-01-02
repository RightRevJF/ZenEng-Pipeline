"""FORECAST (written and pushed before the run): no exception. Two or three lines of one step (they could change places), four places each, two words and two notes to choose from.
The hearer is deep reading's: he has the tune of every place in the verse, he has the lines, each with its tune, and not which comes first. He sings along; at each place he keeps the lines whose tune agrees with
this place's tune up to and with this note, and whose words agree with what he has sung so far. Where those left want different words he must guess: he is lost.
CLAIM: nobody is lost <=> for every two lines of the step the tunes part no later than the words (p_t <= p_w). With codes' row (no note changed under an unchanged word, p_t >= p_w): the tune parts just where the words part."""
import itertools
def part(x,y): return next((i for i,(a,b) in enumerate(zip(x,y)) if a!=b),len(x))
def lost(words,tunes):
    n=len(words)
    for s in range(n):
        for k in range(len(words[0])):
            left=[l for l in range(n) if tunes[l][:k+1]==tunes[s][:k+1] and words[l][:k]==words[s][:k]]
            if len({words[l][k] for l in left})>1: return True
    return False
if __name__=='__main__':
    S=list(itertools.product((0,1),repeat=4)); bad=tot=0
    for w in itertools.combinations(S,2):
        for t in itertools.product(S,repeat=2):
            tot+=1; bad+=lost(w,t)==(part(*t)<=part(*w))
    print('two lines:',tot,'exceptions',bad); bad=tot=0
    for w in itertools.combinations(S[::2]+S[1::4],3):
        for t in itertools.product(S,repeat=3):
            tot+=1; bad+=lost(w,t)==all(part(t[i],t[j])<=part(w[i],w[j]) for i,j in itertools.combinations(range(3),2))
    print('three lines:',tot,'exceptions',bad)
