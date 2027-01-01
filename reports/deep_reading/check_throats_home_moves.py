# Forecast: FORECAST_the_throats_home_moves.md (pushed first). Made-up songs and voices only.
import numpy as np
rng=np.random.default_rng(11)
low=np.array([2,3,2,1,2,2.]); 
def cost(song,homes):            # homes: where the easy place stands at each note, before the key is chosen; best key = mean difference
    d=song-homes; return ((d-d.mean())**2).mean()
bad=0
for _ in range(2000):
    n=rng.integers(2,12); k=rng.integers(1,n); L=rng.uniform(0,9); g=rng.uniform(0,9)
    line=rng.integers(0,5,6).astype(float); line-=line.mean()
    hi=np.repeat(np.arange(n)<k,6); song=np.tile(line,n)+L*hi; c=cost(song,g*hi); p=1-k/n
    bad+=abs(c-(line.var()+p*(1-p)*(L-g)**2))>1e-9
print('G1 broken in',bad,'of 2000')
hi=np.repeat([0,0,0,0,1,1,1,1],6)
for L,g in ((3,0),(3,3),(0,3),(0,0),(5,3)): print(f'half the song is refrain, lifted {L}, easy place up {g}: lift costs',round(cost(np.tile(low,8)+L*hi,g*hi)-low.var(),2))
v=rng.normal(0,4.4,200000); tune=rng.normal(0,2.5,200000); tot=((tune[:,None][:2000]-v[None,:2000])**2).mean(); k=(tune[:2000].mean()-v[:2000].mean())
print('G3 tune spread',round(tune[:2000].var(),1),'+ voices spread',round(v[:2000].var(),1),'=',round(tune[:2000].var()+v[:2000].var(),1),'counted',round(tot-k*k,1),'| share of the voices',round(4.4**2/(4.4**2+2.5**2),2))
print('print: 16.1 dB louder went with 8.2 half-steps higher:',round(8.2/16.1,2),'half-steps a decibel; held to one pitch they got',round(8.3/16.1,2),'of the loudness')
