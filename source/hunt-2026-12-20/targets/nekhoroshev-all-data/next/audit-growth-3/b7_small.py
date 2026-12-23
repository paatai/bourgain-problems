# the cases of b7_more.py in which rho was not yet small enough
from b7_compare import *
import math
def orders(e,r): return [round(math.log(e[i]/e[i+1])/math.log(r[i]/r[i+1]),2) for i in range(len(r)-1)]
S1=(64,[(10,7)]); J2=(49,[(5,9),(8,11)]); J2q4=(64,[(7,11),(10,12)])
print("# q=3, odd and even data, one link, smaller rho (expected order 6)")
for s in (-1,1):
    r=(0.22,0.19,0.165); print("  orders",orders([run(3,1.0,0.0,1,*S1,0.1,x,0.0125,1024,0.00025,200,sym=s) for x in r],r),flush=True)
print("# q=3, two links"); r=(0.25,0.21,0.18); print("  orders",orders([run(3,1.0,0.0,1,*J2,0.1,x,0.012,1024,0.00025,200) for x in r],r),flush=True)
print("# q=4, two links (expected order 8)"); r=(0.22,0.2,0.18); print("  orders",orders([run(4,1.0,0.0,1,*J2q4,0.1,x,0.0003,1024,0.00015,200) for x in r],r),flush=True)
print("# q=4, two links, dilation k=2: the error must not grow"); run(4,1.0,0.0,2,*J2q4,0.1,0.22,0.0003,1024,0.00015/4,200)
