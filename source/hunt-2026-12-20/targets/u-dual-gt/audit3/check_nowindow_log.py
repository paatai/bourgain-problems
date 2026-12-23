# Auditor's check of the side remark in Section 9, item 3: without a window the partial sums of the chirp are not bounded.
# h(y) = e(N y^2/2) on [0,1), 1-periodic, N even; P_{<=0}h(0) = sum_{k<=0} h^(k) (symmetric-limit sense) should be ~ (1/(4 pi)) log N in modulus.
import numpy as np
from math import pi, log
prev=None
for N in (2**8,2**10,2**12,2**14,2**16,2**18):
    # p.v. formula: P_{<=0}h(0) = h(0)/2 + h^(0)/2 - (i/2) * I,  I = int_0^{1/2} [h(-t)-h(t)] cot(pi t) dt with h(-t)=e(N(1-t)^2/2), h(t)=e(N t^2/2)
    m=64*N; t=(np.arange(m)+0.5)/(2*m)
    e=lambda x: np.exp(2j*pi*x)
    I=np.sum((e(N*(1-t)**2/2)-e(N*t**2/2))/np.tan(pi*t))/(2*m)
    y=(np.arange(m)+0.5)/m; h0=np.mean(e(N*y*y/2))
    v=0.5+0.5*h0-0.5j*I
    print(N, abs(v), "slope per log N:", None if prev is None else (abs(v)-prev)/log(4), " 1/(4 pi) =", 1/(4*pi)); prev=abs(v)
