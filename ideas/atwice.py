exec(open('lenfree.py').read().split('for n in')[0])
exec(open('mixdefs.py').read().split('\n',1)[1])
exec(open('bounds.py').read().split('def bounds')[0].split('\n',2)[2])
for n in (8,16,32):
    c=(2,)*(n//2)
    lo_arg=max(partitions(n), key=lambda c: log2pml_lo(c)-mixq(c))
    print(n,'all-twice exact regret', round(log2pml_lo(c)-mixq(c),2), ' lower-bound max at', lo_arg[:6], '...', round(log2pml_lo(lo_arg)-mixq(lo_arg),2), flush=True)
