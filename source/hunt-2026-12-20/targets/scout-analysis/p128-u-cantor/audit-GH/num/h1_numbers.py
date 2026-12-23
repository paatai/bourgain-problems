"""THEOREM-H: all 'for large i' conditions of Sections 2, 3 in logarithmic form, with every absolute constant replaced by C0,
 and the exact lengths of early and late gaps for i=18..21."""
import numpy as np
L2 = np.log(2)
def conds(i, C0):
    lc = np.log(C0); r = i**4; b = 2.0**(i-1); z = -float(i)**3; z1 = -float(i-1)**3; lm = -float(i)**2
    lN = 2*i**3+1e-9; lDel = lc-i**4*np.log(4); lDel1 = lc-(i-1)**4*np.log(4)
    add = lambda *a: np.logaddexp.reduce(a)
    tol = -(i+2)*L2+lm
    return {
     'r_i<2^{i-1}': (np.log(r) < np.log(b)),
     '2^i>=2 i^4+..(cells i+1, early gaps i+1 <= 4^{-i^4})': (-2*b*L2 <= -i**4*np.log(4)),
     'C2 eps<=m*': (lc+6*np.log(i)+z <= lm),
     '(1) periodicity': (add(lDel+3*i**3+L2, L2-lN) <= z),
     '(2) Im small': (add(lDel+3*i**3+lc, lc-2*i**3) <= z),
     '(3) Im mean': (add(lc+np.log(1+lN)-lN, lDel) <= z),
     'loss C2 eps/m': (lc+6*np.log(i)+z-lm <= -(i+1)*L2+lm),
     'Y>=y/2': (-b*L2-3*z1 <= -L2),
     'uncovered part': (add(lDel1-3*z1, (r+10)*L2+2*i**3-b*L2-3*z1)+lc <= tol),
     'tail y/rho': (lc+2*z1 <= tol),
     'constants on windows': (lc+lN-b*L2-3*z1 <= tol),
     'Delta/Lambda': (lDel+lc <= tol)}
for C0 in (10., 1e3, 1e6):
    first = {}
    for i in range(3, 400):
        for k, v in conds(i, C0).items():
            if not v: first[k] = i+1
    print(f'C={C0:g}: each condition holds for all i (up to 400) from: ', {k: first.get(k, 3) for k in conds(5, C0)})
beta = 1.0; J = 2**21
eps = 0.5**np.minimum(np.arange(1, J+1), 1070.0); idx = 2**np.arange(2, 22); eps[idx-1] = beta/np.arange(2, 22)
logP = np.concatenate([[0], np.cumsum(np.log1p(-eps))])/L2; j = np.arange(0, J+1); log2L = -j+logP
le = np.where(np.isin(np.arange(1, J+1), idx), np.log2(eps), -np.arange(1, J+1.0))
gap = le+log2L[:-1]                      # log2 of the length of a gap of generation j=1..J (L_0=1)
cE = np.log2(np.prod(1-0.5**np.arange(1, 200)))
for i in range(18, 22):
    a, r = 2**(i-1), i**4; Lam = log2L[2**i-1]; Lam1 = log2L[a-1]; end = min(2**i-1, J)
    early = gap[a:a+r].max(); late = gap[a+r:end].max() if a+r < end else -np.inf
    print(f'i={i}: r_i={r} < 2^(i-1)={a}: {r<a}; log2(early/Lambda_(i-1))={early-Lam1:.2f} <= {-a}: {early-Lam1<=-a}; log2(late/Lambda_i)={late-Lam:.2f} <= {-cE-2*r:.2f}: {late-Lam<=-cE-2*r}; log2(Lambda_i/Lambda_(i-1))={Lam-Lam1:.2f} <= {-a}: {Lam-Lam1<=-a}; P/R in [c_E,1]: {2**logP[2**i]/np.prod(1-beta/np.arange(2,i+1)):.4f} (c_E={2**cE:.4f})')
