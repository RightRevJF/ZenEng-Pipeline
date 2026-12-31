from aot_page02_counts_copy import clash
from aot_page01_counts_copy import forms
for cfg in ((.2,.05,16),(.2,.05,4),(.2,.2,16),(.2,.5,16),(.2,1,16)):
    fs=list(forms(8))
    r=sorted(((round(clash(x,*cfg),2),x) for x in fs),reverse=True)
    print(cfg,'round',round(clash('ABCABCAB',*cfg),2),'round4',round(clash('ABCDABCD',*cfg),2),'AABACADA',round(clash('AABACADA',*cfg),2),'top',r[:3])
