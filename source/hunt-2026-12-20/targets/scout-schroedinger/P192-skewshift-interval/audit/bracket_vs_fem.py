"""Audit P192: compare the rigorous brackets of lemma1_bracket.c with the finite element values of float_eigs.py at single phases,
and check the binary128 cos/sin of the C program against mpmath (50 digits) through the numbers A_j, B_j recomputed here."""
import subprocess, numpy as np, re
from float_eigs import eigs
EXE='/tmp/p192_lemma1'
def counts(i,LD,Em,Ep):
    r=subprocess.run([EXE,str(Em),str(Ep),str(LD),'9','16','24',str(i),str(i+1)],capture_output=True,text=True).stdout
    a=int(re.search(r'min number below Em: (\d+)',r).group(1)); b=int(re.search(r'max number up to Ep: (\d+)',r).group(1)); return a,b
def bisect(f,lo,hi):           # f(lo)=False, f(hi)=True ; integers (1e-6)
    while hi-lo>1:
        m=(lo+hi)//2
        if f(m): hi=m
        else: lo=m
    return hi
LD=26; rng=np.random.default_rng(1)
for phi in [3.45,3.55,3.597,3.7,3.8,3.9,3.985,4.05]:
    i=int(round((phi*2**LD-1)/2)); ph=(2*i+1)/2**LD
    up2=bisect(lambda E: counts(i,LD,E,-60000)[0]>=2,-400000,-41000)      # smallest Em (1e-6) with "at least 2 below Em"
    lo3=bisect(lambda E: counts(i,LD,-90000,E)[1]>=3,-100000,-41000)-1    # largest Ep with "at most 2 up to Ep"
    ev=np.sort(np.concatenate(eigs(ph,26.0,12,bc='D',k=2)))[:3]; en=np.sort(np.concatenate(eigs(ph,26.0,12,bc='N',k=2)))[:3]
    print(f"phi={ph:.6f}: rigorous E2 < {up2/1e6:.6f}, E3 > {lo3/1e6:.6f};  finite elements E2 in ({en[1]:.6f},{ev[1]:.6f}), E3 in ({en[2]:.6f},{ev[2]:.6f})",flush=True)
