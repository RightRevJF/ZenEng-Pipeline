"""Page 4's line on copies, for any speed of learning: a line heard j times is s_j things, s never rising. Lean of a line = sum of s_j (g_j - g_{last+1-j})."""
import random
random.seed(1); bad=sign=N=0
for _ in range(20000):
    r=random.randint(2,7); g=[random.randint(1,6) for _ in range(r-1)]; s=sorted([random.randint(1,9) for _ in range(r-1)],reverse=True)
    lean=sum(a*b for a,b in zip(s,g))-sum(a*b for a,b in zip(s,g[::-1])); N+=1
    if g==sorted(g) and lean>0: bad+=1          # waits that never shorten: lighter as sung, or level
    if g==sorted(g,reverse=True) and lean<0: bad+=1
print(N,'lines; waits that never shorten but heavier as sung, or the other way about:',bad)
