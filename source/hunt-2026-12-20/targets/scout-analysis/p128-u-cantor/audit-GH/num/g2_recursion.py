"""Section 5 of THEOREM-G: largest solutions of D_i = D_{i-1}+G(e_i D_i) (equality in Lemma 3(c), without 2^{-i}).
Claim: if i e_i is bounded and sum R_i = oo, there is no solution with D_i -> oo and R_i D_i bounded; if sum R_i < oo there are such solutions.
G1 = sharp small-e limit log cosh x;  G2 = the G of the text with c_1 = 0.1 (min{4x^2, x-c_1 min(x,1)})."""
import numpy as np
def lc(x): return x+np.log1p(np.exp(-2*x))-np.log(2)
def G2(x, c=.1): return min(4*x*x, x-c*min(x, 1))
def step(Dp, e, G):         # largest root of D-G(eD)=Dp : iterate downwards from the upper bound Dp/(1-e)
    D = Dp/(1-e)
    for _ in range(400):
        Dn = Dp+G(e*D)
        if abs(Dn-D) <= 1e-13*D: return Dn
        D = Dn
    return D
def run(eseq, D0, G, marks):
    D, R, S, out = D0, 1., 0., []
    for i, e in enumerate(eseq, 1):
        D = step(D, e, G) if e*D > 1e-9 else D; R *= 1-e; S += R
        if i in marks: out.append((i, D, R*D, S))
    return out
N = 300000; marks = {10**k for k in range(1, 6)} | {N}
for name, G in (('log cosh', lc), ('G text, c1=0.1', G2)):
    for beta in (.5, .9, 1., 1.1, 1.5, 2.):
        for D0 in (5., 60.):
            o = run((min(.5, beta/i) for i in range(1, N+1)), D0, G, marks)
            print(f'{name:15s} beta={beta:3.1f} D_0={D0:4.0f} | D_i: '+' '.join(f'{x[1]:.4g}' for x in o)+' | R_iD_i: '+' '.join(f'{x[2]:.3g}' for x in o))
print('\nWithout sup i e_i < oo: e_n = 2/(l+3) at n=l^3, e_n = 4^{-n} otherwise (so sum R_n = oo, sum over the large ones < oo)')
ls = {l**3: 2/(l+3) for l in range(1, 67)}
for D0 in (5., 60.):
    o = run((ls.get(n, 4.**-n if n < 500 else 0.) for n in range(1, N+1)), D0, lc, marks)
    print(f'  D_0={D0:3.0f} | D_i: '+' '.join(f'{x[1]:.4g}' for x in o)+' | R_iD_i: '+' '.join(f'{x[2]:.3g}' for x in o)+' | sum R: '+' '.join(f'{x[3]:.4g}' for x in o))
