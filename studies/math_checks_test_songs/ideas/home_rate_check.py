# Test songs, 24 Dec: checks IDEA_the_clock_has_a_home_rate. Not run on any song.
import math
def levels(bpm, beats_per_bar=4):
    q=60/bpm
    return {'eighth':q/2,'quarter':q,'half':2*q,'bar':beats_per_bar*q,'2 bars':2*beats_per_bar*q,'4 bars':4*beats_per_bar*q}
def w(p,home=0.6,s=1.0): return math.exp(-(math.log2(p/home))**2/(2*s*s))
if __name__=='__main__':
    for bpm in [60,100,180]:
        lv=levels(bpm); inside={k:round(v,2) for k,v in lv.items() if 0.1<=v<=5.0}
        beat=min(lv,key=lambda k:abs(math.log2(lv[k]/0.6))); top=max(inside.values())
        print(bpm,inside,'beat',beat,round(lv[beat],2),'w',round(w(lv[beat]),2),'levels',len(inside),'reach of 4 slots (s)',round(4*top,1))
