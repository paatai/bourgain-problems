from b7_compare import *
import math
def orders(e,r): return [round(math.log(e[i]/e[i+1])/math.log(r[i]/r[i+1]),2) for i in range(len(r)-1)]
J1=(25,[(4,7)]); S1=(64,[(10,7)]); J2=(49,[(5,9),(8,11)]); J2q4=(64,[(7,11),(10,12)])
print("# G=512: no aliasing of first order products.  q=3, one link, pure power (expected order 6)")
r=(0.35,0.3,0.25); print("  orders",orders([run(3,1.0,0.0,1,*J1,0.1,x,0.04,512,0.001,200) for x in r],r))
print("# q=3 with a small term 0.05|u|^8 u (expected order 2; the size 1 of the coefficient gives phase errors > 1 for these rho)")
r=(0.35,0.3,0.25,0.2); print("  orders",orders([run(3,1.0,0.05,1,*J1,0.1,x,0.04,512,0.001,200) for x in r],r))
print("# dilation k: the error must not grow with k")
for k in (1,2,3): run(3,1.0,0.0,k,*J1,0.1,0.35,0.04,512,0.001/k**2,200)
for k in (1,2,3): run(3,1.0,0.05,k,*J1,0.1,0.35,0.04,512,0.001/k**2,200)
print("# q=3, even and odd data (nu=2), one link")
for s in (1,-1):
    r=(0.35,0.3,0.25); print("  orders",orders([run(3,1.0,0.0,1,*S1,0.1,x,0.0125,1024,0.00025,200,sym=s) for x in r],r))
print("# q=3, two links")
r=(0.35,0.3,0.25); print("  orders",orders([run(3,1.0,0.0,1,*J2,0.1,x,0.012,1024,0.00025,200) for x in r],r))
print("# q=4, one link (expected order 8)")
r=(0.4,0.35,0.3); print("  orders",orders([run(4,1.0,0.0,1,*J1,0.1,x,0.0035,512,0.0008,200) for x in r],r))
print("# q=4, two links")
r=(0.35,0.3,0.25); print("  orders",orders([run(4,1.0,0.0,1,*J2q4,0.1,x,0.0003,1024,0.00015,200) for x in r],r))
