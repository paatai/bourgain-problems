"""Second audit of P027, check of Remark 7(3) in the version 32c04fff (AI-generated, own program, one core).

A. The induction step |P_{j-1}|^2 <= 5j/n  =>  |P_j|^2 <= 5(j+1)/n  as a pointwise statement: worst case over |P|, the phase of v
   and the error of G_j, by a grid search; and the two elementary inequalities that the text does not write out, in exact arithmetic.
B. n = 64 (the smallest n of the text): the first steps with true trigonometric polynomials, q_1 = 1.
C. The complete construction for small n with q_1 = 1: spectrum of F, coefficients and L^1 norm of rho, value (rho*F)(1),
   and the last inequality 4K >= n^(1/2) a - 2|P_n| for the extension f -> rho*f, whose norm K is known.
D. The numbers in "What stays open".
"""
from fractions import Fraction as Fr
import numpy as np

print("A. induction step")
# exact, n = 64; both left sides decrease in n
n = 64
r = Fr(9, 4)                                   # (5 + 4/64)^(1/2) = 9/4 exactly
assert r*r == 5 + Fr(4, 64)
# n * (2 r n^(-3/2) + n^(-3)) with n^(1/2) = 8
print("   n(2|P'| n^-3/2 + n^-3) <=", float(2*r/8 + Fr(1, 64**2)), "(must be <= 1)")
assert 2*r/8 + Fr(1, 64**2) <= 1
print("   (3 + 1/n)^2 =", float((3 + Fr(1, 64))**2), "(must be <= 10)")
assert (3 + Fr(1, 64))**2 <= 10
worst = 0
th = np.linspace(0, 2*np.pi, 721)
for n in (64, 65, 100, 343, 1000, 10**5):
    c = n**-0.5
    for j in sorted(set([2, 3, 4, 5, 6, 8, 16, 32, n//2, n - 1, n])):
        # P = x >= 0 without loss of generality (rotate P and v together)
        x = np.unique(np.concatenate([np.linspace(0, (5*j/n)**.5, 2001), np.linspace(0, min(3*c, (5*j/n)**.5), 2001)]))[:, None]
        v = np.exp(1j*th)[None, :]
        g = -x**2/np.maximum(x**2, 1/n)
        new = np.abs(x + c*(np.conj(v) + g*v)) + n**-1.5      # the error of G_j points outwards
        q = np.max(new)**2*n/(5*(j + 1))
        worst = max(worst, q)
        assert q <= 1 + 1e-12, (n, j, q)
print("   worst value of n|P_j|^2/(5(j+1)) over the grid:", round(worst, 6))


def build(n, L, steps=None, verbose=False):
    """polynomials on a grid of 2^L points; G_j is a de la Vallee-Poussin mean of g with maximal error <= 1/n on the grid"""
    m = 1 << L
    k = np.arange(m)
    freq = np.where(k < m//2, k, k - m)
    c = n**-0.5
    def mono(q): return np.exp(2j*np.pi*((q*k) % m)/m)
    q = [1]
    P = c*np.conj(mono(1))
    F = np.zeros(m, complex)
    rows = [(1, 1, 0, np.max(np.abs(P)))]
    for j in range(2, (steps or n) + 1):
        g = -P**2/np.maximum(np.abs(P)**2, 1/n)
        gh = np.fft.fft(g)/m
        D = 1
        while True:
            w = np.clip(2 - np.abs(freq)/D, 0, 1)          # 1 for |k| <= D, 0 for |k| >= 2D
            G = np.fft.ifft(gh*w)*m
            if np.max(np.abs(G - g)) <= 1/n:
                break
            D = max(D + 1, int(1.25*D))
            if D > m//16:
                return None if steps is None else (q, P, F, freq, rows)
        deg = 2*D - 1 if D > 1 else 1
        qj = max(4*q[-1], deg + 1)
        if qj + deg >= m//2:
            return None if steps is None else (q, P, F, freq, rows)
        z = mono(qj)
        P = P + c*(np.conj(z) + G*z)
        F = F + c*G*z
        q.append(qj)
        rows.append((j, qj, deg, np.max(np.abs(P))))
        assert np.max(np.abs(P))**2 <= 5*(j + 1)/n + 1e-12
    return q, P, F, freq, rows


print("B. n = 64, first steps with true polynomials (grid 2^23)")
q, P, F, freq, rows = build(64, 23, steps=6)
for j, qj, deg, mx in rows:
    print(f"   j={j} q_j={qj:8d} deg G_j={deg:8d}  n max|P_j|^2 = {64*mx**2:7.4f}  bound 5(j+1) = {5*(j+1)}")
Fh = np.fft.fft(F)/len(F)
print("   largest coefficient of F at k <= 0:", f"{np.max(np.abs(Fh[freq <= 0])):.1e}")
assert np.max(np.abs(Fh[freq <= 0])) < 1e-12

print("C. complete construction, small n, q_1 = 1")
for n, L in ((3, 16), (4, 19), (5, 22)):
    out = build(n, L)
    if out is None:
        print("   n =", n, ": grid too small"); continue
    q, P, F, freq, rows = out
    m = len(P)
    a = 1.0                                              # largest admissible value; the text needs n >= 64 for a = 2n^(-1/6) <= 1
    Fh, Ph = np.fft.fft(F)/m, np.fft.fft(P)/m
    # rho by its Fourier coefficients 2 (a/2)^|eps|, sum eps = -1
    coeff = {0: {0: 1.0}}                                # sigma -> {k: value}
    for qj in q:
        new = {}
        for s, d in coeff.items():
            for k0, val in d.items():
                for e, f in ((0, 1.0), (1, a/2), (-1, a/2)):
                    dd = new.setdefault(s + e, {})
                    assert k0 + e*qj not in dd            # the sums eps_j q_j are pairwise different
                    dd[k0 + e*qj] = val*f
        coeff = new
    rho = {k0: 2*val for k0, val in coeff[-1].items()}
    allk = [k0 for d in coeff.values() for k0 in d]
    assert len(allk) == len(set(allk)) == 3**n
    assert all(abs(rho[-qj] - a) < 1e-14 for qj in q)
    other = max(abs(v) for k0, v in rho.items() if -k0 not in q)
    rh = np.zeros(m, complex)
    for k0, v in rho.items(): rh[k0 % m] += v
    l1 = np.mean(np.abs(np.fft.ifft(rh)*m))
    lhs = sum(v*Fh[k0 % m] for k0, v in rho.items())
    rhoP = sum(v*Ph[k0 % m] for k0, v in rho.items())
    # the extension f -> rho*f of w has norm at most K0 = max(|rho|_1, n^(1/2) max|rho^|)
    K0 = max(l1, n**.5*max(abs(v) for v in rho.values()))
    print(f"   n={n} q={q} |P_n|={np.max(np.abs(P)):.4f} F^(k<=0)<={np.max(np.abs(Fh[freq <= 0])):.1e} |rho|_1={l1:.4f}"
          f" other={other:.4f}<={2*(a/2)**3:.4f} (rho*F)(1)-(rho*P_n)(1)+n^(1/2)a={abs(lhs - rhoP + n**.5*a):.1e}"
          f"  (|P_n|+1)K0={(np.max(np.abs(P)) + 1)*K0:.3f}>={abs(lhs):.3f}")
    assert np.max(np.abs(Fh[freq <= 0])) < 1e-12 and l1 <= 2 and other <= 2*(a/2)**3 + 1e-14
    assert abs(lhs - rhoP + n**.5*a) < 1e-9 and abs(rhoP) <= l1*np.max(np.abs(P)) + 1e-9
    assert (np.max(np.abs(P)) + 1)*K0 >= abs(lhs) - 1e-9

print("D. numbers in 'What stays open'")
from mpmath import mp, mpf, log, sqrt, cbrt
mp.dps = 30
B = lambda n: (2*cbrt(mpf(n)) - 4)/(42*sqrt(1 + log(mpf(n))))
A = lambda n: (sqrt(mpf(n))/(2*(1 + log(mpf(n)))) - 4)/(42*sqrt(1 + log(mpf(n))))
ld = lambda n: log(mpf(n)) + (n + 1)*log(mpf(4))
for name, f, n0 in (("(4.2)", A, 48111170), ("2n^(-1/6)", B, 533368)):
    print(f"   {name}: n={n0 - 1}: {mp.nstr(f(n0 - 1), 12)}, n={n0}: {mp.nstr(f(n0), 12)}, log(n 4^(n+1)) = {mp.nstr(ld(n0), 10)}")
    assert f(n0 - 1) <= 1 < f(n0)
assert ld(533368) < 8*10**5 and ld(48111170) > 6*10**7
print("all assertions passed")
