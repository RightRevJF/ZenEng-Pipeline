from aot_page03_counts_copy import solve, most, forms
from aot_page01_counts_copy import logP
# Best play's own choice at a tie, room 1: after one line A, a new line B comes; he holds A (heard once)
for n in (4,6,8):
    v,agree,ex,pol=solve(n,1)
    # history (0,)? first line taken up gives hist ('o',); then newcomer 'o' at t=1 with held (1,)
    key=(('o',),(1,))
    print('lines',n,': after A then a new B, best play: ',pol.get(key), '  (keep = hold on to A; 0 = take up B)')
    print('   when the newcomer is the least heard, best play agrees with "keep the old":',agree)
