# Test songs, 24 Dec: toy attending oscillator after Large & Jones (1999), for IDEA_attention_keeps_time. Not run on any song.
import math
def attend(onsets, p=1.0, eta=0.5, kappa=1.0, alpha=0.5):
    """phase-correcting oscillator; attentional pulse exp(kappa(cos 2pi phi - 1)) at each onset."""
    t_exp=onsets[0]; out=[]
    for t in onsets[1:]:
        # advance expected times to the one nearest t
        while t_exp + p/2 < t: t_exp += p
        phi=(t-t_exp)/p                     # in (-0.5,0.5]
        a=math.exp(kappa*(math.cos(2*math.pi*phi)-1))
        out.append((round(t,2),round(phi,2),round(a,2),round(kappa,2)))
        t_exp += eta*(t-t_exp)              # phase correction
        kappa=max(0.1,kappa+alpha*(math.cos(2*math.pi*phi)-0.5))  # focus sharpens when on time
    return out
if __name__=='__main__':
    steady=[0,1,2,3,4,5,6,7,8]
    swung=[0,1,1.5,2,3,3.5,4,5,5.5]   # off-beat eighths among beats
    loose=[0,0.7,2.1,2.6,4.3,4.9,6.4,7.2,7.9]
    for n,o in [('steady',steady),('off-beats',swung),('loose',loose)]:
        r=attend(o); A=sum(x[2] for x in r)/len(r)
        print(n,r,'mean attention',round(A,2),'final kappa',r[-1][3])
