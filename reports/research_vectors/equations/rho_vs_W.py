import sys; sys.argv=[sys.argv[0]]
from pir_home import run
for W in [1,2,4]:
    row=[]
    for rho in [0.02,0.05,0.1,0.2,0.3]:
        b,_=run(5,0.6,rho,W,n=250); row.append(f"{rho}:{b:.3f}")
    print("W",W," ".join(row), flush=True)
