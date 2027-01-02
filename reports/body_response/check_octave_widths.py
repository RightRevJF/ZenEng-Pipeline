"""Arithmetic for section 11 of IDEA_an_octave_of_room.md. The formula at four widths of voice, and the 21 ranges printed by Herbst and others 2012, table 3."""
from fractions import Fraction as F
import statistics as s
lost=lambda W,w:min(F(1),max(F(0),1-F(W-w+1,12)))
for W in (19,22,23,24,31,38):
    print('voices',W,'| all sing a part 12 wide: sure of',1-lost(W,12),'| 19 wide:',1-lost(W,19),'| widest tune sure of everybody:',W-11)
print('voices 22 against the 1979 study, widths 9 16 18 24:',[round(float(1-lost(22,w)),2) for w in (9,16,18,24)],'study .98 .84 .75 .50')
r=[34,33,32,40,38,37,40,32,37,31,36,36,35,43,40,41,43,41,37,45,40]
print('Herbst table 3:',len(r),'people, mean',round(s.mean(r),1),'sd',round(s.stdev(r),2),'least',min(r),'most',max(r))
