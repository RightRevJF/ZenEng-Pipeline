# Test songs, 24 Dec: checks IDEA_the_return_is_due. Not run on any song.
import math
def fit(starts, end, after, rho_star=0.3):
    out=[]
    for a,b in zip(starts,starts[1:]):
        gap=b-a; delay=(end-b)+after; rho=gap/delay
        out.append((gap,delay,round(rho,3),round(abs(math.log(rho/rho_star)),2)))
    return out, round(sum(x[3] for x in out)/len(out),2)
if __name__=='__main__':
    for name,st in [('spread',[45,105,165]),('bunched',[45,60,75]),('late',[150,160,170])]:
        for after in [0,300]:
            print(name,'after',after,fit(st,180,after))
