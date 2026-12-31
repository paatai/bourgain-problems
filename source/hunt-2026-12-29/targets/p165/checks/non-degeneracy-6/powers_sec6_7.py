#!/usr/bin/env python3
from powers import *
# ---------- Section 6: everything is compared with eps0 = -3+4c1 ----------
print('=== Section 6 (needed: eps0 = %s) ==='%(-3+4*c1))
need=-3+4*c1
R_M=one           # radius of the region ~ M
def reg(mu): return (mu if mu>one else one)
mus=[one+cpp,mk(Fr(5,4)),mk(Fr(3,2)),mk(Fr(7,4)),L6]
zeta_M=mk(0)                     # ||zeta^(M)||
def zeta_mu(mu): return -(mu+1)*h+c5      # ||P_~mu zeta^(mu)||
def zeta_mu_low(mu): return zeta_mu(mu)-mu*h      # lambda<<mu (at least lambda>=1: factor (lambda mu)^{-1/2})
def Zreg(mu): return (mu-1)*h                     # ||Z'|| on the ball of radius mu
# s: ||chi_R s|| <= R^{1/2} L6^{-3/2}
s_src=-Fr(3,2)*L6
print(' Lemma 6.2 source pieces (per R^{1/2}), needed',s_src)
for j0 in [mk(0),one*h,one,L6]:
    rel(f'three big waves',-Fr(3,2)*L6,s_src+cpp)
    rel(f'pair h wbar_l (edge), j0=M^{j0}, further wave (j0 L6)^-1/4',j0-2*L6-(j0+L6)/4,s_src+cpp)
    rel(f'pair |h|^2-4s, j0=M^{j0}, further wave (j0 L6)^-1/4',-Fr(3,2)*L6+j0/2-((j0+L6)/4),s_src+cpp)
for j0 in [-L6,mk(-1),mk(0),one,L6]:
    amp=(j0 if j0>mk(0) else mk(0))/2-L6; coef=(j0/2 if j0<mk(0) else -j0/2)
    rel(f'H big, one wave of same type (edge), first alternative, j0=M^{j0}',amp+coef-(j0+L6)/2,s_src+cpp)
    rel(f'H big, one wave of same type (edge), second alternative, j0=M^{j0}',amp+(j0/2 if j0<mk(0) else mk(0))-(j0+L6)/2,s_src+cpp)
print(' T1:')
rel('mu=M (1) wave of w, L4 L4 L2',-one*h+(R_M/2+s_src)+0,need)
rel('mu=M (2) Z_k big',-one*h+R_M/2+s_src,need)
rel('mu=M (3) only s_kappa big, bilinear',R_M/2+s_src-one*h,need)
rel('mu=M lambda<=M_-  zeta small: M^{-1/2+c5}',-one*h+c5+R_M/2+s_src,need)
for mu in mus:
    rel(f'mu={mu}: lambda<<mu',mu/2+s_src+zeta_mu_low(mu)+Zreg(mu),need)
    rel(f'mu={mu}: lambda~mu with another big factor mu^-1/2',mu/2+s_src+zeta_mu(mu)-mu/2+Zreg(mu),need)
rel('several s (sup of one s: L6^-1/2)',-L6/2+R_M/2+s_src,need)
print(' T2:')
rel('(A) three big waves of u',-Fr(3,2)*L6,need)
rel('(A) two big waves and Z_k',-Fr(3,2)*L6,need)
rel('(A) zeta big + two others',-L6-1+3*c5,need)
rel('(B) zeta big, wave of other type',-L6/2-1+3*c5-L6,need)
rel('(B) zeta big, edge pair',-L6-1+3*c5,need)
rel('(C) zeta, Z big, edge',-L6-1+3*c5,need)
rel('(C) zeta, Z big, other type',-L6-L6/2-1+3*c5,need)
rel('(D) two waves, both conj.',-2*L6,need)
for j0 in [mk(0),one*h,one-cpp]:
    rel(f'(D) edge pair h wbar, j0=M^{j0}, factor M^-1/2',j0-2*L6-h+c5,need)
    rel(f'(D) |h|^2-4s, j0=M^{j0}, factor M^-1/2',-Fr(3,2)*L6+j0/2-h+c5,need)
for j0 in [one-cpp,mk(Fr(3,2)),L6]:
    rel(f'(D) j0>=M/10: edge pair with (j0 L6)^-1/2',j0-2*L6-(j0+L6)/2,need)
    rel(f'(D) j0>=M/10: |h|^2-4s with (j0 L6)^-1/2',-Fr(3,2)*L6+j0/2-(j0+L6)/2,need)
rel('(D) mu>=M_+: edge pair j0<=L6 with M^{-1+3c5}, gain/further (j0L6)^-1/4 ignored',mk(0)+L6-2*L6-1+3*c5,need)
rel('(D) mu>=M_+: |h|^2 j0<=L6',-Fr(3,2)*L6+L6/2-1+3*c5,need)
rel('(E) trivial bound without Lemma 3.4: L6^-1 M^-1/2  (must be BAD)',-L6-h+c5,need)
rel('(E) with Lemma 3.4',(-L6-h+c1)-h+c5,need)
rel('(E) frequencies [j*,M/10]',-L6-h+c5-(js+L6)/2,need)
rel('(E) j0>=M/10',-L6-(one+L6)/2,need)
rel('(E) mu>=M_+ trivial',-L6-1+3*c5,need)
rel('(E) edge pair h Zbar_l, j0=M^{1-}',one-2*L6-h+c5,need)
print(' Lemma 3.4 pieces, needed L6^-1 M^{-1/2+c1} =',-L6-h+c1)
n34=-L6-h+c1+cpp
rel('g>=M^3',mk(-3)+cpp,n34)
rel('Step1 g^-1/4 at g=L6',-L6-L6/4,n34)
rel("Step1 (g m')^-1/2 at g=L6",-L6-(L6+mprime)/2,n34)
rel("Step2 (m'M)^1/2 g^-1/4",-L6+(mprime+1)/2-L6/4,n34)
rel("Step2 (m'M)^1/2 W^-1/2",-L6+(mprime+1)/2-W/2,n34)
rel("Step3 j* m'",-L6+js+mprime,n34)
