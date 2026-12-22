# AUDIT: the argument of Theorem 1 (iii) does not see the spectral type.  Example with ALL its hypotheses and ALL its conclusions
# in which every eigenfunction has finite support.
#
# On l^2(N_0) let E_r be the averaging over the dyadic blocks of length 2^r, p_r = 2^(-2^r), H = sum_{r>=0} p_r E_r.
#  * bounded, self-adjoint, bounded on l^1, and 0 <= H(n,m) <= C 2^(-|n-m|) (n, m in a common block of length 2^s implies |n-m| < 2^s);
#  * sum_n (E_r psi)(n) = sum_n psi(n), so ell(psi) = sum_n psi(n) satisfies ell(e^{-itH} psi) = e^{-iut} ell(psi), u = sum_r p_r;
#  * the Haar functions h (block of length 2^(r+1), values +-2^(-(r+1)/2), mean zero) are a complete orthonormal system of eigenfunctions,
#    with eigenvalue lam_r = sum_{s<=r} p_s; u is not an eigenvalue.
# So Section 3.5 of CONSTRUCTOR.md applies verbatim (g = 1, d = 1): the l^1 mass outside every ball has liminf of time averages >= 1 and
# all moments p > 1 diverge, although the spectrum is pure point with finitely supported eigenfunctions.
import mpmath as mp, random
mp.mp.dps = 60
RM = 14                                          # number of levels kept; the tail of the series is 2^-RM
p = [mp.mpf(2)**(-2**r) for r in range(RM+3)]
gap = [mp.fsum(p[s+1:]) for s in range(RM+1)]    # u - lam_s

def level_masses(t):
    """|psi_t(n)| 2^r for n in [2^r, 2^(r+1)), r = 0..RM-1, and |psi_t(0)|; psi_0 = delta_0; common phase e^{-iut} removed"""
    ph = [mp.expj(t*g) for g in gap]
    tail = [mp.mpf(0)]*(RM+2)                    # tail[r] = sum_{s>=r} 2^-(s+1) ph_s  (last term doubled: remaining levels, phase ~ 1)
    tail[RM] = mp.mpf(2)**(-RM)
    for r in range(RM-1, -1, -1): tail[r] = tail[r+1]+mp.mpf(2)**(-(r+1))*ph[r]
    out = [abs(tail[r+1]-mp.mpf(2)**(-(r+1))*ph[r])*2**r for r in range(RM)]
    ell = tail[0]+sum((tail[r+1]-mp.mpf(2)**(-(r+1))*ph[r])*2**r for r in range(RM))
    return abs(tail[0]), out, ell

random.seed(3)
print('conserved sum at a random time (must be 1, truncation error 2^-14):', mp.nstr(level_masses(mp.mpf(random.random()*1e9))[2], 8))
print('time averages over [0,T], 200 random times:   T,   l1 mass at n>=2, n>=4, n>=8, n>=16, n>=32,   l2 mass at n>=8, n>=32')
for e in (1, 2, 4, 6, 10, 15, 20, 30):
    T = mp.mpf(10)**e; S = [0]*5; L2 = [0]*2; K = 200
    for _ in range(K):
        a0, out, _e = level_masses(T*mp.mpf(random.random()))
        for i in range(5): S[i] += float(sum(out[i+1:]))/K
        for i, r0 in enumerate((3, 5)): L2[i] += float(sum(out[r]**2/2**r for r in range(r0, RM)))/K
    print(f'   1e{e:<3d}', ' '.join(f'{x:7.4f}' for x in S), '   ', ' '.join(f'{x:.2e}' for x in L2))
