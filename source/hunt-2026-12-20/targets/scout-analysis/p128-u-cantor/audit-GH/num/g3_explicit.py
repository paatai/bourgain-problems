"""Theorem G with explicit thresholds (Lemma 1 of H instead of Lemma 2 of G):
   Q_i=i/R_i, q=Q_{i+1}, zeta_i=exp(-4q), h=zeta_i^3, N_i=ceil(zeta_i^-2), n_i=ceil(C Q_i), nu_i=exp(-C Q_i), m_i^*=exp(-Q_i).
 All conditions of Sections 3, 4 of G and of Lemma 1 of H in logarithmic form; every unspecified absolute constant is replaced by K.
 Second part: recounted sequence (F against G): the same thresholds hold, sum R = oo, sup i e_i = oo."""
import numpy as np
L2 = np.log(2); add = np.logaddexp
def check(e, C, K):
    R = np.cumprod(1-e); i = np.arange(1, len(e)+1); Q = i/R; q = np.append(Q[1:], np.nan); lK = np.log(K)
    lz = -4*q; lz1 = np.append(np.nan, lz[:-1]); lm = -Q; lnu = -C*Q; lnu1 = np.append(np.nan, lnu[:-1])
    n = np.ceil(C*Q); nn = np.append(n[1:], np.nan); lnun = np.append(lnu[1:], np.nan); lN = 8*q+1e-9
    leps = np.log(16*q*q)+lz
    D = {'comparison Q_i<=q<=4Q_i': (q >= Q) & (q <= 4*Q),
         'nu_i<=2^{-i-1}': lnu <= -(i+1)*L2,
         'C2 eps<=m*': lK+leps <= lm,
         'loss C2 eps/m': lK+leps-lm <= -(i+1)*L2+lm,
         '(1)': add(np.log(4)+lnu-3*lz, L2-lN) <= lz,
         '(2)': lK+add(add(-nn*L2, L2+lnu), add(L2+lnun-nn*L2, 5*lz))-3*lz <= lz,
         '(3)': add(lK+np.log(1+lN)-lN, L2+lnu) <= lz,
         'Y>=y/2': -n*L2-3*lz1 <= -L2,
         'passage y_{i-1}->Lambda_i': lK+add(add(2*lz1, L2+lnu1-3*lz1), add(lN+L2-n*L2-3*lz1, L2+lnu)) <= -(i+2)*L2+lm}
    ok = np.ones(len(e), bool); first = {}
    for k, v in D.items():
        v = v[1:-1]; bad = np.where(~v)[0]; first[k] = int(bad[-1]+3) if len(bad) else 2
    return first
N = 4000; i = np.arange(1, N+1)
seqs = {'min(1/2,1/i)': np.minimum(.5, 1/i), 'min(1/2,0.6/i)': np.minimum(.5, .6/i), 'min(1/2,3/i)': np.minimum(.5, 3/i),
        '1/((i+1)log(i+2))': 1/((i+1)*np.log(i+2)), 'random O(1/i)': np.minimum(.5, 2*np.random.default_rng(1).random(N)/i)}
for name, e in seqs.items():
    for C in (70., 100.):
        for K in (10., 1e4):
            f = check(e, C, K); print(f'e={name:20s} C={C:4.0f} K={K:7.0f}: all conditions hold for i >= {max(f.values())}', {k: v for k, v in f.items() if v == max(f.values())} if max(f.values()) > 2 else '')
f = check(np.minimum(.5, 1/i), 40., 10.); print('with C=40 (too small), last failure:', {k: v for k, v in f.items() if v > 100})
# recounted sequence
e, big, l, Rl = [], [], 0, 1.
while len(e) < 200000:
    e.append(2/(l+4)); big.append(len(e)); Rl *= 1-2/(l+4); l += 1
    M = int(np.ceil(1/Rl)); e += [4.**-min(len(e)+a+1, 500) for a in range(M)]
e = np.array(e[:200000]); R = np.cumprod(1-e); ii = np.arange(1, len(e)+1)
b = [x for x in big if x <= len(e)]
print(f'recounted: sum of R over all steps up to i=10^3,10^4,10^5,2*10^5: {[round(R[:k].sum(), 1) for k in (1000, 10000, 100000, 200000)]}; sum of R over the original large steps: {R[np.array(b)-1].sum():.4f}; max i e_i up to the same i: {[round((ii*e)[:k].max(), 1) for k in (1000, 10000, 100000, 200000)]}')
print('recounted, C=70, K=10^4: all conditions hold for i >=', max(check(e, 70., 1e4).values()))
# example j_i=i^4, eps_j=2^-j: 2^{-j}<=nu_i 2^{j-j_i} for j>(i-1)^4 and i^4-(i-1)^4>=C Q_i, beta=1
C = 70.; e = np.minimum(.5, 1/i); Q = i/np.cumprod(1-e); x = i.astype(float)
c1 = 2*((x-1)**4+1)*L2 >= x**4*L2+C*Q; c2 = x**4-(x-1)**4 >= C*Q
print('j_i=i^4, eps_j=2^-j otherwise, e_i=min(1/2,1/i): size condition holds from i =', np.where(~c1)[0][-1]+2, ', spacing condition from i =', np.where(~c2)[0][-1]+2)
